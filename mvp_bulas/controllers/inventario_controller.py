import os
import pdfplumber
import pandas as pd

class InventarioController:
    def __init__(self, assets_dir="assets"):
        self.assets_dir = assets_dir

    def processar_pdfs(self):
        registros = []
        if not os.path.exists(self.assets_dir):
            print(f"Diretório {self.assets_dir} não encontrado.")
            return

        files = [f for f in os.listdir(self.assets_dir) if f.lower().endswith('.pdf')]
        print(f"Encontrados {len(files)} arquivos PDF na pasta {self.assets_dir}.")
        
        for filename in files:
            path = os.path.join(self.assets_dir, filename)
            try:
                print(f"Processando: {filename}")
                with pdfplumber.open(path) as pdf:
                    full_text = ""
                    for page in pdf.pages:
                        extracted = page.extract_text() or ""
                        full_text += extracted + "\n"
                    
                    medicamento = self._extrair_medicamento_simples(full_text)
                    
                    # Normaliza texto para busca (remove acentos/case se quisesse ser muito robusto, mas upper resolve parte)
                    text_upper = full_text.upper()
                    possui_eficacia = "RESULTADOS DE EFICÁCIA" in text_upper or "RESULTADOS DE EFICACIA" in text_upper
                    
                    registros.append({
                        "arquivo": filename,
                        "medicamento_detectado": medicamento,
                        "possui_secao_eficacia": "Sim" if possui_eficacia else "Não",
                        "tamanho_texto": len(full_text)
                    })
            except Exception as e:
                print(f"Erro ao processar {filename}: {e}")
                registros.append({
                    "arquivo": filename,
                    "medicamento_detectado": "ERRO",
                    "possui_secao_eficacia": "ERRO",
                    "tamanho_texto": 0
                })

        df = pd.DataFrame(registros)
        output_file = "inventario.csv"
        df.to_csv(output_file, index=False)
        print(f"Relatório gerado com sucesso: {output_file}")
        return df

    def _extrair_medicamento_simples(self, text):
        """
        Tenta identificar o nome do medicamento.
        Heurística 1: Primeira linha de texto não vazia.
        """
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        if not lines:
            return "N/A"
        
        # Pega a primeira linha que parece ser um título (ex: > 3 caracteres)
        for line in lines:
            if len(line) > 3:
                return line
        return lines[0]
