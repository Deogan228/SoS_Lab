package com.ems.model;

import io.swagger.v3.oas.annotations.media.Schema;

import java.time.OffsetDateTime;
import java.util.UUID;

/** Бизнес-модель устройства съёма данных. */
@Schema(description = "Устройство съёма данных")
public record Device(
        @Schema(description = "Идентификатор") UUID id,
        @Schema(description = "Серийный номер") String serialNumber,
        @Schema(description = "Модель") String model,
        @Schema(description = "Тип снимаемых данных") DeviceKind kind,
        @Schema(description = "Состояние") DeviceStatus status,
        @Schema(description = "Размещение") String location,
        @Schema(description = "Время регистрации в сервисе") OffsetDateTime registeredAt) {
}
