# Stacks Bare-Metal por Plataforma (FreeBSD, Linux, illumos e OpenBSD)

## FreeBSD: Armazenamento, Jails e OCI

No ecossistema FreeBSD, a soberania de infraestrutura baseia-se em OpenZFS integrado ao kernel, conteinerização de altíssima densidade via Jails e compatibilidade OCI nativa.

### Jails VNET & Bastille

As **Jails** isolam processos, sistemas de arquivos e pilhas de rede compartilhando o kernel do host com overhead virtualmente nulo:

1. **VNET (Virtual Network Stack):** Cada Jail possui interface virtual (`epair`), tabela de roteamento e regras de `pf` independentes.
2. **Bastille:** Automação declarativa de Jails:
    ```sh
    bastille bootstrap <release>
    bastille create -V app-server <release> 10.0.0.10/24 vnet0
    bastille start app-server
    bastille cmd app-server pkg install -y go git
    ```

### Podman Nativo e Containers OCI (`runj`)

O FreeBSD executa `podman` nativamente mapeando especificações OCI diretamente para Jails via runtime `runj` e redes Netavark:

```sh
pkg install podman
podman pull freebsd/freebsd-runtime:latest
podman run --rm -it freebsd/freebsd-runtime:latest uname -a
```

### Firewall `pf` Moderno

Sintaxe inline com tradução `nat-to` e redirecionamento `rdr-to`:

```pf
pass out on $ext_if inet from !($ext_if) to any nat-to ($ext_if)
pass in on $ext_if proto tcp to any port 80 rdr-to 10.0.0.10 port 8080
```

### OpenZFS, Snapshots & Boot Environments (`bectl`)

```sh
zfs snapshot zroot/data@backup_today
zfs send -i zroot/data@backup_yesterday zroot/data@backup_today | ssh backup-node zfs receive pool/replica
bectl create pre-upgrade
bectl activate pre-upgrade
```

- Use `/usr/libexec/flua` (`libucl`, `jail(3lua)`, `lposix`) para automação leve integrada ao sistema base.

## Linux: Virtualização, Podman e Incus

No Linux, a soberania de infraestrutura apoia-se em conteinerização sem daemon (Podman), virtualização aberta com Proxmox VE, containers de sistema Incus/LXC e observabilidade eBPF.

### Podman Rootless & Quadlets (`systemd`)

1. **Rootless por Padrão:** Containers executam sem privilégios de root via `subuid`/`subgid` (com `:Z` para rotulagem SELinux):
    ```sh
    podman run -d --name web -p 8080:8080 -v ./data:/data:Z ghcr.io/org/web:latest
    ```
2. **Quadlets Declarativos (`~/.config/containers/systemd/api.container`):**

    ```ini
    [Unit]
    Description=API Microservice
    After=network-online.target

    [Container]
    Image=ghcr.io/org/api:latest
    PublishPort=8080:8080
    Volume=%h/data:/data:Z

    [Install]
    WantedBy=default.target
    ```

    Gerencie via `systemctl --user daemon-reload && systemctl --user start api`.

### Containers de Sistema com Incus / LXC

Para ambientes que demandam um espaço de usuário completo com boot sub-segundo integrado a pools ZFS ou Btrfs:

```sh
incus launch images:debian/stable node-worker
incus exec node-worker -- apt update
```

### Proxmox VE & Observabilidade eBPF

- **Proxmox VE:** Unifica hipervisor **KVM** e containers **LXC** sobre clusters Ceph ou OpenZFS, com SDN e firewall integrado.
- **eBPF:** Auditoria contínua de rede, segurança em runtime e rastreamento de syscalls com overhead mínimo no kernel.

## illumos: Zones, SmartOS e Crossbow

A linhagem illumos (mantida por distribuições como **SmartOS** e **OmniOS CE**) prioriza isolamento multitenant, observabilidade profunda com DTrace e virtualização nativa de rede e storage.

### Solaris / illumos Zones & SmartOS

1. **Zonas Nativas & `lx-brand`:** Espaços isolados sobre o kernel único com alocação estrita de recursos e tradução direta de syscalls Linux quando necessário.
2. **Hipervisor sem Disco (SmartOS):** Execução do sistema operacional em RAM via PXE/mídia somente leitura, mantendo 100% dos discos dedicados ao pool ZFS (`zones`).
3. **Manifestos Declarativos (`vmadm`) & Supervisão SMF:**
    ```sh
    vmadm create -f instance.json
    vmadm list
    ```

### Virtualização de Rede com Crossbow

O subsistema **Crossbow** implementa virtualização de rede diretamente na camada de driver:

```sh
dladm create-vnic -l igb0 -m auto -p maxbw=1G vnic_app0
```

- **Etherstubs:** Switches virtuais em memória de kernel para isolamento e roteamento entre Zonas locais sem tráfego físico externo.
- **Hiperconvergência:** Combina Zones/Bhyve VMM com ZFS e Crossbow em arquitetura totalmente aberta e auditável.

## OpenBSD: Borda, Roteamento e Bastions

O OpenBSD atua como camada defensiva primária para roteadores de borda, concentradores VPN, balanceadores TLS e firewalls determinísticos.

### Firewall Packet Filter (`pf`)

```pf
set skip on lo
block drop all
pass in on egress proto tcp to port { 22 80 443 } modulate state (max-src-conn 50, max-src-conn-rate 15/5)
pass out on egress modulate state
```

### Confinamento de Processos: `pledge` & `unveil`

- **`pledge(2)`:** Restringe em tempo de execução o subconjunto de syscalls permitidas ao processo (ex.: `stdio`, `rpath`, `inet`).
- **`unveil(2)`:** Oculta o restante da árvore de diretórios do processo, impedindo acesso a arquivos fora dos caminhos explicitamente liberados.

### Roteamento & Proxies Nativos

- **`relayd`:** Proxy reverso e balanceador de carga com terminação TLS e checagens de saúde integradas.
- **`bgpd` / `ospfd`:** Daemons nativos de roteamento dinâmico para interconexão BGP multihomed.
- **WireGuard (`wg`):** Túneis criptográficos integrados diretamente ao kernel para malhas privadas entre hosts.
