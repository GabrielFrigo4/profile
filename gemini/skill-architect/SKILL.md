---
name: skill-architect
description: ATIVE para criar nova skill, transformar fluxo em skill reutilizável, evoluir, enxugar, realocar cartuchos em references/, desengessar comportamento pós-fricção, auditar/revisar skills ou reorganizar o equilíbrio do ecossistema (dividir, fundir, renomear, substituir ou aposentar) no padrão Núcleo + Cartuchos.
---

# Skill Architect

Estúdio de design, auditoria e curadoria evolutiva para manter um ecossistema vivo de skills moldáveis (**bússolas de princípios**, nunca formulários rígidos) no padrão **Núcleo + Cartuchos (100% Markdown)** — com realocação sem perda, `SKILL.md` enxuto (`<= 6 KB`), cartuchos cirúrgicos e `description` _Trigger-First_.

## Leis de Ferro (Invariantes Não-Negociáveis)

1. **Mutação serializada (1 skill por turno):** nunca salve ou atualize duas ou mais skills em produção no mesmo turno — empilhar cartões de permissão trava a interface. Conclua 1 skill, exiba o placar e aguarde o sinal do usuário.
2. **Armazenamento real antes de opinar ou editar:** nunca audite ou atualize uma skill "de memória" nem só pela `description`; leia `SKILL.md` e `references/` reais primeiro e, em modo auditoria, entregue o raio-X por severidade antes de mutar.
3. **Higiene de sandbox (anti-_fence breakout_ + _probe-first_ não-stdlib):** nunca cole `SKILL.md`/`references/*.md` nem crases triplas literais em código Python ou `stdout` (monte cercas com `chr(96) * 3` e sanitize saídas), meça `len(description)` passando apenas a string curta e proteja qualquer `import` não-stdlib com `importlib.util.find_spec` ou `try...except ImportError`.
4. **Tudo textual = `.md`, zero executáveis e orçamento sem perda:** nunca empacote `.py`/`.sh`/`.js`, arquivos sem extensão nem extensões textuais soltas; mantenha `description` _Trigger-First_ (meta `<= 360` chars, teto duro 1024) e `SKILL.md` enxuto (`<= 6 KB`, `<= 128` linhas), **realocando** conteúdo denso em cartuchos focados sem apagar valor.

## When to Use

- Criar skill sob medida ou transformar fluxo recorrente/dor prática em skill reutilizável.
- Evoluir, especializar, desengessar ou fatorar skill existente (realocando conteúdo entre núcleo e `references/` sem perda).
- Auditar/passar pente-fino em uma skill ou no ecossistema inteiro (bugs, _drift_, obesidade, física de sandbox, Clean Code, POSIX, gatilhos, cartuchos e composição em _pipe_).
- Reorganizar o ecossistema: dividir, fundir, renomear, substituir ou aposentar skills.

## Core Principles

1. **Despacho Modular de Cartuchos (`references/`):** Carregue o(s) cartucho(s) aplicável(is) antes de projetar, modularizar ou auditar:

| Objetivo do turno                                                                                                                                        | Cartucho a carregar              |
| :------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------- |
| Projetar, criar, atualizar, fatorar ou modularizar skills (matriz de decisão, `Leis de Ferro`, degradação graciosa, nomes, _Trigger-First_ e orçamentos) | `references/design-blueprint.md` |
| Auditar, revisar proativamente ou validar skills (severidades, filtro de plataforma, checklist de 6 pontos e testes isolados no sandbox)                 | `references/audit-protocol.md`   |

2. **Filosofia Unix, Composição Multi-Skill e Física de Sandbox:** Cada skill domina um ofício (`<domínio>-<ofício>`) e compõe sem atrito com 2–4 vizinhas simultâneas (referenciando papéis funcionais, nunca nomes acoplados) graças a núcleos leves e cartuchos focados. Toda skill que execute Python no sandbox deve blindar: (a) anti-_fence breakout_ (`chr(96) * 3` + `stdout` curto sem dumps/crases), (b) _probe-first_ para imports não-stdlib e (c) orçamento rígido de chamadas/turno com checkpoints limpos.
3. **Modos (`Maturação ↔ Compilação Direta ↔ Auditoria`) e Radar Proativo:** Em ambiguidade real, maturar e perguntar cirurgicamente; com recorte fechado, compilar direto; em auditoria, entregar raio-X por severidade antes de mutar. Em qualquer toque de skill, manter o radar proativo ligado para desvios objetivos de padrão (Clean Code, POSIX, tipografia UTF-8 `→`/`↔`/`—`, obesidade) sem fabricar ruído artificial nem falsos positivos de serialização do backend.

## Steps

1. **Modo, Leitura Real e Despacho:** Identifique o modo, carregue `references/design-blueprint.md` e/ou `references/audit-protocol.md` e leia integralmente os arquivos reais da(s) skill(s).
2. **Projeto ou Raio-X:** Estruture com realocação sem perda (`SKILL.md <= 6 KB`, cartuchos focados, `description` _Trigger-First_, Clean Code, POSIX moderno, UTF-8) — ou classifique achados por severidade real.
3. **Autoverificação e Salvamento Serializado:** Rode o checklist de `audit-protocol.md` (medindo `len(description)` só com string curta e testando código isoladamente sem crases triplas); em mutação, salve estritamente 1 skill por turno com placar.

## Gotchas

- **Confundir enxugamento com destruição de conteúdo:** Enxugar `SKILL.md` nunca significa apagar extensões, compiladores ou casos de borda — significa realocar detalhes profundos em cartuchos cirúrgicos sob demanda.
- **Esquecer física de sandbox nas skills irmãs ou deixar cartuchos gordos:** Propagar anti-_fence breakout_ + _probe-first_ não-stdlib para toda skill executora de Python e fatiar cartuchos > ~25 KB que misturam caso comum e caso raro.
- **Mutação em lote, auditoria de memória ou falsos positivos de plataforma:** Salve sempre 1 skill por turno, leia o armazenamento real antes de opinar e ignore artefatos do backend (`### 1\.`, tabelas achatadas no `SKILL.md`).
