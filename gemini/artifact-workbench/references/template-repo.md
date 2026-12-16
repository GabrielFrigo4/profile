# Módulo — Blocos de Projeto Canônico, CI LaTeX e Higiene de Repositório

Especialização modular da `artifact-workbench` para estruturar projetos mantíveis além do `Makefile`: pipeline CI de compilação LaTeX (`lualatex` → `dist/`), higiene de repositório e auditoria estática. Os blocos abaixo são combináveis sob demanda; inclua apenas o que fizer sentido para o ciclo de vida do repositório.

## 1. Workflow CI para Compilação LaTeX (`.github/workflows/latex-pdf.yml`)

Automatiza a geração dos PDFs em `dist/` via `make build-latex`, ignorando alterações puramente administrativas (`README.md`, `TODO.md`, `.githooks/**`) e cancelando execuções redundantes na mesma branch.

### Bloco A — Ativações, Exclusões e Concorrência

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
            - uses: actions/checkout@v7

            - name: Install LuaLaTeX Toolchain
              run: |
                  sudo DEBIAN_FRONTEND=noninteractive apt update
                  sudo DEBIAN_FRONTEND=noninteractive apt install -y --no-install-recommends \
                      texlive-luatex \
                      texlive-latex-recommended \
                      texlive-latex-extra \
                      texlive-fonts-recommended \
                      texlive-fonts-extra \
                      texlive-lang-portuguese \
                      texlive-pictures \
                      fonts-texgyre \
                      fonts-dejavu-core \
                      fonts-inter

            - name: Compile LaTeX Documents Into dist/
              run: make build-latex

            - name: Upload LaTeX PDF Artifacts
              uses: actions/upload-artifact@v7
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
- **Zero-Dirty:** valide `git status` limpo após build + `make clean`.

## 3. Quality Gates Estáticos Opcionais

Em repositórios com suíte automatizada (`make audit`), os quatro verificadores de maior retorno são:

1. **Sintaxe de shell e build:** `sh -n` em scripts `.sh` e auditoria POSIX do `Makefile`.
2. **Higiene de bytecode/temporários:** falha imediata se restarem `__pycache__`, `*.pyc` ou `*.log` no repositório após `make clean`.
3. **Orçamento de skills (quando houver `gemini/` ou `skills/`):** `SKILL.md` entre 17 e 128 linhas (teto rígido 256), `name` idêntico ao diretório e zero escapes octais em blocos de código.
4. **Taxonomia de comentários:** permitir apenas diretivas de sistema (shebangs/pragmas) e separadores estruturais padronizados, barrando comentários narrativos redundantes.

## 4. Governança CI/CD Zero-Hardcoding, `pre-commit` e Orquestração `actions*`

- **Zero versões fixas em workflows:** use sempre `ubuntu-latest`, `node-version: "lts/*"`, `python-version: "3.x"`, `go-version: "stable"` e `npm install -g prettier` (sem `@X.Y.Z` nem releases fixas de SO), mantendo as tags major de GitHub Actions (`actions/checkout`, `actions/upload-artifact`) alinhadas ao `Template` do repositório.
- **Higiene de `pre-commit`:** declare `export PYTHONDONTWRITEBYTECODE=1` no topo do hook e aplique `--diff-filter=d` na verificação de artefatos proibidos (permitindo `git rm` de `.pyc` legados sem bloquear o commit).
- **Alinhamento de Prettier (`pre-commit` × CI):** se o `pre-commit` invocar o `prettier` global do host em versão anterior ao `latest` do CI, ele reverterá silenciosamente formatações feitas com versão mais nova; mantenha o `prettier` global atualizado ou coloque um `prettier` `latest` à frente no `PATH` durante o commit.
- **Orquestração `actions-cancel` / `actions-rerun` em hubs:** cancele execuções pendentes **antes** de `git push` em cada repositório; nunca execute `actions-cancel` no hub logo após dar `push` em um sub-repositório listado em `ACTIONS_REPOS` (o cancelamento do hub interrompe o run recém-iniciado do filho). Após o `push`, monitore `make actions` até conclusão e colete `make actions-logs` em caso de falha.
- **Formatação Python no FreeBSD (`uv run`):** em repositórios com dependências nativas C++/X11 (ex.: `moderngl`/`glcontext`), evite `uv run ruff` apenas para formatar arquivos soltos (aciona compilação do venv completo); prefira `uvx ruff` ou ferramenta isolada.
