SET NAMES utf8mb4;

DROP DATABASE IF EXISTS todo_seguro;
CREATE DATABASE todo_seguro CHARACTER SET utf8mb4;
USE todo_seguro;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL  -- guarda o hash
);

CREATE TABLE tarefas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    titulo VARCHAR(100) NOT NULL,
    descricao TEXT,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);



DROP USER IF EXISTS 'app_seguro'@'localhost';
CREATE USER 'app_seguro'@'localhost' IDENTIFIED BY 'SenhaLab_123!';
GRANT SELECT, INSERT, DELETE ON todo_seguro.* TO 'app_seguro'@'localhost';
