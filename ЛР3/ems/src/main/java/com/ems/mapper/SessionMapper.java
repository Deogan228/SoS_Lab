package com.ems.mapper;

import com.ems.dto.SessionDto;
import com.ems.entity.SessionEntity;
import com.ems.model.Session;
import org.mapstruct.Mapper;
import org.mapstruct.Mapping;
import org.mapstruct.ReportingPolicy;

import java.time.OffsetDateTime;
import java.util.UUID;

@Mapper(unmappedTargetPolicy = ReportingPolicy.ERROR)
public interface SessionMapper {

    Session toModel(SessionEntity entity);

    @Mapping(target = "id", source = "id")
    @Mapping(target = "startedAt", source = "startedAt")
    @Mapping(target = "finishedAt", ignore = true)
    @Mapping(target = "status", constant = "CREATED")
    SessionEntity toEntity(UUID id, SessionDto dto, OffsetDateTime startedAt);

    /** Закрытый сеанс — новый объект: копия исходного с временем окончания и состоянием COMPLETED. */
    @Mapping(target = "finishedAt", source = "closedAt")
    @Mapping(target = "status", constant = "COMPLETED")
    SessionEntity close(SessionEntity session, OffsetDateTime closedAt);
}
