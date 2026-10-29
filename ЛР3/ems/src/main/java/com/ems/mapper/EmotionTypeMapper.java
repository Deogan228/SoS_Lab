package com.ems.mapper;

import com.ems.entity.EmotionTypeEntity;
import com.ems.model.EmotionType;
import org.mapstruct.Mapper;
import org.mapstruct.ReportingPolicy;

@Mapper(unmappedTargetPolicy = ReportingPolicy.ERROR)
public interface EmotionTypeMapper {

    EmotionType toModel(EmotionTypeEntity entity);
}
