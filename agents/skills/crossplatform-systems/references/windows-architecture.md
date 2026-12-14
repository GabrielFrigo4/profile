# 🪟 Windows Architecture & Ecosystem Deep Dive

> Referência técnica para interoperabilidade Win32, MSYS2 UCRT64, suíte tripartite de shells, Hyper-V e WSL2.

---

## 1. Subsistemas & Suíte Tripartite de Shells

O ecossistema trata o Windows como cidadão de primeira classe em 4 camadas integradas:

- **MSYS2 (`UCRT64`):** Toolchain POSIX/GCC moderno (`pacman -Syu`), `git`, `bash`, `zsh`, symlinks NTFS nativos (`MSYS=winsymlinks:nativestrict`).
- **PowerShell 7+ (`pwsh`):** Perfil modular em `Documents\PowerShell` (ou `WindowsPowerShell`), funções `Update-*`, `Set-Alias -Force -Option AllScope`.
- **NuShell (`nu`):** `$env.PATH` sincronizado com Win32 `Path` e `$env.ENV_CONVERSIONS`.
- **CMD + Clink:** `autorun.cmd`, `doskey` e scripts Lua (`profile.lua`, `lib/update.lua`) com fallback transparente.

---

## 2. Sistema de Arquivos, EOL & Permissões

- **Junctions & Symlinks:** Use `mklink /J` (junctions) ou symlinks nativos sem exigir privilégios elevados quando Developer Mode estiver ativo; nunca duplique diretórios como `~/.vim` (`vimfiles`).
- **Finais de Linha (`.gitattributes`):** `eol=crlf` apenas em `.bat`, `.cmd`, `.ps1`; `eol=lf` estrito em scripts POSIX, Lua, Markdown e configs compartilhadas.
- **Execução:** `PYTHONPYCACHEPREFIX` redirecionado para `%LOCALAPPDATA%\cache\pycache` / `$XDG_CACHE_HOME`.

---

## 3. Pacotes, Virtualização & WSL2

- **Gerenciadores:** `winget`, `scoop` e `choco` (orquestrados em cascata por `Update-System` / `Update-Windows`).
- **Virtualização:** **Hyper-V** para VMs nativas (`wn` / `lx` / `fb`) e **WSL2** (`wsl.exe --update`) para runtimes Linux integrados.
- **Antigravity CLI:** `agy.cmd` / `agy.exe` resolvido dinamicamente sem depender de hardcode de drive.
