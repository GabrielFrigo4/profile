# Padrões de Ondas Multi-Agente (Gemini Web)

Padrões de execução para **Divisão e Conquista**: **Dividir** em eixos disjuntos, **Conquistar** em paralelo com critérios objetivos e **Combinar** na raiz.

## 1. Wave-0: Fan-Out de Auditoria + Revisão Adversarial

Ideal para decisões arquiteturais, planejamento de ondas e pente-fino em repositórios inteiros:

- **N especialistas de domínio (Read-Only):** cada um inspeciona um eixo concreto no disco (ex.: Governança, Testes/CI, Localidade, UI/Runtime, Segurança) com caminhos absolutos e restrição explícita `SOMENTE LEITURA`.
- **1 Revisor Adversarial (Read-Only):** recebe a proposta completa com a missão explícita de apontar armadilhas reais, trade-offs escondidos e a trava exata para cada risco (sem bajulação).

## 2. Wave-1: Execução Disjunta + Integrador Sequencial

Quando o escopo de escrita está aprovado:

- Divida os arquivos em conjuntos estritamente disjuntos (A ∩ B = ∅).
- Nenhum worker toca arquivos de alta contenção (`README.md`, `TODO.md`, `Makefile`, lockfiles, completions geradas).
- Após todos os workers concluírem, o agente principal (Integrador) roda geradores, atualiza documentação, executa `make test` / `make audit` e empacota a entrega.

## 3. Pente-Fino em Massa (Multi-Repo / Multi-Onda)

Para auditar dezenas de arquivos ou todos os sub-repositórios de um hub:

- Particione por repositório ou por camada (1 subagente por sub-repositório ou por família de arquivos), rodando em lotes de 6 a 10 subagentes read-only por onda até cobrir 100% da superfície sem perder precisão por estouro de contexto.
