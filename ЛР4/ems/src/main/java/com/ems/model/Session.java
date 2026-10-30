package com.ems.model;

import io.swagger.v3.oas.annotations.media.Schema;

import java.time.OffsetDateTime;
import java.util.UUID;

/** Бизнес-модель сеанса мониторинга. */
@Schema(description = "Сеанс мониторинга")
public record Session(
        @Schema(description = "Идентификатор") UUID id,
        @Schema(description = "Id субъекта") UUID subjectId,
        @Schema(description = "Id устройства") UUID deviceId,
        @Schema(description = "Время начала, проставляет сервер") OffsetDateTime startedAt,
        @Schema(description = "Время окончания, пусто — сеанс открыт") OffsetDateTime finishedAt,
        @Schema(description = "Состояние") SessionStatus status) {
}
