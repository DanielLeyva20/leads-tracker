-- Ejecutar en MySQL (RDS o local)
CREATE DATABASE IF NOT EXISTS leads_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE leads_db;

CREATE TABLE IF NOT EXISTS leads (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    nombre_completo  VARCHAR(255)        NOT NULL,
    correo           VARCHAR(255) UNIQUE NOT NULL,
    telefono         VARCHAR(20),
    interes          VARCHAR(100),
    fecha_registro   TIMESTAMP           DEFAULT CURRENT_TIMESTAMP
);
