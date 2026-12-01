# Módulo — Engenharia Reversa e Reconstrução Fiel

Especialização modular da `artifact-workbench` para reconstruir artefatos fechados ou compilados (como PDFs, DOCX complexos, apresentações ou pacotes prontos) em código-fonte editável e mantível (LaTeX, HTML/CSS, Org Mode, Markdown/Pandoc, etc.) preservando fidelidade visual, geométrica e textual. Assume os princípios universais do `SKILL.md` já ativos.

## 1. Extração Estrutural Silenciosa (Antes de Escrever 1 Linha)

Nunca reconstrua no "olhômetro". Extraia em workspace isolado as métricas reais do artefato original:

- **Geometria e página:** dimensões exatas (`pt`/`mm`), orientação, margens reais inferidas pelas caixas de texto, colunas, cabeçalhos, rodapés e numeração de página.
- **Tipografia:** famílias de fonte embutidas, tamanhos nominais de corpo, títulos, legendas e código, entrelinha (_leading_) e recuo de parágrafo.
- **Paleta e elementos gráficos:** cores exatas em HEX/RGB (títulos, caixas, fundos, bordas, links), espessura de filetes, raios de borda e espaçamentos verticais.
- **Estrutura e ativos:** hierarquia de seções, tabelas, equações, notas de rodapé, hiperlinks/sumário e extração de figuras raster/vetoriais originais (para reinserção sem perda de qualidade).

## 2. Escolha do Motor e Arquitetura Editável

- **Motor aderente ao domínio:** prefira LaTeX (`pdflatex`/`lualatex`) para matemática densa, tipografia acadêmica e teoremas; HTML/CSS + `WeasyPrint` (ou equivalente determinístico) para layouts editoriais modernos, grids e cartões; Org Mode (`.org`) quando o destino for fluxo estruturado no Emacs; geradores nativos para EPUB/DOCX/PPTX.
- **Separação forma ↔ conteúdo:** ao reconstruir múltiplos arquivos de uma mesma série ou um documento longo, isole estilo e macros em base compartilhada (`Template.tex`, `style.css`) e mantenha o conteúdo limpo nos arquivos principais.
- **Transparência em substituições inevitáveis:** se uma fonte proprietária do original não existir no ambiente, escolha o equivalente métrico mais fiel disponível e **declare explicitamente** a substituição no relatório final.

## 3. Fidelidade Textual e Estrutural

- **Zero reescrita silenciosa:** preserve integralmente o conteúdo, notação, acentuação UTF-8, pontuação e numeração do original — alterando apenas o que o usuário explicitamente pediu para editar.
- **Símbolos e matemática:** valide com cuidado sinais de menos (`−` vs. `-`), subscritos/sobrescritos, operadores e frações extraídos de PDF, pois camadas de texto em PDF frequentemente embaralham glifos matemáticos.

## 4. Validação por _Diff_ (Estrutural, Geométrica e Visual)

Antes de encerrar a reconstrução:

1. **Paridade textual:** compare o texto normalizado extraído do original vs. reconstruído para detectar parágrafos omitidos, notas perdidas ou caracteres corrompidos.
2. **Paridade geométrica:** confira contagem de páginas, dimensões de página, ausência de `??` e _overfulls_ severos (seguindo `references/document-audit.md`).
3. **Conferência visual honesta:** se o ambiente permitir renderizar páginas lado a lado, inspecione visualmente desvios de alinhamento, quebra de página e paleta; caso contrário, declare exatamente o que foi verificado programaticamente e aponte o que depende de inspeção humana.

## 5. Gotchas Específicos

- **Margens e cores "de cabeça":** Aproximar azul/cinza ou margens sem medir gera um PDF que parece "quase igual", mas destoa imediatamente ao lado da coleção original.
- **Confiar cegamente na extração de texto de fórmulas:** Extratores de PDF frequentemente corrompem expoentes, letras gregas e matrizes; revise toda expressão matemática após a extração.
- **Esquecer cabeçalhos, rodapés ou imagens embutidas:** Focar apenas no corpo do texto e perder logotipos, gráficos vetoriais ou metadados de página do original.
- **Misturar reconstrução com edição não pedida:** Aproveitar a engenharia reversa para "melhorar" o texto original sem autorização do usuário.
