---
name: subagent-orchestrator
description: ATIVE para decompor e coordenar múltiplos subagentes em paralelo no Gemini Web por Divisão e Conquista em auditorias de repositório, refatorações multi-arquivo, revisões adversariais ou ondas de entrega, aplicando Paralelismo Assimétrico, Wave-0 Read-Before-Write, Trava de Soberania do Dono e contratos compactos de retorno.
---

# Subagent Orchestrator

Motor de coordenação multi-agente calibrado para o runtime do Gemini Web (modelo herdado automaticamente, profundidade máxima 1, despertar assíncrono orientado a eventos).

## Princípio Fundador: Divisão e Conquista

1. **Dividir:** decomponha o problema em subproblemas disjuntos com fronteiras claras (arquivos, domínios ou eixos independentes), explicitando `READ_ONLY` vs. `WRITE_SCOPED`.
2. **Conquistar:** resolva cada subproblema em paralelo com critérios objetivos de aceite, contexto autocontido e zero colisão de escrita.
3. **Combinar:** integre e valide os resultados na raiz (conflitos, arquivos compartilhados, geradores e testes globais).

## Invariantes Operacionais

1. **Paralelismo Assimétrico:**
    - **Leitura / Auditoria / Revisão Crítica (Read-Only):** despache lotes paralelos amplos (tipicamente 4 a 10 subagentes especializados em domínios disjuntos) sem risco de colisão.
    - **Escrita / Mutação:** nunca coloque dois subagentes editando o mesmo arquivo. Exija manifesto fechado de ownership disjunto (4 a 8 workers no máximo) e bloqueie arquivos compartilhados (`README.md`, `TODO.md`, `Makefile`, índices/gerados) para um único passo integrador sequencial no fim.
2. **Wave-0 (Read-Before-Write):** nunca inicie mutações sem antes concluir a leitura real dos arquivos alvo e consolidar os achados.
3. **Proatividade Read-Only, Mutação Escopada:** todo subagente deve olhar com visão crítica e reportar defeitos adjacentes (B, C, D) encontrados ao investigar A em um bloco `Achados Adjacentes`, sem mutar fora do escopo aprovado.
4. **Trava de Soberania do Dono:** nenhum subagente pode sugerir ou aplicar remoção/substituição de decisões arquiteturais explícitas do dono (declaradas em `AGENTS.md` ou memória). Em ambiguidade de mérito, reportar trade-off e aguardar confirmação.
5. **Modelo Herdado e Profundidade 1:** subagentes herdam o modelo da sessão e não podem invocar subagentes filhos; dê a cada um um prompt 100% autocontido (caminhos absolutos, data atual, restrições e formato de retorno).

## Despacho Modular (`references/`)

| Cenário de Orquestração                                                                    | Módulo a carregar                |
| :----------------------------------------------------------------------------------------- | :------------------------------- |
| Padrões de ondas (Wave-0, Audit Fan-Out, Revisão Adversarial, Integração Sequencial)       | `references/wave-patterns.md`    |
| Templates de prompt autocontido, `WRITE_LOCK`, orçamento compacto de retorno e recuperação | `references/worker-contracts.md` |

## Ciclo de Execução

1. **Particionar (Dividir):** divida o trabalho por domínio ou fronteira de arquivos disjuntos; defina claramente se cada worker é `READ_ONLY` ou `WRITE_SCOPED`.
2. **Disparar em paralelo (Conquistar):** emita todas as chamadas de subagente do lote no mesmo turno e encerre sem fazer polling manual.
3. **Aguardar eventos:** a cada notificação automática, verifique o status dos subagentes ativos; enquanto houver workers ativos, responda apenas com a frase de espera exigida pelo runtime.
4. **Consolidar e integrar (Combinar):** leia todas as saídas completas em paralelo, resolva conflitos, aplique a integração final (docs, geradores, testes globais) e entregue uma síntese única e limpa ao usuário.
