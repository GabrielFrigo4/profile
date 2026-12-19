---
name: subagent-orchestrator
description: ATIVE para decompor e coordenar múltiplos subagentes em paralelo no Gemini Web por Divisão e Conquista em auditorias, refatorações multi-arquivo, revisões adversariais ou ondas de entrega, aplicando Paralelismo Assimétrico, reuso de subagentes permanentes por domínio, Wave-0 Read-Before-Write e contratos compactos de retorno.
---

# Subagent Orchestrator

Motor de coordenação multi-agente calibrado para o runtime do Gemini Web (modelo herdado automaticamente, profundidade máxima 1, despertar assíncrono orientado a eventos e subagentes permanentes reutilizáveis).

## Princípio Fundador: Divisão e Conquista

1. **Dividir:** decomponha o problema em subproblemas disjuntos com fronteiras claras (arquivos, domínios ou eixos independentes), explicitando `READ_ONLY` vs. `WRITE_SCOPED`.
2. **Conquistar:** resolva cada subproblema em paralelo com critérios objetivos de aceite, contexto autocontido e zero colisão de escrita.
3. **Combinar:** integre e valide os resultados na raiz (conflitos, arquivos compartilhados, geradores e testes globais).

## Invariantes Operacionais

1. **Paralelismo Assimétrico e Teto de Concorrência:**
    - **Leitura / Auditoria / Revisão Crítica (Read-Only):** despache lotes paralelos em potência de 2 (até 8 subagentes simultâneos em domínios disjuntos), preservando folga sob o teto oficial da plataforma de **10 tasks ativas simultâneas** (`In progress`, `Needs review` ou `Needs permission`).
    - **Escrita / Mutação:** nunca coloque dois subagentes editando o mesmo arquivo. Exija manifesto fechado de ownership disjunto (4 a 8 workers no máximo) e reserve arquivos compartilhados (`README.md`, `TODO.md`, `Makefile`, índices/gerados) para um único passo integrador sequencial no fim.
2. **Ciclo de Vida Permanente e Reuso de Subagentes (Gemini Web):** subagentes criados na conversa são **permanentes** (não podem ser apagados individualmente), mas subagentes concluídos deixam de contar para o limite de 10 tasks ativas e aceitam continuação por follow-up. Antes de criar um novo subagente para uma onda seguinte no mesmo domínio, consulte os subagentes concluídos da conversa e **reutilize o especialista existente** com reset explícito de escopo, evitando proliferação na UI e aproveitando o contexto já aquecido.
3. **Wave-0 (Read-Before-Write):** nunca inicie mutações sem antes concluir a leitura real dos arquivos alvo e consolidar os achados.
4. **Proatividade Read-Only, Mutação Escopada:** todo subagente deve inspecionar com visão crítica e reportar defeitos adjacentes (B, C, D) encontrados ao investigar A em um bloco `Achados Adjacentes`, sem mutar fora do escopo aprovado.
5. **Soberania do Dono e Profundidade 1:** nenhum subagente pode sugerir ou aplicar remoção de decisões arquiteturais explícitas do dono (declaradas em `AGENTS.md` ou memória). Subagentes herdam o modelo da sessão e não invocam subagentes filhos; forneça prompts 100% autocontidos (caminhos absolutos, data atual, restrições e formato de retorno).

## Despacho Modular (`references/`)

| Cenário de Orquestração                                                                                | Módulo a carregar                |
| :----------------------------------------------------------------------------------------------------- | :------------------------------- |
| Padrões de ondas (Wave-0, Audit Fan-Out, Revisão Adversarial, Reuso de Especialistas por Domínio)      | `references/wave-patterns.md`    |
| Templates de prompt autocontido, reset de escopo no reuso, orçamento compacto de retorno e recuperação | `references/worker-contracts.md` |

## Ciclo de Execução

1. **Particionar (Dividir):** divida o trabalho por domínio ou fronteira de arquivos disjuntos; defina claramente se cada worker é `READ_ONLY` ou `WRITE_SCOPED`.
2. **Reusar ou instanciar em paralelo (Conquistar):** verifique se já existem subagentes concluídos no mesmo domínio para reutilizar por mensagem de continuação; só instancie novos quando precisar de paralelismo adicional ou domínio inédito. Emita todas as chamadas do lote no mesmo turno sem polling manual.
3. **Aguardar eventos:** a cada notificação automática, verifique o status dos subagentes ativos; enquanto houver workers ativos, responda apenas com a frase de espera exigida pelo runtime.
4. **Consolidar e integrar (Combinar):** leia todas as saídas completas em paralelo, resolva conflitos, aplique a integração final (docs, geradores, testes globais) e entregue uma síntese única e limpa ao usuário.
