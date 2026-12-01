---
name: skill-architect
description: ATIVE para criar nova skill, transformar fluxo em skill reutilizável, evoluir, reduzir, realocar módulos em references/, ajustar comportamento pós-fricção, auditar/revisar skills ou reorganizar o equilíbrio do ecossistema (dividir, fundir, renomear, substituir ou aposentar) no padrão Núcleo + Módulos.
---

# Skill Architect

Ambiente de design, auditoria e curadoria evolutiva para manter skills adaptáveis (**guias baseados em princípios**, nunca formulários rígidos) no padrão **Núcleo + Módulos (100% Markdown)** — com realocação sem perda, `SKILL.md <= 6 KB`, módulos focados, `description` _Trigger-First_ e tom técnico sóbrio (estilo RFC).

## Invariantes Operacionais

1. **Mutação serializada (1 skill por turno):** nunca salve ou atualize duas ou mais skills em produção no mesmo turno — empilhar cartões de permissão bloqueia a interface. Conclua 1 skill, exiba o placar e aguarde sinal do usuário.
2. **Armazenamento real antes de opinar ou editar:** nunca audite ou atualize de memória nem só pela `description`; leia `SKILL.md` e `references/` reais primeiro e, em modo auditoria, entregue o diagnóstico por severidade antes de mutar.
3. **Higiene de sandbox (anti-_fence breakout_ + _probe-first_ não-stdlib):** nunca cole `SKILL.md`/`references/*.md` nem crases triplas literais em Python ou `stdout` (use `chr(96) * 3` e sanitize saídas), meça `len(description)` só com a string curta e proteja todo `import` não-stdlib com `importlib.util.find_spec` ou `try...except ImportError`.
4. **Tudo textual = `.md`, orçamento sem perda e tom técnico RFC:** nunca empacote `.py`/`.sh`/`.js`, arquivos sem extensão nem extensões textuais soltas; mantenha `description` _Trigger-First_ (meta `<= 360` chars, teto duro 1024), `SKILL.md <= 6 KB` (`<= 128` linhas) com realocação sem perda em `references/`, e prosa técnica sóbria (sem metáforas poéticas, coloquialismos, hipérboles ou termos marciais/sensíveis a filtros de política).

## When to Use

- Criar skill sob medida ou transformar fluxo recorrente ou problema prático em skill reutilizável.
- Evoluir, especializar, ajustar ou reorganizar skill existente (realocando conteúdo entre núcleo e `references/` sem perda).
- Auditar ou revisar detalhadamente uma skill ou o ecossistema inteiro (defeitos, _drift_, excesso de volume, regras do sandbox, Clean Code, POSIX, tom técnico/lexical, condições de ativação, módulos e composição em _pipe_).
- Reorganizar o ecossistema: dividir, fundir, renomear, substituir ou aposentar skills.

## Core Principles

1. **Despacho de Módulos (`references/`):** Carregue o(s) módulo(s) aplicável(is) antes de projetar, modularizar ou auditar:

| Objetivo do turno                                                                                                                                            | Módulo a carregar                |
| :----------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------- |
| Projetar, criar, atualizar ou modularizar skills (Camada 0 vs. skills, matriz de decisão, `Invariantes Operacionais`, tom RFC, _Trigger-First_ e orçamentos) | `references/design-blueprint.md` |
| Auditar, revisar proativamente ou validar skills (severidades, filtro de plataforma, checklist de 6 pontos, higiene lexical e testes isolados)               | `references/audit-protocol.md`   |

2. **Fronteira Camada 0 (`PROMPT.md`) ↔ Skills Opcionais e _Pipe_:** Regras universais de ambiente, sandbox e ativação pertencem aos blocos modulares de `PROMPT.md` (Camada 0, neutra em estilo). Preferências opcionais (brevidade, idioma, estilo de código, persona) pertencem exclusivamente às skills (`<domínio>-<ofício>`), que compõem em 2–4 skills simultâneas referenciando papéis funcionais e propagando as 3 regras de sandbox (`chr(96) * 3` + `stdout` curto, _probe-first_ não-stdlib e _batching_/checkpoints) em toda skill executora de Python.
3. **Modos (`Maturação ↔ Compilação Direta ↔ Auditoria`) e Revisão Proativa:** Em ambiguidade real, analisar e perguntar objetivamente; com recorte fechado, compilar diretamente; em auditoria, entregar diagnóstico antes de mutar. Em toda edição, manter revisão proativa ativa para desvios objetivos (Clean Code, POSIX, tom RFC/higiene lexical, UTF-8 `→`/`↔`/`—`, volume) sem ruído artificial nem falsos positivos do backend.

## Steps

1. **Modo, Leitura Real e Despacho:** Identifique o modo, carregue `design-blueprint.md` e/ou `audit-protocol.md` e leia integralmente os arquivos reais da(s) skill(s).
2. **Projeto ou Diagnóstico:** Estruture com realocação sem perda (`SKILL.md <= 6 KB`, módulos focados, `description` _Trigger-First_, tom técnico RFC, Clean Code, POSIX moderno, UTF-8) — ou classifique achados por severidade.
3. **Autoverificação e Salvamento Serializado:** Execute o checklist de 6 pontos de `audit-protocol.md` (medindo `len(description)` só com string curta e testando código isoladamente sem crases triplas); em mutação, salve 1 skill por turno com placar.

## Gotchas

- **Confundir redução de núcleo com perda de conteúdo:** Reduzir `SKILL.md` significa realocar detalhes profundos em módulos focados sob demanda, nunca apagar extensões, compiladores ou casos de borda.
- **Vazar tom poético, gírias ou termos sensíveis a filtros de política:** Evite metáforas teatrais, termos marciais/viscerais (`cartucho`, `gatilho`, `disparo`, `guilhotina`, `golpe`, `mutilação`, `sequestro`, `Leis de Ferro`) e coloquialismos em skills e `PROMPT.md`.
- **Esquecer regras do sandbox ou deixar módulos extensos demais:** Propague anti-_fence breakout_ + _probe-first_ não-stdlib para toda skill executora de Python e divida módulos > ~25 KB que misturam caso comum e caso raro.
- **Mutação em lote, auditoria de memória ou falsos positivos de plataforma:** Salve 1 skill por turno, leia o armazenamento real antes de opinar e ignore artefatos do backend (`### 1\.`, tabelas achatadas no `SKILL.md`).
