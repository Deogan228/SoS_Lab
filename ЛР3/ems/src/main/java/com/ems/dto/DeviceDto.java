package com.ems.dto;

import com.ems.model.DeviceKind;
import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;

/** DTO запроса. Состояние и время регистрации задаёт сервер. */
@Schema(description = "Данные устройства, которые задаёт клиент")
public record DeviceDto(
        @Schema(description = "Серийный номер", example = "CAM-0002")
        @NotBlank @Size(max = 64) String serialNumber,

        @Schema(description = "Модель", example = "Logitech C920")
        @NotBlank @Size(max = 128) String model,

        @Schema(description = "Тип снимаемых данных", example = "camera")
        @NotNull DeviceKind kind,

        @Schema(description = "Размещение", example = "Лаборатория 2-305")
        @Size(max = 255) String location) {
}
