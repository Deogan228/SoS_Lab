package com.ems.service;

/** Связанная запись не найдена (например, субъект при создании сеанса). */
public class NotFoundException extends RuntimeException {

    public NotFoundException(String message) {
        super(message);
    }
}
