package com.ems.report;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.media.Content;
import io.swagger.v3.oas.annotations.media.Schema;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.tags.Tag;
import org.springframework.http.ContentDisposition;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.UUID;

@RestController
@RequestMapping("/api/v1/sessions")
@Tag(name = "reports")
public class SessionReportController {

    private static final String DOCX =
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document";

    private final SessionReportService service;

    public SessionReportController(SessionReportService service) {
        this.service = service;
    }

    @GetMapping("/{id}/report")
    @Operation(operationId = "getSessionReport",
            summary = "Отчёт по сеансу мониторинга в формате DOCX")
    @ApiResponse(responseCode = "200", description = "Файл отчёта",
            content = @Content(mediaType = DOCX,
                    schema = @Schema(type = "string", format = "binary")))
    @ApiResponse(responseCode = "404", description = "Сеанс не найден",
            content = @Content)
    public ResponseEntity<byte[]> report(@PathVariable UUID id) {
        ContentDisposition attachment = ContentDisposition.attachment()
                .filename("session-report-" + id + ".docx")
                .build();
        return service.sessionReport(id)
                .map(doc -> ResponseEntity.ok()
                        .contentType(MediaType.parseMediaType(DOCX))
                        .header(HttpHeaders.CONTENT_DISPOSITION, attachment.toString())
                        .body(doc.getContent()))
                .orElse(ResponseEntity.notFound().build());
    }
}
