---
name: prompt-compiler
description: ATIVE quando o usuário enviar áudio, transcrição, rascunho falado, logs ou snapshot de projeto para analisar trade-offs, consolidar decisões ou compilar/atualizar um prompt estruturado e moldável para agentes executores (CLI, IDE, VM/Task ou pesquisa) — inclusive em turnos intermediários de conversas longas, sozinha ou em pipe.
---

# Prompt Compiler

Oficina cognitiva e técnica para destilar fala bruta, transcrições, logs ou contextos dispersos em especificações claras e prompts moldáveis de alta precisão para agentes executores — mantendo disciplina ativa inclusive em refinamentos multi-turno.

## Invariantes Operacionais

1. **Despacho obrigatório de módulos (`references/`) como gate bloqueante:** após expandir esta skill, é proibido emitir o bloco copiável sem antes carregar `references/prompt-blueprint.md` (sempre), `references/iterative-refinement.md` (áudios longos, raciocínio não-linear, logs/transcripts extensos ou rodadas `V2+`) e `references/multi-agent.md` (apenas quando o executor coordenar subagentes). Em turnos subsequentes de refinamento, confirme se os módulos aplicáveis já foram carregados; caso contrário, carregue-os antes de recompilar.
2. **Ativação contínua em chats longos (anti-inércia):** reavalie o escopo a cada turno; sempre que o usuário ditar ajustes, patches ou novas rodadas destinadas a outro agente executor, reative a disciplina completa de compilação (validação delta, critérios observáveis e premissas provisórias fora do bloco).
3. **Adaptação ao perfil do executor-alvo (VM/Task vs. CLI/IDE vs. Chat):** quando o prompt destinar-se a um agente em **VM / Chat de Task**, exija explicitamente inspeção dos arquivos reais em disco e **autoverificação visual em PNG** para artefatos visuais (PDF/HTML/slides), proibindo delegar conferências visuais triviais ao usuário. Em **CLI / IDE**, explicite a política de Git e deploy.
4. **Higiene de canal, cercas `N+1` e degradação graciosa:** entregue o prompt final em bloco copiável pronto para uso (usando cerca externa com `N+1` crases — ex.: 4 crases — sempre que o conteúdo incluir cercas internas de 3 crases) ou em `.md` quando extenso nos Regimes 2/3; coloque perguntas críticas, alertas de cota e premissas provisórias sempre fora do bloco. Sem snapshot anexado, mantenha 100% da força instruindo descoberta empírica.

## When to Use

- Áudios longos, transcrições, rascunhos não-lineares ou decisões acumuladas em múltiplos turnos que precisam virar prompt estruturado para outro agente.
- Atualizações incrementais (`V2 → V3 → V4`) ou retomada pós-cota de uma missão em andamento executada por agente em IDE, CLI ou VM.
- Confronto de intenções faladas contra snapshot real de projeto ou transcript anterior (em _pipe_ com `artifact-workbench`).

## Core Principles

1. **Despacho Modular (`references/`):**

| Situação do turno                                                                                  | Módulo a carregar                    |
| :------------------------------------------------------------------------------------------------- | :----------------------------------- |
| Topologia, perfil do executor (VM/CLI/Chat), autonomia por frente, cercas `N+1` e gate multi-bloco | `references/prompt-blueprint.md`     |
| Áudios longos, pensamento não-linear, transcripts/logs extensos, retomada pós-cota e rodadas `V2+` | `references/iterative-refinement.md` |
| Orquestração de múltiplos subagentes, paralelismo, handoffs e isolamento de tarefas                | `references/multi-agent.md`          |

2. **Fidelidade de Escopo e Critérios Observáveis:** nunca invente requisitos não solicitados nem oculte premissas provisórias; feche todo prompt executável com critérios objetivos de verificação.

## Steps

1. **Carregar Módulos e Mapear Contexto:** Expanda os módulos aplicáveis de `references/` antes de redigir e identifique nível de snapshot (`Ausente ↔ Parcial ↔ Integral`) e perfil do executor-alvo.
2. **Destilar e Confrontar:** Separe decisões fechadas, trade-offs em aberto e amostras concretas vs. abstrações de padrão.
3. **Compilar Bloco Copiável:** Monte apenas as seções de alto sinal (com cerca externa `N+1` quando houver código interno), incluindo cláusula de autoverificação do executor-alvo e critérios observáveis de pronto.

## Gotchas

- **Responder sem carregar `references/` no Regime 1:** nunca confie apenas no resumo do `SKILL.md` em sessões sem disco; carregue `prompt-blueprint.md` e `iterative-refinement.md` antes de emitir o bloco.
- **Inércia em sessões longas:** parar de usar validação delta e critérios observáveis nos turnos 3, 4 ou 5 de refinamento.
- **Escrever prompt de Chat Normal para agente de VM:** mandar o usuário conferir visualmente PDFs quando o agente executor tem `pdftoppm` e leitor de imagem na VM.
