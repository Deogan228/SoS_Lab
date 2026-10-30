package com.ems.service;

import com.ems.dao.DeviceDao;
import com.ems.dao.EmotionRecordDao;
import com.ems.dao.ListQuery;
import com.ems.dao.RecordingDao;
import com.ems.dao.SessionDao;
import com.ems.dao.SubjectDao;
import com.ems.dto.SessionDto;
import com.ems.entity.RecordingEntity;
import com.ems.mapper.SessionMapper;
import com.ems.model.Session;
import org.springframework.lang.Nullable;
import org.springframework.stereotype.Service;

import java.time.Clock;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

@Service
public class SessionService {

    private final SessionDao sessionDao;
    private final SubjectDao subjectDao;
    private final DeviceDao deviceDao;
    private final RecordingDao recordingDao;
    private final EmotionRecordDao emotionRecordDao;
    private final SessionMapper mapper;
    private final Clock clock;

    public SessionService(SessionDao sessionDao, SubjectDao subjectDao, DeviceDao deviceDao,
                          RecordingDao recordingDao, EmotionRecordDao emotionRecordDao,
                          SessionMapper mapper, Clock clock) {
        this.sessionDao = sessionDao;
        this.subjectDao = subjectDao;
        this.deviceDao = deviceDao;
        this.recordingDao = recordingDao;
        this.emotionRecordDao = emotionRecordDao;
        this.mapper = mapper;
        this.clock = clock;
    }

    public List<Session> findAll(ListQuery query, @Nullable UUID subjectId, @Nullable UUID deviceId) {
        return sessionDao.findAll(query, subjectId, deviceId).stream().map(mapper::toModel).toList();
    }

    public Optional<Session> findById(UUID id) {
        return sessionDao.findById(id).map(mapper::toModel);
    }

    /** Время начала и состояние сеанса задаёт сервер. */
    public Session create(SessionDto dto) {
        if (!subjectDao.existsById(dto.subjectId())) {
            throw new NotFoundException("Субъект " + dto.subjectId() + " не найден");
        }
        if (!deviceDao.existsById(dto.deviceId())) {
            throw new NotFoundException("Устройство " + dto.deviceId() + " не найдено");
        }
        return mapper.toModel(sessionDao.insert(
                mapper.toEntity(UUID.randomUUID(), dto, OffsetDateTime.now(clock))));
    }

    /** Закрытие сеанса вместо PUT: время окончания проставляет сервер, повторно закрыть нельзя. */
    public Optional<Session> close(UUID id) {
        return sessionDao.findById(id)
                .map(existing -> {
                    if (existing.getFinishedAt() != null) {
                        throw new ConflictException("Сеанс уже закрыт");
                    }
                    return sessionDao.update(mapper.close(existing, OffsetDateTime.now(clock)));
                })
                .map(mapper::toModel);
    }

    /** Сеанс удаляется вместе с загруженными данными и результатами распознавания. */
    public boolean delete(UUID id) {
        if (!sessionDao.existsById(id)) {
            return false;
        }
        List<RecordingEntity> recordings = recordingDao.findAllBySessionId(id);
        List<UUID> recordingIds = recordings.stream().map(RecordingEntity::getId).toList();
        emotionRecordDao.deleteAll(emotionRecordDao.findAllByRecordingIds(recordingIds));
        recordingDao.deleteAll(recordings);
        sessionDao.deleteById(id);
        return true;
    }
}
