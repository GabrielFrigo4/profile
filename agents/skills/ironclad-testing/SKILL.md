---
name: ironclad-testing
description: "ATIVE para projetar, escrever ou auditar testes unitários, adversariais e de integração com foco em invariantes de borda, falhas determinísticas, sanitizers, teste de mutação e quality gates em C23, C++23, POSIX sh, Go e Python."
---

# Ironclad Testing — Engenharia de Testes e Invariantes

Padrões de qualidade defensiva e testes adversariais para validação de software e automação. Ao testar qualquer componente, valide fronteiras, injete falhas e confirme saída limpa diante de entradas inválidas em vez de cobrir apenas o caminho feliz.

## Princípios de Teste Adversarial

1. **Falha determinística:** diante de entradas inválidas ou erros de ambiente, o código deve encerrar de forma segura, atômica, limpa e com código de saída diferente de zero.
2. **Sem cobertura cosmética:** evite testes cujo único assert seja `assert True` ou checagem de erro sem validar o payload e os invariantes de estado.
3. **Mentalidade de mutação:** antes de encerrar um caso de teste, verifique se alterar `<` para `<=` ou remover uma guarda de erro faria o teste falhar; caso contrário, reescreva o teste.
4. **Silêncio no sucesso, diagnóstico na falha:** suítes aprovadas emitem saída mínima (ou resumo de 1 linha); falhas reportam no `stderr` o caso exato, arquivo/linha, esperado vs. recebido e variáveis envolvidas.

## As 5 Barreiras de Contenção (Shift-Left)

1. **Barreira 0 — Análise Estática:** compiladores estritos (`-Wall -Wextra -Wpedantic -Werror`), `sh -n`, `shellcheck -s sh -S error`, `ruff`/`mypy --strict`, `go vet`.
2. **Barreira 1 — Sanitizers e Corridas:** `-fsanitize=address,undefined` em C23/C++23 e `go test -race -count=1 ./...` em Go.
3. **Barreira 2 — Invariantes de Borda:** limites numéricos, strings vazias/hostis, permissões de filesystem, symlinks quebrados e sinais inesperados.
4. **Barreira 3 — Harness Hermético:** `make test` ou `make check` local, offline, reproduzível e rápido (`< 1s` para unitários).
5. **Barreira 4 — Quality Gates:** hooks `.githooks/pre-commit` e CI estéril.

## Módulos de Referência (`references/`)

| Domínio de Teste                                        | Quando Carregar                                                                                                          | Referência                                                                       |
| :------------------------------------------------------ | :----------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------- |
| **Barreiras, Anti-Padrões "Primo 2" e Checklist**       | Revisão de cobertura real e eliminação de testes cosméticos/tautológicos                                                 | [`references/barriers-and-checklist.md`](references/barriers-and-checklist.md)   |
| **Testes de Propriedade, Invariantes e Fuzz Stdlib**    | Testar universos inteiros com `random.Random(seed)`, _shrinking_ e corpus adversarial (Python 3.11+ stdlib + POSIX `sh`) | [`references/property-and-contracts.md`](references/property-and-contracts.md)   |
| **Mutação Dirigida & Gate Dual de Performance (`bsh`)** | Validar auditores/parsers via mutação real e proteger latência de boot sem flakiness                                     | [`references/mutation-and-perf-gates.md`](references/mutation-and-perf-gates.md) |

## Implementações de Referência (`examples/`)

| Linguagem / Runtime     | Padrão e Invariantes                                                   | Arquivo                                                                  |
| :---------------------- | :--------------------------------------------------------------------- | :----------------------------------------------------------------------- |
| **C Moderno (C23)**     | Aritmética segura `<stdckdint.h>`, `nullptr`, asserções e sanitizers   | [`examples/c23/test_invariants.c`](./examples/c23/test_invariants.c)     |
| **C++ Moderno (C++23)** | `std::expected`, `std::print` e `static_assert` em compile-time        | [`examples/cpp23/test_expected.cpp`](./examples/cpp23/test_expected.cpp) |
| **POSIX Shell (`sh`)**  | Runner hermético puro com subshells, `trap` e zero dependências        | [`examples/posix_sh/test_runner.sh`](./examples/posix_sh/test_runner.sh) |
| **Go**                  | Testes paralelos table-driven (`t.Parallel()`), bordas e anti-leak     | [`examples/go/timeout_test.go`](./examples/go/timeout_test.go)           |
| **Python (`stdlib`)**   | `unittest` com `subTest` e `assertRaises` (zero dependências externas) | [`examples/python/test_parser.py`](./examples/python/test_parser.py)     |
