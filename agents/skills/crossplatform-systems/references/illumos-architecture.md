# ☀️ illumos Architecture & Ecosystem Deep Dive

> Referência técnica para illumos (OmniOS / SmartOS / OpenIndiana): SMF, IPS (`pkg`), Zones/LX-Zones, Bhyve (`zadm`), `beadm` e `ksh93`.

---

## 1. Kernel, Eventos & Observabilidade

- **Eventos Assíncronos:** Portas de eventos `port_create(3C)` / `port_get(3C)` (equivalente a `kqueue`/`epoll`).
- **Observabilidade:** **DTrace** nativo no kernel e userland (`dtrace -n ...`), `kstat`, `prstat`, `dladm` e `ipadm`.
- **ZFS & Boot Environments:** `beadm create`, `beadm activate`, `beadm destroy` para checkpoints atômicos antes de alterações de sistema.

---

## 2. Userland Dual (`/usr/gnu/bin` vs Nativo) & Shells

- **Userland:** Utilitários POSIX/SVR4 nativos em `/usr/bin` (`ps -ef`, `stat`, `sed`) vs. ferramentas GNU em `/usr/gnu/bin`. Nunca coloque `/usr/gnu/bin` na frente do `$PATH` padrão.
- **Shells:** `/bin/ksh93` nativo do illumos rejeita sintaxe como `local` em funções `fn()`; ele fica **fora de escopo** para o runtime interativo (use `zsh` ou `bash` via `pkg`).

---

## 3. Pacotes, SMF, Zones & Bhyve (`zadm`)

- **Pacotes:** `pkg refresh && pkg update` (IPS no OmniOS/OpenIndiana) ou `pkgin` (SmartOS).
- **Serviços (SMF):** `svcs`, `svcadm enable -s svc`, `svcadm restart svc`, `svccfg`.
- **Containers & VMs:**
    - **Zones / LX-zones (`ilc` / `lxc`):** `zonecfg` / `zoneadm` + Crossbow VNICs (`dladm create-vnic`); LX-zones rodam userland Linux (Devuan/Alpine OpenRC, sem `systemd`).
    - **Bhyve (`zadm`):** Gerenciamento declarativo de VMs KVM/Bhyve sobre ZFS (`zadm create`, `zadm start`, `zadm console`).
