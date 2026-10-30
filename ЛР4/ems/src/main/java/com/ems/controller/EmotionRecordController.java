package com.ems.controller;

import com.ems.dao.ListQuery;
import com.ems.model.EmotionRecord;
import com.ems.service.EmotionRecordService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.media.Content;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import org.springdoc.core.annotations.ParameterObject;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/emotion-records")
@Tag(name = "emotion-records")
public class EmotionRecordController {

    private final EmotionRecordService service;

    public EmotionRecordController(EmotionRecordService service) {
        this.service = service;
    }

    @GetMapping
    @Operation(operationId = "getAllEmotionRecords",
            summary = "Получение результатов распознавания")
    public List<EmotionRecord> findAll(
            @Parameter(description = "Фильтр по сеансу")
            @RequestParam(required = false) UUID sessionId,
            @ParameterObject @Valid ListQuery query) {
        return service.findAll(query, sessionId);
    }

    @GetMapping("/{id}")
    @Operation(operationId = "getEmotionRecordById",
            summary = "Получение результата распознавания по id")
    @ApiResponse(responseCode = "200", description = "Найденный результат")
    @ApiResponse(responseCode = "404", description = "Результат не найден",
            content = @Content)
    public ResponseEntity<EmotionRecord> findById(@PathVariable UUID id) {
        return ResponseEntity.of(service.findById(id));
    }
}
