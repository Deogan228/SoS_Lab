package com.ems.controller;

import com.ems.dao.ListQuery;
import com.ems.model.Recording;
import com.ems.service.RecordingService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.media.Content;
import io.swagger.v3.oas.annotations.media.Schema;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import org.springdoc.core.annotations.ParameterObject;
import org.springframework.http.ProblemDetail;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1")
@Tag(name = "recordings")
public class RecordingController {

    private final RecordingService service;

    public RecordingController(RecordingService service) {
        this.service = service;
    }

    @GetMapping("/sessions/{sessionId}/recordings")
    @Operation(operationId = "getSessionRecordings",
            summary = "Получение загруженных данных сеанса")
    @ApiResponse(responseCode = "200", description = "Загруженные данные сеанса")
    @ApiResponse(responseCode = "404", description = "Сеанс не найден",
            content = @Content(schema = @Schema(implementation = ProblemDetail.class)))
    public List<Recording> findAllBySession(@PathVariable UUID sessionId,
                                            @ParameterObject @Valid ListQuery query) {
        return service.findAllBySession(sessionId, query);
    }

    @GetMapping("/recordings/{id}")
    @Operation(operationId = "getRecordingById",
            summary = "Получение загруженных данных по id")
    @ApiResponse(responseCode = "200", description = "Найденные данные")
    @ApiResponse(responseCode = "404", description = "Данные не найдены",
            content = @Content)
    public ResponseEntity<Recording> findById(@PathVariable UUID id) {
        return ResponseEntity.of(service.findById(id));
    }
}
