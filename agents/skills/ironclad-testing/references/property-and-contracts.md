# Property-Based Testing, Invariantes e Fuzz Determinístico (Stdlib Pura)

> Prevenir classes inteiras de defeitos testando o **universo do problema**, nunca hardcodando 50 instâncias triviais ("testar o primo 2 em vez dos primos"). Zero dependências externas: 100% Python `3.11+` stdlib e POSIX `sh`.

## 1. Anti-Padrões Proibidos ("Testes Primo 2")

- **Grep no código-fonte como teste funcional:** `grep -q` em scripts não prova comportamento; invoque a função real com stub controlado e valide `argv`, `stdout`, `stderr` e `returncode`.
- **Over-mocking tautológico:** substituir a lógica sob teste por mocks e verificar que o mock devolveu o que o teste acabou de passar.
- **Instâncias fixas para domínios infinitos:** testar `version_key`, parsers ou normalizadores com 3–5 strings fixas em vez de propriedades universais.
- **Ignorar `returncode` ou `stderr`:** um crash rápido nunca pode passar como sucesso ou `ULTRA`.

## 2. Gerador Determinístico + Shrinking Mínimo (`unittest` + `random`)

```python
import os
import random

def make_rng() -> tuple[int, random.Random]:
    seed = int(os.environ.get("TEST_SEED", "20261218"))
    return seed, random.Random(seed)
```

- Sempre imprima `TEST_SEED=<seed>` na mensagem de falha para reprodução exata em qualquer máquina.
- Quando uma entrada aleatória falhar, reduza (_shrink_) o contraexemplo antes de falhar (ou promova o contraexemplo mínimo para um caso determinístico permanente no tier rápido `make test`).

## 3. Corpus Adversarial Obrigatório

Para qualquer função que manipule caminhos, argumentos, nomes, env vars ou payloads:

- Strings vazias `""`, espaços simples/múltiplos, tabs, newlines `
` / `
`.
- Metacaracteres shell/SQL/XML/PS1: `'`, `"`, `` ` ``, `$(id)`, `$HOME`, `;`, `|`, `&`, `<`, `>`, `*`, `?`, `\`.
- Segurança de filesystem: `../escape`, caminhos absolutos em arquivos compactados (Zip-Slip), symlinks quebrados ou circulares, permissões `0000`/`0400`, `GIT_DIR` herdado, `PATH` vazio ou duplicado.
- Unicode multi-byte, combinantes e glifos PUA Nerd Fonts (alinhamento de colunas e saída limpa em pipe via `pty.openpty()`).

## 4. Os 5 Invariantes Algébricos Canônicos

1. **Round-trip:** `decode(encode(x)) == x` (arquivos, serialização shell/env, escaping).
2. **Idempotência:** `f(f(x)) == f(x)` (`path-dedup`, `install.sh`, normalizadores).
3. **Ordem total e monotonicidade:** reflexividade, antissimetria e transitividade em comparadores (`version_key`).
4. **Oráculo diferencial:** comparar caminho rápido (`_compat`/IFUNC/`flua`) contra implementação de referência pura no mesmo domínio.
5. **Fail-closed e limpeza atômica:** entradas inválidas retornam código não-zero e deixam zero arquivos temporários ou diretórios corrompidos para trás.
