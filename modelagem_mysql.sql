CREATE TABLE usuarios_usuario (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    password VARCHAR(128) NOT NULL,
    last_login DATETIME NULL,
    is_superuser TINYINT(1) NOT NULL DEFAULT 0,
    username VARCHAR(150) NOT NULL UNIQUE,
    first_name VARCHAR(150) NOT NULL,
    last_name VARCHAR(150) NOT NULL,
    is_staff TINYINT(1) NOT NULL DEFAULT 0,
    is_active TINYINT(1) NOT NULL DEFAULT 1,
    date_joined DATETIME NOT NULL,
    email VARCHAR(254) NOT NULL UNIQUE,
    tipo_usuario VARCHAR(20) NOT NULL DEFAULT 'paciente',
    telefone VARCHAR(20) NULL,
    criado_em DATETIME NOT NULL,
    atualizado_em DATETIME NOT NULL
);

CREATE TABLE pacientes_paciente (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    usuario_id BIGINT NOT NULL UNIQUE,
    data_nascimento DATE NULL,
    sexo VARCHAR(20) NULL,
    telefone VARCHAR(20) NULL,
    cpf VARCHAR(14) NULL UNIQUE,
    cep VARCHAR(9) NULL,
    rua VARCHAR(150) NULL,
    numero VARCHAR(20) NULL,
    complemento VARCHAR(100) NULL,
    bairro VARCHAR(100) NULL,
    cidade VARCHAR(100) NULL,
    estado VARCHAR(2) NULL,
    atualizado_em DATETIME NOT NULL,
    CONSTRAINT fk_paciente_usuario FOREIGN KEY (usuario_id) REFERENCES usuarios_usuario(id)
);

CREATE TABLE especialidades_especialidade (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(120) NOT NULL UNIQUE,
    descricao LONGTEXT NULL,
    ativo TINYINT(1) NOT NULL DEFAULT 1,
    criado_em DATETIME NOT NULL
);

CREATE TABLE medicos_medico (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(150) NOT NULL,
    crm VARCHAR(30) NOT NULL UNIQUE,
    telefone VARCHAR(20) NULL,
    email VARCHAR(254) NULL,
    especialidade_id BIGINT NOT NULL,
    ativo TINYINT(1) NOT NULL DEFAULT 1,
    observacoes LONGTEXT NULL,
    CONSTRAINT fk_medico_especialidade FOREIGN KEY (especialidade_id) REFERENCES especialidades_especialidade(id)
);

CREATE TABLE medicos_agendamedico (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    medico_id BIGINT NOT NULL,
    dia_semana INT NOT NULL,
    hora_inicio TIME NOT NULL,
    hora_fim TIME NOT NULL,
    intervalo_minutos INT NOT NULL DEFAULT 30,
    ativo TINYINT(1) NOT NULL DEFAULT 1,
    CONSTRAINT fk_agenda_medico FOREIGN KEY (medico_id) REFERENCES medicos_medico(id)
);

CREATE TABLE agendamentos_agendamento (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    paciente_id BIGINT NOT NULL,
    medico_id BIGINT NOT NULL,
    especialidade_id BIGINT NOT NULL,
    data_consulta DATE NOT NULL,
    horario_consulta TIME NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'agendado',
    observacoes LONGTEXT NULL,
    criado_em DATETIME NOT NULL,
    atualizado_em DATETIME NOT NULL,
    CONSTRAINT fk_agendamento_paciente FOREIGN KEY (paciente_id) REFERENCES pacientes_paciente(id),
    CONSTRAINT fk_agendamento_medico FOREIGN KEY (medico_id) REFERENCES medicos_medico(id),
    CONSTRAINT fk_agendamento_especialidade FOREIGN KEY (especialidade_id) REFERENCES especialidades_especialidade(id)
);

CREATE UNIQUE INDEX idx_agendamento_medico_data_hora
ON agendamentos_agendamento (medico_id, data_consulta, horario_consulta);
