package com.ems.model;

import com.fasterxml.jackson.annotation.JsonValue;
import io.jmix.core.metamodel.datatype.EnumClass;
import io.swagger.v3.oas.annotations.media.Schema;
import org.springframework.lang.Nullable;

import java.util.Arrays;

/** Состояние обработки загруженных данных. В БД и в JSON хранится строковый код. */
@Schema(enumAsRef = true, description = "Состояние обработки загруженных данных")
public enum RecordingStatus implements EnumClass<String> {

    PENDING("pending"),
    PROCESSING("processing"),
    PROCESSED("processed"),
    FAILED("failed");

    private final String id;

    RecordingStatus(String id) {
        this.id = id;
    }

    @Override
    public String getId() {
        return id;
    }

    /** Код значения в JSON (getId() из обобщённого EnumClass для этого не подходит). */
    @JsonValue
    public String code() {
        return id;
    }

    @Nullable
    public static RecordingStatus fromId(@Nullable String id) {
        return Arrays.stream(values())
                .filter(value -> value.id.equals(id))
                .findFirst()
                .orElse(null);
    }
}
