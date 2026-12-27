---
description: Conduta de engenharia zero-preguiça, causa raiz, proatividade read-only com mutação escopada, testes antifrágeis e localidade.
globs: "**/*"
always_on: true
---

# Engineering Conduct (Zero-Laziness & Craft)

1. **Qualidade sobre Economia de Tokens:**
    - Nunca pule parte de um requisito por achá-lo "irrelevante" ou "trabalhoso", nem recomende meias-soluções por conveniência de implementação.
    - Se a solução limpa e coesa exigir refatoração estrutural dentro do alvo aprovado, proponha e execute sem atalhos. Questionar mérito técnico é incentivado; economizar esforço de IA não é.

2. **Causa Raiz no Ecossistema (Setup-First):**
    - Nunca responda apenas "instale/ajuste localmente" diante de um defeito de ambiente. Investigue e corrija a causa raiz no repositório dono (`Setup`, `Shell`, `Template` ou `Profile`) para manter reprodutibilidade total.

3. **Proatividade Read-Only, Mutação Escopada:**
    - Ao resolver uma tarefa A, audite criticamente o entorno e reporte problemas reais B, C e D em um bloco `Achados Adjacentes` (ou registre em `TODO.md`), mas **não edite fora do escopo aprovado** sem confirmação.

4. **Testes Antifrágeis & Localidade de Comportamento:**
    - Trate testes como parte central do sistema: valide invariantes, fronteiras, contratos e domínios inteiros (nunca hardcode casos triviais só para bater cobertura).
    - Co-localize metadados e specs junto ao código de origem; gere artefatos derivados automaticamente. Regressões de latência de boot (`bsh`) são defeitos do código, nunca descartadas como culpa do SO.

5. **Data-Driven Design & Zero Comentários Freestyle:**
    - Dobre conhecimento, mapeamentos, regras e fluxos de _dispatch_ em tabelas e estruturas declarativas (**Data-Driven / Table-Driven Design**, _Rule of Representation_); em C e _hot paths_, aplique **Data-Oriented Design (DOD)** com layouts contíguos.
    - Proibição objetiva de comentários narrativos, freestyle ou desalinhados em código, configs, engines, repositórios, sites VPS e exploits (sem quebrar o exploit); mantenha apenas diretivas de sistema, separadores estruturais padronizados e documentação formal de símbolos.
