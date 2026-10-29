package com.ems.model;

import com.fasterxml.jackson.annotation.JsonValue;
import io.jmix.core.metamodel.datatype.EnumClass;
import io.swagger.v3.oas.annotations.media.Schema;
import org.springframework.lang.Nullable;

import java.util.Arrays;

/** Тип данных, которые снимает устройство. В БД и в JSON хранится строковый код. */
@Schema(enumAsRef = true, description = "Тип данных, которые снимает устройство")
public enum DeviceKind implements EnumClass<String> {

    CAMERA("camera"),
    MICROPHONE("microphone"),
    WRISTBAND("wristband"),
    EEG("eeg");

    private final String id;

    DeviceKind(String id) {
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
    public static DeviceKind fromId(@Nullable String id) {
        return Arrays.stream(values())
                .filter(value -> value.id.equals(id))
                .findFirst()
                .orElse(null);
    }
}
