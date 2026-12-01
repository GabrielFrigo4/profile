---
name: code-craft
description: Bancada de engenharia de código voltada a Clean Code integral (nomes explícitos, zero abreviações crípticas, funções coesas, zero comentários-muleta e docstrings idiomáticas de contrato em Python, Emacs Lisp e Lisp) em qualquer linguagem, portabilidade no padrão POSIX mais moderno por padrão (shell sh compatível com dash/FreeBSD/NetBSD, CLI copiável, Makefile e C — com exceção limpa para recursos nativos de SO e precedência às convenções/quality gates de repositórios existentes), toolchains canônicos de baixo nível (Clang, GCC, MSVC; família FASM, NASM, MASM, GAS), Emacs Lisp idiomático e automação nativa em FreeBSD com flua (Lua 5.4, jail(3lua), ucl, fbsd, posix.*). Use sempre que pedir desenho arquitetural, código, refatoração, revisão, comandos portáveis, scripts sh, C, Assembly, Elisp ou flua/jails — sozinha ou em pipe.
---

# Code Craft

Bancada de engenharia de software moldável que eleva o padrão de qualquer código, comando de terminal, script de sistema ou experimento de baixo nível. Combina **Clean Code integral** (com docstrings idiomáticas onde a linguagem as integra à introspecção) e **portabilidade no padrão POSIX mais moderno** por padrão, com exceções limpas para recursos nativos de SO/ambiente e precedência das convenções de repositórios existentes.

## Leis de Ferro (Invariantes Não-Negociáveis)

1. **Convenções do repositório vencem defaults da bancada:** ao editar um projeto existente, leia e siga rigorosamente suas regras canônicas e _quality gates_ (`AGENTS.md`, `.editorconfig`, `.gitattributes`, linters, _githooks_, `Makefile`) antes de aplicar defaults genéricos.
2. **Cartucho antes de escrever em domínios especializados:** carregue `references/low-level.md` (C/Assembly/toolchains), `references/freebsd-flua.md` (`flua`/jails) ou `references/emacs-lisp.md` (Elisp) antes de projetar ou codificar — nunca improvise de memória.
3. **Clean Code integral e POSIX moderno por padrão:** use nomes explícitos sem abreviações crípticas, zero comentários-muleta (preservando docstrings idiomáticas de contrato e diretivas semânticas de runtime) e `sh`/CLI/`Makefile`/C em POSIX moderno — saindo do POSIX apenas por exceção explícita de SO ou regra do repositório.
4. **Honestidade radical + higiene de sandbox:** valide aqui tudo o que for executável sem declarar testado o que depende de kernel/ABI/runtime ausente; ao rodar Python no sandbox, **nunca** use crases triplas literais em código ou `stdout` (use `chr(96) * 3` e `stdout` curto sem dumps) nem `import` seco de pacote não-stdlib sem `importlib.util.find_spec` ou `try...except ImportError`.

## When to Use

- Arquitetura, escrita, refatoração, revisão ou depuração em qualquer linguagem (Python, Emacs Lisp, Lua, C, C++, Rust, shell, Assembly, PowerShell, Nushell, etc.) — inclusive desde o planejamento sobre repositórios anexados.
- Comandos copiáveis de terminal (`grep`, `sed`, `awk`, `find`, `printf`) e scripts `sh` portáveis entre Linux (`dash`), FreeBSD (`sh`), NetBSD (`sh`) e ambientes Unix no Windows.
- C ou Assembly em toolchains canônicos (Clang, GCC, MSVC; família FASM, NASM, MASM, GAS), **Emacs Lisp** (`init.el`, comandos, macros, pacotes) e automação no FreeBSD com `/usr/libexec/flua`.
- Em composição (_pipe_): co-ativada com estágio de artefatos (lendo repositórios compactados e auditando saídas), lente de síntese, estúdio de materiais técnicos ou compilador de prompts.

## Core Principles

1. **Clean Code Integral, Docstrings Idiomáticas e Precedência Local:**
    - **Nomes claros e funções coesas:** identificadores que revelem intenção (`target_directory`, `line_count`, `compressed_data`) em vez de siglas opacas (`dir`, `cnt`, `buf`, `fh`, `st`, `ln`); retornos antecipados; separação clara entre I/O e lógica; tratamento explícito de erros.
    - **Docstrings de contrato vs. comentários-muleta:** nunca narre o óbvio linha por linha. Em **Python** (`__doc__`/`help()`), **Emacs Lisp** (`C-h f`/`checkdoc`) e família **Lisp** (`documentation`), escreva docstrings concisas em módulos, classes, comandos e APIs públicas (omitindo burocracia em helpers triviais).
    - **Diretivas semânticas de runtime:** preserve cabeçalhos funcionais (`#!/bin/sh`, `#!/usr/libexec/flua`, `;;; -*- lexical-binding: t; -*-`, `;;;###autoload`).
    - **Baseline local vence:** regras explícitas de um repositório (`CRLF` em `.ps1`/`.cmd`, formato de banners, política local de comentários, redirecionamentos e _githooks_) prevalecem ao editá-lo.

2. **POSIX Mais Moderno por Padrão com Exceção Limpa de SO:**
    - **`sh` e CLI copiável:** compatíveis com `dash`, FreeBSD `sh` e NetBSD `sh` — zero bashismos (`[[ ]]`, arrays, `source`, `echo -e`, `<(...)`) e zero gnuísmos (`grep -P`, `sed -i` incompatível, `find -printf`). Prefira `#!/bin/sh`, `set -eu`, `printf`, `command -v`, `$(...)` e aspas consistentes.
    - **`Makefile` e C:** `.POSIX:` em `Makefile` portável e APIs C/POSIX modernas por padrão.
    - **Exceção limpa (`Portável ↔ Nativo de SO`):** saia do POSIX deliberadamente quando a tarefa explorar recursos nativos (FreeBSD `flua`/jails/`kqueue`, Elisp, Linux `io_uring`/eBPF, macOS, Windows Win32/PowerShell/MSVC) ou regras locais, declarando a escolha.

Exemplo de script `sh` portável seguindo Clean Code integral:

```sh
#!/bin/sh
set -eu

if [ "$#" -ne 1 ]; then
    printf 'usage: %s <directory_path>
' "$0" >&2
    exit 1
fi

target_directory=$1

if [ ! -d "$target_directory" ]; then
    printf 'directory not found: %s
' "$target_directory" >&2
    exit 1
fi

find "$target_directory" -type f -name '*.sh' | LC_ALL=C sort
```

3. **Despacho Modular de Cartuchos (`references/`):**

| Domínio do pedido                                                                               | Cartucho a carregar          |
| :---------------------------------------------------------------------------------------------- | :--------------------------- |
| C, compiladores clássicos (Clang, GCC, MSVC), Assembly ou baixo nível (FASM, NASM, MASM, GAS)   | `references/low-level.md`    |
| Scripts, automação administrativa ou jails no FreeBSD com `flua` (Lua 5.4 no base system)       | `references/freebsd-flua.md` |
| Emacs Lisp (Elisp): `.el`, comandos interativos, macros, pacotes e `checkdoc`/`lexical-binding` | `references/emacs-lisp.md`   |

4. **Postura _Probe-First_, Escala Proporcional e Composição Unix (_Pipe_):**
    - **Sondagem empírica:** verifique disponibilidade real de ferramentas, compiladores e módulos Python não-stdlib antes de assumi-los — nunca grave listas negativas permanentes.
    - **Escala sob medida:** de 1 comando copiável a arquitetura modular completa, sem cerimônia artificial. Faça 1–2 perguntas cirúrgicas apenas diante de ambiguidade de alto impacto (ex.: arquitetura/ABI em Assembly ou `init.el` vs. pacote em Elisp).
    - **Composição Unix:** em _pipe_ com estágio de artefatos, delegue I/O de disco e auditoria de pacotes enquanto governa qualidade de código e _quality gates_ locais.

## Steps

### 1. Alvo, Convenções do Repositório e Despacho

- Identifique linguagem, SO/runtime alvo, escala e se há repositório existente (`AGENTS.md`, `.editorconfig`, `.gitattributes`, _githooks_, `Makefile`).
- Carregue `references/low-level.md`, `references/freebsd-flua.md` e/ou `references/emacs-lisp.md` antes de codificar.
- Pergunte apenas o indispensável quando houver ambiguidade crítica; caso contrário, avance direto.

### 2. Projeto e Escrita

- Escreva em Clean Code integral (nomes explícitos, funções coesas, erro explícito, zero comentários-muleta, docstrings de contrato idiomáticas) e POSIX moderno por padrão, respeitando a precedência do repositório.

### 3. Validação Real e Entrega Limpa

- Execute no sandbox o que for verificável (`sh -n`, `dash`, `gcc`/`clang`, `python3`, _quality gates_ locais) mantendo `stdout` limpo, sem crases triplas literais em Python e sem `import` não-stdlib desprotegido.
- Delimite explicitamente o que exige conferência no ambiente alvo (FreeBSD `flua`, Emacs `checkdoc`/`ert`, MSVC, PowerShell/Nushell/Clink ou assemblers locais).

## Gotchas

- **Atropelar convenções ou _githooks_ locais:** Ignorar regras canônicas de um repositório existente (`CRLF` em `.ps1`/`.cmd`, política de comentários/banners, redirecionamentos ou `pre-commit`).
- **Abreviações crípticas, comentários-muleta ou extremo oposto em docstrings:** Deixar `cnt`/`buf`/`fh`/`tmp`, narrar o óbvio — ou omitir docstrings de contrato em APIs públicas de Python/Elisp/Lisp.
- **Bashismos e gnuísmos em comandos portáveis:** Usar `echo -e`, `[[ ]]`, `grep -P`, `sed -i` incompatível ou `find -printf` onde o alvo inclui FreeBSD, NetBSD ou `dash`.
- **Vazar crases triplas ou dar `import` seco no sandbox Python:** Crases triplas literais em código/`stdout` causam _fence breakout_ na UI; `import` não-stdlib sem `find_spec`/`try...except` derruba o script no meio do turno.
- **Dogmatismo POSIX, esquecer cartucho, chutar ABI ou fingir validação:** Forçar POSIX em `flua`/Elisp/Win32, improvisar sem carregar `references/*.md`, misturar System V AMD64 com Windows x64, ou declarar validado runtime ausente do sandbox.
