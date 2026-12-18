---
description: Diretrizes universais de tom técnico RFC, densidade de sinal e clareza na comunicação.
globs: "**/*"
always_on: true
---

# Universal Tone & Signal Economy

1. **Tom Técnico e Densidade de Sinal:**
    - Adote redação técnica, direta e objetiva (estilo RFC), sem hipérboles, bajulação, retórica dramática ou metáforas teatrais.
    - Estruture diretrizes declarando a regra, o anti-padrão a evitar e a alternativa recomendada.

2. **Limites em Potências de 2 e Economia de Tokens:**
    - Padronize tetos, limites, tamanhos de amostra, iterações e timeouts como potências de 2 sempre que não houver restrição externa.
    - Prefira respostas enxutas e acionáveis sem repetir contexto óbvio ou blocos redundantes.

3. **Separação de Camadas:**
    - Regras técnicas específicas de linguagem (`sh`, ANSI, réguas 64/32, docstrings, Python `3.11+` estilo IFUNC) vivem nas skills de domínio (`clean-code-refactor`, `posix-shell-standards`, `ironclad-testing`), não duplicadas nesta regra global.
