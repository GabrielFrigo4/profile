# Módulo — Clean Code Integral, Taxonomia de Comentários, Pseudocódigo e POSIX

Especialização modular da `code-craft` com o padrão completo de legibilidade, taxonomia tripartite de comentários, pseudocódigo didático limpo, docstrings por linguagem, precedência de repositórios e portabilidade POSIX moderna (`sh`, CLI, `Makefile` e C).

## 1. Clean Code Integral e Taxonomia Tripartite de Comentários

Todo código produzido ou revisado deve ser compreensível em uma leitura rápida:

- **Nomes descritivos, zero abreviações crípticas:** use identificadores que revelem intenção real (`target_directory`, `line_count`, `compressed_data`) em vez de siglas opacas (`dir`, `cnt`, `buf`, `fh`, `tmp1`).
- **Funções coesas e tratamento explícito de erro:** prefira retornos antecipados, evite aninhamento profundo e nunca silencie erros de I/O, argumentos ou syscalls.
- **Taxonomia tripartite de comentários (alinhada a projetos canônicos):**
    1. _Sistema (permitido):_ shebangs (`#!/bin/sh`, `#!/usr/libexec/flua`), pragmas, cabeçalhos de linter e diretivas de runtime (`;;; -*- lexical-binding: t; -*-`, `;;;###autoload`).
    2. _Estrutural (permitido quando a baseline adotar):_ separadores de seção padronizados (ex.: réguas de 64 `-` ou `### ===` em `Makefile` e `.gitignore`).
    3. _Explicativo/narrativo (proibido):_ comentários `#`, `//`, `--` ou `/* ... */` narrando linha a linha o que o código já expressa — proibidos em código-fonte, configs e blocos de código dentro de Markdown/LaTeX.
- **Docstrings idiomáticas de contrato:** em linguagens que integram docstrings ao runtime (**Python** `__doc__`, **Emacs Lisp** `C-h f`/`checkdoc`, família **Lisp**), escreva docstrings concisas em módulos, classes e APIs públicas (omitindo burocracia em helpers triviais).

## 2. Pseudocódigo Didático Limpo (Documentos, Livros e Apêndices)

Ao produzir ou revisar listagens conceituais em livros técnicos e artigos (em _pipe_ com `material-studio`):

- Mova toda motivação, invariante ou explicação para o parágrafo introdutório antes do bloco, mantendo o bloco de pseudocódigo **100% livre de comentários internos**.
- Desacople o pseudocódigo de imports, SDKs, caminhos de disco ou classes voláteis de frameworks, usando identificadores de domínio legíveis.

## 3. Precedência de Baseline e Portabilidade POSIX Moderna

- **Precedência:** convenções explícitas em `AGENTS.md`, `.editorconfig`, `.gitattributes`, linters e hooks sempre prevalecem no repositório existente.
- **Shell (`sh`) e CLI portáveis:** compatíveis simultaneamente com `dash`, FreeBSD `sh` e NetBSD `sh`. Evite `[[ ]]`, arrays, `source`, `echo -e`, `<(...)`, `grep -P`, `sed -i` sem sufixo portável e `find -printf`. Prefira `#!/bin/sh`, `set -eu`, `printf`, `command -v`, `$(...)` e aspas consistentes.
- **Exceção limpa (`Portável ↔ Nativo de SO`):** saia do POSIX deliberadamente apenas para recursos nativos (`flua`, jails, `kqueue`, Emacs Lisp, `io_uring`, Win32/PowerShell) ou exigência explícita da baseline.

## 4. Gotchas Específicos

- **Deixar comentários inline escaparem em apêndices LaTeX/Markdown:** trate listagens documentais com o mesmo rigor de Clean Code do código de produção.
- **Usar escapes octais (`\033`) em scripts ou Makefiles:** prefira `$$'\e'` ou `\x1b` em `printf`.
