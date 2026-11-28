---
name: latex-typesetting
description: >-
    Editoração científica com LuaLaTeX (LuaHBTeX) como padrão ouro e único default,
    PDF 2.0 nativo, fontspec/microtype, isolamento de artefatos em build/, Makefiles
    POSIX silenciosos, sincronização dinâmica de listagens e redação acadêmica rigorosa.
---

# 📄 LaTeX Typesetting — Padrão Ouro LuaLaTeX & Redação Rigorosa

Diretrizes para documentos científicos, relatórios técnicos e monografias em **LuaLaTeX (`LuaHBTeX`)** mantendo diretórios `.tex` limpos, compilação determinística e tipografia moderna.

---

## 🎯 1. Motor Padrão Ouro (`LuaLaTeX`) & Isolamento (`-outdir=build`)

**LuaLaTeX é o padrão ouro oficial e único default do ecossistema.** Todo projeto novo e existente deve ser escrito nativamente para LuaLaTeX desde o preâmbulo (Clean-Break, sem retrocompatibilidade ou fallback para `pdflatex`).

- **Invariante Clean Outdir:** Compiladores TeX (`lualatex`, `bibtex`, `biber`) geram dezenas de auxiliares (`.aux`, `.bbl`, `.blg`, `.log`, `.out`, `.toc`, `.fls`, `.synctex.gz`). Toda compilação deve redirecionar saídas intermediárias e PDFs para `build/` (ignorado no Git), preservando intacto o diretório-fonte `.tex`.
- **Pipeline Canônico:** Fontes (`main.tex`, `referencias.bib`, `figuras/`) $\rightarrow$ `latexmk -lualatex -outdir=build` (ou fallback `lualatex`/`bibtex`) $\rightarrow$ `build/main.pdf`.
- **Exceções Externas Raras:** Motores legados (`pdflatex` ou `xelatex`) só devem ser usados quando uma plataforma, editora ou repositório de terceiros explicitamente rejeitar `lualatex` ou `\directlua`. Mesmo nesses casos raros, prefira preâmbulos limpos sem dependências desnecessárias e sinalize a exceção.

---

## ⚡ 2. Poder Nativo do LuaLaTeX (Sem Over-Engineering)

Aproveite as capacidades intrínsecas do motor LuaHBTeX onde geram ganho real de qualidade e manutenção:

- **PDF 2.0 & Compressão Nativa (Antes de `\documentclass`):**
    ```latex
    \directlua{
      pdf.setmajorversion(2)
      pdf.setminorversion(0)
      pdf.setcompresslevel(9)
      pdf.setobjcompresslevel(3)
    }
    ```
- **Tipografia OpenType & Unicode Nativo (`fontspec`):** Use `\usepackage{fontspec}` + `\defaultfontfeatures{Ligatures=TeX}` com fontes OpenType (`TeX Gyre Heros`, `Fira Sans`, `Roboto`, `DejaVu Sans Mono`, `Latin Modern Roman`). **Nunca** use `\usepackage[utf8]{inputenc}`, `\usepackage[T1]{fontenc}`, `fix-cm`, `glyphtounicode`, `\pdfgentounicode=1`, `[pdftex]` em `graphicx` ou `\DeclareUnicodeCharacter`.
- **Microtipografia Completa (`microtype`):** Carregue `\usepackage{microtype}` — em LuaLaTeX, tanto protrusão de margem quanto expansão de glifos operam nativamente sobre fontes OpenType.
- **Controle de Viúvas e Órfãs (`lua-widow-control`):** Em livros e monografias longas (`book.tex`, handbooks), inclua `\usepackage{lua-widow-control}` para eliminar linhas viúvas/órfãs automaticamente via Lua sem alterar a mancha gráfica.
- **Grafos em Lua & Memória Dinâmica:** Use `\usetikzlibrary{graphdrawing}` para posicionamento algorítmico automático em TikZ e aproveite a alocação dinâmica de memória do LuaTeX sem estouros em livros densos.
- **Lua Pragmática (`\directlua` / `luacode`):** Use Lua embutida para utilidades tipográficas reais e cálculos determinísticos dentro do documento; não duplique em Lua pipelines externos que já possuem geradores próprios (como scripts Python de benchmarks).

---

## 🔄 3. Sincronização de Código com Listagens (`Listings` / `Minted`)

Para trechos de implementação apresentados em documentos científicos:

1. Mantenha o código-fonte compilável e testável em seu diretório original (ex.: `src/algoritmo.cpp`).
2. Inclua dinamicamente via `\lstinputlisting[language=C++]{../src/algoritmo.cpp}` ou script acionado antes da compilação no `Makefile`.
3. Valide no `pre-commit` ou CI que listagens e artefatos embarcados não divergem da fonte original.

---

## 📚 4. Módulos de Referência

| Subdomínio                     | Conteúdo Coberto                                                               | Referência                                                                     |
| :----------------------------- | :----------------------------------------------------------------------------- | :----------------------------------------------------------------------------- |
| **Makefile & `.gitignore`**    | Receita POSIX silenciosa (`bmake`/`gmake`) com `-lualatex` e `-outdir=build`   | [`references/makefile-and-gitignore.md`](references/makefile-and-gitignore.md) |
| **Redação Acadêmica No-Fluff** | Teste do leitor não-nativo, voz impessoal, precisão terminológica e Math-First | [`references/academic-writing.md`](references/academic-writing.md)             |

---

## 🔗 5. Fontes Oficiais & Referências Seminais

- **LuaTeX Reference & LaTeX Project:** <https://www.luatex.org/> | <https://www.latex-project.org/> | <https://www.ctan.org/>
- **Leslie Lamport:** _LaTeX: A Document Preparation System_ (Addison-Wesley).
- **Donald E. Knuth:** _The TeXbook_ — <https://www-cs-faculty.stanford.edu/~knuth/abcde.html>
