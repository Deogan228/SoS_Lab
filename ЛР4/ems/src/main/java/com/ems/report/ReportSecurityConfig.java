package com.ems.report;

import io.jmix.core.security.InMemoryUserRepository;
import io.jmix.core.security.UserRepository;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

/**
 * Модуль Reports работает поверх модуля безопасности JMIX, а тому нужен источник
 * пользователей. Входа в сервисе нет, поэтому достаточно встроенного хранилища
 * пользователей JMIX в памяти.
 */
@Configuration
public class ReportSecurityConfig {

    @Bean
    UserRepository userRepository() {
        return new InMemoryUserRepository();
    }
}
