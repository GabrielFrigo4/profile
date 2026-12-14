# 🚩 NetBSD Architecture & Ecosystem Deep Dive

> Referência técnica para NetBSD: `pkgsrc` (`/usr/pkg`), `nvmm(4)` + QEMU, `wscons` e armadilhas de shell POSIX.

---

## 1. `pkgsrc`, Hierarquia `/usr/pkg` & Serviços

- **Base vs Terceiros:** Sistema base em `/bin`, `/sbin`, `/usr/bin`, `/usr/sbin`; todos os pacotes `pkgsrc` residem em **`/usr/pkg`** (`/usr/pkg/bin`, `/usr/pkg/etc`, `/usr/pkg/include`, `/usr/pkg/lib`).
- **Gerenciador Binário (`pkgin`):** `pkgin -y update && pkgin -y upgrade`, limpeza com `pkgin -y autoremove && pkgin -y clean`.
- **Serviços (`rc.d`):** `/etc/rc.conf` e `/etc/rc.d/<servico> start|restart|status` (sem `systemctl`).

---

## 2. Shell Base vs Classe Ouro

- O `/bin/sh` nativo do NetBSD é um `ash` POSIX restrito sem suporte completo a todas as extensões interativas da **Classe Ouro** (`zsh`, `bash`, FreeBSD `sh`, OpenBSD `ksh`).
- **Diretiva:** Em runtime interativo no NetBSD, provisione `zsh` ou `bash` via `pkgin`; em scripts de setup/boot cru, evite depender de recursos avançados no `/bin/sh` nativo.

---

## 3. Kernel (`kqueue`), Console & Virtualização (`nvmm`)

- **Eventos & Console:** `kqueue(2)` / `kevent(2)`; console `wscons` (`/dev/ttyE*`).
- **Hipervisor (`nvmm(4)`):** Aceleração de hardware nativa via **`qemu-system-x86_64 -accel nvmm`** (com fallback TCG se dentro de VM sem nested virt).
- **Flags & Portabilidade:** `stat -f` (BSD), `sed -i ''`, sem `grep -P` ou `readlink -f` garantidos no base antigo (prefira `realpath` / POSIX `cd -P && pwd -P`).
