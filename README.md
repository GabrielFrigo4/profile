# 🎨 Universal Profile Environment

> Repositório central de dotfiles declarativos de softwares, configurações de editores, perfis de emuladores de terminal, linters globais e catálogo de habilidades portáteis para agentes de IA. Componente de identidade do desenvolvedor do **Quarteto de Produtividade**.

---

### 🏛️ O Quarteto de Produtividade

[![Setup](https://img.shields.io/badge/📦_Setup-Sistema_%26_Cookbook-blue)](https://github.com/GabrielFrigo4/setup)
[![Shell](https://img.shields.io/badge/🐚_Shell-Terminal_Runtime-purple)](https://github.com/GabrielFrigo4/shell)
[![Vault](https://img.shields.io/badge/🔐_Vault-Cofre_Privado-red)](https://github.com/GabrielFrigo4/vault)
[![Profile](https://img.shields.io/badge/🎨_Profile-Dotfiles_%26_IA-green)](https://github.com/GabrielFrigo4/profile)

> 📖 **Arquitetura Unificada do Ecossistema:** Conheça a matriz completa de responsabilidades, ciclo de boot e segregação de privilégios em [ENVIRONMENT.md](ENVIRONMENT.md).
> 📜 **Princípios de Engenharia & Dotfiles:** Conheça os 22 princípios de engenharia UNIX + Clean Code em [PRINCIPLES.md](PRINCIPLES.md).
> 🗺️ **Roadmap & Status do Projeto:** Acompanhe o planejamento e a matriz de status em [TODO.md](TODO.md).
> 🤝 **Guia de Contribuição & Setup:** Instruções de bancada, ganchos Git e quality gates em [CONTRIBUTING.md](CONTRIBUTING.md).

---

### 🖥️ Ambientes & Sistemas Homologados

![FreeBSD](https://img.shields.io/badge/FreeBSD-Supported-red?logo=freebsd&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-Supported-blue?logo=linux&logoColor=white)
![macOS](https://img.shields.io/badge/macOS-Supported-black?logo=apple&logoColor=white)
![Windows](<https://img.shields.io/badge/Windows_(Native_%26_MSYS2)-Supported-purple?logo=gitforwindows&logoColor=white>)
![OpenBSD](https://img.shields.io/badge/OpenBSD-Supported-yellow?logo=openbsd&logoColor=white)
![NetBSD](https://img.shields.io/badge/NetBSD-Supported-orange?logo=netbsd&logoColor=white)
![illumos](https://img.shields.io/badge/illumos-Supported-orange?logo=openzfs&logoColor=white)
[![Roadmap](https://img.shields.io/badge/🗺️_Roadmap-TODO.md-teal)](TODO.md)
[![Contributing](https://img.shields.io/badge/🤝_Contributing-CONTRIBUTING.md-orange)](CONTRIBUTING.md)

O **Universal Profile** opera com paridade multiplataforma absoluta em **FreeBSD**, **Linux**, **macOS**, **OpenBSD**, **NetBSD**, **illumos** e **Windows** (nativo via PowerShell e sob MSYS2 via POSIX). Dotfiles estáticos, linters e skills de IA são vinculados via links simbólicos atômicos (`ln -sf`), enquanto artefatos adaptativos ao ambiente gráfico (`gtk.css`, `settings.ini` e `index.theme` de cursor) são materializados diretamente por cópia gerada no destino, sem necessidade de privilégios de superusuário (`sudo`).

### 🎨 Editores, Terminais & IA

![Google Gemini & Antigravity](https://img.shields.io/badge/Antigravity_%2F_Gemini-Ready-blue?logo=googlegemini&logoColor=white)
![Visual Studio Code](https://img.shields.io/badge/VS_Code-Ready-007ACC?logo=visualstudiocode&logoColor=white)
![Zed](https://img.shields.io/badge/Zed-Ready-orange?logo=zed&logoColor=white)
![GNU Emacs](https://img.shields.io/badge/GNU_Emacs-Lite-purple?logo=gnuemacs&logoColor=white)
![Vim](https://img.shields.io/badge/Vim-Lite-green?logo=vim&logoColor=white)

```mermaid
flowchart TD
    subgraph HOME ["🏠 Espaço do Usuário ($HOME / ~/.config)"]
        PR_REPO["🎨 Profile (~/.local/share/profile)"]
        SYNC["⚡ profile.sh sync"]
    end

    subgraph TARGETS ["🎯 Alvos Gerenciados"]
        ED["💻 Editores (VSCode, VSCodium, Zed, Antigravity)"]
        TR["📟 Terminais (Foot, XTerm, Konsole, WT, Tmux, Zellij)"]
        TL["🛠️ Linters (.clang-format, prettier, stylua, ruff)"]
        SK["🧠 Portable AI Agents (17 Skills & 4 Rules)"]
    end

    GW["✨ Gemini Web Skills (7 Skills Modulares em gemini/)"]

    PR_REPO --> SYNC
    SYNC -->|"Symlinks (dotfiles) + Cópia adaptativa (GTK/Cursor)"| TARGETS
    PR_REPO -.->|"Catálogo versionado (Núcleo + Módulos)"| GW
```

---

## 🧠 Filosofia: A Identidade Residente & Zero-Sudo

Diferente do **Setup** (que exige `sudo`/`root` para instalar pacotes no sistema operacional) ou do **Vault** (que guarda segredos criptografados privados), o **Profile** é a sua **identidade de trabalho pública e residente no `$HOME`**:

1. **Zero Privilégios Administrativos (Zero-Sudo):** Todos os arquivos e scripts operam estritamente no espaço do usuário comum (`$HOME` / `~/.local/share/`).
2. **Formatos Declarativos Puros:** Configurações escritas em formatos universais e legíveis (`.json`, `.toml`, `.yaml`, `.el`, `.vim`), fáceis de inspecionar, auditar e versionar.
3. **Symlinks Estáticos vs. Materialização Adaptativa (GTK & Cursor):**
    - **Modo Residente (Recomendado):** Clone o repositório em `~/.local/share/profile` e execute `sh profile.sh sync`. Dotfiles estáticos (editores, terminais, linters, atalhos `.desktop` e skills em `agents/`) recebem symlinks atômicos (`ln -sf`); já `gtk-3.0/gtk.css`, `gtk-4.0/gtk.css`, `gtk-3.0/settings.ini`, `gtk-4.0/settings.ini` (`core/_profile/desktop.py`) e `icons/default/index.theme` (`core/_profile/display.py`) são materializados por cópia gerada diretamente no destino (`0644`) adaptando `@import 'colors.css'`, tema claro/escuro e cursor conforme o DE detectado.
    - **Modo Estático / RAW:** Copie arquivos avulsos diretamente pela interface do GitHub para máquinas temporárias.
4. **Runtime POSIX Puro & Ferramental Python 3.11+:** A camada residente (`profile.sh`, `install.sh` e `core/*.sh`) permanece em POSIX `sh` puro sem exigir Python em tempo de execução, alinhada à arquitetura híbrida do ecossistema (`Python 3.11+` stdlib com aprimoramento progressivo por detecção de capacidades em tempo de execução, estilo `IFUNC`, além de `flua` no FreeBSD). O Python fica restrito às ferramentas de manutenção e qualidade (`.scripts/audit/`, `.scripts/actions.py` e ganchos `.githooks/`), enquanto `.scripts/_compat.py` segue estritamente _opt-in_.

---

## 📂 Estrutura do Repositório

- **[`profile.sh`](profile.sh)** — **Interface Unificada de Componente:** Entrypoint CLI para `sync`, `update`, `test`, `audit` e exportação de ambiente.
- **[`desktop/`](desktop/)** — **Desktop, Toolkits GTK, Openbox & Atalhos (`.desktop`):** Templates adaptativos GTK 3/4 (light/dark por DE), `openbox/rc.xml` base, CSS de salvaguarda CSD e atalhos XDG centralizados em [`desktop/applications/`](desktop/applications/).
- **[`editors/`](editors/README.md)** — **Configurações de Editores & IDEs Modernos:** Antigravity, VS Code, VSCodium e Zed (os editores modais Emacs, NeoVim, Vim e Helix operam como repositórios autônomos independentes).
- **[`terminals/`](terminals/README.md)** — **Emuladores & Multiplexadores:** Foot, XTerm, Konsole, Windows Terminal, Tmux, Zellij e Terminfo (os runtimes de shells alternativos pertencem ao Universal Shell).
- **[`tools/`](tools/README.md)** — **Formatadores & Linters Globais:** `.clang-format`, `.editorconfig`, `.prettierrc`, `.stylua.toml`, `clangd.yaml`, `ruff.toml` e configurações Mermaid.
- **[`browsers/`](browsers/README.md)** — **Navegadores:** Ajustes e perfis de navegadores (Firefox e Chromium).
- **[`agents/`](agents/README.md)** — **Artefatos de IA Locais (Skills & Rules):** Catálogo de 17 skills cognitivas e 4 regras canônicas transversais para Google Antigravity/Gemini CLI com sincronização automatizada em `~/.gemini/config/`.
- **[`gemini/`](gemini/README.md)** — **Gemini Web Skills (Núcleo + Módulos):** Pré-prompt global ([`PROMPT.md`](gemini/PROMPT.md)) e catálogo versionado de 7 skills componíveis (32 módulos em `references/`) projetadas para o ambiente Gemini Web.
- **[`.scripts/audit/`](.scripts/audit/README.md)** — Suíte de validação estática de integridade, formatos e links.
- **[`docs/`](docs/README.md)** — Documentação técnica completa da estação de trabalho e arquitetura.

---

## 🚀 Instalação & Sincronização Rápida

### 🗺️ Matriz de Caminhos de Instalação do Profile

| Localização Canônica           | Escopo / Privilégios           | Status & Recomendação  | Casos de Uso & Contexto                                                                             |
| :----------------------------- | :----------------------------- | :--------------------: | :-------------------------------------------------------------------------------------------------- |
| **`~/.local/share/profile`**   | XDG Data (Rootless)            |   ⭐ **Recomendado**   | Padrão soberano moderno em Linux, BSDs, macOS e MSYS2 com isolamento limpo de dotfiles.             |
| **`~/.config/profile`**        | XDG Config (Rootless)          | 🔵 **Alternativa XDG** | Instalações unificadas onde o profile reside diretamente dentro do diretório de configurações.      |
| **`~/.profile`**               | Home Direta (Clássico UNIX)    | ⚪ **Fallback Legado** | Sistemas UNIX clássicos, ambientes mínimos sem suporte a XDG ou preferência por dotdirs no `$HOME`. |
| **`/usr/local/share/profile`** | Global / FHS (`root` / `sudo`) | ⚠️ **Não Recomendado** | Apenas para imagens base multiusuário imutáveis; desaconselhado por quebrar autonomia do usuário.   |

---

### 🐧 Unix & 🪟 MSYS2 (Modo Rootless — Recomendado)

#### Opção A: XDG Data (Canônico Rootless — Recomendado)

```sh
git clone "https://github.com/GabrielFrigo4/profile" "${HOME}/.local/share/profile"
sh "${HOME}/.local/share/profile/profile.sh" sync
```

#### Opção B: XDG Config (Ergonomia unificada sob ~/.config)

```sh
git clone "https://github.com/GabrielFrigo4/profile" "${HOME}/.config/profile"
sh "${HOME}/.config/profile/profile.sh" sync
```

#### Opção C: Home Direta (Fallback Clássico UNIX / Ambientes Legados)

```sh
git clone "https://github.com/GabrielFrigo4/profile" "${HOME}/.profile"
sh "${HOME}/.profile/profile.sh" sync
```

---

### 🪟 Windows (Arquitetura Tripartite: Ouro, Prata e Bronze)

O ecossistema adota a filosofia **UNIX First** e uma hierarquia tripartite de soberania e responsabilidade:

- 🥇 **Classe 1 (Ouro) — UNIX Nativo:** Linux, FreeBSD, OpenBSD, NetBSD, macOS e illumos operam com soberania total, POSIX estrito, symlinks atômicos nativos e máxima fidelidade ao ecossistema.
- 🥈 **Classe 2 (Prata) — MSYS2 Soberano:** No Windows, o MSYS2 atua como o **Centro de Comando e automação soberano**. Executa os scripts canônicos `.sh` (`profile.sh`, `vault.sh`), compilação nativa e manipulação de symlinks NTFS via `MSYS=winsymlinks:nativestrict`.
- 🥉 **Classe 3 (Bronze) — Terminais Nativos do Windows:** PowerShell, NuShell e CMD/Clink atuam como **consumidores rápidos de camada fina** (_thin consumers_), provendo prompts interativos e delegando a manutenção estrutural ao motor POSIX da Classe 2, com resolução defensiva que filtra terminantemente stubs do WSL (`System32\bash.exe`).

#### Recomendações de Ambiente Windows

1. **Modo Desenvolvedor (Recomendado):** Permite a criação de symlinks nativos NTFS sem privilégios de administrador:
    ```cmd
    reg add "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\AppModelUnlock" /t REG_DWORD /f /v "AllowDevelopmentWithoutDevLicense" /d "1"
    ```
2. **Sudo Nativo (Windows 11):** Ative para comandos com elevação direta sem trocar de janela:
    ```cmd
    sudo config --enable normal
    ```
    _(Ou utilize o [`gsudo`](https://gerardog.github.io/gsudo/))._

#### Sincronização via MSYS2 / POSIX Bash:

```sh
git clone "https://github.com/GabrielFrigo4/profile" "${HOME}/.local/share/profile"
sh "${HOME}/.local/share/profile/profile.sh" sync
```

#### Sincronização a partir de PowerShell, NuShell ou CMD:

Após clonar no caminho canônico (`$HOME\.local\share\profile`), execute em qualquer terminal nativo:

- **Sincronização padrão:** `uprc` ou `sync-profile`
- **Auditoria de divergências:** `sync-profile -Status` (ou `profile.sh sync --status`)
- **Reconciliação reversa (Host ➔ Git):** `sync-profile -Pull` (ou `profile.sh sync --pull`)
- **Modo headless (containers e servidores sem GUI):** `profile.sh sync --headless` (ou `PROFILE_HEADLESS=1`)

> [!NOTE]
> Caso o Modo Desenvolvedor não esteja ativado no Windows, o motor `profile.sh` realiza automaticamente um **fallback gracioso para cópia física** com avisos semânticos `_ui_warn`. Utilize `sync-profile -Pull` a qualquer momento para levar alterações feitas nos arquivos de configuração do Windows de volta ao repositório Git.

---

## 🚀 Setup do Projeto & Ganchos Git

Para configurar o ambiente de desenvolvimento local, ativar os quality gates automáticos e validar a integridade do repositório (`hooks`, `test`, `audit`, `format`, `fix-banners`, `ci`):

```sh
make hooks
make test
make audit
make ci
```

> 🤝 **Instruções Detalhadas:** Consulte o [CONTRIBUTING.md](CONTRIBUTING.md) para convenções de commits, regras de symlinks atômicos, portabilidade de dotfiles e diretrizes de desenvolvimento.

---

## 🔗 Integração com o Quarteto de Produtividade

- 📦 **[Setup](https://github.com/GabrielFrigo4/setup)**: Provisiona a máquina hospedeira e pacotes base com privilégios de sistema.
- 🐚 **[Shell](https://github.com/GabrielFrigo4/shell)**: Fornece prompts rápidos e o motor da linha de comando.
- 🔐 **[Vault](https://github.com/GabrielFrigo4/vault)**: Fornece chaves SSH e segredos privados.
- 🎨 **[Profile](https://github.com/GabrielFrigo4/profile)**: Personaliza os aplicativos gráficos, linters e inteligência artificial no `$HOME`.

---

## 🌐 Plataformas Suportadas (Out-of-the-Box)

- **7 SOs Cidadãos de Primeira Classe:** `Linux`, `FreeBSD`, `Windows`, `macOS`, `OpenBSD`, `NetBSD` e `illumos` — projetado para operar _out-of-the-box_ imediatamente após `git clone`.
