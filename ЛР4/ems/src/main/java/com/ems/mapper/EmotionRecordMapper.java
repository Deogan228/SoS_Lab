package com.ems.mapper;

import com.ems.entity.EmotionRecordEntity;
import com.ems.model.EmotionRecord;
import org.mapstruct.Mapper;
import org.mapstruct.Mapping;
import org.mapstruct.ReportingPolicy;

import java.util.UUID;

@Mapper(unmappedTargetPolicy = ReportingPolicy.ERROR)
public interface EmotionRecordMapper {

    /** Id сеанса в таблице emotion_record не хранится — он передаётся отдельно. */
    @Mapping(target = "sessionId", source = "sessionId")
    EmotionRecord toModel(EmotionRecordEntity entity, UUID sessionId);
}
