package com.ems.report;

import com.ems.dao.DeviceDao;
import com.ems.dao.EmotionRecordDao;
import com.ems.dao.EmotionTypeDao;
import com.ems.dao.ListQuery;
import com.ems.dao.RecordingDao;
import com.ems.dao.SubjectDao;
import com.ems.entity.DeviceEntity;
import com.ems.entity.EmotionTypeEntity;
import com.ems.entity.RecordingEntity;
import com.ems.entity.SessionEntity;
import com.ems.entity.SubjectEntity;
import io.jmix.core.Sort;
import org.springframework.lang.Nullable;
import org.springframework.stereotype.Component;

import java.text.Collator;
import java.time.Clock;
import java.time.Duration;
import java.time.OffsetDateTime;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;
import java.util.Comparator;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;
import java.util.OptionalDouble;
import java.util.UUID;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

/**
 * Данные отчёта по сеансу: загрузка через DAO и строки бэндов — карты «поле шаблона → значение».
 * Расчёты (длительность, сводка, доли, средние, преобладающая эмоция) — чистые статические
 * функции: результат зависит только от аргументов, аргументы не изменяются.
 */
@Component
public class SessionReportCalculator {

    static final String EMPTY = "—";
    private static final Locale RU = Locale.of("ru");
    private static final DateTimeFormatter DATE = DateTimeFormatter.ofPattern("dd.MM.yyyy");
    private static final DateTimeFormatter DATE_TIME = DateTimeFormatter.ofPattern("dd.MM.yyyy HH:mm");

    /** Одно распознавание: время, название эмоции, уверенность от 0 до 1, имя файла. */
    public record Detection(OffsetDateTime time, String emotion, double confidence, String file) {
    }

    /** Строка сводки: эмоция, количество, доля от всех распознаваний и средняя уверенность. */
    public record EmotionStat(String emotion, long count, double share, double avgConfidence) {
    }

    private final SubjectDao subjectDao;
    private final DeviceDao deviceDao;
    private final RecordingDao recordingDao;
    private final EmotionRecordDao emotionRecordDao;
    private final EmotionTypeDao emotionTypeDao;
    private final Clock clock;

    public SessionReportCalculator(SubjectDao subjectDao, DeviceDao deviceDao, RecordingDao recordingDao,
                                   EmotionRecordDao emotionRecordDao, EmotionTypeDao emotionTypeDao,
                                   Clock clock) {
        this.subjectDao = subjectDao;
        this.deviceDao = deviceDao;
        this.recordingDao = recordingDao;
        this.emotionRecordDao = emotionRecordDao;
        this.emotionTypeDao = emotionTypeDao;
        this.clock = clock;
    }

    // ------------------------------------------------------------ строки бэндов

    /** Бэнд Session: сведения о субъекте, устройстве и сеансе и итоги — одна строка. */
    public Map<String, Object> header(SessionEntity session) {
        SubjectEntity subject = subjectDao.findById(session.getSubjectId()).orElseThrow();
        DeviceEntity device = deviceDao.findById(session.getDeviceId()).orElseThrow();
        List<RecordingEntity> recordings = recordingDao.findAllBySessionId(session.getId());
        List<Detection> detections = detections(recordings);
        ZoneId zone = clock.getZone();
        return Map.ofEntries(
                Map.entry("subject", orEmpty(subject.getFullName())),
                Map.entry("birthDate", subject.getBirthDate() == null ? EMPTY : subject.getBirthDate().format(DATE)),
                Map.entry("deviceModel", orEmpty(device.getModel())),
                Map.entry("serialNumber", orEmpty(device.getSerialNumber())),
                Map.entry("deviceKind", device.getKind() == null ? EMPTY : device.getKind().code()),
                Map.entry("location", orEmpty(device.getLocation())),
                Map.entry("sessionId", session.getId().toString()),
                Map.entry("started", dateTime(session.getStartedAt(), zone)),
                Map.entry("finished", dateTime(session.getFinishedAt(), zone)),
                Map.entry("duration", durationMinutes(session.getStartedAt(), session.getFinishedAt())
                        .map(minutes -> minutes + " мин")
                        .orElse(EMPTY)),
                Map.entry("status", session.getStatus() == null ? EMPTY : session.getStatus().code()),
                Map.entry("recordings", String.valueOf(recordings.size())),
                Map.entry("total", String.valueOf(detections.size())),
                Map.entry("avgConfidence", percent(averageConfidence(detections))),
                Map.entry("dominant", dominant(summarize(detections)).orElse(EMPTY)),
                Map.entry("generatedAt", dateTime(OffsetDateTime.now(clock), zone)));
    }

    /** Бэнд Emotions: распознанные эмоции по времени. */
    public List<Map<String, Object>> emotions(SessionEntity session) {
        ZoneId zone = clock.getZone();
        List<Detection> rows = chronological(detections(recordingDao.findAllBySessionId(session.getId())));
        return IntStream.range(0, rows.size())
                .mapToObj(i -> Map.<String, Object>of(
                        "n", String.valueOf(i + 1),
                        "time", dateTime(rows.get(i).time(), zone),
                        "emotion", rows.get(i).emotion(),
                        "confidence", percent(rows.get(i).confidence()),
                        "file", rows.get(i).file()))
                .toList();
    }

    /** Бэнд Summary: сводка по эмоциям. */
    public List<Map<String, Object>> summary(SessionEntity session) {
        return summarize(detections(recordingDao.findAllBySessionId(session.getId()))).stream()
                .map(stat -> Map.<String, Object>of(
                        "emotion", stat.emotion(),
                        "count", String.valueOf(stat.count()),
                        "share", percent(stat.share()),
                        "avgConfidence", percent(stat.avgConfidence())))
                .toList();
    }

    /** Результаты распознавания по загрузкам сеанса; названия эмоций — из справочника. */
    private List<Detection> detections(List<RecordingEntity> recordings) {
        Map<UUID, String> fileByRecording = recordings.stream()
                .collect(Collectors.toUnmodifiableMap(RecordingEntity::getId, r -> orEmpty(r.getFileName())));
        Map<Long, String> emotionNames = emotionTypeDao.findAll(new ListQuery(200, 0, "id", Sort.Direction.ASC))
                .stream()
                .collect(Collectors.toUnmodifiableMap(EmotionTypeEntity::getId, EmotionTypeEntity::getName));
        return emotionRecordDao.findAllByRecordingIds(fileByRecording.keySet()).stream()
                .map(record -> new Detection(record.getDetectedAt(),
                        emotionNames.getOrDefault(record.getEmotionTypeId(), EMPTY),
                        record.getConfidence(),
                        fileByRecording.get(record.getRecordingId())))
                .toList();
    }

    // ------------------------------------------------------------ расчёты — чистые функции

    /** Длительность сеанса в минутах; пусто, если сеанс ещё не закрыт. */
    static Optional<Long> durationMinutes(OffsetDateTime started, @Nullable OffsetDateTime finished) {
        return Optional.ofNullable(finished).map(end -> Duration.between(started, end).toMinutes());
    }

    /** Порядок таблицы: по времени, при равном времени — по убыванию уверенности. */
    static List<Detection> chronological(List<Detection> detections) {
        return detections.stream()
                .sorted(Comparator.comparing(Detection::time)
                        .thenComparing(Comparator.comparingDouble(Detection::confidence).reversed()))
                .toList();
    }

    /** Средняя уверенность; пусто, если распознаваний нет. */
    static OptionalDouble averageConfidence(List<Detection> detections) {
        return detections.stream().mapToDouble(Detection::confidence).average();
    }

    /** Сводка: по убыванию количества, при равенстве — по названию в русском алфавитном порядке. */
    static List<EmotionStat> summarize(List<Detection> detections) {
        return detections.stream()
                .collect(Collectors.groupingBy(Detection::emotion, Collectors.toUnmodifiableList()))
                .entrySet().stream()
                .map(group -> new EmotionStat(group.getKey(), group.getValue().size(),
                        (double) group.getValue().size() / detections.size(),
                        averageConfidence(group.getValue()).orElse(0)))
                .sorted(Comparator.comparingLong(EmotionStat::count).reversed()
                        .thenComparing(EmotionStat::emotion, Collator.getInstance(RU)))
                .toList();
    }

    /** Преобладающая эмоция — первая строка сводки; пусто, если распознаваний нет. */
    static Optional<String> dominant(List<EmotionStat> summary) {
        return summary.stream().findFirst().map(EmotionStat::emotion);
    }

    // ------------------------------------------------------------ форматы

    static String dateTime(@Nullable OffsetDateTime value, ZoneId zone) {
        return value == null ? EMPTY : value.atZoneSameInstant(zone).format(DATE_TIME);
    }

    /** Доля от 0 до 1 — в процентах с одним знаком после запятой: 0.7125 → «71,3 %». */
    static String percent(double value) {
        return String.format(RU, "%.1f %%", value * 100);
    }

    static String percent(OptionalDouble value) {
        return value.isPresent() ? percent(value.getAsDouble()) : EMPTY;
    }

    static String orEmpty(@Nullable String value) {
        return value == null || value.isBlank() ? EMPTY : value;
    }
}
