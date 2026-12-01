# Módulo — Baixo Nível, Compiladores C e Assemblers

Especialização modular da `code-craft` para programação em C, seleção de toolchains de compilação C e experimentos ou módulos em Assembly. Assume os princípios universais do `SKILL.md` já ativos (Clean Code integral, zero abreviações crípticas, zero comentários redundantes e padrão POSIX mais moderno por padrão) e concentra-se nos pilares canônicos consolidados desse universo.

## 1. Pilares Canônicos de Compiladores C

Diferente de ferramentas passageiras, o ecossistema C orbita três compiladores canônicos estáveis. Ao sugerir flags, diagnóstico ou ajustes de build, adapte ao compilador alvo sem assumir extensões proprietárias em silêncio:

| Compilador | Driver / CLI                    | Perfil técnico e flags recomendadas                                                                                                                                              |
| :--------- | :------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Clang**  | `clang` (`clang-cl` no Windows) | Diagnósticos nítidos, suporte nativo na primeira tentativa linha no FreeBSD/macOS/Linux e sanitizers maduros (`-std=c17 -Wall -Wextra -Wpedantic -fsanitize=address,undefined`). |
| **GCC**    | `gcc`                           | Padrão amplo em Linux, MSYS2 e sistemas embarcados; otimizações maduras e cobertura extensa de arquiteturas (`-std=c17 -Wall -Wextra -Wpedantic`).                               |
| **MSVC**   | `cl`                            | Compilador nativo do ecossistema Windows/Visual Studio (`/std:c17 /W4 /utf-8 /permissive-`, podendo ativar `/fsanitize=address` em depuração).                                   |

### Portabilidade C + POSIX Moderno com Fronteiras Limpas

Escreva código C aderente ao padrão C moderno e às APIs POSIX mais recentes por padrão, sem depender de extensões GNU-C (`typeof` antigo, _statement expressions_, VLAs implícitos) quando o código precisar compilar também em MSVC ou Clang restrito. Sempre que um recurso específico de sistema operacional for indispensável (Win32, `kqueue` no FreeBSD, `epoll`/`io_uring` no Linux), isole a adaptação em funções pequenas atrás de macros de plataforma claras (`#if defined(_WIN32)`, `#if defined(__FreeBSD__)`) mantendo o núcleo do código 100% portável.

Exemplo em C com Clean Code integral, tratamento explícito de erro e zero comentários internos:

```c
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int count_lines_in_stream(FILE *input_stream, size_t *line_count) {
    int current_character = 0;
    int previous_character = '\n';
    size_t lines = 0;

    while ((current_character = fgetc(input_stream)) != EOF) {
        if (current_character == '\n') {
            lines++;
        }
        previous_character = current_character;
    }

    if (ferror(input_stream)) {
        return -1;
    }

    if (previous_character != '\n') {
        lines++;
    }

    *line_count = lines;
    return 0;
}

int main(int argument_count, char **argument_values) {
    if (argument_count != 2) {
        fprintf(stderr, "usage: %s <file_path>\n", argument_values[0]);
        return EXIT_FAILURE;
    }

    FILE *input_stream = fopen(argument_values[1], "rb");
    if (input_stream == NULL) {
        fprintf(stderr, "cannot open %s: %s\n", argument_values[1], strerror(errno));
        return EXIT_FAILURE;
    }

    size_t line_count = 0;
    int read_status = count_lines_in_stream(input_stream, &line_count);
    int close_status = fclose(input_stream);
    if (read_status != 0 || close_status != 0) {
        fprintf(stderr, "failed reading %s: %s\n", argument_values[1], strerror(errno));
        return EXIT_FAILURE;
    }

    printf("%zu\n", line_count);
    return EXIT_SUCCESS;
}
```

## 2. Pilares Canônicos de Assemblers

Para estudos, otimizações pontuais ou experimentos em baixo nível, o ecossistema concentra-se em quatro famílias canônicas de assemblers — cada uma com sintaxe, diretivas e ergonomia próprias:

| Família / Assembler | Executáveis comuns                 | Sintaxe e vocação principal                                                                                                                                                                                                                                                          |
| :------------------ | :--------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Família FASM**    | `fasm`, `fasm2`, `fasmg`           | Sintaxe Intel limpa e sistema de macros altamente expressivo; gera binários executáveis ou objetos diretamente sem exigir linker externo (`fasm` clássico x86/x86-64; `fasm2` evolução x86/x86-64 sobre motor macro moderno; `fasmg` motor macro-orientado agnóstico a arquitetura). |
| **NASM**            | `nasm`                             | Sintaxe Intel amplamente documentada e portátil entre ELF (Linux/FreeBSD), Mach-O (macOS) e Win64/COFF (Windows); excelente para estudo, experimentos e integração com C.                                                                                                            |
| **MASM**            | `ml`, `ml64`                       | Assembler oficial da Microsoft integrado ao ecossistema Windows/MSVC; sintaxe Intel com diretivas próprias (`PROC`/`ENDP`, convenções Win64 e integração direta com projetos Visual Studio).                                                                                         |
| **GAS**             | `as` (ou via driver `gcc`/`clang`) | GNU Assembler padrão em toolchains Unix/GCC/Clang (com suporte equivalente no assembler integrado do LLVM); usa sintaxe AT&T por padrão e aceita sintaxe Intel limpa via `.intel_syntax noprefix`.                                                                                   |

## 3. Calibragem de Arquitetura, ABI e Clean Code em Assembly

Antes de escrever qualquer código em Assembly, confirme (ou declare explicitamente quando o pedido já definir o alvo):

- **Arquitetura:** ex.: `x86-64` ou `aarch64`.
- **Sistema operacional e ABI:** **System V AMD64 ABI** (FreeBSD, Linux, macOS — argumentos inteiros em `rdi`, `rsi`, `rdx`, `rcx`, `r8`, `r9`; retorno em `rax`) vs. **Microsoft x64 ABI** (Windows — argumentos inteiros em `rcx`, `rdx`, `r8`, `r9`, exigindo _shadow space_ de 32 bytes na pilha reservado pelo chamador).
- **Alinhamento de pilha e registradores preservados:** garanta alinhamento de 16 bytes em `rsp` antes de qualquer `call` (exigido por instruções vetoriais da `libc` e APIs do sistema) e preserve fielmente todos os registradores _callee-saved_ da ABI ativa.
- **Interface de entrada:** defina se o experimento chama `libc` (mais portável entre sistemas operacionais e ideal para linkar com C) ou invoca syscalls diretas do kernel (amarradas ao SO específico, onde números de syscall diferem entre FreeBSD e Linux).
- **Clean Code em Assembly:** use rótulos descritivos (`sum_loop`, `sum_done`, `parse_error`) em vez de `L1`/`L2`, nomeie constantes de tamanho/syscall/descritor em vez de números mágicos soltos e mantenha prólogo, corpo e epílogo nítidos.

Exemplo mínimo em GAS com sintaxe Intel (System V AMD64 ABI, linkável diretamente com `gcc` ou `clang`, recebendo ponteiro em `rdi` e contagem em `rsi` e devolvendo a soma em `eax`):

```asm
.intel_syntax noprefix
.text
.globl sum_integers

sum_integers:
    xor eax, eax
    test rsi, rsi
    jz sum_done

sum_loop:
    add eax, dword ptr [rdi]
    add rdi, 4
    dec rsi
    jnz sum_loop

sum_done:
    ret
```

## 4. Gotchas Específicos

- **Misturar convenções de chamada (System V vs. Win64):** Passar argumentos em `rdi`/`rsi` num binário Windows ou esquecer o _shadow space_ de 32 bytes na Microsoft x64 ABI provoca falha imediata de execução.
- **Desalinhar a pilha antes de `call`:** Chamar funções da `libc` (como `printf`) com `rsp` desalinhado fora de múltiplo de 16 bytes causa falha de segmentação em instruções SSE/AVX.
- **Reaproveitar números de syscall entre Linux e FreeBSD:** Tabelas e convenções de syscall variam entre kernels; quando a intenção for portabilidade ou aprendizado geral, linke com `libc` ou declare explicitamente o kernel alvo.
- **Ignorar warnings ou extensões GNU em C:** Compilar sem `-Wall -Wextra -Wpedantic` (ou `/W4` no MSVC) esconde bugs reais de sinal, alinhamento e ponteiros; usar extensões exclusivas de GCC sem aviso quebra o build no MSVC.
- **Sintaxe misturada em GAS:** Esquecer `.intel_syntax noprefix` faz o GAS interpretar registradores sem `%` como símbolos de memória e inverter a ordem origem/destino dos operandos.
