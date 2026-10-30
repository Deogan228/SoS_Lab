package com.ems.model;

import io.swagger.v3.oas.annotations.media.Schema;

import java.time.OffsetDateTime;
import java.util.UUID;

/** Бизнес-модель результата распознавания. Id сеанса в таблице не хранится (3НФ) — его добавляет сервис. */
@Schema(description = "Результат распознавания эмоции")
public record EmotionRecord(
        @Schema(description = "Идентификатор") UUID id,
        @Schema(description = "Id сеанса") UUID sessionId,
        @Schema(description = "Id загруженных данных") UUID recordingId,
        @Schema(description = "Id типа эмоции") Long emotionTypeId,
        @Schema(description = "Время фиксации эмоции") OffsetDateTime detectedAt,
        @Schema(description = "Уверенность распознавания, от 0 до 1") Float confidence) {
}
