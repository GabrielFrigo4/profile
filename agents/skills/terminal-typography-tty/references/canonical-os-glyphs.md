# Matriz Canônica de Glifos de Sistemas & Terminal

Esta referência estabelece a tabela oficial de correspondência entre sistemas operacionais, distribuições, emissores semânticos (`_ui_*`), elementos de controle de versão (VCS) e seus glifos vetoriais canônicos no ecossistema soberano.

As fontes executáveis sincronizadas com esta matriz são `Shell/core/ui.sh` (`_ui_os_icon`) e `Template/.scripts/_ui.py` (`OS_ICONS` e `STATUS_GLYPHS`, propagado em modo _opt-in_ via `# template:sync`).

## Sistemas Operacionais & Núcleos

| Sistema / Família                   | Glifo | Nome Nerd Fonts       | Codepoint | Família Primária       | Fallback ASCII  |
| :---------------------------------- | :---: | :-------------------- | :-------- | :--------------------- | :-------------- |
| **Linux (Tux)**                     | ` `  | `nf-linux-tux`        | `U+F31A`  | Font Logos             | `[LINUX]`       |
| **Android**                         | ` `  | `nf-fa-android`       | `U+F17B`  | FontAwesome            | `[ANDROID]`     |
| **FreeBSD**                         | ` `  | `nf-linux-freebsd`    | `U+F30C`  | Font Logos             | `[BSD]`         |
| **GhostBSD**                        | ` `  | `nf-linux-freebsd`    | `U+F30C`  | Font Logos             | `[GHOSTBSD]`    |
| **NomadBSD**                        | ` `  | `nf-linux-freebsd`    | `U+F30C`  | Font Logos             | `[NOMADBSD]`    |
| **OpenBSD**                         | ` `  | `nf-linux-openbsd`    | `U+F328`  | Font Logos             | `[BSD]`         |
| **NetBSD**                          | ` `  | `nf-fa-flag`          | `U+F024`  | FontAwesome            | `[BSD]`         |
| **DragonFly BSD**                   | ` `  | `nf-fae-butterfly`    | `U+E28E`  | Font Awesome Extension | `[BSD]`         |
| **illumos**                         | ` `  | `nf-linux-illumos`    | `U+F326`  | Font Logos             | `[ILLUMOS]`     |
| **OmniOS**                          | ` `  | `nf-linux-illumos`    | `U+F326`  | Font Logos             | `[OMNIOS]`      |
| **SmartOS**                         | ` `  | `nf-linux-illumos`    | `U+F326`  | Font Logos             | `[SMARTOS]`     |
| **OpenIndiana**                     | ` `  | `nf-linux-illumos`    | `U+F326`  | Font Logos             | `[OPENINDIANA]` |
| **Solaris/SunOS**                   | `󰖨 `  | `nf-md-weather_sunny` | `U+F05A8` | Material Design        | `[SOLARIS]`     |
| **macOS / Darwin**                  | ` `  | `nf-linux-apple`      | `U+F302`  | Font Logos             | `[MAC]`         |
| **Windows (11+ / build >= 22000)**  | ` `  | `nf-custom-windows`   | `U+E62A`  | Seti-UI + Custom       | `[WIN]`         |
| **Windows (<= 10 / build < 22000)** | ` `  | `nf-fa-windows`       | `U+F17A`  | FontAwesome            | `[WIN]`         |
| **UNIX Genérico / AIX**             | ` `  | `nf-dev-unix`         | `U+E8CC`  | Devicons               | `[UNIX]`        |

## Distribuições Linux

| Distribuição        | Glifo | Nome Nerd Fonts         | Codepoint | Família Primária | Fallback ASCII |
| :------------------ | :---: | :---------------------- | :-------- | :--------------- | :------------- |
| **Alpine Linux**    | ` `  | `nf-linux-alpine`       | `U+F300`  | Font Logos       | `[ALPINE]`     |
| **Arch Linux**      | ` `  | `nf-linux-arch`         | `U+F303`  | Font Logos       | `[ARCH]`       |
| **Debian**          | ` `  | `nf-linux-debian`       | `U+F306`  | Font Logos       | `[DEBIAN]`     |
| **Devuan**          | ` `  | `nf-linux-devuan`       | `U+F307`  | Font Logos       | `[DEVUAN]`     |
| **Fedora**          | ` `  | `nf-linux-fedora`       | `U+F30A`  | Font Logos       | `[FEDORA]`     |
| **Gentoo**          | ` `  | `nf-linux-gentoo`       | `U+F30D`  | Font Logos       | `[GENTOO]`     |
| **NixOS**           | ` `  | `nf-linux-nixos`        | `U+F313`  | Font Logos       | `[NIXOS]`      |
| **openSUSE / SLES** | ` `  | `nf-linux-opensuse`     | `U+F314`  | Font Logos       | `[SUSE]`       |
| **Raspbian**        | ` `  | `nf-linux-raspberry_pi` | `U+F315`  | Font Logos       | `[RPI]`        |
| **Red Hat (RHEL)**  | ` `  | `nf-linux-redhat`       | `U+F316`  | Font Logos       | `[RHEL]`       |
| **Rocky Linux**     | ` `  | `nf-linux-rocky`        | `U+F32B`  | Font Logos       | `[ROCKY]`      |
| **Ubuntu**          | ` `  | `nf-linux-ubuntu`       | `U+F31B`  | Font Logos       | `[UBUNTU]`     |
| **Void Linux**      | ` `  | `nf-linux-void`         | `U+F32E`  | Font Logos       | `[VOID]`       |

Distribuições adicionais presentes no mapa executável (`_ui_os_icon` e `OS_ICONS`): `alma`/`almalinux` (`U+F31D`), `amzn`/`amazon` (`U+F270`), `artix` (`U+F31F`), `azurelinux`/`mariner` (`U+F0805`), `cachyos` (`U+F385`), `centos` (`U+F304`), `elementary` (`U+F309`), `endeavouros` (`U+F322`), `garuda` (`U+F06D3`), `guix` (`U+F325`), `kali` (`U+F327`), `kubuntu` (`U+F333`), `linuxmint`/`mint` (`U+F30E`), `lubuntu` (`U+F364`), `mageia` (`U+F310`), `manjaro` (`U+F312`), `mx` (`U+F33F`), `neon` (`U+F331`), `nobara` (`U+F380`), `ol`/`oracle` (`U+F0337`), `openwrt` (`U+F382`), `parrot` (`U+F329`), `pop` (`U+F32A`), `puppy` (`U+F341`), `qubes` (`U+F342`), `slackware` (`U+F318`), `solus` (`U+F32D`), `tails` (`U+F343`), `xubuntu` (`U+F368`), `zorin` (`U+F32F`).

## Status Semântico (`_ui_*`)

Todos os helpers `_ui_*` utilizam glifos vetoriais BMP (sem seletor de variação `U+FE0F` nem pares substitutos UTF-16) no modo PTY rico e degradam para rótulos ASCII nos demais modos:

| Helper     | Glifo PTY | Nome / Origem                | Codepoint | Cor ANSI          | Fallback ASCII | Stream   |
| :--------- | :-------: | :--------------------------- | :-------- | :---------------- | :------------- | :------- |
| `_ui_step` |   `==>`   | ASCII                        | `U+003D`  | Ciano (`1;36`)    | `==>`          | `stdout` |
| `_ui_sub`  |    `↳`    | Downwards Arrow Tip Right    | `U+21B3`  | Azul (`1;34`)     | `->`           | `stdout` |
| `_ui_ok`   |    `✔`    | Heavy Check Mark             | `U+2714`  | Verde (`1;32`)    | `OK`           | `stdout` |
| `_ui_warn` |    ``    | `nf-fa-exclamation_triangle` | `U+F071`  | Amarelo (`1;33`)  | `WARN`         | `stderr` |
| `_ui_err`  |    `✘`    | Heavy Ballot X               | `U+2718`  | Vermelho (`1;31`) | `FAIL`         | `stderr` |
| `_ui_info` |    ``    | `nf-fa-circle_info`          | `U+F05A`  | Magenta (`1;35`)  | `INFO`         | `stdout` |

## VCS & Estado do Shell

| Elemento Semântico    | Glifo | Nome Nerd Fonts     | Codepoint | Finalidade                           |
| :-------------------- | :---: | :------------------ | :-------- | :----------------------------------- |
| **Branch Git / Got**  | ` `  | `nf-oct-git_branch` | `U+F418`  | Identificação de branch ativa        |
| **Working Tree Suja** |  `*`  | ASCII Asterisco     | `U+002A`  | Indicador de alterações pendentes    |
| **Sucesso / Retorno** |  `✔`  | Heavy Check Mark    | `U+2714`  | Retorno com status zero (`$? = 0`)   |
| **Falha / Erro**      |  `✘`  | Heavy Ballot X      | `U+2718`  | Retorno com erro (`$? != 0`)         |
| **Privilégio Root**   | `⚡`  | High Voltage Sign   | `U+26A1`  | Execução como superusuário (`UID 0`) |
| **Shell Interativo**  | ` `  | `nf-oct-terminal`   | `U+F489`  | Indicador de shell ativo no prompt   |

## Regra de Degradação (PTY / TTY Puro / Pipe)

Os emissores semânticos de UI (`core/ui.sh`, `.scripts/ui.sh`, `_ui.py`, `ui.fish`, `config.nu`, `profile.ps1`, `lib/archive.ps1`, `profile.lua` e `aweshell.el`) aplicam despacho de capacidades em tempo de execução (estilo `IFUNC`), separando cor ANSI (`_ui_has_color`) de glifos vetoriais (`_ui_has_icons`):

- **PTY com Nerd Font (`rich`):** emite cor ANSI e glifos vetoriais semânticos (`✔`, ``, `✘`, ``, `↳`, `──`).
- **TTY puro (`ansi`: `FORCE_RAW_TTY=1`, `RAW_TTY=1`, `LC_RAW_TTY=1`, `UNIVERSAL_RAW_TTY=1`, `NO_ICONS=1` ou `TERM` em `linux`, `cons25*`, `wvt25*`, `wsvt*`, `vt[0-9]*`):** mantém cor ANSI 16 e substitui glifos pelos equivalentes ASCII (`OK`, `WARN`, `FAIL`, `INFO`, `->`, `--`). Valores explícitos `0`/`false`/`no` em `RAW_TTY`, `LC_RAW_TTY` ou `UNIVERSAL_RAW_TTY` têm precedência sobre `1`/`true`/`yes` e sobre heurísticas de `TERM` (mas não sobre `FORCE_RAW_TTY`).
- **Pipe, redirecionamento, `NO_COLOR`, `CLICOLOR=0` ou `TERM=dumb` (`plain`):** emite apenas texto ASCII puro, sem escapes ANSI nem glifos.
- **Omissão de ícone de SO em TTY puro/pipe:** `_ui_os_icon <id>` e `os_icon()` retornam string vazia fora do modo `rich` (salvo com `--raw` / `raw=True` para cache de prompt), evitando rótulos redundantes quando o nome já é impresso (por exemplo, `1:debian` em vez de `[DEBIAN] debian`).
