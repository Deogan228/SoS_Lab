package com.ems.service;

import com.ems.dao.EmotionTypeDao;
import com.ems.dao.ListQuery;
import com.ems.mapper.EmotionTypeMapper;
import com.ems.model.EmotionType;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Optional;

@Service
public class EmotionTypeService {

    private final EmotionTypeDao emotionTypeDao;
    private final EmotionTypeMapper mapper;

    public EmotionTypeService(EmotionTypeDao emotionTypeDao, EmotionTypeMapper mapper) {
        this.emotionTypeDao = emotionTypeDao;
        this.mapper = mapper;
    }

    public List<EmotionType> findAll(ListQuery query) {
        return emotionTypeDao.findAll(query).stream().map(mapper::toModel).toList();
    }

    public Optional<EmotionType> findById(Long id) {
        return emotionTypeDao.findById(id).map(mapper::toModel);
    }
}
