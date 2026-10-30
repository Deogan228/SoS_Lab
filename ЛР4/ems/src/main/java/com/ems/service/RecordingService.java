package com.ems.service;

import com.ems.dao.ListQuery;
import com.ems.dao.RecordingDao;
import com.ems.dao.SessionDao;
import com.ems.mapper.RecordingMapper;
import com.ems.model.Recording;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Optional;
import java.util.UUID;

@Service
public class RecordingService {

    private final RecordingDao recordingDao;
    private final SessionDao sessionDao;
    private final RecordingMapper mapper;

    public RecordingService(RecordingDao recordingDao, SessionDao sessionDao, RecordingMapper mapper) {
        this.recordingDao = recordingDao;
        this.sessionDao = sessionDao;
        this.mapper = mapper;
    }

    public List<Recording> findAllBySession(UUID sessionId, ListQuery query) {
        if (!sessionDao.existsById(sessionId)) {
            throw new NotFoundException("Сеанс " + sessionId + " не найден");
        }
        return recordingDao.findAllBySessionId(query, sessionId).stream().map(mapper::toModel).toList();
    }

    public Optional<Recording> findById(UUID id) {
        return recordingDao.findById(id).map(mapper::toModel);
    }
}
