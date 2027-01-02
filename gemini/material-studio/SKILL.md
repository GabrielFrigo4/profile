---
name: material-studio
description: "ATIVE para transformar temas livres, necessidades práticas ou fontes densas (livros, aulas, slides, artigos, repositórios ou listas de exercícios) em materiais acabados (mini-livros didáticos, resoluções socráticas, PDF, EPUB, HTML, Org, slides, DOCX ou pacotes com código-fonte e Makefile), sozinha ou em pipe."
---

# Material Studio

Oficina editorial e pedagógica agnóstica a formato para projetar, redigir e entregar materiais claros, rigorosos e ergonômicos a partir de temas livres, demandas práticas ou fontes densas.

## Invariantes Operacionais

1. **Despacho modular sob medida + anti-compactação:** carregue o módulo de estilo correspondente no mesmo turno antes de produzir. Carregue `references/production-architecture.md` em criações novas; em edições incrementais de obra existente (formato e estilo já definidos no `.zip`/fonte), dispense-o. No Regime 3 (VM), grave `style-contract.md` em obras longas sujeitas à compactação.
2. **Motor adequado + Temas opt-in vs. formato socrático:** adote **`lualatex`** para coleções com `Makefile`, livros técnicos e matemática densa; prefira **HTML/WeasyPrint** para lotes rápidos em cartões visuais sem exigência de `.tex`. Mantenha temas de catálogo opt-in em pedidos abertos; em `problem-guided.md` e `socratic-minibook.md`, aplique blocos semânticos coloridos sem exigir PDF de referência.
3. **Separação de papéis em _pipe_ + zero prints de livros:** com fontes anexadas, pacotes `.zip` ou build compilável (inclusive em auditoria, reestruturação ou edição substantiva de livros empacotados), componha `material-studio` (líder editorial) + `artifact-workbench` (I/O, build e auditoria) + `code-craft` (quando houver código, pseudocódigo ou `Makefile`). Todo elemento visual em obras destiladas nasce 100% vetorial e autoral: nunca copie, extraia ou tire print de imagem idêntica de livro original.
4. **Honestidade visual adaptativa:** no Regime 3 (VM), valide visualmente os PNGs renderizados antes de entregar (inclusive após polimentos); nos Regimes 1 e 2, separe validação programática de conferência visual humana.

## When to Use

- Transformar livros longos (mesmo > 45 MB, em inglês ou escaneados), notas de aula, slides Beamer, artigos ou temas livres em **mini-livros didáticos autocontidos** ou materiais acabados.
- Criar resoluções comentadas socráticas de listas, resumos, glossários de definições, guias práticos, livros matriz antifrágeis ou guias de código lado a lado.
- Produzir séries homogêneas sobre base visual compartilhada (`.tex` ou CSS) ou editar/reestruturar obras recebidas em `.zip`.

## Core Principles

1. **Ortogonalidade (`Tema ≠ Estilo`), Anatomia Canônica e Página 100% Preenchida:** separe aparência visual de estratégia editorial; cumpra uma **Anatomia Canônica** consistente do início ao fim, aproveitando **100% da área útil da página até o rodapé** (`\flushbottom` + `heightrounded` + floats em LaTeX; fluxo contínuo sem `break-inside: avoid` em cards longos no HTML/CSS) e usando quebra adaptativa por capítulo (quebra forçada apenas em aberturas de `\part` ou sob pedido explícito).
2. **Despacho Modular (`references/`):**

| Necessidade do material                                                                                       | Módulo a carregar                       |
| :------------------------------------------------------------------------------------------------------------ | :-------------------------------------- |
| Decisões editoriais, orçamento cognitivo, pesquisa densa, escolha de formato e empacotamento (criações novas) | `references/production-architecture.md` |
| **Mini-Livro Didático Autocontido** (destilação de livros longos, notas, slides, 10 caixas e Selo Ouro)       | `references/socratic-minibook.md`       |
| Resoluções autocontidas de listas/exercícios (9 camadas socráticas, sem perda de contexto)                    | `references/problem-guided.md`          |
| Glossários de definições rastreadas (`Definições`) ou resumos curtos de 10–15 min (`Resumos`)                 | `references/study-digest.md`            |
| Guias práticos, tutoriais orientados à ação e passo a passo de uso/configuração                               | `references/practical-guide.md`         |
| Compêndios de consulta e **Livro Matriz Antifrágil** (desacoplado de código volátil)                          | `references/reference-compendium.md`    |
| **Guia de Código Lado a Lado + Defesa Oral** (acoplado a `arquivo:linha`, arguição)                           | `references/code-walkthrough.md`        |
| Catálogo **opt-in** de temas LuaLaTeX (`slate-cards`, `cobalt-pills`, `emerald-socratic`, `editorial-matrix`) | `references/theme-latex.md`             |
| Padrões HTML/CSS para PDF (Chromium vs. WeasyPrint, anti-buraco branco, paginação unificada e SVG)            | `references/theme-html.md`              |

## Steps

1. **Diagnosticar e Despachar:** identifique público, estilo, longevidade e motor; carregue o módulo de estilo (e `production-architecture.md` em obras novas; módulo de tema quando aplicável).
2. **Estruturar e Produzir:** em obras longas ou lotes homogêneos, compartilhe base visual única (`Template.tex` ou motor HTML/CSS) respeitando precisão conceitual, leitura fluida e preenchimento integral da página.
3. **Auditar e Entregar:** valide compilação, logs, geometria de rodapé e integridade (+ contact sheet PNG no Regime 3) em _pipe_ com `artifact-workbench` e entregue com resumo enxuto no chat.

## Gotchas

- **Misturar Livro Matriz com Guia de Código:** obras desacopladas (`reference-compendium.md`) e guias acoplados a `arquivo:linha` (`code-walkthrough.md`) têm regras opostas.
- **Esquecer o _pipe_ em livros recebidos em `.zip`:** edição editorial ou reestruturação de compêndio empacotado exige `material-studio` na liderança desde o 1º turno.
- **Deixar páginas intermediárias pela metade:** nunca combine `\clearpage` cego em capítulos curtos com figuras não-flutuantes ou `break-inside: avoid` em caixas longas.
