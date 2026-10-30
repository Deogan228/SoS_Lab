package com.ems.controller;

import com.ems.dao.ListQuery;
import com.ems.dto.SubjectDto;
import com.ems.model.Subject;
import com.ems.service.SubjectService;
import io.swagger.v3.oas.annotations.Operation;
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
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.servlet.support.ServletUriComponentsBuilder;

import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/subjects")
@Tag(name = "subjects")
public class SubjectController {

    private final SubjectService service;

    public SubjectController(SubjectService service) {
        this.service = service;
    }

    @GetMapping
    @Operation(operationId = "getAllSubjects",
            summary = "Получение всех субъектов")
    public List<Subject> findAll(@ParameterObject @Valid ListQuery query) {
        return service.findAll(query);
    }

    @GetMapping("/{id}")
    @Operation(operationId = "getSubjectById",
            summary = "Получение субъекта по id")
    @ApiResponse(responseCode = "200", description = "Найденный субъект")
    @ApiResponse(responseCode = "404", description = "Субъект не найден",
            content = @Content)
    public ResponseEntity<Subject> findById(@PathVariable UUID id) {
        return ResponseEntity.of(service.findById(id));
    }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    @Operation(operationId = "createSubject",
            summary = "Создание субъекта")
    public ResponseEntity<Subject> create(@Valid @RequestBody SubjectDto dto) {
        Subject created = service.create(dto);
        return ResponseEntity
                .created(ServletUriComponentsBuilder.fromCurrentRequest()
                        .path("/{id}").buildAndExpand(created.id()).toUri())
                .body(created);
    }

    @PutMapping("/{id}")
    @Operation(operationId = "updateSubjectById",
            summary = "Обновление субъекта по id")
    @ApiResponse(responseCode = "200", description = "Обновлённый субъект")
    @ApiResponse(responseCode = "404", description = "Субъект не найден",
            content = @Content)
    public ResponseEntity<Subject> update(@PathVariable UUID id,
                                          @Valid @RequestBody SubjectDto dto) {
        return ResponseEntity.of(service.update(id, dto));
    }

    @DeleteMapping("/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    @Operation(operationId = "deleteSubjectById",
            summary = "Удаление субъекта по id")
    @ApiResponse(responseCode = "204", description = "Субъект удалён")
    @ApiResponse(responseCode = "404", description = "Субъект не найден",
            content = @Content)
    @ApiResponse(responseCode = "409", description = "У субъекта есть сеансы",
            content = @Content(schema = @Schema(implementation = ProblemDetail.class)))
    public ResponseEntity<Void> delete(@PathVariable UUID id) {
        return service.delete(id)
                ? ResponseEntity.noContent().build()
                : ResponseEntity.notFound().build();
    }
}
