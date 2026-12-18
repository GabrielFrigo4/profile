# Contratos de Workers, Orçamento Compacto e Recuperação

## 1. Prompt Autocontido Obrigatório

Subagentes não herdam o histórico do chat principal. Todo prompt de delegação deve conter:

- **Papel e modo:** `READ_ONLY` ou `WRITE_SCOPED` (com lista fechada de arquivos).
- **Âncora de ambiente:** caminho absoluto da árvore de trabalho e data atual.
- **Trava de Soberania:** lista curta dos invioláveis do repositório que não podem ser alterados.
- **Formato de saída compacto:** limite explícito de resposta (tabelas curtas, caminhos + linhas exatas, zero dump integral de arquivos).

## 2. Contrato de Retorno Compacto

Peça sempre que o subagente devolva:

1. **Evidências objetivas** (arquivo, linha, fato verificado).
2. **Proposta / Veredito cirúrgico** (o que corrigir ou implementar exatamente).
3. **`Achados Adjacentes`** (bugs B, C, D encontrados no entorno, classificados por severidade, sem editar fora do escopo).

## 3. Recuperação e Limite de Retries

- Se um worker falhar ou devolver saída rasa, não repita o mesmo prompt cosmeticamente: corrija a fronteira de contexto ou assuma diretamente após no máximo 1 retry direcionado.
- Nunca confie em afirmações sem evidência de arquivo/linha; valide tudo no integrador com testes reais antes de reportar ao usuário.
