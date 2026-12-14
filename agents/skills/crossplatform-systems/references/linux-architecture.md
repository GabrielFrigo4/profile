# 🐧 Linux Architecture & Ecosystem Deep Dive

> Referência técnica para neutralidade de init, I/O de alta performance, containers/VMs e multi-distro em ambientes Linux.

---

## 1. Neutralidade de Init & Service Managers

Scripts e automações jamais devem assumir `systemd` como único PID 1:

| Init / Supervisor | Distribuições Típicas                   | Comando de Serviço           |
| :---------------- | :-------------------------------------- | :--------------------------- |
| **systemd**       | Debian, Ubuntu, Fedora, Rocky, Arch     | `systemctl enable --now svc` |
| **OpenRC**        | Devuan, Alpine, Gentoo                  | `rc-service svc start`       |
| **runit**         | Void Linux                              | `sv up svc`                  |
| **s6 / SysVinit** | Chimera, containers minimalistas, antiX | `service svc start`          |

---

## 2. Kernel, I/O & Console Virtual

- **Multiplexação:** `epoll(7)` e `io_uring` (evite depender exclusivamente de `io_uring` em containers restritos por seccomp).
- **Console (`fbcon`):** Até 63 VTs (`/dev/tty1`–`/dev/tty63`), paleta CGA/VGA reprogramável via `/sys/module/vt/parameters/default_{red,grn,blu}` ou sequências OSC `\e]P0...`.
- **Gráficos:** Wayland (`XDG_RUNTIME_DIR` + `/run/user/$UID/bus`) e X11 (`/tmp/.X11-unix`), aceleração VA-API Intel (`LIBVA_DRIVER_NAME=iHD`).

---

## 3. Gerenciadores de Pacotes, Containers & VMs

- **Sistema:** `pacman` (Arch), `apt` (Debian/Ubuntu), `dnf`/`tdnf` (Fedora/Rocky/Azure), `zypper` (openSUSE), `xbps-install` (Void), `apk` (Alpine), `emerge` (Gentoo), `nix` (NixOS).
- **Extras:** `paru`/`yay` (AUR), `flatpak`, `snap`, Linuxbrew (`/home/linuxbrew/.linuxbrew`).
- **Virtualização:** KVM/QEMU via `libvirt`/`virsh` (VMs) e **Incus** / Podman (containers `systemd` nativos como Debian, Rocky e Alpine).
