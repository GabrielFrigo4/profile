---
name: universal-profile
description: >-
    Comprehensive guide and operational runbook for extending, refactoring, and auditing the Universal Profile repository.
    Use when adding new editor settings (VS Code, Zed, Antigravity, Emacs, Vim), terminal profiles (Konsole, NuShell, PowerShell),
    global formatters (.clang-format, prettier, stylua), creating portable AI skills, and managing dotfile symlinks.
---

# Universal Profile — Development & Dotfiles Runbook

Este guia detalha o fluxo operacional para estender, refatorar e auditar o repositório **Universal Profile Environment** (`Profile`), garantindo aderência rigorosa aos 22 Princípios de Engenharia UNIX + Clean Code para dotfiles e inteligência artificial.

---

## 1. Mapeamento de Camadas (Onde colocar cada arquivo)

Antes de criar qualquer arquivo, posicione-o na pasta correta:

| Camada                | Diretório    | Papel & Responsabilidade                                 | Exemplos                                       |
| :-------------------- | :----------- | :------------------------------------------------------- | :--------------------------------------------- |
| **Editores**          | `editors/`   | Configurações declarativas autocontidas por editor.      | Antigravity, VS Code, Zed, Emacs, Vim          |
| **Terminais**         | `terminals/` | Perfis gráficos e scripts de inicialização de terminais. | Konsole, Windows Terminal, NuShell, PowerShell |
| **Linters & Tools**   | `tools/`     | Arquivos de configuração globais de formatação e LSP.    | `.clang-format`, `.prettierrc`, `.stylua.toml` |
| **Navegadores**       | `browsers/`  | Ajustes de navegadores no host.                          | Firefox Wayland e clipboard                    |
| **Habilidades de IA** | `agents/`    | Skills portáteis (`skills/`) e rules (`rules/`) globais. | `SKILL.md` com YAML Frontmatter                |
| **Gemini Web Skills** | `gemini/`    | Skills componíveis do Gemini Web (Núcleo + Cartuchos).   | `SKILL.md` + `references/` (fora do sync XDG)  |
| **Sincronização**     | `core/`      | Scripts em shell para orquestrar e sincronizar dotfiles. | `core/sync.sh`, `sh profile.sh sync`           |
| **Documentação**      | `docs/`      | Manuais de arquitetura e integração do ecossistema.      | `ARCHITECTURE.md`, `PROFILE.md`, `VAULT.md`    |

---

## 2. Invariantes Arquiteturais Inegociáveis

1. **Zero Privilégios Administrativos (`zero-sudo`):**
    - NUNCA introduza comandos que necessitem de elevação de privilégios (`sudo`/`doas`). O Profile atua estritamente no espaço do usuário comum (`$HOME`).
2. **Pureza Declarativa:**
    - Preferência absoluta por JSON, TOML e YAML formatados.
3. **Conformidade XDG:**
    - Todos os destinos devem seguir a especificação XDG Base Directory (`~/.config/`).
4. **README em Domínios Principais:**
    - Todo diretório de domínio (`editors/`, `terminals/`, `tools/`, `browsers/`, `agents/`, `gemini/`, `docs/`) DEVE conter um `README.md` conciso com catálogo de arquivos e instruções de sincronização ou uso.

---

## 3. Checklist de Validação Obrigatório

```sh
git diff --check

make format
make ci

./.githooks/pre-commit
```
