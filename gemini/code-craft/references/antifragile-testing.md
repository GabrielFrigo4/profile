# Antifragile Testing & Performance Gates (Code Craft)

> Testes são parte estrutural do sistema, não burocracia para inflar cobertura. Previna classes inteiras de erros validando o universo do problema, nunca hardcodando casos triviais pontuais.

## 1. Anti-Padrões Proibidos ("Testes Primo 2")

- **Nunca testar instâncias isoladas no lugar de invariantes:** se uma função ordena versões, escapa paths ou processa números, valide a propriedade sobre um domínio gerado (`random.Random(seed)` + `itertools.product`) em vez de listar 3–5 casos fixos.
- **Nunca usar `grep` no código-fonte como substituto de teste funcional:** execute a função/CLI real com stub controlado e verifique `argv`, `stdout`, `stderr` e `returncode`.
- **Nunca fazer over-mocking tautológico:** mocke apenas fronteiras externas reais (rede, relógio, binários externos ausentes), nunca a própria lógica sob teste.
- **Nunca ignorar `returncode` ou erros silenciosos:** comandos que saem `0` após falhas resgatadas (ex.: `gem update`) devem falhar ruidosamente.

## 2. Contratos Obrigatórios (Python 3.11+ Stdlib + POSIX `sh`)

1. **Seed determinística e _shrinking_:** leia `TEST_SEED` do ambiente (default fixo) e imprima a seed na falha para reprodução 100% determinística.
2. **Corpus adversarial:** strings vazias, espaços, aspas, `$()`, backticks, newlines, `../` (path traversal), symlinks quebrados, permissões restritas, `GIT_DIR` herdado, Unicode multi-byte e contraste PTY (`pty.openpty()`) vs pipe limpo.
3. **Invariantes canônicos:** round-trip (`decode(encode(x)) == x`), idempotência (`f(f(x)) == f(x)`), ordem total (reflexividade/antissimetria/transitividade), oráculo diferencial e fail-closed atômico.
4. **Mutação dirigida:** para todo auditor/validador, inclua testes que injetam defeitos reais na entrada e provam que o auditor rejeita cada mutação.
5. **Performance como contrato (2 camadas):** proteja hot paths (como boot de shell `bsh`) com invariante estrutural determinístico (`returncode == 0`, zero `python3` no boot, teto de forks) + delta pareado A/B (`T_cfg - T_bare`).
