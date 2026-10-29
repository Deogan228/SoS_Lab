package com.ems.model;

import io.swagger.v3.oas.annotations.media.Schema;

import java.time.OffsetDateTime;
import java.util.UUID;

/** Бизнес-модель загруженных данных сеанса. Ссылка на файл в хранилище наружу не отдаётся. */
@Schema(description = "Загруженные данные сеанса")
public record Recording(
        @Schema(description = "Идентификатор") UUID id,
        @Schema(description = "Id сеанса") UUID sessionId,
        @Schema(description = "Имя файла") String fileName,
        @Schema(description = "MIME-тип") String mediaType,
        @Schema(description = "Размер в байтах") Long sizeBytes,
        @Schema(description = "Время съёма данных") OffsetDateTime capturedAt,
        @Schema(description = "Время загрузки в сервис") OffsetDateTime uploadedAt,
        @Schema(description = "Состояние обработки") RecordingStatus status,
        @Schema(description = "Причина ошибки обработки") String errorMessage) {
}
