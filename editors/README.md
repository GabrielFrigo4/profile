# 📝 Editors (Dotfiles Declarativos & Configurações de Editores)

> Configurações declarativas, listas de extensões e dotfiles estáticos para editores de código no Host.

---

## 🎯 Finalidade

Esta pasta reúne exclusivamente os **arquivos declarativos de configuração** (`settings.json`, `extensions.txt`, configs standalone) dos editores de código utilizados no Host, organizados de forma **autocontida por editor**.

> ℹ️ **Sincronização de Extensões:** Utilize `sh profile.sh extensions` (ou `sh profile.sh sync --extensions`) via [`core/extensions.sh`](../core/extensions.sh) para instalar, exportar ou auditar extensões declaradas. Para pacotes de editores no host, utilize [`common/editors/install.sh`](https://github.com/GabrielFrigo4/setup/blob/main/common/editors/install.sh) no **[Setup](https://github.com/GabrielFrigo4/setup)**.

---

## 📂 Catálogo de Configurações

| Editor                          | Arquivos Declarativos                                   | Destino (Linux / FreeBSD)                            | Destino (Windows)             |
| :------------------------------ | :------------------------------------------------------ | :--------------------------------------------------- | :---------------------------- |
| **[Antigravity](antigravity/)** | `settings.json`, `extensions.txt`                       | `~/.config/Antigravity/User/`                        | `%APPDATA%\Antigravity\User\` |
| **[Common](common/)**           | `settings.json`, [`sync-settings.py`](sync-settings.py) | Base compartilhada (geração via `make sync-editors`) | Base compartilhada            |
| **[VS Code](vscode/)**          | `settings.json`, `extensions.txt`                       | `~/.config/Code/User/`, `~/.config/Code - OSS/User/` | `%APPDATA%\Code\User\`        |
| **[VS Codium](vscodium/)**      | `settings.json`, `extensions.txt`                       | `~/.config/VSCodium/User/`                           | `%APPDATA%\VSCodium\User\`    |
| **[Zed](zed/)**                 | `settings.json`                                         | `~/.config/zed/`                                     | `%APPDATA%\Zed\`              |
| **[Emacs](emacs/)**             | `lite.el` (standalone)                                  | `~/.emacs`                                           | `%USERPROFILE%\.emacs`        |
| **[Vim](vim/)**                 | `lite.vim` (standalone)                                 | `~/.vimrc`                                           | `%USERPROFILE%\_vimrc`        |

---

## 🚀 Como Usar

### 1. Sincronizar Extensões Declaradas

```sh
sh profile.sh extensions status
sh profile.sh extensions install
```

### 2. Configurações de Editores GUI

Edite [`common/settings.json`](common/settings.json) para alterar propriedades comuns e rode `make sync-editors` para gerar os arquivos `settings.json` de VS Code (`Pylance`), VSCodium (`None`) e Antigravity (Open VSX). Os arquivos `extensions.txt` permanecem independentes por marketplace.

> [!NOTE]
> **Decisão Intencional — `"files.watcherExclude": { "**/\*": true }`:** Os `settings.json` de VS Code, VSCodium e Antigravity desabilitam _file watchers_ de disco globalmente de forma deliberada em todas as plataformas. Isso evita listas manuais infinitas de diretórios de build por linguagem (`target/`, `build/`, `node_modules/`), contorna a limitação do Parcel watcher do editor que ignora `.gitignore` e garante estabilidade no FreeBSD (`kqueue` / limites de descritores).

### 3. Configurações Standalone de Terminal (Emacs & Vim)

Copie [`lite.el`](emacs/lite.el) para `~/.emacs` ou [`lite.vim`](vim/lite.vim) para `~/.vimrc` em ambientes onde você deseja um editor leve sem dependências de plugins externos.
