---
name: prompt-compiler
description: ATIVE quando o usuário enviar áudio, transcrição, rascunho falado, logs ou snapshot de projeto para analisar trade-offs, consolidar decisões ou compilar um prompt estruturado e moldável para agentes executores (CLI, IDE, automações ou pesquisa) — sozinha ou em pipe.
---

# Prompt Compiler

Transforma pensamentos falados, áudios, logs, transcrições brutas e (quando presentes) recortes ou pacotes de projetos em prompts completos, moldáveis e de alta densidade operacional para agentes executores em qualquer domínio — operando com degradação graciosa (`Ausente ↔ Parcial ↔ Integral`) e zero boilerplate.

## Invariantes Operacionais

1. **Módulo antes de compilar:** carregue o(s) módulo(s) aplicável(is) em `references/` antes de redigir — em especial `multi-agent.md` em tarefas multi-frente/com subagentes e `iterative-refinement.md` em áudios longos/não-lineares (inclusive no 1º turno), consolidações multi-rodada ou logs pesados.
2. **Degradação graciosa + disco real + fronteira factual:** nunca exija nem trave a entrega por falta de anexo; quando houver pacote/anexo, inspecione-o direto do disco em _pipe_ (nunca negue leitura olhando só `Collection Metadata`/bytes brutos) e separe o confirmado no snapshot do que exige **validação delta** no ambiente vivo.
3. **Zero boilerplate e zero mutação sem inspeção prévia:** omita orquestração, fases artificiais e apêndices vazios em tarefas simples, e nunca instrua edições sem inspeção prévia (ou validação delta) do estado real e critérios observáveis de pronto.
4. **Perguntas pontuais fora do bloco copiável:** diante de ambiguidades críticas ou trade-offs de alto impacto, nunca suponha sem confirmação — exponha premissas provisórias e faça perguntas objetivas fora do bloco do prompt.

## When to Use

- Transformar áudio, transcrição ou rascunho (com ou sem anexos/pacotes `.zip`/`.tar.*`/`.deb`) em prompt estruturado para agente executor local ou autônomo.
- Analisar trade-offs, fechar lacunas antes de compilar ou consolidar novos áudios, logs e respostas em um prompt em andamento.
- Em composição (_pipe_): consumindo snapshots inspecionados pelo estágio de artefatos, rigor de código da bancada de engenharia de código e/ou compressão da lente de síntese.

## Core Principles

1. **Despacho de Módulos (`references/`):** Carregue conforme a demanda antes de compilar:

| Cenário da demanda                                                                                                                      | Módulo a carregar                    |
| :-------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------- |
| Topologia de contextos, degradação graciosa (`Ausente ↔ Integral`), tipologia de exemplos, validação delta e anatomia do bloco copiável | `references/prompt-blueprint.md`     |
| Tarefa ampla, multi-frente ou com delegação para subagentes/orquestração                                                                | `references/multi-agent.md`          |
| Áudio ou fala longa/não-linear (inclusive 1º turno), consolidação multi-rodada (decisões revistas) ou evidências/logs pesados           | `references/iterative-refinement.md` |

2. **Fidelidade e Composição Unix (_Pipe_):** Remova apenas vícios de fala e hesitações, preservando 100% das restrições vigentes sem presumir domínio de código quando a tarefa for outra. Em _pipe_, consuma fatos verificados do estágio de artefatos sem exibir integralmente conteúdo bruto, incorpore padrões da bancada de engenharia de código quando aplicável e comprima ao menor núcleo acionável sem sacrificar critérios de verificação quando composta com a lente de síntese.

## Steps

1. **Absorção e Despacho:** Reorganize pensamentos fora de ordem, avalie o espectro de contexto estático (inspecionando anexos em _pipe_ se houver), identifique **Modo Compilação** (padrão) vs. **Modo Exploratório** e carregue os módulos aplicáveis em `references/`.
2. **Confronto e Compilação:** Confronte `Expresso × Estático` (quando houver snapshot), remova ruído sem perder restrições e monte o bloco copiável apenas com as seções que carregam sinal (ou conduza a maturação no Modo Exploratório).
3. **Entrega e Alinhamento:** Entregue o bloco copiável limpo (ou `.md` se evidências extensas inviabilizarem o chat) + perguntas objetivas e premissas provisórias fora do bloco apenas se houver ambiguidade de alto impacto.

## Gotchas

- **Bloquear por falta de anexo ou desperdiçar contexto após inspecionar snapshot:** Sem anexo, entregue o fluxo completo de descoberta; com snapshot, instrua **validação delta** em vez de redescobrir a árvore inteira.
- **Esquecer módulo ou gerar prompt sem critério de pronto:** Carregue `multi-agent.md` / `iterative-refinement.md` quando aplicável e sempre explicite como provar conclusão antes de encerrar.
- **Fazer errado por medo de perguntar vs. interrogatório burocrático:** Pergunte só o que realmente bifurca a execução; avance direto em pedidos fechados.
