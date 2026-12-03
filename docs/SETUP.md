# 📦 O Repositório Setup (Provisionamento de Sistema Operacional)

> Papel, contratos de interface e integração do repositório **Setup** dentro do **Quarteto de Produtividade**.

---

## 🎯 Visão Geral

O repositório **[Setup](https://github.com/GabrielFrigo4/setup)** é o pilar de infraestrutura do sistema hospedeiro (_Clean Host_). Ele é responsável por todas as tarefas que exigem **privilégios administrativos (`root` / `sudo` / `doas` / Admin)**:

- Instalação e atualização de pacotes do sistema via `dnf`, `apt`, `pkg`, `pkg_add`, `pkgin`, `pacman`, `apk`, `zypper`, `xbps-install`, `brew`, `winget` e `scoop`.
- Configuração de drivers de hardware, subsistema de som, aceleração gráfica e Wayland.
- Provisionamento de subsistemas de containers (**Incus**, **Podman**, **Docker**) e **FreeBSD Jails**.
- Automações de inicialização do kernel, sysctl e storage ZFS.

---

## 🚀 Como o Profile se Conecta ao Setup

1. O **Setup** é executado primeiro no ciclo de vida da máquina (modelo **Clone Soberano** via `bootstrap.sh` clonando em `~/.local/share/setup`).
2. O **Setup** instala os editores gráficos (VS Code, Zed, Antigravity) e dependências básicas de sistema.
3. Em seguida, o **Profile** entra em ação no espaço do usuário (`$HOME`), aplicando symlinks atômicos (`ln -sf`) para dotfiles estáticos e runbooks cognitivos, e materializando por cópia adaptativa (`0644`) os arquivos dependentes de ambiente (`gtk.css`, `settings.ini` e `index.theme`).

---

## 🔗 Referências

- Repositório oficial: **[Setup no GitHub](https://github.com/GabrielFrigo4/setup)**
- Manifesto federado: **[ENVIRONMENT.md](../ENVIRONMENT.md)**
- Princípios de engenharia: **[PRINCIPLES.md](../PRINCIPLES.md)**
