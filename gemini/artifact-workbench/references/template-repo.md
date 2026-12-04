# Módulo — Blocos de Projeto Canônico, CI LaTeX e Higiene de Repositório

Especialização modular da `artifact-workbench` para estruturar projetos mantíveis além do `Makefile`: pipeline CI de compilação LaTeX (`lualatex` → `dist/`), higiene de repositório e auditoria estática. Os blocos abaixo são combináveis sob demanda; inclua apenas o que fizer sentido para o ciclo de vida do repositório.

## 1. Workflow CI para Compilação LaTeX (`.github/workflows/latex-pdf.yml`)

Automatiza a geração dos PDFs em `dist/` via `make build-latex`, ignorando alterações puramente administrativas (`README.md`, `TODO.md`, `.githooks/**`) e cancelando execuções redundantes na mesma branch.

### Bloco A — Disparos, Exclusões e Concorrência

```yaml
name: Build LaTeX PDFs

on:
    push:
        branches: [main, master]
        paths-ignore:
            - "README.md"
            - "TODO.md"
            - "LICENSE"
            - "AGENTS.md"
            - ".gitignore"
            - ".editorconfig"
            - ".githooks/**"
    pull_request:
        branches: [main, master]
        paths-ignore:
            - "README.md"
            - "TODO.md"
            - "LICENSE"
            - "AGENTS.md"
            - ".gitignore"
            - ".editorconfig"
            - ".githooks/**"
    workflow_call:
    workflow_dispatch:

concurrency:
    group: ${{ github.workflow }}-${{ github.ref }}
    cancel-in-progress: true
```

### Bloco B — Toolchain LuaLaTeX + Build e Upload de Artefatos

Instala a toolchain mínima moderna focada em `texlive-luatex`, fontes padrão e pacotes de layout, delegando a compilação ao alvo `make build-latex` (evitando duplicar lógica de build no YAML).

```yaml
jobs:
    build-latex:
        name: Compile LaTeX PDFs
        runs-on: ubuntu-latest
        steps:
            - uses: actions/checkout@v4

            - name: Install LuaLaTeX Toolchain
              run: |
                  sudo DEBIAN_FRONTEND=noninteractive apt-get update
                  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends             texlive-luatex             texlive-latex-recommended             texlive-latex-extra             texlive-fonts-recommended             texlive-fonts-extra             texlive-lang-portuguese             texlive-pictures             fonts-texgyre             fonts-dejavu-core             fonts-inter

            - name: Compile LaTeX Documents Into dist/
              run: make build-latex

            - name: Upload LaTeX PDF Artifacts
              uses: actions/upload-artifact@v4
              with:
                  name: pdf-latex
                  path: dist/*.pdf
                  if-no-files-found: error
                  retention-days: 7
```

## 2. Higiene Canônica de Repositório (Boilerplate Enxuto)

Ao inicializar um repositório mantível de documentos ou código, aplique somente os controles compatíveis com o escopo:

- **`.gitignore` essencial para LaTeX e Python:** exclua `build/`, `.build/`, `dist/`, `*.aux`, `*.log`, `*.out`, `*.toc`, `*.fls`, `*.fdb_latexmk`, `__pycache__/`, `*.pyc` e `.venv/`.
- **`.editorconfig`:** `charset = utf-8`, `end_of_line = lf`, `insert_final_newline = true`, `trim_trailing_whitespace = true`, com exceção explícita `[Makefile] indent_style = tab`.
- **Permissões determinísticas (`Out-of-the-Box`):** `0755` para scripts executáveis e `.githooks/*`, `0644` para fontes, `.tex`, `.md` e configs; `0600`/`0700` para cofres e credenciais.
- **Isolamento de terceiros e Zero-Dirty:** trate diretórios `Open Source/` ou `OSS/` como somente-leitura para formatadores/auditores, e valide `git status` limpo após build + `make clean`.

## 3. Quality Gates Estáticos Opcionais

Em repositórios com suíte automatizada (`make audit`), os quatro verificadores de maior retorno são:

1. **Sintaxe de shell e build:** `sh -n` em scripts `.sh` e auditoria POSIX do `Makefile`.
2. **Higiene de bytecode/temporários:** falha imediata se restarem `__pycache__`, `*.pyc` ou `*.log` no repositório após `make clean`.
3. **Orçamento de skills (quando houver `gemini/` ou `skills/`):** `SKILL.md` entre 17 e 128 linhas (teto rígido 256), `name` idêntico ao diretório e zero escapes octais em blocos de código.
4. **Taxonomia de comentários:** permitir apenas diretivas de sistema (shebangs/pragmas) e separadores estruturais padronizados, barrando comentários narrativos redundantes.
