package com.ems.dao;

import com.ems.entity.SessionEntity;
import io.jmix.core.querycondition.LogicalCondition;
import io.jmix.core.querycondition.PropertyCondition;
import org.springframework.lang.Nullable;
import org.springframework.stereotype.Component;

import java.util.List;
import java.util.UUID;

@Component
public class SessionDao extends JmixCrudDao<SessionEntity, UUID> {

    public SessionDao() {
        super(SessionEntity.class);
    }

    /** Фильтры необязательные: пустой параметр условие не накладывает. */
    public List<SessionEntity> findAll(ListQuery query, @Nullable UUID subjectId, @Nullable UUID deviceId) {
        return findAll(query, LogicalCondition.and(
                PropertyCondition.equal("subjectId", subjectId).skipNullOrEmpty(),
                PropertyCondition.equal("deviceId", deviceId).skipNullOrEmpty()));
    }

    public boolean existsBySubjectId(UUID subjectId) {
        return exists(PropertyCondition.equal("subjectId", subjectId));
    }

    public boolean existsByDeviceId(UUID deviceId) {
        return exists(PropertyCondition.equal("deviceId", deviceId));
    }
}
