# Arquiteturas Linux e illumos

## Linux

> Referência técnica para neutralidade de init, I/O de alta performance, containers/VMs e multi-distro em ambientes Linux.

### 1. Neutralidade de Init & Service Managers

Scripts e automações não devem assumir `systemd` como único PID 1:

| Init / Supervisor | Distribuições Típicas                   | Comando de Serviço           |
| :---------------- | :-------------------------------------- | :--------------------------- |
| **systemd**       | Debian, Ubuntu, Fedora, Rocky, Arch     | `systemctl enable --now svc` |
| **OpenRC**        | Devuan, Alpine, Gentoo                  | `rc-service svc start`       |
| **runit**         | Void Linux                              | `sv up svc`                  |
| **s6 / SysVinit** | Chimera, containers minimalistas, antiX | `service svc start`          |

### 2. Kernel, I/O & Console Virtual

- **Multiplexação:** `epoll(7)` e `io_uring` (evite depender exclusivamente de `io_uring` em containers restritos por seccomp).
- **Console (`fbcon`):** Até 63 VTs (`/dev/tty1`–`/dev/tty63`), paleta CGA/VGA reprogramável via `/sys/module/vt/parameters/default_{red,grn,blu}` ou sequências OSC `\e]P0...`.
- **Gráficos:** Wayland (`XDG_RUNTIME_DIR` + `/run/user/$UID/bus`) e X11 (`/tmp/.X11-unix`), aceleração VA-API Intel (`LIBVA_DRIVER_NAME=iHD`).

### 3. Gerenciadores de Pacotes, Containers & VMs

- **Sistema:** `pacman` (Arch), `apt` (Debian/Ubuntu), `dnf`/`tdnf` (Fedora/Rocky/Azure), `zypper` (openSUSE), `xbps-install` (Void), `apk` (Alpine), `emerge` (Gentoo), `nix` (NixOS).
- **Extras:** `paru`/`yay` (AUR), `flatpak`, `snap`, Linuxbrew (`/home/linuxbrew/.linuxbrew`).
- **Virtualização:** KVM/QEMU via `libvirt`/`virsh` (VMs) e **Incus** / Podman (containers `systemd` nativos como Debian, Rocky e Alpine).

## illumos

> Referência técnica para illumos (OmniOS / SmartOS / OpenIndiana): SMF, IPS (`pkg`), Zones/LX-Zones, Bhyve (`zadm`), `beadm` e `ksh93`.

### 1. Kernel, Eventos & Observabilidade

- **Eventos Assíncronos:** Portas de eventos `port_create(3C)` / `port_get(3C)` (equivalente a `kqueue`/`epoll`).
- **Observabilidade:** **DTrace** nativo no kernel e userland (`dtrace -n ...`), `kstat`, `prstat`, `dladm` e `ipadm`.
- **ZFS & Boot Environments:** `beadm create`, `beadm activate`, `beadm destroy` para checkpoints atômicos antes de alterações de sistema.

### 2. Userland Dual (`/usr/gnu/bin` vs Nativo) & Shells

- **Userland:** Utilitários POSIX/SVR4 nativos em `/usr/bin` (`ps -ef`, `stat`, `sed`) vs. ferramentas GNU em `/usr/gnu/bin`. Nunca coloque `/usr/gnu/bin` na frente do `$PATH` padrão.
- **Shells:** `/bin/ksh93` nativo do illumos rejeita sintaxe como `local` em funções `fn()`; ele fica **fora de escopo** para o runtime interativo (use `zsh` ou `bash` via `pkg`).

### 3. Pacotes, SMF, Zones & Bhyve (`zadm`)

- **Pacotes:** `pkg refresh && pkg update` (IPS no OmniOS/OpenIndiana) ou `pkgin` (SmartOS).
- **Serviços (SMF):** `svcs`, `svcadm enable -s svc`, `svcadm restart svc`, `svccfg`.
- **Containers & VMs:**
    - **Zones / LX-zones (`ilc` / `lxc`):** `zonecfg` / `zoneadm` + Crossbow VNICs (`dladm create-vnic`); LX-zones rodam userland Linux (Devuan/Alpine OpenRC, sem `systemd`).
    - **Bhyve (`zadm`):** Gerenciamento declarativo de VMs KVM/Bhyve sobre ZFS (`zadm create`, `zadm start`, `zadm console`).
