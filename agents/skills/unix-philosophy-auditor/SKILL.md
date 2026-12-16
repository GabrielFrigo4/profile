---
name: unix-philosophy-auditor
description: "ATIVE para auditar arquitetura, CLIs e scripts contra os 22 Princípios UNIX e de soberania, além de projetar sistemas antifrágeis com auto-cura de permissões, cascata ativa XDG/FHS e padrões resilientes multi-shell; para limpeza de código e templates, use clean-code-refactor."
---

# Unix Philosophy Auditor & Antifragile Engineering

Avaliação crítica de arquitetura, CLIs, scripts e sistemas contra os **22 Princípios de Engenharia** (17 UNIX de Eric S. Raymond + 5 regras de soberania e antifragilidade), combinada com padrões práticos de auto-cura em tempo de execução e descoberta resiliente.

## Invariantes Operacionais

1. **Cânone sem duplicação:** para o texto integral dos 17 princípios UNIX originais, consulte `PRINCIPLES.md` na raiz do repositório; este núcleo concentra as 5 regras soberanas e o despacho de auditoria.
2. **Soberania e precedência local:** respeite `CLI` > `$VAR` > Projeto > `$HOME` > Sistema e prefira `doas` apenas quando `doas.conf` existir (`/etc/doas.conf`, `/usr/local/etc/doas.conf` ou `/usr/pkg/etc/doas.conf`); caso contrário, use `sudo`.
3. **Hermetismo e zero falha cega:** deletar `.agents/` (`rm -rf .agents`) preserva 100% da execução em produção; nunca injete flags vazias (`-i ""`) nem assuma caminhos fixos sem validar `[ -f "$VAR" ]`.

## As 5 Regras Soberanas (18 a 22)

|   #    | Princípio                       | Diretriz de Auditoria                                                                                                  |
| :----: | :------------------------------ | :--------------------------------------------------------------------------------------------------------------------- |
| **18** | **Soberania do Usuário**        | Honra a escolha do usuário (`doas` com `doas.conf` > `sudo`) e a precedência `CLI` > `$VAR` > Projeto > `$HOME` > Sys. |
| **19** | **Autonomia Reentrante**        | Opera autônomo isolado; ativa sinergias em silêncio quando integrado a outros repositórios.                            |
| **20** | **Hermetismo de Produção**      | Invariante `rm -rf .agents`. Zero acoplamento ou dependência de IA em runtime de produção.                             |
| **21** | **Desacoplamento Dev-Hub**      | Edições ocorrem na bancada (`<dev-hub>`), isolada do clone de runtime, exceto quando a bancada não existir.            |
| **22** | **Antifragilidade e Auto-Cura** | Cascata ativa de descoberta XDG/FHS, reparação silenciosa de permissões e adaptação dinâmica a perturbações.           |

## Espectro da Resiliência Sistêmica

| Dimensão               | Frágil                | Robusto                  | Antifrágil                                             |
| :--------------------- | :-------------------- | :----------------------- | :----------------------------------------------------- |
| **Localização**        | Caminho fixo          | Fallback estático rígido | Cascata ativa: Env → Projeto → XDG → FHS               |
| **Permissões POSIX**   | Aborta (`too open`)   | Pede ajuste manual       | Auto-cura silenciosa (`chmod 0600`) antes da invocação |
| **Estado de Sessão**   | Variável vazia quebra | Usa default estático     | Descobre recurso real e reexporta na sessão ativa      |
| **Encaminhamento CLI** | Alias rígido          | Função sem repasse       | Função repassando `"$@"`, `$args` ou `...$rest`        |
| **Falha de Recurso**   | Aborta com `-i ""`    | Retorna erro limpo       | Verifica vias alternativas (ex.: `ssh-agent`) antes    |

## Despacho de Módulos (`references/`)

| Objetivo                                                                                               | Módulo a carregar                                                          |
| :----------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------- |
| Executar auditoria ponto a ponto (8 checagens), formato de relatório e literatura canônica             | [`references/audit-checklist.md`](references/audit-checklist.md)           |
| Implementar os 5 pilares antifrágeis, exemplos multi-shell (`sh`, NuShell, PowerShell) e anti-patterns | [`references/antifragile-patterns.md`](references/antifragile-patterns.md) |

## Fluxo de Execução

1. **Classifique o pedido:** auditoria arquitetural → carregue `audit-checklist.md`; implementação resiliente ou multi-shell → carregue `antifragile-patterns.md` (ou ambos se o pedido cruzar os dois escopos).
2. **Inspecione o código real:** verifique ruído em `stdout`, ANSI em pipe (`! [ -t 1 ]`), falha precoce (`set -eu`), precedência local e validação física de caminhos.
3. **Entregue diagnóstico objetivo:** pontue `X / 22`, liste violações concretas com arquivo/linha e proponha ações corretivas diretas.
