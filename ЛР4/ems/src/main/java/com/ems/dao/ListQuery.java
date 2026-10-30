package com.ems.dao;

import io.jmix.core.Sort;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;

/**
 * Параметры выборки множества записей. У каждого параметра есть значение по умолчанию.
 * Иммутабельный объект: значения по умолчанию подставляются в конструкторе.
 */
public record ListQuery(
        @Parameter(description = "Сколько записей вернуть",
                schema = @Schema(defaultValue = "50", minimum = "1", maximum = "200"))
        @Min(1) @Max(200) Integer limit,

        @Parameter(description = "Сколько записей пропустить",
                schema = @Schema(defaultValue = "0", minimum = "0"))
        @Min(0) Integer offset,

        @Parameter(description = "Поле сортировки", schema = @Schema(defaultValue = "id"))
        String orderBy,

        @Parameter(description = "Порядок сортировки", schema = @Schema(defaultValue = "ASC"))
        Sort.Direction sort) {

    public ListQuery {
        limit = limit == null ? 50 : limit;
        offset = offset == null ? 0 : offset;
        orderBy = orderBy == null || orderBy.isBlank() ? "id" : orderBy;
        sort = sort == null ? Sort.Direction.ASC : sort;
    }
}
