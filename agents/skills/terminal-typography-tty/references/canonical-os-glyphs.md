# Matriz Canônica de Glifos de Sistemas & Terminal

Esta referência estabelece a tabela oficial de correspondência entre sistemas operacionais, distribuições, elementos de controle de versão (VCS) e seus glifos vetoriais canônicos no ecossistema soberano.

## Sistemas Operacionais & Núcleos

| Sistema / Família   | Glifo | Nome Nerd Fonts           | Codepoint | Família Primária | Fallback ASCII  |
| :------------------ | :---: | :------------------------ | :-------- | :--------------- | :-------------- |
| **Linux (Tux)**     | ` `  | `nf-linux-tux`            | `U+F31A`  | Font Logos       | `[LINUX]`       |
| **FreeBSD**         | ` `  | `nf-linux-freebsd`        | `U+F30C`  | Font Logos       | `[BSD]`         |
| **GhostBSD**        | ` `  | `nf-linux-freebsd`        | `U+F30C`  | Font Logos       | `[GHOSTBSD]`    |
| **NomadBSD**        | ` `  | `nf-linux-freebsd`        | `U+F30C`  | Font Logos       | `[NOMADBSD]`    |
| **OpenBSD**         | ` `  | `nf-linux-openbsd`        | `U+F328`  | Font Logos       | `[BSD]`         |
| **NetBSD**          | ` `  | `nf-fa-flag`              | `U+F024`  | FontAwesome      | `[BSD]`         |
| **DragonFly BSD**   | ` `  | `nf-custom-dragonfly_bsd` | `U+EEF8`  | Custom PUA       | `[BSD]`         |
| **illumos**         | ` `  | `nf-linux-illumos`        | `U+F326`  | Font Logos       | `[ILLUMOS]`     |
| **OmniOS**          | ` `  | `nf-linux-illumos`        | `U+F326`  | Font Logos       | `[OMNIOS]`      |
| **SmartOS**         | ` `  | `nf-linux-illumos`        | `U+F326`  | Font Logos       | `[SMARTOS]`     |
| **OpenIndiana**     | ` `  | `nf-linux-illumos`        | `U+F326`  | Font Logos       | `[OPENINDIANA]` |
| **Solaris/SunOS**   | `󰖨 `  | `nf-md-weather_sunny`     | `U+F05A8` | Material Design  | `[SOLARIS]`     |
| **macOS / Darwin**  | ` `  | `nf-linux-apple`          | `U+F302`  | Font Logos       | `[MAC]`         |
| **Windows / MSYS2** | ` `  | `nf-custom-windows`       | `U+E62A`  | Custom PUA       | `[WIN]`         |
| **UNIX Genérico**   | ` `  | `nf-md-server_network`    | `U+E8CC`  | Material Design  | `[UNIX]`        |

## Distribuições Linux

| Distribuição       | Glifo | Nome Nerd Fonts         | Codepoint | Família Primária | Fallback ASCII |
| :----------------- | :---: | :---------------------- | :-------- | :--------------- | :------------- |
| **Alpine Linux**   | ` `  | `nf-linux-alpine`       | `U+F300`  | Font Logos       | `[ALPINE]`     |
| **Arch Linux**     | ` `  | `nf-linux-arch`         | `U+F303`  | Font Logos       | `[ARCH]`       |
| **Debian**         | ` `  | `nf-linux-debian`       | `U+F306`  | Font Logos       | `[DEBIAN]`     |
| **Devuan**         | ` `  | `nf-linux-devuan`       | `U+F307`  | Font Logos       | `[DEVUAN]`     |
| **Fedora**         | ` `  | `nf-linux-fedora`       | `U+F30A`  | Font Logos       | `[FEDORA]`     |
| **Gentoo**         | ` `  | `nf-linux-gentoo`       | `U+F30D`  | Font Logos       | `[GENTOO]`     |
| **NixOS**          | ` `  | `nf-linux-nixos`        | `U+F313`  | Font Logos       | `[NIXOS]`      |
| **openSUSE**       | ` `  | `nf-linux-opensuse`     | `U+F314`  | Font Logos       | `[SUSE]`       |
| **Raspbian**       | ` `  | `nf-linux-raspberry_pi` | `U+F315`  | Font Logos       | `[RPI]`        |
| **Red Hat (RHEL)** | ` `  | `nf-linux-redhat`       | `U+F316`  | Font Logos       | `[RHEL]`       |
| **Rocky Linux**    | ` `  | `nf-linux-rocky`        | `U+F32B`  | Font Logos       | `[ROCKY]`      |
| **Ubuntu**         | ` `  | `nf-linux-ubuntu`       | `U+F31B`  | Font Logos       | `[UBUNTU]`     |
| **Void Linux**     | ` `  | `nf-linux-void`         | `U+F32E`  | Font Logos       | `[VOID]`       |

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

Os emissores semânticos de UI (`core/ui.sh`, `.scripts/ui.sh`, `_vm/ui.py`, `_archive/ui.py` e `ui.fish`) separam cor ANSI (`_ui_has_color`) de glifos/ícones (`_ui_has_icons`):

- **PTY com Nerd Font (`_ui_has_icons` verdadeiro):** emite cor ANSI e glifos vetoriais/ícones semânticos.
- **TTY puro (`RAW_TTY=1`, `LC_RAW_TTY=1`, `UNIVERSAL_RAW_TTY=1`, `FORCE_RAW_TTY=1`, `NO_ICONS=1` ou `TERM` em `linux`, `cons25*`, `wvt25*`, `wsvt*`, `vt[0-9]*`):** mantém cor ANSI e substitui glifos/emojis pelos equivalentes ASCII (`OK`, `WARN`, `FAIL`, `INFO`, `->`, `--`).
- **Pipe, redirecionamento ou `NO_COLOR`:** emite apenas texto ASCII puro, sem escapes ANSI nem glifos.
