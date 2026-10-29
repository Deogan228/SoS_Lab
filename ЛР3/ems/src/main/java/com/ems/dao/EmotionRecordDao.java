package com.ems.dao;

import com.ems.entity.EmotionRecordEntity;
import io.jmix.core.querycondition.PropertyCondition;
import org.springframework.stereotype.Component;

import java.util.Collection;
import java.util.List;
import java.util.UUID;

@Component
public class EmotionRecordDao extends JmixCrudDao<EmotionRecordEntity, UUID> {

    public EmotionRecordDao() {
        super(EmotionRecordEntity.class);
    }

    /** Результаты распознавания сеанса: сеанс определяется через загруженные данные (3НФ). */
    public List<EmotionRecordEntity> findAllBySessionId(ListQuery query, UUID sessionId) {
        return dataManager.load(EmotionRecordEntity.class)
                .query("select e from ems_EmotionRecord e where e.recordingId in "
                        + "(select r.id from ems_Recording r where r.sessionId = :sessionId)")
                .parameter("sessionId", sessionId)
                .sort(sortOf(query))
                .firstResult(query.offset())
                .maxResults(query.limit())
                .list();
    }

    public List<EmotionRecordEntity> findAllByRecordingIds(Collection<UUID> recordingIds) {
        return recordingIds.isEmpty() ? List.of() : findAll(PropertyCondition.inList("recordingId", recordingIds));
    }
}
