---
name: skill-architect
description: ATIVE para criar nova skill, transformar fluxo em skill reutilizável, evoluir, reduzir, realocar módulos em references/, ajustar comportamento pós-fricção, auditar/revisar skills ou reorganizar o equilíbrio do ecossistema (dividir, fundir, renomear, substituir ou aposentar) no padrão Núcleo + Módulos.
---

# Skill Architect

Ambiente de design, auditoria e curadoria evolutiva para manter skills adaptáveis (**guias baseados em princípios**, nunca formulários rígidos) no padrão **Núcleo + Módulos (100% Markdown)** — com realocação sem perda, `SKILL.md <= 6 KB`, despacho em 2 níveis, `description` _Trigger-First_ e tom técnico sóbrio (estilo RFC).

## Invariantes Operacionais

1. **Mutação serializada (1 skill por turno):** nunca salve ou atualize duas ou mais skills em produção no mesmo turno — empilhar cartões de permissão bloqueia a interface. Conclua 1 skill, exiba o placar e aguarde sinal do usuário.
2. **Armazenamento real antes de opinar ou editar:** nunca audite ou atualize de memória nem só pela `description`; leia `SKILL.md` e `references/` reais primeiro e, em modo auditoria, entregue o diagnóstico por severidade antes de mutar.
3. **Higiene de sandbox e medição isolada:** siga a higiene de sandbox da Camada 0 (`chr(96) * 3`, `find_spec`/`try...except`, `stdout` curto); nunca cole `SKILL.md`/`references/*.md` em Python nem no `stdout`, e meça `len(description)` passando apenas a string curta.
4. **Tudo textual = `.md`, orçamento sem perda e tom técnico RFC:** nunca empacote `.py`/`.sh`/`.js`, arquivos sem extensão nem extensões textuais soltas; mantenha `description` _Trigger-First_ (meta `<= 360` chars, teto duro 1024), `SKILL.md <= 6 KB` (`<= 128` linhas) com realocação sem perda em `references/`, e prosa técnica sóbria (sem metáforas poéticas, coloquialismos, hipérboles ou termos marciais/sensíveis a filtros de política).

## When to Use

- Criar skill sob medida ou transformar fluxo recorrente ou problema prático em skill reutilizável.
- Evoluir, especializar, ajustar ou reorganizar skill existente (realocando conteúdo entre núcleo e `references/` sem perda).
- Auditar ou revisar detalhadamente uma skill ou o ecossistema inteiro (defeitos, _drift_, excesso de volume, overhead de boot, regras do sandbox, Clean Code, POSIX, tom técnico/lexical, condições de ativação, módulos e composição em _pipe_).
- Reorganizar o ecossistema: dividir, fundir, renomear, substituir ou aposentar skills.

## Core Principles

1. **Despacho de Módulos (`references/`):** Carregue o(s) módulo(s) aplicável(is) antes de projetar, modularizar ou auditar:

| Objetivo do turno                                                                                                                                               | Módulo a carregar                |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------- |
| Projetar, criar, atualizar ou modularizar skills (Camada 0 vs. skills, despacho em 2 níveis, `Invariantes Operacionais`, tom RFC, _Trigger-First_ e orçamentos) | `references/design-blueprint.md` |
| Auditar, revisar proativamente ou validar skills (severidades, filtro de plataforma, checklist de 6 pontos, higiene lexical e testes isolados)                  | `references/audit-protocol.md`   |

2. **Fronteira Camada 0 (`PROMPT.md`) ↔ Skills Opcionais e Desduplicação Leve:** Regras universais de ambiente, contingência de runtime, _batching_ em 2 fases e continuidade pós-expansão vivem como fonte única nos blocos modulares de `PROMPT.md` (Camada 0, neutra em estilo). Nos `SKILL.md`, use ponteiros curtos de 1 linha em vez de repetir parágrafos inteiros (reduzindo ruído sem perder resiliência). Preferências opcionais pertencem exclusivamente às skills (`<domínio>-<ofício>`), com despacho em 2 níveis (fluxo comum no núcleo vs. módulos obrigatórios para especialidades) e isolamento em _pipes_ sob degradação parcial.
3. **Modos (`Maturação ↔ Compilação Direta ↔ Auditoria`) e Revisão Proativa:** Em ambiguidade real, analisar e perguntar objetivamente; com recorte fechado, compilar diretamente; em auditoria, entregar diagnóstico antes de mutar. Em toda edição, manter revisão proativa ativa para desvios objetivos (Clean Code, POSIX, tom RFC/higiene lexical, UTF-8 `→`/`↔`/`—`, volume e overhead de boot) sem ruído artificial nem falsos positivos do backend.

## Steps

1. **Modo, Leitura Real e Despacho:** Identifique o modo, carregue `design-blueprint.md` e/ou `audit-protocol.md` e leia integralmente os arquivos reais da(s) skill(s).
2. **Projeto ou Diagnóstico:** Estruture com realocação sem perda (`SKILL.md <= 6 KB`, despacho em 2 níveis, `description` _Trigger-First_, tom técnico RFC, Clean Code, POSIX moderno, UTF-8) — ou classifique achados por severidade.
3. **Autoverificação e Salvamento Serializado:** Execute o checklist de 6 pontos de `audit-protocol.md` (medindo `len(description)` só com string curta e testando código isoladamente sem crases triplas); em mutação, salve 1 skill por turno com placar.

## Gotchas

- **Redundância pesada com `PROMPT.md` ou ritual obrigatório em fluxo trivial:** Repetir blocos inteiros da Camada 0 no `SKILL.md` ou forçar leitura de módulos extensos em tarefas simples induz o modelo a ignorar `references/` e aumenta o overhead de boot; prefira ponteiro curto + despacho em 2 níveis.
- **Confundir redução de núcleo com perda de conteúdo:** Reduzir `SKILL.md` significa realocar detalhes profundos em módulos focados sob demanda, nunca apagar extensões, compiladores ou casos de borda.
- **Vazar tom poético, gírias ou termos sensíveis a filtros de política:** Evite metáforas teatrais, termos marciais/viscerais (`cartucho`, `gatilho`, `disparo`, `guilhotina`, `golpe`, `mutilação`, `sequestro`, `Leis de Ferro`) e coloquialismos em skills e `PROMPT.md`.
- **Mutação em lote, auditoria de memória ou falsos positivos de plataforma:** Salve 1 skill por turno, leia o armazenamento real antes de opinar e ignore artefatos do backend (`### 1\.`, tabelas achatadas no `SKILL.md`).
