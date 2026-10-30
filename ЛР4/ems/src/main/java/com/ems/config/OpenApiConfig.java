package com.ems.config;

import io.swagger.v3.oas.annotations.OpenAPIDefinition;
import io.swagger.v3.oas.annotations.info.Info;
import io.swagger.v3.oas.annotations.servers.Server;
import io.swagger.v3.oas.annotations.tags.Tag;
import org.springframework.context.annotation.Configuration;

/** Общие сведения для документации OpenAPI 3.0; сами точки доступа описываются в контроллерах. */
@Configuration
@OpenAPIDefinition(
        info = @Info(
                title = "Emotion Monitoring Service",
                version = "1.0.0",
                description = "Сервис мониторинга эмоций. Лабораторная работа №3: REST-сервис на JMIX."),
        servers = @Server(url = "http://localhost:8080", description = "Сервер разработки"),
        tags = {
                @Tag(name = "subjects", description = "Субъекты наблюдения"),
                @Tag(name = "devices", description = "Устройства съёма данных"),
                @Tag(name = "sessions", description = "Сеансы мониторинга"),
                @Tag(name = "recordings", description = "Загруженные данные сеансов"),
                @Tag(name = "emotion-records", description = "Результаты распознавания"),
                @Tag(name = "emotion-types", description = "Справочник типов эмоций"),
                @Tag(name = "reports", description = "Генерация отчётов")})
public class OpenApiConfig {
}
