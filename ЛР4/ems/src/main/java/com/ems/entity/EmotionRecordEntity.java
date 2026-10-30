package com.ems.entity;

import io.jmix.core.metamodel.annotation.JmixEntity;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.Table;

import java.time.OffsetDateTime;
import java.util.UUID;

/** Сущность — прямое отображение таблицы emotion_record. */
@JmixEntity
@Entity(name = "ems_EmotionRecord")
@Table(name = "emotion_record")
public class EmotionRecordEntity {

    @Id
    @Column(name = "id", nullable = false)
    private UUID id;

    @Column(name = "recording_id", nullable = false)
    private UUID recordingId;

    @Column(name = "emotion_type_id", nullable = false)
    private Long emotionTypeId;

    @Column(name = "detected_at", nullable = false)
    private OffsetDateTime detectedAt;

    @Column(name = "confidence", nullable = false)
    private Float confidence;

    public UUID getId() {
        return id;
    }

    public void setId(UUID id) {
        this.id = id;
    }

    public UUID getRecordingId() {
        return recordingId;
    }

    public void setRecordingId(UUID recordingId) {
        this.recordingId = recordingId;
    }

    public Long getEmotionTypeId() {
        return emotionTypeId;
    }

    public void setEmotionTypeId(Long emotionTypeId) {
        this.emotionTypeId = emotionTypeId;
    }

    public OffsetDateTime getDetectedAt() {
        return detectedAt;
    }

    public void setDetectedAt(OffsetDateTime detectedAt) {
        this.detectedAt = detectedAt;
    }

    public Float getConfidence() {
        return confidence;
    }

    public void setConfidence(Float confidence) {
        this.confidence = confidence;
    }
}
