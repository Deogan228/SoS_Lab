# Emotion Monitoring Service — REST-сервис с модулем отчётов (ЛР4)

JMIX 2.8.6 (Spring Boot 3.5), Java 21. Устанавливать ничего не нужно: Gradle скачается сам,
БД — встроенная HSQLDB, схема создаётся при первом запуске.

## Запуск

```
gradlew.bat bootRun
```

Или в IntelliJ IDEA: открыть папку `ems` как Gradle-проект и запустить `EmsApplication`.

## Адреса

- Swagger UI — http://localhost:8080/swagger-ui.html
- Документация OpenAPI 3.0 — http://localhost:8080/v3/api-docs
- API — http://localhost:8080/api/v1/...
- Отчёт по сеансу (DOCX) — http://localhost:8080/api/v1/sessions/e3a9c8b2-3f4d-4e5a-8b6c-7d8e9f0a1b23/report

## Сброс базы

Удалить папку `.jmix` — при следующем запуске схема и демо-данные создадутся заново.
