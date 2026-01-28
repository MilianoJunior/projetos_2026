import unittest
import sys
import sqlite3
from pathlib import Path

# Adiciona o diretório raiz ao path para importar os módulos do projeto
sys.path.append(str(Path(__file__).resolve().parent.parent))

from db.conn import get_db_connection, init_db, DB_PATH

class TestEtapa1DB(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        """Garante que o banco de dados está inicializado antes dos testes."""
        if not DB_PATH.exists():
            init_db()

    def setUp(self):
        """Cria uma nova conexão para cada teste."""
        self.conn = get_db_connection()
        # Inicia uma transação explícita (embora o driver Python faça isso implicitamente)
        # A ideia é não dar commit ao final para reverter as mudanças
    
    def tearDown(self):
        """Fecha a conexão e reverte alterações (rollback)."""
        self.conn.rollback() # Desfaz quaisquer alterações feitas durante o teste
        self.conn.close()

    def test_01_tabelas_existem(self):
        """Verifica se as 4 tabelas principais foram criadas no esquema."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tabelas_encontradas = {row['name'] for row in cursor.fetchall()}
        
        tabelas_esperadas = {'medicamento', 'parasita', 'fonte', 'eficacia'}
        
        # Verifica se todas as esperadas estão presentes
        # (usamos issubset porque pode haver tabelas de sistema como sqlite_sequence)
        self.assertTrue(tabelas_esperadas.issubset(tabelas_encontradas),
                        f"Tabelas faltando. Esperadas: {tabelas_esperadas}. Encontradas: {tabelas_encontradas}")

    def test_02_fluxo_insercao_relacionamento(self):
        """Teste de integração: Insere dados interligados nas 4 tabelas e consulta."""
        cursor = self.conn.cursor()
        
        # 1. Inserir Medicamento
        cursor.execute("INSERT INTO medicamento (nome, principio_ativo, classe) VALUES (?, ?, ?)",
                       ("MedTeste", "Testezol", "Antiteste"))
        med_id = cursor.lastrowid
        
        # 2. Inserir Parasita
        cursor.execute("INSERT INTO parasita (nome_cientifico, nome_comum, grupo) VALUES (?, ?, ?)",
                       ("Testus parasitcus", "Verme de teste", "Nematodeo"))
        par_id = cursor.lastrowid
        
        # 3. Inserir Fonte
        cursor.execute("INSERT INTO fonte (tipo, referencia_texto, ano) VALUES (?, ?, ?)",
                       ("bula", "Bula do MedTeste", 2024))
        fonte_id = cursor.lastrowid
        
        # 4. Inserir Eficacia (FKs para as anteriores)
        cursor.execute("""
            INSERT INTO eficacia 
            (medicamento_id, parasita_id, condicao_texto, eficacia_pct, regime_texto, populacao, fonte_id, trecho_original)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (med_id, par_id, "Infecção teste", 99.5, "Dose única", "Adultos", fonte_id, "Texto original extraído..."))
        
        eficacia_id = cursor.lastrowid
        
        # 5. Validação: Consultar eficácia com joins para trazer nomes
        query = """
            SELECT 
                m.nome as med_nome,
                p.nome_cientifico as par_nome,
                e.eficacia_pct
            FROM eficacia e
            JOIN medicamento m ON e.medicamento_id = m.id
            JOIN parasita p ON e.parasita_id = p.id
            WHERE e.id = ?
        """
        cursor.execute(query, (eficacia_id,))
        resultado = cursor.fetchone()
        
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado['med_nome'], "MedTeste")
        self.assertEqual(resultado['par_nome'], "Testus parasitcus")
        self.assertEqual(resultado['eficacia_pct'], 99.5)

if __name__ == '__main__':
    unittest.main()
