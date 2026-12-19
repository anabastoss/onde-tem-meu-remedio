CREATE TABLE bairros (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY NOT NULL,
    nome VARCHAR(150) UNIQUE NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE farmacias (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY NOT NULL,
    nome VARCHAR(150) NOT NULL,
    bairro_id INT UNSIGNED NOT NULL,
    endereco VARCHAR(150) NOT NULL,
    tipo ENUM('farmacia', 'ubs') NOT NULL DEFAULT 'farmacia',
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (bairro_id) REFERENCES bairros (id)
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE horarios (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY NOT NULL,
    farmacia_id INT UNSIGNED NOT NULL,
    dia_semana TINYINT NOT NULL COMMENT '0 = segunda, 6 = domingo (padrão do Python)',
    abre TIME NOT NULL,
    fecha TIME NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (farmacia_id) REFERENCES farmacias (id),
    UNIQUE (farmacia_id, dia_semana)
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE medicamentos (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY NOT NULL,
    nome VARCHAR(150) NOT NULL,
    apresentacao VARCHAR(150) NOT NULL,
    categoria ENUM('medicamento', 'insumo') NOT NULL DEFAULT 'medicamento',
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
    UNIQUE (nome, apresentacao)
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE estoque (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY NOT NULL,
    farmacia_id INT UNSIGNED NOT NULL,
    medicamento_id INT UNSIGNED NOT NULL,
    quantidade INT UNSIGNED NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (farmacia_id) REFERENCES farmacias (id),
    FOREIGN KEY (medicamento_id) REFERENCES medicamentos (id),
    UNIQUE (farmacia_id, medicamento_id)
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE relatos (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY NOT NULL,
    medicamento_id INT UNSIGNED NOT NULL,
    farmacia_id INT UNSIGNED NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
    origem ENUM('simulado', 'formulario') NOT NULL,
    FOREIGN KEY (farmacia_id) REFERENCES farmacias (id),
    FOREIGN KEY (medicamento_id) REFERENCES medicamentos (id)
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;