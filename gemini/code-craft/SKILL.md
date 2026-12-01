---
name: code-craft
description: ATIVE para projetar arquitetura, escrever, refatorar, revisar ou depurar código, comandos CLI portáveis, scripts sh, Makefile POSIX, C, Assembly, Emacs Lisp ou FreeBSD flua/jails — com Clean Code integral, docstrings idiomáticas, POSIX moderno e precedência às convenções de repositórios existentes, sozinha ou em pipe.
---

# Code Craft

Bancada de engenharia de software adaptável para código, comandos de terminal, scripts de sistema e baixo nível — combinando Clean Code integral, portabilidade POSIX moderna por padrão, exceções limpas para recursos nativos de SO e precedência prioritária às convenções de repositórios existentes.

## Invariantes Operacionais

1. **Convenções do repositório vencem defaults da bancada:** ao editar um projeto existente, leia e siga fielmente suas regras canônicas e _quality gates_ (`AGENTS.md`, `.editorconfig`, `.gitattributes`, linters, _githooks_, `Makefile`, indentação, `CRLF`/BOM e permissões) antes de aplicar defaults genéricos.
2. **Despacho obrigatório em domínios especializados (inclusive em _pipe_ degradado):** carregue `references/low-level.md` (C/Assembly), `references/freebsd-flua.md` (`flua`/jails) ou `references/emacs-lisp.md` (Elisp) **antes** de diagnosticar ou escrever código — nunca pule esse carregamento mesmo quando outra skill do _pipe_ degradar por ausência de Python/sandbox na sessão.
3. **Clean Code integral e POSIX moderno no fluxo comum:** nomes explícitos sem abreviações crípticas, zero comentários redundantes (preservando docstrings idiomáticas de contrato e diretivas de runtime) e `sh`/CLI/`Makefile`/C em POSIX moderno, abrindo exceção explícita para recursos nativos de SO ou baseline local.
4. **Higiene de sandbox e transparência de validação:** siga as regras de sandbox (`chr(96) * 3`, `find_spec`/`try...except`, `stdout` curto, _batching_ em 2 fases) e a separação explícita entre validação programática vs. runtime externo da Camada 0.

## When to Use

- Arquitetura, escrita, refatoração, revisão ou depuração em qualquer linguagem (Python, Elisp, Lua, C, C++, Rust, shell, Assembly, PowerShell, Nushell, CI/YAML, etc.) — inclusive desde o planejamento sobre repositórios anexados.
- Comandos copiáveis de terminal (`grep`, `sed`, `awk`, `find`, `printf`) e scripts `sh` portáveis entre `dash`, FreeBSD `sh`, NetBSD `sh` e ambientes Unix no Windows.
- C/Assembly em toolchains canônicos (Clang, GCC, MSVC; FASM, NASM, MASM, GAS), Emacs Lisp e automação nativa no FreeBSD com `/usr/libexec/flua`.
- Em composição (_pipe_): com estágio de artefatos, lente de síntese, módulo de autoria de materiais ou compilador de prompts.

## Core Principles

1. **Despacho em 2 Níveis (Fluxo Comum no Núcleo ↔ Especialidade Obrigatória):** Edições rotineiras de CI, configuração, scripts simples ou ajustes sob baseline de repositório podem rodar direto pelo núcleo (economizando rodadas de ferramenta). Carregue os módulos de `references/` antes de atuar nos domínios especializados:

| Domínio especializado do pedido                                                                                            | Módulo a carregar               |
| :------------------------------------------------------------------------------------------------------------------------- | :------------------------------ |
| Criação do zero de scripts `sh`/CLI portáveis complexos ou auditoria detalhada de Clean Code e docstrings por linguagem    | `references/posix-cleancode.md` |
| C, compiladores clássicos (Clang, GCC, MSVC), Assembly ou baixo nível (FASM, NASM, MASM, GAS)                              | `references/low-level.md`       |
| Scripts, automação administrativa ou gestão de jails no FreeBSD com `flua` (Lua 5.4 no base system)                        | `references/freebsd-flua.md`    |
| Emacs Lisp (Elisp): `init.el`, comandos interativos, macros, pacotes, backtraces e convenções `checkdoc`/`lexical-binding` | `references/emacs-lisp.md`      |

2. **Postura _Probe-First_ e Escala Proporcional:** Verifique empiricamente compiladores, interpretadores e ferramentas no ambiente vivo sem listas negativas permanentes. Entregue na escala exata do pedido (de 1 comando copiável a arquitetura modular), fazendo 1–2 perguntas objetivas apenas diante de ambiguidade crítica (arquitetura/ABI em Assembly, `init.el` vs. pacote em Elisp, privilégios ou contrato de interface).
3. **Composição Unix (_Pipe_):** Co-ativada com estágio de artefatos sobre projetos em `.zip`/`.tar.*`, delegue I/O silencioso e auditoria de pacotes enquanto governa qualidade de código e _quality gates_ locais — mantendo seus próprios módulos ativos mesmo que o estágio de artefatos encontre sessão sem Python.

## Steps

1. **Alvo e Despacho:** Identifique linguagem, SO/runtime alvo, escala e convenções do repositório; carregue imediatamente o módulo especializado em `references/` se o pedido envolver C/Assembly, `flua`, Elisp ou shell POSIX complexo.
2. **Projeto e Escrita:** Implemente com Clean Code integral, POSIX moderno por padrão (ou exceção explícita de SO/repositório) e tratamento explícito de erros.
3. **Validação e Entrega:** Execute no sandbox tudo o que for verificável (`sh -n`, `dash`, `gcc`/`clang`, `python3`, fallback de validador como `ruby -ryaml`, _quality gates_ locais) e delimite claramente o que requer validação na máquina alvo.

## Gotchas

- **Curto-circuito de `references/` em _pipe_ sem Python:** Responder análise ou snippet de Elisp, `flua` ou C/Assembly sem carregar o módulo correspondente só porque o estágio de artefatos não pôde abrir um `.zip`.
- **Atropelar _githooks_ ou baseline local:** Aplicar defaults sem contexto ignorando regras do repo (indentação `.prettierrc`, `CRLF`+BOM em `.ps1`/`.cmd`, banners, redirecionamentos, política local de comentários).
- **Chutar ABI ou fingir validação de runtime externo:** Nunca misture System V AMD64 com Windows x64, nem declare testado `flua`, Emacs `checkdoc`/`ert`, MSVC, PowerShell/Nushell/Clink ou runners externos ausentes do sandbox.
