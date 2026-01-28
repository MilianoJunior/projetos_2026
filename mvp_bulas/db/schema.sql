-- Tabela de Medicamentos
CREATE TABLE IF NOT EXISTS medicamento (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    principio_ativo TEXT NOT NULL,
    classe TEXT NOT NULL
);

-- Tabela de Parasitas/Doenças
CREATE TABLE IF NOT EXISTS parasita (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_cientifico TEXT,
    nome_comum TEXT,
    grupo TEXT
);

-- Tabela de Fontes (Bulas ou Artigos)
CREATE TABLE IF NOT EXISTS fonte (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tipo TEXT NOT NULL CHECK(tipo IN ('bula', 'artigo')),
    referencia_texto TEXT NOT NULL,
    ano INTEGER,
    url TEXT
);

-- Tabela de Eficácia (O coração do sistema)
CREATE TABLE IF NOT EXISTS eficacia (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicamento_id INTEGER NOT NULL,
    parasita_id INTEGER, -- Pode ser nulo se a condição for descrita apenas em texto
    condicao_texto TEXT NOT NULL, -- Doença ou condição tratada
    eficacia_pct REAL, -- Valor percentual (ex: 95.5)
    regime_texto TEXT, -- Ex: "Dose única", "3 dias"
    populacao TEXT, -- Ex: "Crianças", "Adultos", "Geral"
    fonte_id INTEGER NOT NULL,
    trecho_original TEXT, -- Para auditoria
    FOREIGN KEY (medicamento_id) REFERENCES medicamento(id),
    FOREIGN KEY (parasita_id) REFERENCES parasita(id),
    FOREIGN KEY (fonte_id) REFERENCES fonte(id)
);
