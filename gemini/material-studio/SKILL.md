---
name: material-studio
description: ATIVE para transformar temas livres, necessidades práticas ou fontes densas (livros, aulas, slides, artigos, repositórios ou listas de exercícios) em materiais acabados (PDF, EPUB, HTML, Org Mode, slides, DOCX, livretos, cards ou pacotes com código-fonte e Makefile) — sozinha ou em pipe.
---

# Material Studio

Oficina editorial e pedagógica agnóstica a formato para projetar, redigir e entregar materiais claros, rigorosos e ergonômicos a partir de temas livres, demandas práticas ou fontes densas.

## Invariantes Operacionais

1. **Despacho obrigatório de módulos (`references/`) + sobrevivência pós-compactação:** nunca produza material denso operando só de memória; carregue `references/production-architecture.md` e o módulo de estilo correspondente no mesmo turno. Em tarefas longas no Regime 3 (VM), grave um `style-contract.md` curto no workspace (motor, tema opt-in, rótulos, regras de pontuação) e releia-o antes do build final se ocorrer compactação de contexto.
2. **Motor LaTeX padrão + Temas 100% Opt-In:** sempre que produzir em LaTeX, utilize **`lualatex`** como motor padrão (PDF 2.0, `fontspec`, `\directlua{}`). **Nunca aplique um tema do catálogo por padrão:** em pedidos livres, mantenha liberdade visual; carregue `theme-latex.md` ou `theme-html.md` apenas quando o usuário pedir um tema nomeado ou quando o build exigir compatibilidade específica de motor.
3. **Separação de papéis em _pipe_, canal e persistência por regime:** com fontes anexadas, pacotes ou build compilável, componha com `artifact-workbench` (e `code-craft` sempre que o material incluir blocos de código, pseudocódigo ou `Makefile`). Entregue o material pronto no arquivo e mantenha o chat enxuto. No Regime 2 (Sandbox), pause em checkpoints confortáveis sem confiar em `/tmp`; no Regime 3 (VM), execute ponta a ponta salvando estado em pasta persistente.
4. **Honestidade visual adaptativa:** no Regime 3 (VM com leitor de imagem), valide visualmente os PNGs renderizados (capa, sumário, diagramas/tabelas e última página) antes de entregar; nos Regimes 1 e 2, separe explicitamente validação programática de conferência visual humana.

## When to Use

- Transformar fontes densas (PDFs, livros, notas de aula, slides, artigos, repositórios) ou temas livres em materiais acabados.
- Criar resoluções comentadas autocontidas de listas de exercícios, resumos, glossários de definições, guias práticos, livros matriz antifrágeis ou guias de código lado a lado com defesa oral.
- Produzir séries homogêneas (vários capítulos/problemas sobre base visual compartilhada) ou entregas mantíveis com fontes e `Makefile`.

## Core Principles

1. **Decisão Editorial sob Medida e Ortogonalidade (`Tema ≠ Estilo`):** Trate **aparência visual** (temas opt-in) e **estratégia editorial** (estilo de escrita) como eixos independentes que podem ser combinados livremente.
2. **Despacho Modular (`references/` — obrigatório antes da produção):**

| Necessidade do material                                                                                               | Módulo a carregar                       |
| :-------------------------------------------------------------------------------------------------------------------- | :-------------------------------------- |
| Decisões editoriais, orçamento cognitivo, escolha de formato (`lualatex`, HTML, EPUB, Org) e empacotamento            | `references/production-architecture.md` |
| Resoluções autocontidas de listas/exercícios (9 camadas socráticas, sem perda de contexto)                            | `references/problem-guided.md`          |
| Glossários de definições rastreadas (`Definições`) ou resumos autocontidos de 10–15 min (`Resumos`)                   | `references/study-digest.md`            |
| Guias práticos, tutoriais orientados à ação e passo a passo de uso/configuração                                       | `references/practical-guide.md`         |
| Compêndios de consulta e **Livro Matriz Antifrágil** (desacoplado de código volátil, pseudocódigo limpo)              | `references/reference-compendium.md`    |
| **Guia de Código Lado a Lado + Defesa Oral** (acoplado a `arquivo:linha`, grafo de módulos, arguição)                 | `references/code-walkthrough.md`        |
| Catálogo **opt-in** de temas visuais LuaLaTeX (`slate-cards`, `cobalt-pills`, `emerald-socratic`, `editorial-matrix`) | `references/theme-latex.md`             |
| Padrões HTML/CSS para PDF (Chromium vs. WeasyPrint, fluxo contínuo, higiene geométrica de SVG inline)                 | `references/theme-html.md`              |

## Steps

1. **Diagnosticar e Despachar:** Identifique público, estilo editorial, longevidade (`Descartável ↔ Mantível`) e motor; carregue `production-architecture.md` + módulo de estilo (+ módulo de tema somente se solicitado ou necessário).
2. **Estruturar e Produzir:** Em obras longas ou séries homogêneas, valide primeiro o sumário/piloto sobre base compartilhada; escreva no idioma pedido respeitando precisão conceitual e Clean Code em listagens.
3. **Auditar e Entregar:** Valide compilação, logs e integridade (+ folha de contato PNG no Regime 3) e entregue com resumo enxuto no chat.

## Gotchas

- **Forçar tema pré-definido sem pedido:** Trave temas do catálogo como opt-in para preservar criatividade visual em demandas novas.
- **Misturar Livro Matriz com Guia de Código:** Obras vivas desacopladas (`reference-compendium.md`) e guias acoplados a `arquivo:linha` (`code-walkthrough.md`) têm regras opostas; nunca misture os dois.
- **Perder restrições após compactação na VM:** Grave `style-contract.md` no workspace e releia-o antes do build final.
