package com.ems.controller;

import com.ems.dao.ListQuery;
import com.ems.dto.SessionDto;
import com.ems.model.Session;
import com.ems.service.SessionService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.media.Content;
import io.swagger.v3.oas.annotations.media.Schema;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import org.springdoc.core.annotations.ParameterObject;
import org.springframework.http.HttpStatus;
import org.springframework.http.ProblemDetail;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.servlet.support.ServletUriComponentsBuilder;

import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/sessions")
@Tag(name = "sessions")
public class SessionController {

    private final SessionService service;

    public SessionController(SessionService service) {
        this.service = service;
    }

    @GetMapping
    @Operation(operationId = "getAllSessions",
            summary = "Получение всех сеансов")
    public List<Session> findAll(
            @Parameter(description = "Фильтр по субъекту")
            @RequestParam(required = false) UUID subjectId,
            @Parameter(description = "Фильтр по устройству")
            @RequestParam(required = false) UUID deviceId,
            @ParameterObject @Valid ListQuery query) {
        return service.findAll(query, subjectId, deviceId);
    }

    @GetMapping("/{id}")
    @Operation(operationId = "getSessionById",
            summary = "Получение сеанса по id")
    @ApiResponse(responseCode = "200", description = "Найденный сеанс")
    @ApiResponse(responseCode = "404", description = "Сеанс не найден",
            content = @Content)
    public ResponseEntity<Session> findById(@PathVariable UUID id) {
        return ResponseEntity.of(service.findById(id));
    }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    @Operation(operationId = "createSession",
            summary = "Создание сеанса")
    @ApiResponse(responseCode = "201", description = "Сеанс создан")
    @ApiResponse(responseCode = "404", description = "Субъект или устройство не найдены",
            content = @Content(schema = @Schema(implementation = ProblemDetail.class)))
    public ResponseEntity<Session> create(@Valid @RequestBody SessionDto dto) {
        Session created = service.create(dto);
        return ResponseEntity
                .created(ServletUriComponentsBuilder.fromCurrentRequest()
                        .path("/{id}").buildAndExpand(created.id()).toUri())
                .body(created);
    }

    @PostMapping("/{id}/close")
    @Operation(operationId = "closeSessionById",
            summary = "Закрытие сеанса по id")
    @ApiResponse(responseCode = "200", description = "Закрытый сеанс")
    @ApiResponse(responseCode = "404", description = "Сеанс не найден",
            content = @Content)
    @ApiResponse(responseCode = "409", description = "Сеанс уже закрыт",
            content = @Content(schema = @Schema(implementation = ProblemDetail.class)))
    public ResponseEntity<Session> close(@PathVariable UUID id) {
        return ResponseEntity.of(service.close(id));
    }

    @DeleteMapping("/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    @Operation(operationId = "deleteSessionById",
            summary = "Удаление сеанса по id вместе с его данными")
    @ApiResponse(responseCode = "204", description = "Сеанс удалён")
    @ApiResponse(responseCode = "404", description = "Сеанс не найден",
            content = @Content)
    public ResponseEntity<Void> delete(@PathVariable UUID id) {
        return service.delete(id)
                ? ResponseEntity.noContent().build()
                : ResponseEntity.notFound().build();
    }
}
