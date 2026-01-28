from googlesearch import search
from fpdf import FPDF
import datetime
import os

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, 'Relatório de Pesquisa: Polícia Penal SC', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

def sanitize_text(text):
    """
    Remove caracteres não suportados pelo FPDF padrão
    """
    if not text:
        return ""
    # Substitui caracteres comuns que dão erro no encoding latin-1
    replacements = {
        '–': '-', '—': '-', '“': '"', '”': '"', '‘': "'", '’': "'", '…': '...'
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    
    # Tenta codificar para latin-1, substituindo o que não for possível
    return text.encode('latin-1', 'replace').decode('latin-1')

def realizar_pesquisa(termo, num_resultados=10):
    print(f"Iniciando pesquisa profunda sobre '{termo}'...")
    resultados = []
    
    try:
        # search com advanced=True retorna objetos com title, url, description
        # Nota: Requer googlesearch-python (não apenas 'google')
        for resultado in search(termo, num_results=num_resultados, advanced=True):
            print(f"Encontrado: {resultado.title}")
            resultados.append({
                "title": resultado.title,
                "url": resultado.url,
                "description": resultado.description
            })
    except TypeError:
        # Fallback caso a biblioteca instalada não suporte advanced=True
        print("Modo avançado não suportado, recuperando apenas URLs...")
        for url in search(termo, num_results=num_resultados):
            resultados.append({
                "title": "Resultado da Web",
                "url": url,
                "description": "Descrição não disponível no modo simples."
            })
    except Exception as e:
        print(f"Ocorreu um erro durante a pesquisa: {e}")

    return resultados

def gerar_relatorio_pdf(resultados, nome_arquivo):
    pdf = PDF()
    pdf.add_page()
    
    # Metadados
    pdf.set_font("Arial", size=10)
    data_str = datetime.datetime.now().strftime('%d/%m/%Y às %H:%M')
    pdf.cell(0, 10, f"Relatório gerado em: {data_str}", 0, 1, 'R')
    pdf.ln(5)
    
    if not resultados:
        pdf.cell(0, 10, "Nenhum resultado encontrado.", 0, 1)
    
    for item in resultados:
        title = sanitize_text(item.get('title', 'Sem título'))
        url = item.get('url', '#')
        desc = sanitize_text(item.get('description', ''))
        
        # Título do Item
        pdf.set_font("Arial", 'B', 12)
        pdf.multi_cell(0, 6, title)
        
        # URL
        pdf.set_font("Arial", 'U', 9)
        pdf.set_text_color(0, 0, 255)
        pdf.multi_cell(0, 6, url)
        pdf.set_text_color(0, 0, 0) # Reset cor
        
        # Descrição
        if desc:
            pdf.set_font("Arial", '', 10)
            pdf.multi_cell(0, 6, desc)
            
        pdf.ln(5)
        # Linha separadora
        pdf.line(pdf.get_x(), pdf.get_y(), 190, pdf.get_y())
        pdf.ln(5)

    try:
        pdf.output(nome_arquivo)
        print(f"\nRelatório PDF gerado com sucesso: {os.path.abspath(nome_arquivo)}")
    except Exception as e:
        print(f"Erro ao salvar o PDF: {e}")

if __name__ == "__main__":
    termo_pesquisa = "Policia Penal SC notícias concursos legislação"
    arquivo_saida = "Relatorio_Policia_Penal_SC.pdf"
    
    dados = realizar_pesquisa(termo_pesquisa, num_resultados=15)
    gerar_relatorio_pdf(dados, arquivo_saida)
