-- Сервис мониторинга эмоций. Лабораторная работа №2.
-- Скрипт создания базы данных для PostgreSQL.

-- Справочник типов эмоций
CREATE TABLE emotion_type (
    id    BIGINT       PRIMARY KEY,
    code  VARCHAR(32)  NOT NULL UNIQUE,
    name  VARCHAR(64)  NOT NULL
);

-- Субъект наблюдения
CREATE TABLE subject (
    id          UUID          PRIMARY KEY,
    full_name   VARCHAR(255)  NOT NULL,
    birth_date  DATE
);

-- Устройство съёма данных
CREATE TABLE device (
    id             UUID          PRIMARY KEY,
    serial_number  VARCHAR(64)   NOT NULL UNIQUE,
    model          VARCHAR(128)  NOT NULL,
    kind           VARCHAR(16)   NOT NULL,
    status         VARCHAR(16)   NOT NULL,
    location       VARCHAR(255),
    registered_at  TIMESTAMPTZ   NOT NULL
);

-- Сеанс мониторинга
CREATE TABLE monitoring_session (
    id           UUID         PRIMARY KEY,
    subject_id   UUID         NOT NULL REFERENCES subject (id),
    device_id    UUID         NOT NULL REFERENCES device (id),
    started_at   TIMESTAMPTZ  NOT NULL,
    finished_at  TIMESTAMPTZ,
    status       VARCHAR(16)  NOT NULL
);

-- Загруженные данные сеанса
CREATE TABLE recording (
    id             UUID           PRIMARY KEY,
    session_id     UUID           NOT NULL REFERENCES monitoring_session (id),
    file_ref       VARCHAR(1024)  NOT NULL,
    file_name      VARCHAR(255),
    media_type     VARCHAR(64)    NOT NULL,
    size_bytes     BIGINT         NOT NULL,
    captured_at    TIMESTAMPTZ    NOT NULL,
    uploaded_at    TIMESTAMPTZ    NOT NULL,
    status         VARCHAR(16)    NOT NULL,
    error_message  TEXT
);

-- Результат распознавания
CREATE TABLE emotion_record (
    id               UUID         PRIMARY KEY,
    recording_id     UUID         NOT NULL REFERENCES recording (id),
    emotion_type_id  BIGINT       NOT NULL REFERENCES emotion_type (id),
    detected_at      TIMESTAMPTZ  NOT NULL,
    confidence       REAL         NOT NULL
);

-- Заполнение справочника
INSERT INTO emotion_type (id, code, name) VALUES
    (1, 'neutral',  'Нейтральное'),
    (2, 'happy',    'Радость'),
    (3, 'sad',      'Грусть'),
    (4, 'angry',    'Злость'),
    (5, 'fear',     'Страх'),
    (6, 'surprise', 'Удивление'),
    (7, 'disgust',  'Отвращение');
