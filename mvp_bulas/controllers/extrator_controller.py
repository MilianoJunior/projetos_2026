import os
import re
import json
import pdfplumber

class ExtratorController:
    def __init__(self, assets_dir="assets"):
        self.assets_dir = assets_dir
        # Regex para capturar títulos de seções
        # Ex: "1. INDICAÇÕES", "2. RESULTADOS DE EFICÁCIA"
        # Ex: "I - IDENTIFICAÇÃO DO MEDICAMENTO"
        # Ajustado para incluir acentos (Ã, Õ, Â, etc) e evitar falsos negativos
        self.header_regex = re.compile(
            r"(^\s*\d+\.\s+[A-Z\u00C0-\u00DE\s\-]+$)|(^\s*[IVX]+\s*-\s*[A-Z\u00C0-\u00DE\s\-]+$)", 
            re.MULTILINE
        )

    def processar_pdfs(self):
        resultados = []
        if not os.path.exists(self.assets_dir):
            print(f"Diretório {self.assets_dir} não encontrado.")
            return

        files = [f for f in os.listdir(self.assets_dir) if f.lower().endswith('.pdf')]
        print(f"Encontrados {len(files)} arquivos para extração.")
        
        for filename in files:
            path = os.path.join(self.assets_dir, filename)
            try:
                print(f"Extraindo: {filename}")
                texto_raw = self._extrair_texto_pdf(path)
                
                # Etapa C: Segmentação
                secoes = self._segmentar_texto(texto_raw)
                
                resultados.append({
                    "arquivo": filename,
                    "dados": secoes
                })
            except Exception as e:
                print(f"Erro ao processar {filename}: {e}")

        # Salvar resultado em JSON
        with open("extracao_secoes.json", "w", encoding="utf-8") as f:
            json.dump(resultados, f, ensure_ascii=False, indent=2)
        
        print(f"Extração concluída. Dados salvos em 'extracao_secoes.json'.")

    def _extrair_texto_pdf(self, path):
        full_text = ""
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:
                # Extract text preserving layout broadly
                extracted = page.extract_text() or ""
                full_text += extracted + "\n"
        return full_text

    def _segmentar_texto(self, text):
        """
        Segmenta o texto nas seções de interesse.
        """
        # Normaliza quebras de linha extras para facilitar regex multiline?
        # Manter simples por enquanto.
        
        matches = list(self.header_regex.finditer(text))
        
        secoes_map = {
            "identificacao_texto": "",
            "indicacoes_texto": "",
            "eficacia_texto": "",
            "posologia_texto": ""
        }
        
        if not matches:
            return secoes_map

        for i, match in enumerate(matches):
            header_text = match.group().strip().upper()
            start_idx = match.end()
            
            # O fim desta seção é o início da próxima, ou o fim do texto
            if i + 1 < len(matches):
                end_idx = matches[i+1].start()
            else:
                end_idx = len(text)
            
            content = text[start_idx:end_idx].strip()
            
            # Limpeza básica do conteúdo (remover excesso de espaços/novas linhas)
            content_cleaned = re.sub(r'\s+', ' ', content)
            
            # Mapeamento para as chaves desejadas
            if "IDENTIFI" in header_text:
                secoes_map["identificacao_texto"] = content_cleaned
            elif "INDICA" in header_text and "CONTRA" not in header_text: # Evitar Contra-indicações se o termo for parecido? INDICAÇÕES é seguro.
                secoes_map["indicacoes_texto"] = content_cleaned
            elif "EFIC" in header_text: # RESULTADOS DE EFICÁCIA
                secoes_map["eficacia_texto"] = content_cleaned
            elif "POSOLOGIA" in header_text:
                secoes_map["posologia_texto"] = content_cleaned
                
        return secoes_map
