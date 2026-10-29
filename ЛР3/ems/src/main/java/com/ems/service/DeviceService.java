package com.ems.service;

import com.ems.dao.DeviceDao;
import com.ems.dao.ListQuery;
import com.ems.dao.SessionDao;
import com.ems.dto.DeviceDto;
import com.ems.mapper.DeviceMapper;
import com.ems.model.Device;
import com.ems.model.DeviceStatus;
import org.springframework.stereotype.Service;

import java.time.Clock;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

@Service
public class DeviceService {

    private final DeviceDao deviceDao;
    private final SessionDao sessionDao;
    private final DeviceMapper mapper;
    private final Clock clock;

    public DeviceService(DeviceDao deviceDao, SessionDao sessionDao, DeviceMapper mapper, Clock clock) {
        this.deviceDao = deviceDao;
        this.sessionDao = sessionDao;
        this.mapper = mapper;
        this.clock = clock;
    }

    public List<Device> findAll(ListQuery query) {
        return deviceDao.findAll(query).stream().map(mapper::toModel).toList();
    }

    public Optional<Device> findById(UUID id) {
        return deviceDao.findById(id).map(mapper::toModel);
    }

    /** Новое устройство регистрируется доступным; время регистрации ставит сервер. */
    public Device create(DeviceDto dto) {
        requireUniqueSerial(dto.serialNumber(), null);
        return mapper.toModel(deviceDao.insert(
                mapper.toEntity(UUID.randomUUID(), dto, DeviceStatus.AVAILABLE, OffsetDateTime.now(clock))));
    }

    /** Состояние и время регистрации при обновлении сохраняются прежними. */
    public Optional<Device> update(UUID id, DeviceDto dto) {
        return deviceDao.findById(id)
                .map(existing -> {
                    requireUniqueSerial(dto.serialNumber(), id);
                    return deviceDao.update(
                            mapper.toEntity(id, dto, existing.getStatus(), existing.getRegisteredAt()));
                })
                .map(mapper::toModel);
    }

    public boolean delete(UUID id) {
        if (!deviceDao.existsById(id)) {
            return false;
        }
        if (sessionDao.existsByDeviceId(id)) {
            throw new ConflictException("Устройство использовалось в сеансах мониторинга, удалить его нельзя");
        }
        deviceDao.deleteById(id);
        return true;
    }

    private void requireUniqueSerial(String serialNumber, UUID exceptId) {
        if (deviceDao.existsBySerialNumber(serialNumber, exceptId)) {
            throw new ConflictException("Устройство с серийным номером " + serialNumber + " уже зарегистрировано");
        }
    }
}
