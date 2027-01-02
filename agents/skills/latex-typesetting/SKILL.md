---
name: latex-typesetting
description: "ATIVE para criar, diagramar ou compilar documentos científicos, livros técnicos, mini-livros didáticos e relatórios em LuaLaTeX (LuaHBTeX) com PDF 2.0, Inter nativo, paginação 100% até o rodapé, 10 caixas canônicas, 6 famílias vetoriais, QA determinístico de PDF e redação rigorosa; para Markdown e Mermaid, use technical-writing-standards."
---

# LaTeX Typesetting — Padrão Canônico LuaLaTeX, Paginação 100% & QA Editorial

Diretrizes para documentos científicos, relatórios técnicos, livros e mini-livros em **LuaLaTeX (`LuaHBTeX`)** mantendo fontes `.tex` limpos, compilação determinística em `build/`, preenchimento integral de página e QA vetorial rigoroso.

## 1. Motor Padrão Canônico (`LuaLaTeX`) & Isolamento (`-outdir=build`)

**LuaLaTeX é o padrão canônico oficial e único default do ecossistema.** Todo projeto novo e existente deve ser escrito nativamente para LuaLaTeX desde o preâmbulo (Clean-Break, sem fallback para `pdflatex`).

- **Invariante Clean Outdir:** redirecione auxiliares (`.aux`, `.bbl`, `.blg`, `.log`, `.out`, `.toc`, `.fls`, `.synctex.gz`) e intermediários para `build/` (ignorado no Git), preservando intacto o diretório-fonte `.tex`.
- **Pipeline Canônico:** Fontes (`main.tex`, `style/`, `chapters/`, `referencias.bib`) → `latexmk -lualatex -outdir=build` (ou `lualatex` em múltiplas passadas) → `build/` → `dist/`.
- **Exceções Externas Raras:** use `pdflatex` ou `xelatex` apenas quando uma editora ou plataforma externa rejeitar `lualatex` ou `\directlua`.

## 2. Poder Nativo do LuaLaTeX & Paginação Editorial 100%

- **PDF 2.0 & Compressão Nativa (Antes de `\documentclass`):**
    ```latex
    \directlua{
      pdf.setmajorversion(2)
      pdf.setminorversion(0)
      pdf.setcompresslevel(9)
      pdf.setobjcompresslevel(3)
    }
    ```
- **Fontes OpenType Portáveis (`fontspec`, zero `Inter Display`):** use `\usepackage{fontspec}` + `\defaultfontfeatures{Ligatures=TeX}` com **`Inter` nativo do TeX Live** (Regular/Bold/Italic/BoldItalic; nunca `Inter Display`) e `DejaVu Sans Mono` para código (`TeX Gyre Pagella` / `Latin Modern Roman` para corpo serifado). **Nunca** use `inputenc`, `fontenc`, `fix-cm`, `glyphtounicode`, `\pdfgentounicode=1` ou `[pdftex]`.
- **Microtipografia + Preenchimento 100% da Página:** carregue `\usepackage{microtype}`, `geometry` com **`heightrounded`**, **`\flushbottom`** com micro-elasticidade vertical, figuras/diagramas sempre em **`figure[htbp]`** protegidos por `flafter` e `placeins` (`\FloatBarrier`), tabelas longas em `xltabular` e **`\usepackage{lua-widow-control}`** ao final do preâmbulo (instalado de verdade no TeX Live, sem contornos).
- **Determinismo e Segurança:** fixe a data de capa por metadado + `SOURCE_DATE_EPOCH`; use `listings` (nunca `minted`/`-shell-escape`) e `\directlua` para diagnósticos reais (como medição exata de escala de diagramas no `.log`).

## 3. Sincronização de Código com Listagens (`listings`)

Para trechos de implementação apresentados em documentos técnicos:

1. Mantenha o código-fonte compilável e testável em seu diretório original (ex.: `src/algoritmo.cpp`) ou em blocos `codewalk` auditáveis.
2. Inclua dinamicamente via `\lstinputlisting[language=C++]{../src/algoritmo.cpp}` quando vinculado a código de repositório.
3. Valide no `pre-commit` ou CI que listagens embarcadas não divergem da fonte original e que `literate` preserva operadores copiáveis (`-`, `=`).

## 4. Módulos de Referência

| Subdomínio                           | Conteúdo Coberto                                                                                    | Referência                                                                     |
| :----------------------------------- | :-------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------- |
| **Paginação 100% & Catálogo Visual** | `\flushbottom`, floats, `lua-widow-control`, 10 caixas, 6 famílias vetoriais (zero print), HTML/CSS | [`references/editorial-layout.md`](references/editorial-layout.md)             |
| **QA Determinístico & Selo Ouro**    | Gates `.log`, `%PDF-2.0`, UPM de `Inter` no `PyMuPDF`, branco `<= 28%`, 240 DPI e loop recursivo    | [`references/pdf-qa-and-seal.md`](references/pdf-qa-and-seal.md)               |
| **Makefile & `.gitignore`**          | Receita POSIX silenciosa (`bmake`/`gmake`) com `-lualatex` e `-outdir=build`                        | [`references/makefile-and-gitignore.md`](references/makefile-and-gitignore.md) |
| **Redação Acadêmica No-Fluff**       | Teste do leitor não-nativo, voz impessoal, precisão terminológica e Math-First                      | [`references/academic-writing.md`](references/academic-writing.md)             |

## 5. Fontes Oficiais & Referências Seminais

- **LuaTeX Reference & LaTeX Project:** <https://www.luatex.org/> | <https://www.latex-project.org/> | <https://www.ctan.org/>
- **Leslie Lamport:** _LaTeX: A Document Preparation System_ (Addison-Wesley).
- **Donald E. Knuth:** _The TeXbook_ — <https://www-cs-faculty.stanford.edu/~knuth/abcde.html>
