CREATE DATABASE IF NOT EXISTS service_health;
USE service_health;

CREATE TABLE IF NOT EXISTS health_checks (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    checked_at DATETIME NOT NULL,
    status ENUM('UP', 'DOWN') NOT NULL,
    http_status SMALLINT UNSIGNED NULL,
    disk_used_pct DECIMAL(5, 2) NOT NULL,
    error_message VARCHAR(255) NULL
);

CREATE TABLE IF NOT EXISTS incidents (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    opened_at DATETIME NOT NULL,
    recovered_at DATETIME NULL
);
