package com.ems.controller;

import com.ems.dao.ListQuery;
import com.ems.model.EmotionType;
import com.ems.service.EmotionTypeService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.media.Content;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import org.springdoc.core.annotations.ParameterObject;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
@RequestMapping("/api/v1/emotion-types")
@Tag(name = "emotion-types")
public class EmotionTypeController {

    private final EmotionTypeService service;

    public EmotionTypeController(EmotionTypeService service) {
        this.service = service;
    }

    @GetMapping
    @Operation(operationId = "getAllEmotionTypes",
            summary = "Получение всех типов эмоций")
    public List<EmotionType> findAll(@ParameterObject @Valid ListQuery query) {
        return service.findAll(query);
    }

    @GetMapping("/{id}")
    @Operation(operationId = "getEmotionTypeById",
            summary = "Получение типа эмоции по id")
    @ApiResponse(responseCode = "200", description = "Найденный тип эмоции")
    @ApiResponse(responseCode = "404", description = "Тип эмоции не найден",
            content = @Content)
    public ResponseEntity<EmotionType> findById(@PathVariable Long id) {
        return ResponseEntity.of(service.findById(id));
    }
}
