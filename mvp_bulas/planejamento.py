etapas = {
    "etapa_1": """
0) Definição do que entra no banco (escopo fechado)

Meta do MVP: “consultas rápidas de eficácia por medicamento e por parasita”.

    Campos mínimos que você vai persistir (por item de eficácia):

    medicamento (nome, princípio ativo, classe)

    parasita/condição (nome científico quando houver; senão doença)

    eficácia (%)

    regime (dose única / 3 dias / etc.)

    população (ex.: crianças)

    fonte (bula + referências)

    trecho original (para rastreabilidade/auditoria)

    Exemplo real do padrão na bula do albendazol: a seção “2. RESULTADOS DE EFICÁCIA” traz percentuais e contexto; em seguida lista referências (Jagota, Horton, Dutta).
""",
    "etapa_2": """
1) Preparar o “Inventário” da pasta de PDFs

Objetivo: saber “o que tem em cada PDF” sem ainda extrair tudo.

    Passos

    Varre a pasta.

    Para cada PDF, extrai texto bruto (do jeito que você já faz).

    Salva um registro “documento” (mesmo que você não tenha tabela de documento no MVP, guarde em JSON/CSV no início).

    O que identificar em cada PDF (tags simples):

    Nome do medicamento (normalmente aparece no cabeçalho/identificação). No albendazol aparece logo no início e em “I - Identificação do medicamento”. 

    bula_1769553546863

    Seções que existem: “INDICAÇÕES”, “RESULTADOS DE EFICÁCIA”, “POSOLOGIA”, etc. (só marcar presença)

    Entregável: um relatório tipo inventario.csv com:

    arquivo

    medicamento detectado

    possui_secao_eficacia (sim/não)

    tamanho_texto
""",
    "etapa_3": """
Etapa A: Descoberta de arquivos (folder scan)

Varre a pasta de PDFs.

Para cada PDF: gera um identificador interno (hash do arquivo ou nome).

Etapa B: Extração do texto bruto (PDF → texto)

O regex já entra aqui, mas precisa garantir:

Tratamento de quebras de linha

Normalização de espaços

Remoção de cabeçalhos repetidos (se existirem)

Meta: produzir um texto_limpo por PDF.

Etapa C: Segmentação por seções (o ponto crítico)

Não tente parsear o documento inteiro. Para o MVP, você quer recortar blocos:

“I - IDENTIFICAÇÃO DO MEDICAMENTO”

“1. INDICAÇÕES”

“2. RESULTADOS DE EFICÁCIA” (principal)

(opcional) “8. POSOLOGIA E MODO DE USAR” — útil porque conecta regime/duração com parasitas

Na bula do albendazol isso está bem claro: “1. INDICAÇÕES”, “2. RESULTADOS DE EFICÁCIA”, “3. CARACTERÍSTICAS…” etc. 

bula_1769553546863

Como segmentar (estratégia robusta):

Detectar marcadores de título com regex de “linhas âncora”:

^\s*\d+\.\s+[A-ZÁÉÍÓÚÇ].+ (ex.: “2. RESULTADOS DE EFICÁCIA”)

ou ^\s*[IVX]+\s*-\s*[A-Z] (ex.: “I - IDENTIFICAÇÃO…”)

Capturar o trecho entre o título alvo e o próximo título do mesmo nível.

Resultado desta fase: um dicionário por PDF:

identificacao_texto

indicacoes_texto

eficacia_texto

posologia_texto (se usar)
""",
}