package com.ems.model;

import com.fasterxml.jackson.annotation.JsonValue;
import io.jmix.core.metamodel.datatype.EnumClass;
import io.swagger.v3.oas.annotations.media.Schema;
import org.springframework.lang.Nullable;

import java.util.Arrays;

/** Состояние устройства. В БД и в JSON хранится строковый код. */
@Schema(enumAsRef = true, description = "Состояние устройства")
public enum DeviceStatus implements EnumClass<String> {

    AVAILABLE("available"),
    BUSY("busy"),
    OFFLINE("offline");

    private final String id;

    DeviceStatus(String id) {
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
    public static DeviceStatus fromId(@Nullable String id) {
        return Arrays.stream(values())
                .filter(value -> value.id.equals(id))
                .findFirst()
                .orElse(null);
    }
}
