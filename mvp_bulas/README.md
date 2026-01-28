# MVP — Análise de Eficácia de Antiparasitários

## Visão geral
Este projeto é um **MVP técnico** para organizar, estruturar e consultar **dados de eficácia de medicamentos antiparasitários**, extraídos exclusivamente de **bulas oficiais (ANVISA)** e **estudos científicos citados**.

O sistema **não recomenda, não prescreve e não substitui avaliação médica**.  
Ele **apresenta informação estruturada, rastreável e verificável**.

---

## Objetivo
Reduzir o ruído informacional em torno da eficácia de antiparasitários, permitindo responder de forma clara e objetiva:

> “Qual a eficácia documentada deste medicamento para este parasita, em qual contexto?”

---

## Escopo do MVP
- Classe terapêutica: **Antiparasitários**
- Fonte de dados:
  - Bulas oficiais (ANVISA)
  - Referências científicas citadas nas bulas
- Foco exclusivo:
  - **Resultados de eficácia**
- Interface inicial:
  - **CLI (linha de comando)**

Fora do escopo:
- Prescrição
- Recomendação
- Diagnóstico
- Interpretação clínica

---

## Estrutura do Projeto (MVC leve)

mvp/
├── app.py # Interface CLI
├── README.md
│
├── db/
│ ├── schema.sql # Criação das tabelas SQLite
│ └── conn.py # Conexão com o banco
│
├── models/ # Camada de acesso a dados
│ ├── medicamento_repo.py
│ ├── parasita_repo.py
│ ├── fonte_repo.py
│ └── eficacia_repo.py
│
├── services/ # Regras de negócio
│ ├── parser_eficacia.py # Extração da seção "Resultados de Eficácia"
│ ├── normalizer.py # Normalização de entidades (nomes, percentuais)
│ └── ingest.py # Pipeline de ingestão
│
└── data/
    └── bulas/             # Textos/PDFs das bulas
```

Arquitetura pensada para:
- simplicidade
- rastreabilidade
- fácil evolução para API no futuro

---

## Modelo de Dados (SQLite)

### Tabela: medicamento
| Campo | Tipo |
|------|------|
| id | INTEGER (PK) |
| nome | TEXT |
| principio_ativo | TEXT |
| classe | TEXT |

---

### Tabela: parasita
| Campo | Tipo |
|------|------|
| id | INTEGER (PK) |
| nome_cientifico | TEXT |
| nome_comum | TEXT |
| grupo | TEXT |

---

### Tabela: fonte
| Campo | Tipo |
|------|------|
| id | INTEGER (PK) |
| tipo | TEXT (bula / artigo) |
| referencia_texto | TEXT |
| ano | INTEGER |
| url | TEXT |

---

### Tabela: eficacia
| Campo | Tipo |
|------|------|
| id | INTEGER (PK) |
| medicamento_id | INTEGER (FK) |
| parasita_id | INTEGER (FK, opcional) |
| condicao_texto | TEXT |
| eficacia_pct | REAL |
| regime_texto | TEXT |
| populacao | TEXT |
| fonte_id | INTEGER (FK) |
| trecho_original | TEXT |

Todos os registros de eficácia mantêm **trecho original da bula** para auditoria e transparência.

---

## Interface CLI (exemplo de uso)

```bash
$ python app.py medicamento albendazol

Saída esperada (exemplo):

Medicamento: Albendazol

Parasita                     Eficácia   Regime
---------------------------------------------------------
Ascaris lumbricoides         100%       Dose única diária
Enterobius vermicularis      100%       Dose única diária
Ancylostoma spp.             92%        Dose única diária
Necator americanus           75%        Dose única diária
Giardia lamblia (crianças)   97%        Dose única diária
Taenia spp.                  86%        3 dias consecutivos
Strongyloides stercoralis    62%        3 dias consecutivos
```

## Tecnologias Utilizadas

- **Python 3**
- **SQLite**
- **Regex + NLP leve** (extração controlada)
- **CLI** (sem framework pesado)
- Estrutura preparada para futura migração para FastAPI/PostgreSQL

## Princípios do Projeto

- **Informação > opinião**
- **Fonte explícita > inferência**
- **Simplicidade > hype**
- **Engenharia > promessas**

## Aviso Legal

Este sistema é estritamente informacional.  
Não substitui avaliação médica, farmacêutica ou clínica.

Os dados apresentados refletem o que está documentado nas fontes citadas, sem qualquer recomendação terapêutica.
