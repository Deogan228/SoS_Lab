package com.ems.dao;

import com.ems.entity.RecordingEntity;
import io.jmix.core.querycondition.PropertyCondition;
import org.springframework.stereotype.Component;

import java.util.Collection;
import java.util.List;
import java.util.UUID;

@Component
public class RecordingDao extends JmixCrudDao<RecordingEntity, UUID> {

    public RecordingDao() {
        super(RecordingEntity.class);
    }

    public List<RecordingEntity> findAllBySessionId(ListQuery query, UUID sessionId) {
        return findAll(query, PropertyCondition.equal("sessionId", sessionId));
    }

    public List<RecordingEntity> findAllBySessionId(UUID sessionId) {
        return findAll(PropertyCondition.equal("sessionId", sessionId));
    }

    public List<RecordingEntity> findAllById(Collection<UUID> ids) {
        return ids.isEmpty() ? List.of() : findAll(PropertyCondition.inList("id", ids));
    }
}
