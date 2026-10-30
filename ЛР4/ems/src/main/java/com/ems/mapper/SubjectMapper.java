package com.ems.mapper;

import com.ems.dto.SubjectDto;
import com.ems.entity.SubjectEntity;
import com.ems.model.Subject;
import org.mapstruct.Mapper;
import org.mapstruct.Mapping;
import org.mapstruct.ReportingPolicy;

import java.util.UUID;

/** Перекладывание данных между слоями. Реализацию генерирует MapStruct; все методы — чистые функции. */
@Mapper(unmappedTargetPolicy = ReportingPolicy.ERROR)
public interface SubjectMapper {

    Subject toModel(SubjectEntity entity);

    @Mapping(target = "id", source = "id")
    SubjectEntity toEntity(UUID id, SubjectDto dto);
}
