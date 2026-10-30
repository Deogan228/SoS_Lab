package com.ems.dao;

import java.util.List;
import java.util.Optional;

/**
 * DAO — абстрактный интерфейс доступа к данным одной таблицы.
 * Сервисы работают с этими операциями и не знают, как устроено хранилище.
 *
 * @param <E> сущность
 * @param <K> тип первичного ключа
 */
public interface CrudDao<E, K> {

    List<E> findAll(ListQuery query);

    Optional<E> findById(K id);

    E insert(E entity);

    E update(E entity);

    void deleteById(K id);
}
