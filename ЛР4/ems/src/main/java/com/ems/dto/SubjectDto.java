package com.ems.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Past;
import jakarta.validation.constraints.Size;

import java.time.LocalDate;

/** DTO запроса: только то, что задаёт клиент. Id сервер присваивает сам. */
@Schema(description = "Данные субъекта, которые задаёт клиент")
public record SubjectDto(
        @Schema(description = "ФИО", example = "Иванов Иван Иванович")
        @NotBlank @Size(max = 255) String fullName,

        @Schema(description = "Дата рождения", example = "2001-05-12")
        @Past LocalDate birthDate) {
}
