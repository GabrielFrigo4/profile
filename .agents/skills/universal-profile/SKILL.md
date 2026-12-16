---
name: universal-profile
description: >-
    ATIVE ao estender, refatorar ou auditar o repositório Universal Profile: configs
    de editores (VS Code, Zed, Antigravity), perfis de terminal (Konsole, NuShell,
    PowerShell), formatadores globais, skills portáteis em agents/, gemini/ ou symlinks XDG.
---

# Universal Profile — Runbook de Dotfiles e Governança

Este guia detalha o fluxo operacional para estender, refatorar e auditar o repositório `Profile`, garantindo pureza declarativa, XDG Base Directory e higiene nas camadas de IA.

## 1. Mapeamento de Camadas

| Camada                | Diretório    | Papel e Responsabilidade                                         | Exemplos                                       |
| :-------------------- | :----------- | :--------------------------------------------------------------- | :--------------------------------------------- |
| **Editores**          | `editors/`   | Configurações declarativas autocontidas por editor               | Antigravity, VS Code, Zed, Emacs, Vim          |
| **Terminais**         | `terminals/` | Perfis gráficos e inicialização de terminais                     | Konsole, Windows Terminal, NuShell, PowerShell |
| **Linters e Tools**   | `tools/`     | Configs globais de formatação e LSP                              | `.clang-format`, `.prettierrc`, `.stylua.toml` |
| **Navegadores**       | `browsers/`  | Ajustes de navegadores no host                                   | Firefox Wayland e clipboard                    |
| **Habilidades de IA** | `agents/`    | 17 skills portáteis (`skills/`) e 4 rules globais (`rules/`)     | `SKILL.md` + `references/`                     |
| **Gemini Web Skills** | `gemini/`    | `PROMPT.md` + 7 skills componíveis (32 módulos em `references/`) | `PROMPT.md`, `SKILL.md` + `references/`        |
| **Sincronização**     | `core/`      | Scripts em shell para orquestrar e sincronizar dotfiles          | `core/sync.sh`, `sh profile.sh sync`           |
| **Documentação**      | `docs/`      | Manuais de arquitetura e integração do ecossistema               | `ARCHITECTURE.md`, `PROFILE.md`, `VAULT.md`    |

## 2. Invariantes Arquiteturais

1. **Zero privilégios administrativos:** não introduza comandos que exijam `sudo` ou `doas`; o `Profile` opera exclusivamente no espaço de `${HOME}`.
2. **Pureza declarativa:** prefira JSON, TOML e YAML formatados sem comentários narrativos.
3. **Conformidade XDG:** direcione destinos para `~/.config/` e `~/.local/share/`.
4. **README por domínio:** cada diretório principal (`editors/`, `terminals/`, `tools/`, `browsers/`, `agents/`, `gemini/`, `docs/`) mantém um `README.md` conciso com catálogo e instruções de uso ou sync.

## 3. Quality Gates

```sh
git diff --check
make format
make ci
./.githooks/pre-commit
```
