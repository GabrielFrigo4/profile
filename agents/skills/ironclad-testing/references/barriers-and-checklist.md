# Barreiras de Contenção, Checklist e Referências

Módulo de referência da skill `ironclad-testing` com o detalhamento das 5 barreiras, checklist adversarial e literatura recomendada.

## Detalhamento das 5 Barreiras (Shift-Left)

- **Barreira 0 (Compiladores e Linters):**
    - **C Moderno (C23):** `-std=c23 -Wall -Wextra -Wpedantic -Werror`.
    - **C++ Moderno (C++23):** `-std=c++23 -Wall -Wextra -Wpedantic -Werror`.
    - **POSIX Shell:** `sh -n` e `shellcheck -s sh -S error`.
    - **Python:** `PYTHONDONTWRITEBYTECODE=1 python3 -B`, `ruff` e `mypy --strict`; prefira `unittest` da `stdlib` em utilitários sem dependências externas (use `pytest` apenas em projetos que já o adotam).
    - **Go:** `golangci-lint run` e `go vet`.
- **Barreira 1 (Sanitizers Dinâmicos e Race Detection):**
    - C23 / C++23: compilar e executar testes com `-fsanitize=address,undefined -fno-omit-frame-pointer`.
    - Go: testes de concorrência com `go test -race -count=1 ./...`.
- **Barreira 2 (Invariantes de Borda e Testes Negativos):**
    - _Limites Numéricos:_ `0`, `-1`, `INT_MAX`, `SIZE_MAX`, overflow e underflow.
    - _Limites de Strings:_ strings vazias (`""`), só espaços, bytes nulos prematuros, ausência de newline final.
    - _Limites de Filesystem:_ caminhos inexistentes, arquivos `0000`, diretórios `0400`, symlinks circulares ou quebrados.
    - _Limites de Processo:_ sinais inesperados (`SIGPIPE`, `SIGINT`), variáveis de ambiente indefinidas ou vazias.
- **Barreira 3 (Harness Local Hermético):**
    - `make test` ou `make check` local, hermético, reproduzível e rápido (`< 1s` para unitários).
    - Silêncio total ou resumo de 1 linha no sucesso; causa exata imediata na falha.
- **Barreira 4 (Git Quality Gates):**
    - `.githooks/pre-commit` bloqueia commits quando testes, linters ou Prettier falham.

## Checklist Adversarial (8 Perguntas)

|   #   | Pergunta                                                                            | Se a resposta for "Não" ou "Não sei"                          |
| :---: | :---------------------------------------------------------------------------------- | :------------------------------------------------------------ |
| **1** | Se eu alterar um operador lógico no código sob teste, algum teste falha?            | Escreva um teste de mutação cobrindo essa ramificação exata.  |
| **2** | Testei entrada vazia (`""`, `0`, `nullptr`, `None`, `[]`)?                          | Adicione teste negativo para o valor nulo/vazio.              |
| **3** | Testei caracteres especiais (espaços, aspas, quebras de linha, `$`, bytes nulos)?   | Teste a resiliência de parsing com caracteres hostis.         |
| **4** | O código falha de forma determinística retornando erro ou causa _panic/segfault_?   | Trate o erro na raiz com código de retorno defensivo.         |
| **5** | O teste limpa arquivos temporários mesmo se abortado (`trap`, `finally`)?           | Adicione limpeza idempotente.                                 |
| **6** | O teste depende de rede ou serviços externos?                                       | Isole a lógica pura; testes unitários devem ser 100% offline. |
| **7** | Em C23/C++23, `-fsanitize=address,undefined` rodou sem avisos?                      | Elimine _undefined behavior_ e vazamentos de memória.         |
| **8** | O linter (`shellcheck`, `mypy`, `clang-tidy`) passou sem supressões desnecessárias? | Corrija a causa raiz em vez de silenciar com comentários.     |

## Links Oficiais e Literatura

- **The Open Group (POSIX.1-2024 Base Specifications):** <https://pubs.opengroup.org/onlinepubs/9699919799/>
- **LLVM Clang Sanitizers:** <https://clang.llvm.org/docs/AddressSanitizer.html> | <https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html>
- **ISO C++ Standard:** <https://isocpp.org/>
- **Literatura:** _The Art of Software Testing_ (Myers, Sandler, Badgett), _Working Effectively with Legacy Code_ (Feathers) e _The Practice of Programming_ (Kernighan & Pike).
