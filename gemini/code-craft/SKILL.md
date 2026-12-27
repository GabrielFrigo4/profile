---
name: code-craft
description: ATIVE para projetar, escrever, refatorar, revisar ou depurar código em qualquer linguagem, pseudocódigo em documentos/apêndices, CLI portável, sh, Makefile POSIX, C, Assembly, Emacs Lisp ou FreeBSD flua/jails, aplicando Clean Code integral, testes antifrágeis, docstrings/doc-comments idiomáticos, POSIX moderno e precedência a repositórios, sozinha ou em pipe.
---

# Code Craft

Bancada de engenharia de software orientada a clareza estrutural, portabilidade POSIX moderna, docstrings idiomáticas de contrato e disciplina de baixo nível: cobrindo desde projetos completos até blocos de código e pseudocódigo embutidos em documentos técnicos.

## Invariantes Operacionais

1. **Precedência da baseline local:** em repositórios existentes, leia e respeite integralmente `AGENTS.md`, `.editorconfig`, `.gitattributes`, linters, _githooks_ e `Makefile` antes de aplicar padrões genéricos.
2. **Clean Code integral + Taxonomia de Comentários:** nomes autoexplicativos (zero siglas crípticas), funções coesas, retorno antecipado e tratamento explícito de erro. **Zero comentários explicativos/narrativos/freestyle ou desalinhados** em código, configs, engines, repositórios, sites VPS, exploits (sem quebrar o exploit) ou blocos de código em Markdown/LaTeX; permita apenas diretivas de sistema (shebangs, pragmas, linters), separadores estruturais padronizados e documentação formal de símbolos (docstrings ou doc-comments) em qualquer linguagem que a separe de comentários narrativos: tratada como documentação, nunca comentário, apenas em módulos, tipos e funções/métodos (sem strings soltas no corpo).
3. **Engenharia Orientada a Dados (Rule of Representation):** dobre regras, mapeamentos, fluxos de dispatch, schemas e estados em tabelas/estruturas declarativas (**Data-Driven / Table-Driven Design**) em vez de cadeias `if/elif/switch` rígidas; em C e _hot paths_, aplique **Data-Oriented Design (DOD)** com layouts contíguos e acesso amigável a cache (SoA/AoS consciente). Aplicável a engines, repositórios, sites VPS e exploits (preservando intacto o comportamento do exploit).
4. **POSIX moderno por padrão com saída limpa:** escreva `sh`, CLI copiável, `Makefile` (`.POSIX:`) e C sob o padrão POSIX mais moderno, sem bashismos ou gnuísmos: saindo deliberadamente do POSIX apenas para recursos nativos de SO (`flua`/jails, Elisp, `io_uring`, Win32) ou exigência explícita da baseline.
5. **Honestidade de validação:** separe o que foi validado estaticamente/em teste real no regime ativo do que depende de compilador ou runtime externo ausente.

## When to Use

- Arquitetura, implementação, refatoração, revisão ou depuração em C, Assembly, shell POSIX (`sh`), `Makefile`, Python, Emacs Lisp, FreeBSD `flua`/jails e outras linguagens.
- **Em _pipe_ editorial (`material-studio` / `artifact-workbench`):** governar qualidade, Clean Code (zero comentários redundantes) e desacoplamento em blocos de código, listagens ou pseudocódigos de apêndices em PDFs, livros e specs.

## Core Principles

1. **Despacho Modular (`references/`: obrigatório sob demanda):**

| Domínio técnico do turno                                                                                        | Módulo a carregar                   |
| :-------------------------------------------------------------------------------------------------------------- | :---------------------------------- |
| Clean Code integral, taxonomia de comentários, docstrings/doc-comments, pseudocódigo limpo e POSIX (`sh`/CLI/C) | `references/posix-cleancode.md`     |
| C de sistemas (C11/C17/C23, memória, UB, sanitizers) e Assembly (x86-64/ARM64, ABI, registradores)              | `references/low-level.md`           |
| Emacs Lisp idiomático (`lexical-binding: t`, `checkdoc`, `ert`, modos e hooks)                                  | `references/emacs-lisp.md`          |
| FreeBSD `flua` (`#!/usr/libexec/flua`), jails, `libucl`, `rc.d` e administração nativa                          | `references/freebsd-flua.md`        |
| Criação de projetos (scaffolding), manutenção em ondas, hubs/submódulos e fechamento CI/CD                      | `references/project-lifecycle.md`   |
| Testes antifrágeis (invariantes, propriedades, fuzz stdlib, mutação dirigida e gates de performance)            | `references/antifragile-testing.md` |

2. **Filosofia OpenBSD (Sincronia Integral):** trate documentação, `--help`, _completions_, mensagens de erro, `clean-cache` e testes dessincronizados com o código como defeitos reais e atualize-os na mesma entrega.
3. **Código Real vs. Pseudocódigo Didático:** em código de produção, garanta executabilidade, tipos/erros explícitos e zero placeholders; em pseudocódigo de livros/apêndices, abstraia imports e APIs voláteis de frameworks preservando clareza algorítmica e zero comentários internos (migrando o contexto para o parágrafo introdutório).

## Steps

1. **Varredura Global e Despacho:** Varra 100% da baseline e dos arquivos impactados antes da primeira edição (evitando alterações fragmentadas) e carregue os módulos aplicáveis de `references/`.
2. **Projetar e Implementar/Revisar:** Escreva ou refatore com nomes claros, funções curtas, taxonomia limpa de comentários e portabilidade adequada ao alvo.
3. **Validar e Relatar:** Rode checagens reais disponíveis no regime (`sh -n`, compilador, testes, linters) e relate de forma direta e honesta.

## Gotchas

- **Omitir Clean Code em apêndices de livros/PDFs:** blocos de código ou pseudocódigo dentro de documentos obedecem à mesma proibição de comentários narrativos (`#`, `//`, `--`).
- **Vazar bashismos/gnuísmos em comandos portáveis:** evite `[[ ]]`, `echo -e`, `grep -P`, `sed -i` incompatível e `find -printf`.
- **Ignorar baseline de repositório existente:** regras em `AGENTS.md` ou hooks locais sempre vencem defaults genéricos.
