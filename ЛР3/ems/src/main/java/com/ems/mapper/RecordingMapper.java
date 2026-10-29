package com.ems.mapper;

import com.ems.entity.RecordingEntity;
import com.ems.model.Recording;
import org.mapstruct.Mapper;
import org.mapstruct.ReportingPolicy;

@Mapper(unmappedTargetPolicy = ReportingPolicy.ERROR)
public interface RecordingMapper {

    Recording toModel(RecordingEntity entity);
}
