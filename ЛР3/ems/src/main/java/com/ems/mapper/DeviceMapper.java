package com.ems.mapper;

import com.ems.dto.DeviceDto;
import com.ems.entity.DeviceEntity;
import com.ems.model.Device;
import com.ems.model.DeviceStatus;
import org.mapstruct.Mapper;
import org.mapstruct.Mapping;
import org.mapstruct.ReportingPolicy;

import java.time.OffsetDateTime;
import java.util.UUID;

@Mapper(unmappedTargetPolicy = ReportingPolicy.ERROR)
public interface DeviceMapper {

    Device toModel(DeviceEntity entity);

    /** Поля, которые задаёт сервер (id, состояние, время регистрации), передаются отдельно. */
    @Mapping(target = "id", source = "id")
    @Mapping(target = "status", source = "status")
    @Mapping(target = "registeredAt", source = "registeredAt")
    DeviceEntity toEntity(UUID id, DeviceDto dto, DeviceStatus status, OffsetDateTime registeredAt);
}
