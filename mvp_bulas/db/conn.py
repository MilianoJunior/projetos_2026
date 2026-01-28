import sqlite3
import os
from pathlib import Path

# Define o caminho base do projeto e do banco de dados
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "mvp_bulas.db"

def get_db_connection():
    """Retorna uma conexão com o banco de dados SQLite configurada para Row Factory."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Permite acessar colunas por nome
    return conn

def init_db():
    """Inicializa o banco de dados rodando o script schema.sql."""
    schema_path = BASE_DIR / "db" / "schema.sql"
    
    if not schema_path.exists():
        raise FileNotFoundError(f"Arquivo schema.sql não encontrado em {schema_path}")

    conn = get_db_connection()
    with open(schema_path, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    
    conn.commit()
    conn.close()
    print(f"Banco de dados inicializado em: {DB_PATH}")

if __name__ == "__main__":
    init_db()
