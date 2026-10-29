package com.ems.service;

import com.ems.dao.ListQuery;
import com.ems.dao.SessionDao;
import com.ems.dao.SubjectDao;
import com.ems.dto.SubjectDto;
import com.ems.mapper.SubjectMapper;
import com.ems.model.Subject;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Optional;
import java.util.UUID;

@Service
public class SubjectService {

    private final SubjectDao subjectDao;
    private final SessionDao sessionDao;
    private final SubjectMapper mapper;

    public SubjectService(SubjectDao subjectDao, SessionDao sessionDao, SubjectMapper mapper) {
        this.subjectDao = subjectDao;
        this.sessionDao = sessionDao;
        this.mapper = mapper;
    }

    public List<Subject> findAll(ListQuery query) {
        return subjectDao.findAll(query).stream().map(mapper::toModel).toList();
    }

    public Optional<Subject> findById(UUID id) {
        return subjectDao.findById(id).map(mapper::toModel);
    }

    public Subject create(SubjectDto dto) {
        return mapper.toModel(subjectDao.insert(mapper.toEntity(UUID.randomUUID(), dto)));
    }

    public Optional<Subject> update(UUID id, SubjectDto dto) {
        return subjectDao.findById(id)
                .map(existing -> subjectDao.update(mapper.toEntity(existing.getId(), dto)))
                .map(mapper::toModel);
    }

    public boolean delete(UUID id) {
        if (!subjectDao.existsById(id)) {
            return false;
        }
        if (sessionDao.existsBySubjectId(id)) {
            throw new ConflictException("У субъекта есть сеансы мониторинга, удалить его нельзя");
        }
        subjectDao.deleteById(id);
        return true;
    }
}
