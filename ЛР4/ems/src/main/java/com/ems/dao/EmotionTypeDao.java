package com.ems.dao;

import com.ems.entity.EmotionTypeEntity;
import org.springframework.stereotype.Component;

@Component
public class EmotionTypeDao extends JmixCrudDao<EmotionTypeEntity, Long> {

    public EmotionTypeDao() {
        super(EmotionTypeEntity.class);
    }
}
