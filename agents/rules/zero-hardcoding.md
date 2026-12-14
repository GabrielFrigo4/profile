---
description: Proíbe hardcoding de versões, releases, hostnames ou caminhos fixos; impõe resolução dinâmica fail-closed.
globs: "**/*"
always_on: true
---

# 🛡️ Zero Hardcoding & Atemporalidade

1. **Zero Valores Fixos (Nem Como Fallback):**
    - É proibido fixar versões de SO, pacotes, toolchains, runtimes ou actions, números de release, hostnames específicos ou diretórios raiz fixos em scripts, Makefiles, workflows CI, regras e skills.
    - Nunca mascare falhas de resolução usando um valor datado como fallback.

2. **Resolução Dinâmica Fail-Closed:**
    - Sempre resolva versões, imagens, prefixos e caminhos de bancada dinamicamente em fontes primárias upstream ou detecção em runtime (`$WORKSPACE_DIR`, `uname -s`, `command -v`, índices oficiais).
    - Se a resolução dinâmica falhar, aborte com erro explícito (_fail-closed_) em vez de degradar para uma versão obsoleta.

3. **Atemporalidade em Regras & Skills:**
    - Documente apenas tracks simbólicos, placeholders e variáveis conceituais (`RELEASE`, `stable`, `<host>`, `$WORKSPACE_DIR`).
