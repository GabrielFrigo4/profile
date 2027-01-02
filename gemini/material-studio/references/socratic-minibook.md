# Módulo — Mini-Livro Didático Autocontido (Destilação de Obras Técnicas)

Especialização modular da `material-studio` para transformar obras longas ou densas — livros técnicos (de artigos de 10 páginas até tratados de 2.500+ páginas, inclusive em inglês, EPUB, DjVu ou PDFs escaneados), notas de aula extensas ou slides Beamer — em um **mini-livro em português brasileiro (`pt-BR`) fluido, autocontido e com qualidade de livro publicado**, absorvendo 90%–100% do valor intelectual efetivo da obra sem perder o prazer da leitura.

**Fronteira de escopo:** use `study-digest.md` para resumos curtos de 10–15 min ou glossários; `problem-guided.md` para listas de exercícios resolvidos; `reference-compendium.md` para livros matriz arquiteturais. Use **`socratic-minibook.md`** quando o objetivo for destilar uma obra completa em 1 volume autocontido (usando `\part{...}` internas em tratados extensos).

## 1. Ingestão Fiel de Fontes Longas e Heterogêneas

1. **Extração determinística fatiada contra _context rot_ (`E0`):** nunca injete um livro inteiro no contexto bruto. Use **`PyMuPDF` (`fitz`)** para PDFs (com bookmarks ou via heurística tipográfica descartando 8% topo/rodapé em PDFs sem bookmarks), parser XHTML para EPUB e `djvutxt` para DjVu, fatiando o livro por capítulo/seção em workspace temporário (`build/`).
2. **PDFs escaneados tortos/amassados (zero Tesseract):** quando a camada de texto for ausente ou corrompida, **não** rode OCR comum (destrói fórmulas e sumário); encaminhe diretamente para leitura multimodal (`vision-hi`) sobre páginas renderizadas.
3. **Slides Beamer com overlays (`\pause`/`\onslide`):** desduplique quadros consecutivos mantendo o último/mais completo por título.
4. **Idioma 100% `pt-BR` com fidelidade à melhor fonte:** redija texto, título na capa e nome do PDF sempre em **português brasileiro**, partindo da edição mais recente disponível (geralmente EN) e consultando eventual edição PT apenas como apoio terminológico com bom senso. Registre título original, edição e autor nos metadados do PDF e na capa.

## 2. Leitura Fluida, Atualização Orgânica e 10 Caixas + 6 Famílias Vetoriais

1. **Ritmo cognitivo constante (sem teto arbitrário de páginas):** dimensione a extensão pelas Unidades Conceituais Efetivas (UCEs) da obra, sem amputar tratados longos nem inflar artigos curtos. Proíba estilo telegráfico seco: escreva prosa contínua, clara e instigante.
2. **Atualização direta no texto corrido (zero apêndice de erratas):** preserve clássicos atemporais intactos e incorpore **diretamente no texto corrido** erratas oficiais, revisões de edições recentes e o estado da arte da área, citando o legado apenas quando tiver valor pedagógico explícito. **Nunca** crie apêndice burocrático de erratas ou evolução no final do livro.
3. **Absorção de exercícios-"eureka":** ideias centrais escondidas em exercícios de livros densos devem migrar para a narrativa ou para a caixa `desafio` com `\dica{...}` embutida.
4. **Catálogo fechado de 10 caixas (máx. 1–2 consecutivas sem prosa entre elas):**
    - _Narrativas/Pedagógicas (`breakable`):_ `problema`, `intuicao`, `autocontida`, `passoapasso`, `desafio` (com `\dica{...}`), `pegadinha`.
    - _Domínio técnico (`breakable`, sóbrias):_ `proofbox` (provas/teoremas com QED), `codewalk` (`listings`, incluindo Assembly como perfil), `tradeoff` (decisões arquiteturais ou contraste pontual histórico).
    - _Fechamento (`unbreakable`):_ `colamental` (cartão escuro de 3–5 linhas por capítulo).
5. **6 famílias de imagens 100% vetoriais e autorais (zero print de livro):** toda figura é criada do zero em vetor (`tikz` conceitual, grafos/árvores/`forest`, `pgfplots`/geometria, `\memlayout`/bits/hex em TikZ `matrix`, sequência/protocolos e hardware/`circuitikz`/`tikz-timing`). **Nunca** copie, extraia ou tire print de imagem idêntica de livro original.

## 3. Paginação 100% e Selo Ouro Obrigatório em Loop Recursivo

1. **Aproveitamento integral da página:** siga `references/theme-latex.md` (`\flushbottom`, `geometry[heightrounded]`, micro-elasticidade, `diagrama` como `figure[htbp]` + `flafter` + `placeins`, `xltabular`, `\chapterbanner` adaptativo sem `\clearpage` cego, `lua-widow-control` e `Inter` nativo) ou `references/theme-html.md` (sem `break-inside: avoid` em caixas longas). Em séries consecutivas, compartilhe protocolo de notação e referências cruzadas entre volumes.
2. **Selo Ouro como meta única (nunca falsificado):** valide cada obra em ciclo recursivo fatiado: arquitetura estrutural travando tabela de símbolos e âncoras (`E1`) → redação isolada por capítulo (`E2`) → integração determinística de referências/glossário (`E3`) → QA determinístico (`document-audit.md`) → **Juiz cego independente** (amostragem estratificada nos 3 terços com teste de reconstrução cega anti-_name-drop_) → **Auditor visual** sobre PNGs em 240 DPI. Corrija lacunas conceituais, fluidez ou geometria (incluindo branco de rodapé > 28%) até conquistar **Selo Ouro** legitimamente; atingindo o teto de iterações sem merecer Ouro, registre honestamente o selo real alcançado (`Prata`/`Bronze`/`Pedra`) para refinamento futuro.
