package com.ems.model;

import io.swagger.v3.oas.annotations.media.Schema;

/** Бизнес-модель элемента справочника эмоций. */
@Schema(description = "Тип эмоции")
public record EmotionType(
        @Schema(description = "Идентификатор") Long id,
        @Schema(description = "Код", example = "happy") String code,
        @Schema(description = "Название", example = "Радость") String name) {
}
