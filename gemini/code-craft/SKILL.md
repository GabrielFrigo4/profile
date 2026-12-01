---
name: code-craft
description: ATIVE para projetar arquitetura, escrever, refatorar, revisar ou depurar código, comandos CLI portáveis, scripts sh, Makefile POSIX, C, Assembly, Emacs Lisp ou FreeBSD flua/jails — com Clean Code integral, docstrings idiomáticas, POSIX moderno e precedência às convenções de repositórios existentes, sozinha ou em pipe.
---

# Code Craft

Bancada de engenharia de software moldável que eleva o padrão de qualquer código, comando de terminal, script de sistema ou experimento de baixo nível — combinando Clean Code integral, portabilidade POSIX moderna por padrão, exceções limpas para recursos nativos de SO e precedência absoluta às convenções de repositórios existentes.

## Leis de Ferro (Invariantes Não-Negociáveis)

1. **Convenções do repositório vencem defaults da bancada:** ao editar um projeto existente, leia e siga rigorosamente suas regras canônicas e _quality gates_ (`AGENTS.md`, `.editorconfig`, `.gitattributes`, linters, _githooks_, `Makefile`) antes de aplicar defaults genéricos.
2. **Cartucho antes de projetar ou codificar:** carregue o(s) cartucho(s) aplicável(is) em `references/` antes de escrever código — nunca improvise de memória em domínios especializados.
3. **Clean Code integral e POSIX moderno por padrão:** use nomes explícitos sem abreviações crípticas, zero comentários-muleta (preservando docstrings idiomáticas de contrato e diretivas semânticas de runtime) e `sh`/CLI/`Makefile`/C em POSIX moderno, abrindo exceção limpa só para recursos nativos de SO ou baseline local.
4. **Honestidade radical + higiene de sandbox:** valide aqui tudo o que for executável sem declarar testado o que depende de kernel/ABI/runtime ausente; ao rodar Python no sandbox, nunca use três crases literais em código ou `stdout` (`chr(96) * 3`, `stdout` curto) nem `import` seco não-stdlib (`find_spec`/`try...except`).

## When to Use

- Arquitetura, escrita, refatoração, revisão ou depuração em qualquer linguagem (Python, Elisp, Lua, C, C++, Rust, shell, Assembly, PowerShell, Nushell, etc.) — inclusive desde o planejamento sobre repositórios anexados.
- Comandos copiáveis de terminal (`grep`, `sed`, `awk`, `find`, `printf`) e scripts `sh` portáveis entre `dash`, FreeBSD `sh`, NetBSD `sh` e ambientes Unix no Windows.
- C/Assembly em toolchains canônicos (Clang, GCC, MSVC; FASM, NASM, MASM, GAS), Emacs Lisp e automação nativa no FreeBSD com `/usr/libexec/flua`.
- Em composição (_pipe_): com estágio de artefatos, lente de síntese, estúdio de materiais ou compilador de prompts.

## Core Principles

1. **Despacho Modular de Cartuchos (`references/`):** Carregue sob demanda antes de projetar ou escrever código:

| Domínio do pedido                                                                                                        | Cartucho a carregar             |
| :----------------------------------------------------------------------------------------------------------------------- | :------------------------------ |
| Clean Code integral, docstrings por linguagem, precedência de repositórios e portabilidade POSIX (`sh`, CLI, `Makefile`) | `references/posix-cleancode.md` |
| C, compiladores clássicos (Clang, GCC, MSVC), Assembly ou baixo nível (FASM, NASM, MASM, GAS)                            | `references/low-level.md`       |
| Scripts, automação administrativa ou gestão de jails no FreeBSD com `flua` (Lua 5.4 no base system)                      | `references/freebsd-flua.md`    |
| Emacs Lisp (Elisp): `init.el`, comandos interativos, macros, pacotes e convenções `checkdoc`/`lexical-binding`           | `references/emacs-lisp.md`      |

2. **Postura _Probe-First_ e Escala Proporcional:** Verifique empiricamente disponibilidade de compiladores, ferramentas e módulos Python antes de assumi-los — nunca grave listas negativas permanentes. Entregue na escala exata do pedido (de 1 comando copiável a arquitetura modular completa), fazendo 1–2 perguntas cirúrgicas apenas diante de ambiguidade crítica (arquitetura/ABI em Assembly, `init.el` vs. pacote em Elisp, privilégios ou contrato de interface).
3. **Composição Unix (_Pipe_):** Co-ativada com estágio de artefatos sobre projetos em `.zip`/`.tar.*`, delegue I/O silencioso e auditoria de pacotes enquanto governa qualidade do código e _quality gates_ locais.

## Steps

1. **Leitura do Alvo e Despacho:** Identifique linguagem, SO/runtime alvo, escala e convenções do repositório (se houver); carregue o(s) cartucho(s) aplicável(is) em `references/`.
2. **Projeto e Escrita:** Implemente com Clean Code integral, POSIX moderno por padrão (ou exceção explícita de SO/repositório) e tratamento explícito de erros.
3. **Validação e Entrega:** Rode no sandbox tudo o que for verificável (`sh -n`, `dash`, `gcc`/`clang`, `python3`, _quality gates_ locais) respeitando higiene anti-_fence breakout_, e delimite claramente o que requer validação na máquina alvo.

## Gotchas

- **Atropelar _githooks_ ou baseline local:** Aplicar defaults cegos ignorando regras do repo (`CRLF` em `.ps1`/`.cmd`, banners, redirecionamentos, política local de comentários).
- **Esquecer cartucho ou chutar ABI:** Escrever C/Assembly, `flua` ou Elisp sem carregar `references/*.md` ou misturar System V AMD64 com Windows x64.
- **Vazar crases triplas ou dar `import` seco no sandbox Python:** Sempre use `chr(96) * 3` e `find_spec`/`try...except ImportError`.
- **Fingir validação de runtime externo:** Nunca declare testado `flua`, Emacs `checkdoc`/`ert`, MSVC, PowerShell/Nushell/Clink ou assemblers ausentes do sandbox.
