package com.ems.dao;

import com.ems.entity.DeviceEntity;
import io.jmix.core.querycondition.LogicalCondition;
import io.jmix.core.querycondition.PropertyCondition;
import org.springframework.lang.Nullable;
import org.springframework.stereotype.Component;

import java.util.UUID;

@Component
public class DeviceDao extends JmixCrudDao<DeviceEntity, UUID> {

    public DeviceDao() {
        super(DeviceEntity.class);
    }

    /** Есть ли другое устройство с таким серийным номером (своё при обновлении не считается). */
    public boolean existsBySerialNumber(String serialNumber, @Nullable UUID exceptId) {
        return exists(LogicalCondition.and(
                PropertyCondition.equal("serialNumber", serialNumber),
                PropertyCondition.notEqual("id", exceptId).skipNullOrEmpty()));
    }
}
