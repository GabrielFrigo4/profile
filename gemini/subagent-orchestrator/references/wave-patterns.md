# Padrões de Ondas Multi-Agente (Gemini Web)

Padrões de execução para **Divisão e Conquista**: **Dividir** em eixos disjuntos, **Conquistar** em paralelo com critérios objetivos e **Combinar** na raiz.

## 1. Wave-0: Fan-Out de Auditoria e Revisão Adversarial

Ideal para decisões arquiteturais, planejamento de ondas e auditorias amplas de repositório:

- **N especialistas de domínio (Read-Only):** cada um inspeciona um eixo concreto no disco (ex.: Governança, Testes/CI, Localidade, UI/Runtime, Segurança) com caminhos absolutos e restrição explícita `SOMENTE LEITURA`.
- **1 Revisor Adversarial (Read-Only):** recebe a proposta completa com a missão explícita de apontar armadilhas reais, trade-offs ocultos e a mitigação exata para cada risco (sem bajulação).

## 2. Wave-1: Execução Disjunta e Integrador Sequencial

Quando o escopo de escrita está aprovado:

- Divida os arquivos em conjuntos estritamente disjuntos (A ∩ B = ∅).
- Nenhum worker toca arquivos de alta contenção (`README.md`, `TODO.md`, `Makefile`, lockfiles, completions geradas).
- Após todos os workers concluírem, o agente principal (Integrador) executa geradores, atualiza documentação, roda `make test` / `make audit` e empacota a entrega.

## 3. Auditoria Ampla Multi-Repo / Multi-Onda

Para auditar dezenas de arquivos ou todos os sub-repositórios de um hub:

- Particione por repositório ou por camada (1 subagente por sub-repositório ou por família de arquivos), rodando em lotes de até 8 subagentes read-only em potência de 2 por onda (respeitando o teto oficial de 10 tasks ativas simultâneas) até cobrir 100% da superfície sem estouro de contexto.
- Nunca deixe tasks ou subagentes parados em `Needs review` ou `Needs permission` sem resolução, pois estados pendentes continuam consumindo o limite de 10 tasks ativas (mesmo quando arquivados).

## 4. Reuso de Especialistas por Domínio entre Ondas

No Gemini Web, subagentes são **permanentes** na conversa (não podem ser deletados), mas podem ser reutilizados após concluírem:

- **Papéis duráveis (preferir reuso):** nomeie subagentes por domínio estável (ex.: `Shell Auditor`, `Setup Auditor`, `Editor Auditor`, `Profile & Docs Auditor`, `Adversarial Reviewer`) em vez de nomes efêmeros presos a uma única onda.
- **Quando reusar:** ao abrir uma nova onda no mesmo domínio (ex.: Wave-0 -> Wave-2 de verificação pós-patch), envie mensagem de continuação ao subagente concluído daquele domínio com reset explícito de escopo. Isso evita acumular 20+ subagentes na UI e aproveita o mapa mental já construído do repositório.
- **Quando criar novo:** apenas quando precisar de paralelismo simultâneo acima dos especialistas livres ou quando entrar um domínio totalmente novo sem afinidade com os slots existentes.
