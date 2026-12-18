---
description: Proíbe hardcoding de versões, releases, hostnames ou caminhos fixos; impõe resolução dinâmica fail-closed.
globs: "**/*"
always_on: true
---

# Zero Hardcoding & Atemporalidade

1. **Zero Valores Fixos (Nem Como Fallback):**
    - Não fixe versões de SO, pacotes, toolchains, runtimes ou actions, números de release, hostnames específicos ou diretórios raiz pessoais em scripts, Makefiles, workflows CI, regras e skills.
    - Nunca mascare falhas de resolução usando um valor datado como fallback.

2. **Resolução Dinâmica Fail-Closed:**
    - Resolva versões, imagens, prefixos e caminhos de bancada dinamicamente em fontes primárias upstream ou detecção em runtime (`$WORKSPACE_DIR`, `uname -s`, `command -v`, índices oficiais).
    - Se a resolução dinâmica falhar, aborte com erro explícito (_fail-closed_) em vez de degradar para uma versão obsoleta.

3. **Exceção para Padrões Canônicos de Especificação:**
    - Identificadores formais de especificações, normas de linguagem e pisos mínimos de stdlib com detecção dinâmica estilo IFUNC (como ISO C23, ISO C++23, POSIX.1-2024, Python 3.11+ stdlib, PDF 2.0 e XDG Base Directory) são permitidos quando designam o contrato técnico alvo, nunca como versão fixa de compilador ou pacote.

4. **Atemporalidade em Regras e Skills:**
    - Documente apenas tracks simbólicos, placeholders e variáveis conceituais (`RELEASE`, `stable`, `<host>`, `$WORKSPACE_DIR`).
