# Arquiteturas BSD (FreeBSD, OpenBSD e NetBSD)

## FreeBSD

> Referência técnica detalhada para integração, ciclo de lançamentos e particularidades do FreeBSD em projetos multiplataforma.

### 1. O Ciclo Oficial de Lançamentos (`freebsd.org`)

Conforme o processo de Release Engineering do The FreeBSD Project (<https://www.freebsd.org/releng/>):

| Track       | Descrição Técnica Oficial                                                 | Branch Git | Finalidade                                                    |
| :---------- | :------------------------------------------------------------------------ | :--------- | :------------------------------------------------------------ |
| **CURRENT** | Linha ativa de desenvolvimento de novas arquiteturas e mudanças no kernel | `main`     | Testes de vanguarda; não indicada para produção sem validação |
| **STABLE**  | Ramo estabilizado alimentado por _Merged From CURRENT_ (`MFC`)            | `stable/*` | Consolidação contínua rumo ao próximo corte de produção       |
| **RELEASE** | Versões oficiais de produção mantidas pelo _Security Officer_             | `releng/*` | Servidores, containers, Jails e estações de trabalho          |

### 2. Separação Canônica: Base System vs. `/usr/local`

- **Base System:** Reside em `/bin`, `/sbin`, `/usr/bin`, `/usr/sbin` e `/etc`.
- **Pacotes de Terceiros (`pkg` / Ports):** Instalados sob `/usr/local` (`/usr/local/bin`, `/usr/local/etc`, `/usr/local/include`, `/usr/local/lib`).
- **Diretiva:** Nunca force `#!/usr/bin/bash` ou `/usr/bin/python3`; adote `#!/usr/bin/env sh` e `#!/usr/bin/env <interpretador>`.

### 3. Utilitário `flua` no Base System (`/usr/libexec/flua`)

O interpretador Lua embutido no sistema base fornece módulos C nativos sem dependências externas:

- **`libucl`:** Parser/emissor UCL compatível com JSON e YAML.
- **`libjail` (`jail(3lua)`):** Gerenciamento programático de FreeBSD Jails.
- **`lfs` / `lposix`:** Travessia de arquivos, `fork`, `exec`, `wait`, sinais e descritores.
- **`libfreebsd` / `libhash`:** Consulta via `freebsd.kenv(3lua)` e somas de verificação.

### 4. Containers OCI (`runj`) & Packet Filter (`pf`)

- **Podman + `runj`:** Mapeia contêineres OCI para Jails nativas com redes Netavark (`freebsd/freebsd-runtime`, `freebsd-static`, `freebsd-dynamic`, `freebsd-toolchain`):
    ```sh
    podman run --rm -it freebsd/freebsd-runtime:latest uname -a
    ```
- **Packet Filter (`pf`):** Tradução inline (`nat-to`, `rdr-to`), tabelas persistentes (`table <spammers> persist`) e processamento SMP no kernel.

## OpenBSD

> Referência técnica para OpenBSD: `pledge`/`unveil`, `/bin/ksh`, `doas`, `pf(4)`, `vmm(4)` e `pkg_add`.

### 1. Segurança Nativa & Privilégios

- **Mitigações de Kernel:** `pledge(2)` (restrição de syscalls), `unveil(2)` (visibilidade de filesystem), `W^X` estrito e `KARL` (relinkagem aleatória do kernel no boot).
- **Elevação:** `doas(1)` nativo no base system (`/etc/doas.conf`, `permit persist :wheel`) — nunca assuma `sudo` instalado.
- **Shell Base:** `/bin/ksh` (pdksh OpenBSD) integra a **Classe Ouro** do `Universal Shell` com suporte a `local`; escapes em prompts usam byte `\x01` explícito.

### 2. Base System, Pacotes & Serviços

- **Separação:** Base system (`/bin`, `/sbin`, `/usr/bin`, `/usr/sbin`) vs ports/pacotes em `/usr/local`.
- **Atualizações:** Errata binária do base system via `syspatch`; pacotes de terceiros via `pkg_add -u` e limpeza de órfãos com `pkg_delete -a`.
- **Serviços (`rcctl`):** `rcctl enable svc`, `rcctl start svc`, configuração em `/etc/rc.conf.local`.

### 3. Rede (`pf`), Console (`wscons`) & Virtualização (`vmm`)

- **Firewall (`pf(4)`):** `/etc/pf.conf`, âncoras efêmeras `pfctl -a dev/<nome>` e inspeção via `pflog0`.
- **Console (`wscons(4)`):** `/dev/ttyC0`–`/dev/ttyCfg`, `wsconsctl`.
- **Hipervisor (`vmm(4)` / `vmd`):** Gerenciado via `vmctl` (`vmctl start`, `vmctl stop`, `vmctl console`, `vmctl status`) com console serial nativo (`com0`).

## NetBSD

> Referência técnica para NetBSD: `pkgsrc` (`/usr/pkg`), `nvmm(4)` + QEMU, `wscons` e armadilhas de shell POSIX.

### 1. `pkgsrc`, Hierarquia `/usr/pkg` & Serviços

- **Base vs Terceiros:** Sistema base em `/bin`, `/sbin`, `/usr/bin`, `/usr/sbin`; todos os pacotes `pkgsrc` residem em **`/usr/pkg`** (`/usr/pkg/bin`, `/usr/pkg/etc`, `/usr/pkg/include`, `/usr/pkg/lib`).
- **Gerenciador Binário (`pkgin`):** `pkgin -y update && pkgin -y upgrade`, limpeza com `pkgin -y autoremove && pkgin -y clean`.
- **Serviços (`rc.d`):** `/etc/rc.conf` e `/etc/rc.d/<servico> start|restart|status` (sem `systemctl`).

### 2. Shell Base vs Classe Ouro

- O `/bin/sh` nativo do NetBSD é um `ash` POSIX restrito sem suporte completo a todas as extensões interativas da **Classe Ouro** (`zsh`, `bash`, FreeBSD `sh`, OpenBSD `ksh`).
- **Diretiva:** Em runtime interativo no NetBSD, provisione `zsh` ou `bash` via `pkgin`; em scripts de setup/boot cru, evite depender de recursos avançados no `/bin/sh` nativo.

### 3. Kernel (`kqueue`), Console & Virtualização (`nvmm`)

- **Eventos & Console:** `kqueue(2)` / `kevent(2)`; console `wscons` (`/dev/ttyE*`).
- **Hipervisor (`nvmm(4)`):** Aceleração de hardware nativa via **`qemu-system-x86_64 -accel nvmm`** (com fallback TCG se dentro de VM sem nested virt).
- **Flags & Portabilidade:** `stat -f` (BSD), `sed -i ''`, sem `grep -P` ou `readlink -f` garantidos no base antigo (prefira `realpath` / POSIX `cd -P && pwd -P`).
