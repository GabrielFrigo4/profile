# Mutação Dirigida, 2 Tiers de Execução e Gate Dual de Latência (`bsh`)

## 1. Protocolo de Mutação Dirigida

Todo auditor, linter, parser ou validador de contrato deve possuir testes que **injetam mutações reais** na entrada ou na IR compilada e exigem falha explícita:

- Remover uma flag ou alias obrigatório -> auditor DEVE falhar.
- Duplicar comando ou injetar flag órfã -> auditor DEVE falhar.
- Alterar permissões de cofre (`0644` em vez de `0600`) ou vazar ANSI em pipe -> suíte DEVE falhar.
- Simular comando que retorna exit `0` com `ERROR:` na saída (ex.: `gem update`) -> wrapper DEVE falhar ruidosamente.

## 2. Execução em 2 Tiers

| Tier                                 | Comando          | Orçamento        | Conteúdo                                                                                                            |
| :----------------------------------- | :--------------- | :--------------- | :------------------------------------------------------------------------------------------------------------------ |
| **Rápido (Obrigatório)**             | `make test`      | `< 15s` local    | Invariantes em memória, corpus adversarial, mutação dirigida, PTY vs pipe e regressões determinísticas (seed fixa). |
| **Profundo (Pré-release / Noturno)** | `make test-deep` | Sem trava rígida | Fuzz expandido com múltiplas seeds, matriz combinatória ampla (`itertools.product`) e E2E com ambientes reais.      |

## 3. Gate Dual para Latência de Boot do Shell (`bsh`)

Para proteger o boot do shell em todos os 7 SOs sem falsos positivos em VMs emuladas de CI (OpenBSD, NetBSD, illumos, Windows MSYS2):

1. **Camada 1 — Invariante Estrutural Determinístico (0% flakiness, Hard Gate em `pre-commit` e nos 7 SOs):**
    - Exigir `returncode == 0` e `stderr` vazio em `<shell> -i -c exit` (elimina falso negativo "crash = ULTRA").
    - Contar invocações externas no hot path de boot: `python3 == 0`, `git == 0` fora de cache e total de forks `<= budget_os`.
2. **Camada 2 — Delta Pareado A/B (`T_cfg - T_bare`):**
    - Intercalar medições `(T_bare_i, T_cfg_i)` usando shell limpo (`zsh -f`, `bash --norc --noprofile`, `sh`/`ksh` sem `ENV`) para cancelar CPU steal e custo base da VM.
    - Avaliar `median(delta)` contra teto local rígido e contra razão calibrada `delta <= max(floor_os, K * median(T_bare))` em VMs lentas de CI.
