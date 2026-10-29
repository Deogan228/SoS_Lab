package com.ems.dao;

import com.ems.entity.SubjectEntity;
import org.springframework.stereotype.Component;

import java.util.UUID;

@Component
public class SubjectDao extends JmixCrudDao<SubjectEntity, UUID> {

    public SubjectDao() {
        super(SubjectEntity.class);
    }
}
