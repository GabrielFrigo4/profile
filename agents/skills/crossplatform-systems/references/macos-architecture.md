# 🍎 macOS Architecture & Ecosystem Deep Dive

> Referência técnica para Darwin/XNU, Homebrew Apple Silicon vs Intel, userland BSD e virtualização HVF.

---

## 1. Kernel XNU, Userland BSD & Prefixos

- **Kernel & Eventos:** XNU (Mach + BSD), multiplexação via `kqueue(2)` / `kevent(2)`.
- **Homebrew:**
    - Apple Silicon (`arm64`): `/opt/homebrew/bin`, `/opt/homebrew/opt/...`
    - Intel (`x86_64`): `/usr/local/bin`, `/usr/local/opt/...`
    - Sempre resolva prefixos dinamicamente (`command -v brew` / `brew --prefix`), nunca fixe `/usr/local`.
- **Userland BSD vs GNU:** Ferramentas nativas (`stat -f`, `sed -i ''`, `ls -G`) diferem das extensões GNU (`gstat`, `gsed`, `gls`). Em modo `default`/`bsd`, diretórios `gnubin` nunca precedem ferramentas do sistema no `$PATH`.

---

## 2. Serviços, GUI & Snapshots

- **Supervisor:** `launchd` (`launchctl bootstrap` / `launchctl kickstart`), sem `systemd`.
- **GUI & Teclado:** `mac-command-modifier` (`meta`), `mac-option-modifier` (`super`), fontes via CoreText / HarfBuzz.
- **Pontos de Restauração:** Time Machine local snapshots (`tmutil localsnapshot`, `tmutil listlocalsnapshots /`, `tmutil deletelocalsnapshots`).

---

## 3. Pacotes & Virtualização

- **Pacotes:** Homebrew (`brew update && brew upgrade`, Casks para apps GUI) + Mac App Store (`mas upgrade`).
- **VMs & Containers:** QEMU com aceleração nativa **`-accel hvf`** (Hypervisor.framework) e `OrbStack` / `Lima` / `Colima` para containers Linux.
