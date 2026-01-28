import unittest
import sys
import os

# Adiciona o diretório raiz ao path para conseguir importar o controller
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from controllers.extrator_controller import ExtratorController

class TestExtratorEtapa3(unittest.TestCase):
    def setUp(self):
        self.controller = ExtratorController()

    def test_segmentacao_basica(self):
        """
        Testa se o regex de segmentação está quebrando corretamente
        as seções principais baseadas em numeração e títulos.
        """
        texto_simulado = """
        Bula de Teste
        
        I - IDENTIFICAÇÃO DO MEDICAMENTO
        Albendazol 400mg
        
        1. INDICAÇÕES
        Este medicamento é indicado para tratamento de vermes.
        
        2. RESULTADOS DE EFICÁCIA
        A eficácia é de 100% em ascaridíase.
        Estudos mostram redução de ovos nas fezes.
        
        3. CARACTERÍSTICAS FARMACOLÓGICAS
        O fármaco age inibindo a polimerização tubulina.
        
        8. POSOLOGIA E MODO DE USAR
        Dose única de 400mg.
        
        9. REAÇÕES ADVERSAS
        Pode causar dor abdominal.
        """
        
        resultado = self.controller._segmentar_texto(texto_simulado)
        
        # Verificações
        self.assertIn("Albendazol 400mg", resultado["identificacao_texto"])
        self.assertIn("tratamento de vermes", resultado["indicacoes_texto"])
        
        # Teste crítico: Seção de Eficácia
        self.assertIn("A eficácia é de 100%", resultado["eficacia_texto"])
        self.assertIn("Estudos mostram redução", resultado["eficacia_texto"])
        # Garante que não invadiu a próxima seção
        self.assertNotIn("O fármaco age", resultado["eficacia_texto"])
        
        # Teste Posologia
        self.assertIn("Dose única de 400mg", resultado["posologia_texto"])
        # Garante que parou antes de Reações Adversas
        self.assertNotIn("Pode causar dor abdominal", resultado["posologia_texto"])

    def test_titulos_com_acentos_e_variacoes(self):
        """
        Testa a robustez do REGEX para variações de espaçamento e acentuação.
        """
        texto_simulado = """
        1. INDICAÇÕES
        Texto da indicação.
        
        2. RESULTADOS DE EFICÁCIA
        Texto da eficácia.
        
        3. CARACTERÍSTICAS FARMACOLÓGICAS
        Texto das características.
        """
        
        resultado = self.controller._segmentar_texto(texto_simulado)
        self.assertEqual(resultado["indicacoes_texto"], "Texto da indicação.")
        self.assertEqual(resultado["eficacia_texto"], "Texto da eficácia.")

if __name__ == '__main__':
    unittest.main()
