package com.ems.dao;

import io.jmix.core.DataManager;
import io.jmix.core.EntityStates;
import io.jmix.core.FluentLoader;
import io.jmix.core.Id;
import io.jmix.core.Metadata;
import io.jmix.core.SaveContext;
import io.jmix.core.Sort;
import io.jmix.core.querycondition.Condition;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.lang.Nullable;

import java.util.Collection;
import java.util.List;
import java.util.Optional;

/**
 * Реализация DAO на DataManager — штатном API JMIX для работы с данными.
 * Конкретные DAO наследуют её и добавляют только свои запросы.
 */
public abstract class JmixCrudDao<E, K> implements CrudDao<E, K> {

    @Autowired
    protected DataManager dataManager;
    @Autowired
    private EntityStates entityStates;
    @Autowired
    private Metadata metadata;

    private final Class<E> type;

    protected JmixCrudDao(Class<E> type) {
        this.type = type;
    }

    @Override
    public List<E> findAll(ListQuery query) {
        return findAll(query, null);
    }

    @Override
    public Optional<E> findById(K id) {
        return dataManager.load(type).id(id).optional();
    }

    public boolean existsById(K id) {
        return findById(id).isPresent();
    }

    @Override
    public E insert(E entity) {
        return dataManager.save(entity);
    }

    /** Новый объект с существующим id помечается как «отсоединённый» — и JMIX выполняет UPDATE. */
    @Override
    public E update(E entity) {
        entityStates.makeDetached(entity);
        return dataManager.save(entity);
    }

    @Override
    public void deleteById(K id) {
        dataManager.remove(Id.of(id, type));
    }

    public void deleteAll(Collection<E> entities) {
        if (!entities.isEmpty()) {
            dataManager.save(new SaveContext().removing(entities));
        }
    }

    /** Выборка с условием: offset, limit и сортировка выполняются в СУБД. */
    protected List<E> findAll(ListQuery query, @Nullable Condition condition) {
        FluentLoader.ByCondition<E> loader = condition == null
                ? dataManager.load(type).all()
                : dataManager.load(type).condition(condition);
        return loader.sort(sortOf(query))
                .firstResult(query.offset())
                .maxResults(query.limit())
                .list();
    }

    protected List<E> findAll(Condition condition) {
        return dataManager.load(type).condition(condition).list();
    }

    protected boolean exists(Condition condition) {
        return dataManager.load(type).condition(condition).maxResults(1).optional().isPresent();
    }

    protected Sort sortOf(ListQuery query) {
        if (metadata.getClass(type).findProperty(query.orderBy()) == null) {
            throw new IllegalArgumentException("Нельзя сортировать по полю '" + query.orderBy() + "'");
        }
        return Sort.by(query.sort(), query.orderBy());
    }
}
