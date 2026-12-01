# Módulo — Clean Code Integral, Docstrings Idiomáticas e POSIX Moderno

Especialização modular da `code-craft` com o padrão completo de legibilidade, docstrings por linguagem, precedência de repositórios existentes e portabilidade POSIX moderna (`sh`, utilitários CLI copiáveis, `Makefile` e C). Assume os `Invariantes Operacionais` do `SKILL.md` já ativas.

## 1. Clean Code Integral e Docstrings Idiomáticas de Contrato

Todo código produzido ou refatorado — seja um script de 10 linhas, um comando estruturado, um módulo em C, um pacote Elisp ou um experimento em Assembly — deve ser legível em uma leitura rápida por quem nunca viu o arquivo:

- **Nomes descritivos, zero abreviações crípticas:** escolha identificadores que revelem intenção real (`target_directory`, `line_count`, `compressed_data`) em vez de siglas opacas (`dir`, `cnt`, `buf`, `fh`, `st`, `ln`, `tmp1`).
- **Funções coesas e fluxo limpo:** mantenha cada função focada em uma responsabilidade clara, prefira retornos antecipados para evitar aninhamento profundo e separe entrada/saída da lógica principal.
- **Docstrings idiomáticas de contrato vs. comentários redundantes:** nunca narre o óbvio linha por linha em comentários. Em linguagens que integram docstrings ao runtime e à introspecção — **Python** (`__doc__`/`help()`), **Emacs Lisp** (`C-h f`/`C-h v`/`checkdoc`), família **Lisp** (`documentation`) e doc-comments públicos estruturados — escreva docstrings concisas em módulos, classes, comandos interativos e APIs públicas descrevendo contrato, parâmetros, retorno e efeitos colaterais (omitindo burocracia em helpers triviais).
- **Diretivas semânticas de runtime:** cabeçalhos executáveis exigidos pelo interpretador ou compilador (`#!/bin/sh`, `#!/usr/libexec/flua`, `;;; -*- lexical-binding: t; -*-`, `;;;###autoload`) são instruções funcionais, nunca comentários descartáveis.
- **Tratamento explícito de erro:** nunca silencie falhas de abertura de arquivo, chamadas de sistema, argumentos inválidos ou retornos de erro.

## 2. Precedência de Baseline e _Quality Gates_ de Repositórios Existentes

Ao editar um repositório existente, leia e respeite fielmente suas regras canônicas (`AGENTS.md`, `.editorconfig`, `.gitattributes`, linters, _githooks_, `Makefile`) antes de aplicar defaults genéricos:

- Convenções locais explícitas (`kebab-case` adotado pela baseline, política local de banners/comentários, `CRLF` obrigatório em `.ps1`/`.cmd`, redirecionamentos com aspas `> "/dev/null" 2>&1`, permissões octais de 4 dígitos `0755`/`0644` ou regras de `pre-commit`) **sempre prevalecem** no repositório.
- Os defaults da bancada continuam regendo código novo, scripts avulsos e áreas não especificadas pela baseline local.

## 3. Portabilidade no Padrão POSIX Mais Moderno (`sh`, CLI, `Makefile` e C)

- **Shell (`sh`) e utilitários CLI copiáveis:** escreva scripts e comandos portáveis sob o padrão POSIX mais moderno (sem fixar ano específico), compatíveis simultaneamente com `dash`, `sh` do FreeBSD e `sh` do NetBSD.
- **Zero bashismos e zero gnuísmos:** evite `[[ ]]`, arrays, `source`, `echo -e`, `<(...)`, `grep -P`, `sed -i` sem sufixo portável, `find -printf` e flags longas exclusivas do GNU. Prefira `#!/bin/sh`, `set -eu`, `printf`, `command -v`, `$(...)` e aspas consistentes.
- **`Makefile` e C:** aplique `.POSIX:` em `Makefile` portável (delegando detalhes de build de coleções ao estágio de artefatos quando em _pipe_) e APIs C/POSIX modernas por padrão.
- **Exceção limpa (`Portável ↔ Nativo de SO`):** saia do POSIX deliberadamente sempre que o objetivo explorar recursos próprios de um sistema operacional ou ambiente específico (FreeBSD `flua`/jails/`kqueue`, Emacs Lisp, Linux `io_uring`/eBPF, macOS, Windows Win32/PowerShell/MSVC), convenções da baseline local ou pedido direto do usuário — deixando essa escolha explícita.

Exemplo de referência em `sh` portável (compatível com `dash`, FreeBSD `sh` e NetBSD `sh`) seguindo Clean Code integral:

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

## 4. Gotchas Específicos

- **Confundir docstring idiomática com comentário redundante (nos dois extremos):** Omitir docstrings de contrato em funções/comandos públicos de Python, Emacs Lisp ou Lisp (quebrando `help()`, `C-h f` e `checkdoc`) — ou escrever docstrings burocráticas repetindo o nome de um helper trivial.
- **Vazar bashismos/gnuísmos por hábito de Linux/GNU:** Usar `echo -e`, `[[ ... ]]`, `grep -P`, `sed -i ''` vs. `sed -i` incompatível ou `find -printf` em comandos pensados para FreeBSD, NetBSD ou `dash`.
- **Dogmatismo POSIX fora de lugar:** Forçar POSIX puro quando o pedido envolve `flua`, jails do FreeBSD, Emacs Lisp, Win32/PowerShell ou regras específicas de um repositório existente.
