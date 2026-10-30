package com.ems.service;

/** Операция противоречит текущему состоянию данных. */
public class ConflictException extends RuntimeException {

    public ConflictException(String message) {
        super(message);
    }
}
