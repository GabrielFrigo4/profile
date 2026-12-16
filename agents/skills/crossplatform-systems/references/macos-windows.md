# Arquiteturas macOS e Windows

## macOS (Darwin / XNU)

> Referência técnica para Darwin/XNU, Homebrew Apple Silicon vs Intel, userland BSD e virtualização HVF.

### 1. Kernel XNU, Userland BSD & Prefixos

- **Kernel & Eventos:** XNU (Mach + BSD), multiplexação via `kqueue(2)` / `kevent(2)`.
- **Homebrew:**
    - Apple Silicon (`arm64`): `/opt/homebrew/bin`, `/opt/homebrew/opt/...`
    - Intel (`x86_64`): `/usr/local/bin`, `/usr/local/opt/...`
    - Sempre resolva prefixos dinamicamente (`command -v brew` / `brew --prefix`), nunca fixe `/usr/local`.
- **Userland BSD vs GNU:** Ferramentas nativas (`stat -f`, `sed -i ''`, `ls -G`) diferem das extensões GNU (`gstat`, `gsed`, `gls`). Em modo `default`/`bsd`, diretórios `gnubin` nunca precedem ferramentas do sistema no `$PATH`.

### 2. Serviços, GUI & Snapshots

- **Supervisor:** `launchd` (`launchctl bootstrap` / `launchctl kickstart`), sem `systemd`.
- **GUI & Teclado:** `mac-command-modifier` (`meta`), `mac-option-modifier` (`super`), fontes via CoreText / HarfBuzz.
- **Pontos de Restauração:** Time Machine local snapshots (`tmutil localsnapshot`, `tmutil listlocalsnapshots /`, `tmutil deletelocalsnapshots`).

### 3. Pacotes & Virtualização

- **Pacotes:** Homebrew (`brew update && brew upgrade`, Casks para apps GUI) + Mac App Store (`mas upgrade`).
- **VMs & Containers:** QEMU com aceleração nativa **`-accel hvf`** (Hypervisor.framework) e `OrbStack` / `Lima` / `Colima` para containers Linux.

## Windows (Win32 / MSYS2)

> Referência técnica para interoperabilidade Win32, MSYS2 UCRT64, suíte tripartite de shells, Hyper-V e WSL2.

### 1. Subsistemas & Suíte Tripartite de Shells

O ecossistema trata o Windows como cidadão de primeira classe em 4 camadas integradas:

- **MSYS2 (`UCRT64`):** Toolchain POSIX/GCC moderno (`pacman -Syu`), `git`, `bash`, `zsh`, symlinks NTFS nativos (`MSYS=winsymlinks:nativestrict`).
- **PowerShell moderno (`pwsh`):** Perfil modular em `Documents\PowerShell` (ou `WindowsPowerShell`), funções `Update-*`, `Set-Alias -Force -Option AllScope`.
- **NuShell (`nu`):** `$env.PATH` sincronizado com Win32 `Path` e `$env.ENV_CONVERSIONS`.
- **CMD + Clink:** `autorun.cmd`, `doskey` e scripts Lua (`profile.lua`, `lib/update.lua`) com fallback transparente.

### 2. Sistema de Arquivos, EOL & Permissões

- **Junctions & Symlinks:** Use `mklink /J` (junctions) ou symlinks nativos sem exigir privilégios elevados quando Developer Mode estiver ativo; nunca duplique diretórios como `~/.vim` (`vimfiles`).
- **Finais de Linha (`.gitattributes`):** `eol=crlf` apenas em `.bat`, `.cmd`, `.ps1`; `eol=lf` estrito em scripts POSIX, Lua, Markdown e configs compartilhadas.
- **Execução:** `PYTHONPYCACHEPREFIX` redirecionado para `%LOCALAPPDATA%\cache\pycache` / `$XDG_CACHE_HOME`.

### 3. Pacotes, Virtualização & WSL2

- **Gerenciadores:** `winget`, `scoop` e `choco` (orquestrados em cascata por `Update-System` / `Update-Windows`).
- **Virtualização:** **Hyper-V** para VMs nativas (`wn` / `lx` / `fb`) e **WSL2** (`wsl.exe --update`) para runtimes Linux integrados.
- **Antigravity CLI:** `agy.cmd` / `agy.exe` resolvido dinamicamente sem depender de hardcode de drive.
