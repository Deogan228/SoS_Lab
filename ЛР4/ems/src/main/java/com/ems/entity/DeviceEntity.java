package com.ems.entity;

import com.ems.model.DeviceKind;
import com.ems.model.DeviceStatus;
import io.jmix.core.metamodel.annotation.JmixEntity;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.Table;

import java.time.OffsetDateTime;
import java.util.UUID;

/** Сущность — прямое отображение таблицы device. */
@JmixEntity
@Entity(name = "ems_Device")
@Table(name = "device")
public class DeviceEntity {

    @Id
    @Column(name = "id", nullable = false)
    private UUID id;

    @Column(name = "serial_number", nullable = false, length = 64)
    private String serialNumber;

    @Column(name = "model", nullable = false, length = 128)
    private String model;

    @Column(name = "kind", nullable = false, length = 16)
    private String kind;

    @Column(name = "status", nullable = false, length = 16)
    private String status;

    @Column(name = "location")
    private String location;

    @Column(name = "registered_at", nullable = false)
    private OffsetDateTime registeredAt;

    public UUID getId() {
        return id;
    }

    public void setId(UUID id) {
        this.id = id;
    }

    public String getSerialNumber() {
        return serialNumber;
    }

    public void setSerialNumber(String serialNumber) {
        this.serialNumber = serialNumber;
    }

    public String getModel() {
        return model;
    }

    public void setModel(String model) {
        this.model = model;
    }

    public DeviceKind getKind() {
        return DeviceKind.fromId(kind);
    }

    public void setKind(DeviceKind kind) {
        this.kind = kind == null ? null : kind.getId();
    }

    public DeviceStatus getStatus() {
        return DeviceStatus.fromId(status);
    }

    public void setStatus(DeviceStatus status) {
        this.status = status == null ? null : status.getId();
    }

    public String getLocation() {
        return location;
    }

    public void setLocation(String location) {
        this.location = location;
    }

    public OffsetDateTime getRegisteredAt() {
        return registeredAt;
    }

    public void setRegisteredAt(OffsetDateTime registeredAt) {
        this.registeredAt = registeredAt;
    }
}
