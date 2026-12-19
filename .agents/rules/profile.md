---
description: Diretrizes de engenharia, pureza declarativa, XDG e governança de agentes para o repositório Universal Profile.
globs: "**/*"
always_on: true
---

# Universal Profile — Regras de Engenharia

Estas diretrizes aplicam-se a qualquer modificação no repositório `Profile`. Consulte `ENVIRONMENT.md` e `PRINCIPLES.md` na raiz do hub `Environment` para a arquitetura completa do [Quarteto de Produtividade](https://github.com/GabrielFrigo4/environment).

## 1. Zero Privilégios Administrativos (Zero-Sudo)

- Todo dotfile, configuração e automação deve operar exclusivamente no espaço do usuário comum (`${HOME}` / `~/.config/`).
- Não introduza comandos que exijam `sudo`, `doas` ou privilégios de sistema; tarefas de máquina pertencem ao repositório `Setup`.

## 2. Pureza Declarativa e Formatos Abertos

- Utilize formatos declarativos legíveis:
    - JSON / JSONC e configs gerais com tabs de largura 4 (`tools/.prettierrc`, `.editorconfig`).
    - YAML com 2 espaços de indentação.
    - TOML estruturado por tabelas.
    - Elisp e Vimscript enxutos sem dependências de plugins externos em `lite.*`.
- Não inclua comentários narrativos inline; separe blocos lógicos com linhas em branco.

## 3. XDG Base Directory e Decisões Intencionais

- Respeite a especificação XDG: `~/.config/<ferramenta>/` para configuração e `~/.local/share/<ferramenta>/` para dados persistentes, sem poluir a raiz de `${HOME}`.
- **`files.watcherExclude` multi-SO:** não substitua `"files.watcherExclude": { "**/*": true }` por listas parciais (`node_modules`, `build`, `target`) nos `settings.json` de VS Code, VSCodium e Antigravity. A desativação total dos watchers é intencional para estabilidade no FreeBSD, prevenção contra explosão de descritores e porque o Parcel watcher não respeita `.gitignore` nativamente.

## 4. Progressive Disclosure para Skills de IA (`agents/skills/` e `gemini/`)

- Toda skill deve conter:
    - Frontmatter YAML com `name` idêntico ao diretório e `description` Trigger-First (`≤ 512` chars, teto `1024`).
    - `SKILL.md` entre `16` e `128` linhas e `≤ 8.192` B, com procedimentos diretos.
    - Manuais densos e tabelas auxiliares segregados em `references/`.
- Em `gemini/`, 100% do conteúdo textual auxiliar deve ser `.md` (fora de `assets/`).

## 5. Permissões, Limites de Linhas e READMEs

- **Permissões (4 dígitos):** `0755` para diretórios e scripts executáveis com `#!` (`profile.sh`, `install.sh`, `core/*.sh`, `desktop/wayland/*.sh`, `.githooks/*`, `.scripts/audit/*.py`); `0644` para configs, dotfiles declarativos e Markdown. Aspas em `> "/dev/null" 2>&1`.
- **Orçamento e banners:** scripts entre `8` e `256` linhas (meta `16` a `128`); cabeçalho de 64 hífens nas linhas 2 a 4; réguas internas de 32 caracteres em MAIÚSCULO sem parênteses e sem vazar além da régua.
- **READMEs:** raiz institucional com badges, sistemas suportados, catálogo e CI; subpastas com tabela `| Arquivo / Receita | Descrição | Plataforma |` e blocos limpos sem comentários inline.

## 6. Checklist de Validação

1. `git diff --check` (0 erros).
2. `make format && make ci` (10/10 módulos em `all.py` e 0 avisos em `skills.py`, estrito por padrão).
3. `./.githooks/pre-commit`.
