package com.ems.service;

import com.ems.dao.EmotionRecordDao;
import com.ems.dao.ListQuery;
import com.ems.dao.RecordingDao;
import com.ems.entity.EmotionRecordEntity;
import com.ems.entity.RecordingEntity;
import com.ems.mapper.EmotionRecordMapper;
import com.ems.model.EmotionRecord;
import org.springframework.lang.Nullable;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.UUID;
import java.util.stream.Collectors;

@Service
public class EmotionRecordService {

    private final EmotionRecordDao emotionRecordDao;
    private final RecordingDao recordingDao;
    private final EmotionRecordMapper mapper;

    public EmotionRecordService(EmotionRecordDao emotionRecordDao, RecordingDao recordingDao,
                                EmotionRecordMapper mapper) {
        this.emotionRecordDao = emotionRecordDao;
        this.recordingDao = recordingDao;
        this.mapper = mapper;
    }

    public List<EmotionRecord> findAll(ListQuery query, @Nullable UUID sessionId) {
        List<EmotionRecordEntity> records = sessionId == null
                ? emotionRecordDao.findAll(query)
                : emotionRecordDao.findAllBySessionId(query, sessionId);
        // Id сеанса берётся из загруженных данных одним запросом на всю выборку
        Map<UUID, UUID> sessionByRecording = recordingDao
                .findAllById(records.stream().map(EmotionRecordEntity::getRecordingId).distinct().toList())
                .stream()
                .collect(Collectors.toUnmodifiableMap(RecordingEntity::getId, RecordingEntity::getSessionId));
        return records.stream()
                .map(record -> mapper.toModel(record, sessionByRecording.get(record.getRecordingId())))
                .toList();
    }

    public Optional<EmotionRecord> findById(UUID id) {
        return emotionRecordDao.findById(id)
                .map(record -> mapper.toModel(record, recordingDao.findById(record.getRecordingId())
                        .map(RecordingEntity::getSessionId)
                        .orElse(null)));
    }
}
