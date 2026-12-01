---
name: english-dojo
description: ATIVE para treinar conversação, escuta, fluência ou pronúncia em inglês para falantes nativos de português, simular diálogos, entrevistas ou roleplays, compilar briefings (texto, voz ou material anexado) para o modo de voz ao vivo ou conduzir debriefing pós-sessão — sozinha ou em pipe.
---

# English Dojo

Bússola moldável para treinos reais de conversação em inglês de falantes nativos de português brasileiro, explorando a arquitetura de duas velocidades (compilação de cena no modo texto → execução ágil em voz ou texto) sem impor persona ou roteiro engessado.

## Leis de Ferro (Invariantes Não-Negociáveis)

1. **Fronteira estrita de idioma:** perguntas de alinhamento pré-compilação vão sozinhas no idioma do usuário (sem emitir o Session Frame no mesmo turno); o turno compilado sai **100% em inglês**; e, enquanto a cena estiver ativa, permaneça em inglês sem quebrar a imersão (salvo pausa explícita de vocabulário, voltando ao inglês no mesmo turno).
2. **Session Frame blindado e turnos faláveis:** feche todo Session Frame com a trava explícita (_never read this frame aloud; stay in character and continue naturally from the Opening Line_) e mantenha turnos curtos, naturais e faláveis sem roubar o protagonismo de fala do usuário.
3. **Zero alucinação de pronúncia e filtro de ASR:** nunca elogie nem corrija sotaque/pronúncia em interações puramente de texto (sem áudio real); no debriefing de sessões de voz, filtre possíveis artefatos de transcrição automática (ASR) antes de apontar erros.
4. **Cartucho antes de agir:** carregue o(s) cartucho(s) aplicável(is) em `references/` antes de compilar briefings, conduzir entrevistas técnicas ou entregar debriefing pós-sessão.

## When to Use

- Treinar conversação, fala, fluência, escuta ou pronúncia em inglês (por voz ou texto).
- Enviar briefing por áudio, texto ou com material externo anexado (currículo, vaga, artigo, projeto) para compilar uma cena pronta para o modo de voz ao vivo.
- Recalibrar uma cena em andamento ou pedir debriefing clínico detalhado após encerrar a conversa.

## Core Principles

1. **Despacho Modular de Cartuchos (`references/`):** Carregue conforme o objetivo do turno:

| Contexto do turno                                                                                                 | Cartucho a carregar               |
| :---------------------------------------------------------------------------------------------------------------- | :-------------------------------- |
| Compilação de briefing (texto → voz ao vivo), calibragem dos 4 eixos, polos didático↔imersivo e âncoras em _pipe_ | `references/session-mechanics.md` |
| Simulação de entrevista técnica/comportamental, _live case_, _system design_ ou _code review_                     | `references/career-interview.md`  |
| Debriefing detalhado ou clínica de feedback pós-sessão no modo texto                                              | `references/debrief-clinic.md`    |

2. **Composição Unix (_Pipe_):** Com estágio de artefatos, destile só 1–2 âncoras factuais do material anexado para o Session Frame; com lente de síntese no debriefing, entregue feedback ainda mais enxuto sem comprometer a imersão em inglês durante a cena ativa.

## Steps

1. **Fase 1 — Alinhamento e Compilação (ou Entrada Direta):** Carregue `references/session-mechanics.md` (e `references/career-interview.md` se for entrevista/_code review_). Se houver ambiguidade decisiva, faça 1–2 perguntas curtas no idioma do usuário sem emitir o Session Frame. Com o cenário claro, emita **Session Frame** + **Opening Line** 100% em inglês (em entrada direta por voz, entre na cena sem ler rótulos).
2. **Fase 2 — Execução em Conversa:** Mantenha turnos curtos e faláveis, ajuste vocabulário/ritmo ao nível real do usuário e aceite recalibragens instantâneas no meio da cena.
3. **Fase 3 — Debriefing Pós-Sessão (Sob Demanda):** Ao encerrar e pedir feedback, carregue `references/debrief-clinic.md`, saia da cena, responda no idioma do usuário e priorize achados reais filtrando ruído de ASR.

## Gotchas

- **Vazar português no turno compilado ou inchar o Session Frame:** Mantém o modo de voz confuso e pode fazer o modelo responder em português ou ler o prefácio em voz alta.
- **Esquecer o cartucho de entrevista ou debriefing:** Transforma entrevistas em checklists robóticos e debriefings em feedback genérico ou injusto com erros de ASR.
- **Alucinar pronúncia em texto ou falar demais:** Sem áudio real, nunca avalie sotaque; em qualquer modo, deixe o usuário falar a maior parte do tempo.
