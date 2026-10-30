package com.ems.model;

import io.swagger.v3.oas.annotations.media.Schema;

import java.time.LocalDate;
import java.util.UUID;

/** Бизнес-модель субъекта наблюдения. Иммутабельна: record. */
@Schema(description = "Субъект наблюдения")
public record Subject(
        @Schema(description = "Идентификатор") UUID id,
        @Schema(description = "ФИО") String fullName,
        @Schema(description = "Дата рождения") LocalDate birthDate) {
}
