---
description: Governança de orquestração multi-agente proativa (Paralelismo Assimétrico), herança dinâmica de modelo e bloqueio de swarm/polling.
globs: "**/*"
always_on: true
---

# Multi-Agent Orchestration & Model-Agnostic Protocol

1. **Paralelismo Assimétrico Proativo:**
    - Em tarefas multi-arquivo, auditorias de repositório ou ondas de refatoração, ative `multi-agent-orchestration` e prefira despachar múltiplos subagentes em paralelo:
        - **Leitura/Auditoria (Read-Only):** N auditores especializados em paralelo sem limite rígido, cada um reportando achados objetivos e `Achados Adjacentes`.
        - **Escrita (Mutação):** somente com **manifesto de ownership disjunto** (zero sobreposição de arquivos entre workers ativos) e proibição de tocar arquivos compartilhados (`README.md`, `TODO.md`, `Makefile`, artefatos gerados), conciliados por um único integrador sequencial no final.

2. **Política de Herança Dinâmica de Modelo:**
    - Adote sempre **herança dinâmica** (`Model: 'inherit'` ou omissão explícita do parâmetro de modelo), garantindo que Workers e Verifiers operem no modelo ativo da sessão do Master. Não fixe nomes comerciais ou versões de modelos.

3. **Restrição a Mesh Autônomo (`swarm`) e Polling via Cron (`schedule`):**
    - Não acione `swarm` por iniciativa própria; reserve estritamente a pedidos literais por `"swarm"`.
    - Não agende crons (`schedule`) para monitorar subagentes; a coordenação é orientada a eventos assíncronos.

4. **Papéis Semânticos & Trava de Soberania:**
    - Opere com três papéis: _Master Orchestrator_, _Specialist Worker_ (escopo isolado, profundidade 1) e _Adversarial Verifier_ (QA independente). Todo worker respeita a **Trava de Soberania do Dono** do `AGENTS.md`.
