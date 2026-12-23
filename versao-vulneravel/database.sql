SET NAMES utf8mb4;

DROP DATABASE IF EXISTS todo_vulneravel;
CREATE DATABASE todo_vulneravel CHARACTER SET utf8mb4;
USE todo_vulneravel;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    senha VARCHAR(100) NOT NULL  -- FALHA INTENCIONAL: texto puro
);

CREATE TABLE tarefas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    titulo VARCHAR(100) NOT NULL,
    descricao TEXT,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

INSERT INTO usuarios (username, senha) VALUES
    ('alice', 'alice123'),
    ('bob', 'bob123');

INSERT INTO tarefas (usuario_id, titulo, descricao) VALUES
    (1, 'Estudar Flask', 'Ler sobre rotas'),
    (1, 'Comprar café', 'Para a semana'),
    (2, 'Segredo do Bob', 'Só o Bob deveria ver isto'),
    (2, 'Pagar contas', 'Vence sexta');

DROP USER IF EXISTS 'app_vuln'@'localhost';
CREATE USER 'app_vuln'@'localhost' IDENTIFIED BY 'SenhaLab_123!';
GRANT SELECT, INSERT, DELETE ON todo_vulneravel.* TO 'app_vuln'@'localhost';
