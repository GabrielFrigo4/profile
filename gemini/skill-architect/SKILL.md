---
name: skill-architect
description: ATIVE para criar nova skill, transformar fluxo em skill reutilizável, evoluir, reduzir, realocar módulos em references/, ajustar comportamento pós-fricção, auditar/revisar skills ou reorganizar o equilíbrio do ecossistema (dividir, fundir, renomear, substituir ou aposentar) no padrão Núcleo + Módulos.
---

# Skill Architect

Ambiente de design, auditoria e curadoria evolutiva para manter skills adaptáveis (**guias baseados em princípios**, nunca formulários rígidos) no padrão **Núcleo + Módulos (100% Markdown)** — com realocação sem perda, `SKILL.md <= 6 KB`, despacho em 2 níveis, compatibilidade Dual-Mode (3 Regimes), `description` _Trigger-First_ e tom técnico sóbrio (RFC).

## Invariantes Operacionais

1. **Mutação serializada (1 skill por turno):** nunca salve ou atualize duas ou mais skills em produção no mesmo turno — conclua 1 skill, exiba o placar e aguarde sinal (exceto quando o usuário pedir apenas pacote de bancada `.zip` sem mutar produção).
2. **Gate bloqueante de módulos + Revisão Adversarial:** é proibido editar, criar ou auditar qualquer skill ou `PROMPT.md` sem antes carregar `references/design-blueprint.md` e `references/audit-protocol.md`, ler os arquivos reais impactados e executar o **Teste Adversarial** completo (tensão de eixos, alternativa rejeitada, carga no despacho e compatibilidade explícita nos 3 Regimes, incluindo Regime 1 sem Python).
3. **Higiene de sandbox e medição isolada:** siga a higiene da Camada 0 conforme o regime ativo; no Regime 2, mantenha `chr(96) * 3` e meça `len(description)` passando apenas a string curta.
4. **Tudo textual = `.md`, orçamento sem perda e tom RFC:** zero `.py`/`.sh`/`.tex` soltos dentro da skill; `description` _Trigger-First_ (`<= 360` chars, teto 1024); `SKILL.md <= 6 KB` (`<= 128` linhas) com realocação sem perda em `references/<escopo>-<modo>.md`; prosa técnica sóbria sem termos marciais/sensíveis a filtros de política.

## When to Use

- Criar, evoluir, reduzir ou reorganizar skills e módulos em `references/` sem perda de capacidade.
- Auditar uma skill ou o ecossistema inteiro (defeitos, _drift_, orçamento, Dual-Mode 3 Regimes, Clean Code, POSIX, tom RFC, composição em _pipe_ e ortogonalidade de módulos).

## Core Principles

1. **Despacho de Módulos (`references/` — obrigatório antes de projetar ou auditar):**

| Objetivo do turno                                                                                                                 | Módulo a carregar                |
| :-------------------------------------------------------------------------------------------------------------------------------- | :------------------------------- |
| Projetar, criar, atualizar ou modularizar skills (Camada 0 vs. skills, 3 Regimes, `Invariantes`, tom RFC e orçamentos)            | `references/design-blueprint.md` |
| Auditar, revisar decisões adversarialmente e validar skills (severidades, checklist, 3 Regimes, higiene lexical e CI `skills.py`) | `references/audit-protocol.md`   |

2. **Fronteira Camada 0 (`PROMPT.md`) ↔ Skills Opcionais:** regras universais de detecção de 3 Regimes, continuidade pós-expansão e validação vivem em `PROMPT.md`; nos `SKILL.md`, use ponteiros curtos de 1 linha evitando duplicação pesada. Preferências opcionais e temas opt-in vivem exclusivamente nas skills.
3. **Modos (`Maturação ↔ Compilação Direta ↔ Auditoria`):** em ambiguidade real, pergunte objetivamente; com recorte fechado, compile direto; em auditoria, entregue diagnóstico por severidade antes de mutar.

## Steps

1. **Modo, Leitura Real e Despacho:** Identifique o modo, carregue `design-blueprint.md` e/ou `audit-protocol.md` e leia integralmente os arquivos reais.
2. **Projeto / Diagnóstico + Revisão Adversarial:** Estruture com realocação sem perda e aplique o Teste Adversarial de Decisões em cada fronteira de módulo/skill.
3. **Autoverificação e Entrega:** Rode o checklist de `audit-protocol.md` (incluindo compatibilidade com `skills.py` e orçamento `< 6 KB`); em produção, salve 1 skill por turno com placar.

## Gotchas

- **Agrupar conceitos com eixos opostos no mesmo módulo:** juntar regras contraditórias (ex.: obra desacoplada de código + guia acoplado linha a linha) contamina ambos; rode sempre o Teste de Tensão de Eixos antes de fechar o plano.
- **Quebrar o Chat Normal ao otimizar para a VM:** toda evolução deve usar regras condicionais por regime (1, 2 e 3), preservando 100% das proteções dos Regimes 1 e 2.
- **Vazar tom poético, gírias ou termos sensíveis a filtros de política:** mantenha prosa RFC sóbria (sem `cartucho`, `gatilho`, `disparo`, `guilhotina`, `golpe`, `mutilação`, `sequestro`, `Leis de Ferro`).
