package com.ems.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotNull;

import java.util.UUID;

/** DTO запроса. Время начала и состояние сеанса задаёт сервер. */
@Schema(description = "Данные сеанса, которые задаёт клиент")
public record SessionDto(
        @Schema(description = "Id субъекта")
        @NotNull UUID subjectId,

        @Schema(description = "Id устройства")
        @NotNull UUID deviceId) {
}
