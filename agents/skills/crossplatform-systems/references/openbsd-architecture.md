# 🐡 OpenBSD Architecture & Ecosystem Deep Dive

> Referência técnica para OpenBSD: `pledge`/`unveil`, `/bin/ksh`, `doas`, `pf(4)`, `vmm(4)` e `pkg_add`.

---

## 1. Segurança Nativa & Privilégios

- **Mitigações de Kernel:** `pledge(2)` (restrição de syscalls), `unveil(2)` (visibilidade de filesystem), `W^X` estrito e `KARL` (relinkagem aleatória do kernel no boot).
- **Elevação:** `doas(1)` nativo no base system (`/etc/doas.conf`, `permit persist :wheel`) — nunca assuma `sudo` instalado.
- **Shell Base:** `/bin/ksh` (pdksh OpenBSD) integra a **Classe Ouro** do `Universal Shell` com suporte a `local`; escapes em prompts usam byte `\x01` explícito.

---

## 2. Base System, Pacotes & Serviços

- **Separação:** Base system (`/bin`, `/sbin`, `/usr/bin`, `/usr/sbin`) vs ports/pacotes em `/usr/local`.
- **Atualizações:** Errata binária do base system via `syspatch`; pacotes de terceiros via `pkg_add -u` e limpeza de órfãos com `pkg_delete -a`.
- **Serviços (`rcctl`):** `rcctl enable svc`, `rcctl start svc`, configuração em `/etc/rc.conf.local`.

---

## 3. Rede (`pf`), Console (`wscons`) & Virtualização (`vmm`)

- **Firewall (`pf(4)`):** `/etc/pf.conf`, âncoras efêmeras `pfctl -a dev/<nome>` e inspeção via `pflog0`.
- **Console (`wscons(4)`):** `/dev/ttyC0`–`/dev/ttyCfg`, `wsconsctl`.
- **Hipervisor (`vmm(4)` / `vmd`):** Gerenciado via `vmctl` (`vmctl start`, `vmctl stop`, `vmctl console`, `vmctl status`) com console serial nativo (`com0`).
