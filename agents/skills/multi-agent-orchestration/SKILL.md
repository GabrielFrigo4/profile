---
name: multi-agent-orchestration
description: "ATIVE para aplicar Divisão e Conquista delegando tarefas em paralelo, coordenar subagentes Master-Worker com herança dinâmica de modelo, isolar escopos de arquivos, propagar contratos ABI ou conduzir verificação adversarial; não use para estruturar .agents/ de um repositório."
---

# Orquestração Multi-Agente Master-Worker

Diretrizes operacionais para decomposição paralela com subagentes efêmeros, isolamento estrito de arquivos, herança dinâmica de modelo e validação independente de qualidade.

## Princípio Fundador: Divisão e Conquista

1. **Dividir:** decomponha o problema em subproblemas disjuntos com fronteiras claras (`TASK_ID`, caminhos autorizados e modo `READ_ONLY` ou `WRITE_LOCK`).
2. **Conquistar:** execute os subproblemas em paralelo com critérios objetivos de aceite e contexto mínimo autocontido.
3. **Combinar:** consolide e valide os retornos na raiz (integração de arquivos compartilhados, testes globais e resolução de conflitos).

## 1. Papéis Arquiteturais & Profundidade

- **Master Orchestrator / Planner:** Decompõe o problema, emite contratos isolados, gerencia o pool de concorrência e sintetiza entregas.
- **Specialist Sub-Agent / Execution Worker:** Executa uma tarefa atômica no escopo delimitado (`EnableSubagentTools: false`, profundidade máxima `1`).
- **Adversarial Verifier / QA Agent:** Audita entregas contra critérios de aceite, casos de borda e regressões de forma independente.

## 2. Política de Modelos, Swarm & Polling

- **Herança Dinâmica (`Model: 'inherit'`):** Declare explicitamente `"Model": "inherit"` nas chamadas de delegação (ou utilize tier rápido apenas se exposto dinamicamente pelo runtime). Não fixe nomes comerciais ou versões de modelos.
- **Interdição de Mesh (`swarm`):** Não invoque ferramentas `swarm` por iniciativa própria; restrinja seu uso a pedidos literais por `"swarm"`.
- **Proibição de Polling (`schedule`):** Não agende crons periódicos para monitorar subagentes; utilize conclusão reativa baseada em eventos.

## 3. Paralelismo Assimétrico, Wave-0 & Isolamento de Escopo

- **Wave-0 (Read-Before-Write):** nunca despache escritores sem antes concluir a leitura/auditoria dos arquivos alvo.
- **Paralelismo Assimétrico:**
    - **Auditores Read-Only:** podem rodar em lotes amplos em paralelo sem risco de colisão; devem atuar com postura investigativa e devolver um bloco `Achados Adjacentes` (problemas B, C, D encontrados além de A).
    - **Escritores (`WRITE_LOCK`):** `MIN_ACTIVE = 2`, `AVERAGE_ACTIVE = 4`, `MAX_ACTIVE = 8`, sempre com **manifesto de arquivos disjunto** (zero sobreposição). Arquivos compartilhados (`README.md`, `TODO.md`, `Makefile`, artefatos gerados) ficam bloqueados para workers e são atualizados apenas por um integrador sequencial no fim.
- **Orçamento Compacto de Retorno:** cada worker devolve apenas caminhos, linhas, evidências objetivas, veredito e `Achados Adjacentes` (sem colar arquivos inteiros).
- **Trava de Soberania & Esclarecimento:** nenhum worker pode violar a **Trava de Soberania do Dono** do `AGENTS.md`. Em caso de ambiguidade ou conflito, pausa mutações e envia `### [CLARIFICATION REQUEST]` ao Master.

## 4. Ciclo de Vida & Sub-Protocolos Especializados

1. **Decomposição (Dividir):** Defina `TASK_ID`, caminhos autorizados, regras e critérios objetivos de aceite.
2. **Despacho (Conquistar):** Invoque o lote com contexto mínimo e `"Model": "inherit"`.
3. **Auditoria & Retry (Validar):** Valide retornos com testes reais (máximo `2` ciclos corretivos antes de assumir diretamente).
4. **Teardown (Combinar):** Encerre os subagentes ativos após validar o lote e consolide o resultado final.

| Sub-Protocolo                         | Quando Ativar                                            | Referência                                                                         |
| :------------------------------------ | :------------------------------------------------------- | :--------------------------------------------------------------------------------- |
| **Templates de Delegação & Retorno**  | Despacho padrão Master-Worker e relatórios de entrega    | [`references/delegation-templates.md`](references/delegation-templates.md)         |
| **Tecelagem de Contratos & ABI**      | Propagação atômica de esquemas em stacks poliglotas      | [`references/abi-contract-weaving.md`](references/abi-contract-weaving.md)         |
| **Verificação Adversarial Red/Blue**  | Testes cegos de estresse, parsers e hardening com ASan   | [`references/adversarial-verification.md`](references/adversarial-verification.md) |
| **Torneio Especulativo em Worktrees** | Comparação empírica de N algoritmos em branches isoladas | [`references/speculative-tournament.md`](references/speculative-tournament.md)     |
