CREATE TABLE IF NOT EXISTS tb_instituicao_ensino (
    id SERIAL PRIMARY KEY,
    co_entidade INTEGER NOT NULL UNIQUE,
    nu_ano_censo INTEGER NOT NULL,
    no_entidade VARCHAR(255) NOT NULL,
    co_uf INTEGER NOT NULL,
    sg_uf VARCHAR(2) NOT NULL,
    no_uf VARCHAR(255) NOT NULL,
    co_municipio INTEGER NOT NULL,
    no_municipio VARCHAR(255) NOT NULL,
    qt_mat_bas INTEGER DEFAULT 0,
    qt_mat_inf INTEGER DEFAULT 0,
    qt_mat_fund INTEGER DEFAULT 0,
    qt_mat_med INTEGER DEFAULT 0,
    qt_mat_prof INTEGER DEFAULT 0,
    qt_mat_eja INTEGER DEFAULT 0,
    qt_mat_esp INTEGER DEFAULT 0,
    ativo BOOLEAN NOT NULL DEFAULT TRUE,
    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS tb_curso_tecnico (
    id SERIAL PRIMARY KEY,
    co_entidade INTEGER NOT NULL,
    id_area_curso_profissional INTEGER,
    no_area_curso_profissional VARCHAR(255),
    co_curso_educ_profissional INTEGER,
    no_curso_educ_profissional VARCHAR(255),
    ativo BOOLEAN NOT NULL DEFAULT TRUE,
    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_curso_instituicao
        FOREIGN KEY (co_entidade)
        REFERENCES tb_instituicao_ensino (co_entidade)
);



CREATE TABLE IF NOT EXISTS tb_usuario (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    cpf VARCHAR(14) NOT NULL UNIQUE,
    nascimento VARCHAR(20),
    email VARCHAR(255)
)