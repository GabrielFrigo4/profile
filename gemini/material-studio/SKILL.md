---
name: material-studio
description: ATIVE para transformar temas livres, necessidades práticas ou fontes densas (livros, aulas, slides, artigos, repositórios ou listas de exercícios) em materiais acabados (PDF, EPUB, HTML, Org Mode, slides, DOCX, livretos, cards ou pacotes com código-fonte e Makefile) — sozinha ou em pipe.
---

# Material Studio

Ateliê moldável de autoria didática, técnica e prática que transforma qualquer tema livre, necessidade cotidiana ou fonte densa (inclusive repositórios compactados) em materiais rigorosos, confortáveis e prontos para uso — de guias rápidos e resoluções guiadas a compêndios multi-capítulo e séries mantíveis com base visual compartilhada.

## Leis de Ferro (Invariantes Não-Negociáveis)

1. **Cartucho antes de projetar:** carregue o(s) cartucho(s) aplicável(is) em `references/` antes de estruturar ou produzir o material (inclusive após turnos de espera) — nunca opere no piloto automático de memória.
2. **Compilação determinística e zero _fallback_ silencioso:** em entregas mantíveis, séries ou coleções com fidelidade visual, gere o artefato exclusivamente a partir do código-fonte via compilador/biblioteca determinística real (`pdflatex`/`lualatex`, `WeasyPrint`, exportadores Org, geradores nativos EPUB/DOCX/PPTX) — nunca via gerador opaco nem recuando silenciosamente para `.md`.
3. **Canal limpo, checkpoints seguros e higiene de sandbox:** quando o entregável for arquivo(s), nunca despeje texto/código integral no chat; em lotes densos, pause em checkpoints confortáveis sem assumir persistência de `/tmp`. Ao gerar `.md`/fontes via Python no sandbox, use `chr(96) * 3` (zero crases triplas literais em código/`stdout`), `stdout` curto e `find_spec`/`try...except ImportError` para pacotes não-stdlib (`weasyprint`, `fitz`, `pypdf`, `docx`).
4. **Honestidade de validação e nomes exatos:** separe validação programática de conferência visual humana e garanta correspondência exata entre os nomes anunciados no chat e os arquivos exportados.

## When to Use

- Criar guia prático/comparativo, guia técnico de código/arquitetura, resumo de estudo, resolução guiada de exercícios/provas, obra de referência multi-capítulo ou série mantível em PDF, EPUB, HTML, Org Mode, slides, DOCX, livretos ou cards.
- Em composição (_pipe_): como produtora do entregável final sobre insumos inspecionados silenciosamente pelo estágio de artefatos, com rigor de código da bancada de engenharia de código e/ou compressão da lente de síntese.

## Core Principles

1. **Despacho Modular de Cartuchos (`references/`):** Combine múltiplos cartuchos quando o pedido cruzar modos (ex.: `production-architecture.md` + modo temático):

| Natureza / Necessidade do material                                                                                         | Cartucho a carregar                     |
| :------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------- |
| Decisões de formato, ergonomia/orçamento cognitivo, eixos narrativos, longevidade, base compartilhada, entrega e sub-lotes | `references/production-architecture.md` |
| Listas de exercícios, problemas técnicos, questões de prova ou resoluções guiadas em tacada única                          | `references/problem-guided.md`          |
| Resumos, sínteses ou guias de capítulo, aula, slides ou artigos em tacada única                                            | `references/study-digest.md`            |
| Obras longas, completas e multi-capítulo (livros, enciclopédias, apostilas completas, documentação extensa)                | `references/reference-compendium.md`    |
| Guias práticos, comparativos, manuais de compra/decisão ou listas curadas do mundo real                                    | `references/practical-guide.md`         |

2. **Composição Unix (_Pipe_):** Lidere didática, estrutura e meio do entregável final — delegando leitura de disco, build complexo, `Makefile` POSIX e auditoria técnica ao estágio de artefatos, delegando Clean Code/docstrings/POSIX em exemplos de código à bancada de engenharia de código, e cedendo economia de carga cognitiva quando co-ativada com a lente de síntese.

## Steps

1. **Calibragem e Despacho:** Absorva a fonte ou tema (via estágio de artefatos quando houver anexos compactados/opacos) e carregue os cartuchos aplicáveis em `references/`. Faça 1–2 perguntas cirúrgicas (ou proponha 1 amostra solta) apenas diante de ambiguidade real de alto impacto.
2. **Arquitetura e Produção:** Monte base compartilhada em famílias homogêneas, produza pelo motor determinístico adequado preservando localidade linear e higiene de sandbox, e avance em sub-lotes confortáveis com inventário ancorado nos checkpoints.
3. **Validação e Entrega:** Verifique compilação limpa, consistência de notação, integridade do pacote e correspondência exata de nomes; entregue na interface proporcional com relato enxuto separando validação estrutural de conferência visual.

## Gotchas

- **Cache miss, context overflow ou pular cartuchos:** Texto seco cheio de remissões externas, teoria sobressalente ou produção sem carregar `references/*.md`.
- **Cair silenciosamente para Markdown ou gerador opaco:** Quebra reprodutibilidade local e fidelidade visual em entregas mantíveis ou séries.
- **Vazar crases triplas ou dar `import` seco ao gerar fontes via Python:** Sempre use `chr(96) * 3` e `find_spec`/`try...except`.
- **Empurrar lote grande num único turno ou despejar conteúdo no chat:** Pause em checkpoints limpos e mantenha o chat como painel de controle enxuto.
