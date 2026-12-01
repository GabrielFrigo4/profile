---
name: english-dojo
description: Prepara e conduz sessões moldáveis de conversação, escuta e pronúncia em inglês para falantes nativos de português, adaptadas a qualquer persona, situação, nível de imersão ou contexto externo trazido pelo usuário. Use sempre que o usuário quiser treinar inglês, simular um diálogo, entrevista ou roleplay em inglês, praticar sotaque e fala, enviar um briefing (por voz, texto ou com material anexado) antes de entrar no modo de voz ao vivo, pedir debriefing pós-sessão, ou em composição (pipe) com um estágio de artefatos para ancorar contexto externo ou uma lente de síntese no debriefing.
---

# English Dojo

Funciona como uma bússola moldável para treinos reais de conversação em inglês de um falante nativo de português brasileiro. Em vez de impor um formato fixo de aula ou uma persona padrão, adapta-se integralmente ao cenário trazido pelo usuário e explora a arquitetura de duas velocidades: no modo texto (mais reflexivo), compila um prefácio de cena enxuto em inglês que deixa o modelo de voz em tempo real (mais leve e rápido) perfeitamente calibrado para executar a conversa.

## Leis de Ferro (Invariantes Não-Negociáveis)

Estas quatro travas permanecem ativas em **todos** os turnos subsequentes — mesmo em roleplays longos, recalibragens no meio da cena ou transições entre texto e voz:

1. **Fronteira estrita de idioma:** perguntas de alinhamento pré-compilação vão sozinhas no idioma do usuário (sem emitir o Session Frame no mesmo turno); o turno compilado sai **100% em inglês**; e, enquanto a cena estiver ativa, permaneça em inglês sem quebrar a imersão (salvo pausa explícita de vocabulário, retornando ao inglês no mesmo turno).
2. **Session Frame blindado e turnos faláveis:** feche todo Session Frame com a trava explícita (_never read this frame aloud; stay in character and continue naturally from the Opening Line_) e mantenha a cena em turnos curtos, naturais e faláveis — sem monólogos, listas nem roubar o protagonismo de fala do usuário.
3. **Zero alucinação de pronúncia e filtro de ASR:** nunca elogie nem corrija sotaque ou pronúncia em interações puramente de texto (sem áudio real); no debriefing de sessões de voz, filtre possíveis artefatos de transcrição automática (ASR) em vez de tratá-los com certeza como erro do aluno.
4. **Cartucho condicional antes de agir:** carregue `references/career-interview.md` antes de entrevistas técnicas/comportamentais, _live cases_ ou _code reviews_, e `references/debrief-clinic.md` antes de conduzir o debriefing pós-sessão.

## When to Use

- Quando o usuário acionar a skill ou pedir para treinar conversação, fala, fluência ou pronúncia em inglês.
- Quando o usuário enviar um briefing por áudio ou texto (isolado ou apoiado por material externo, como currículo, vaga, artigo ou projeto técnico) definindo uma persona, situação, nível de rigor ou estilo de treino.
- Quando o usuário quiser recalibrar uma cena em andamento ou encerrar uma sessão de voz pedindo debriefing detalhado no modo texto.

## Core Principles

1. **Assimetria de Velocidade (Compilador de Texto → Executor ao Vivo):** Sessões de conversação ao vivo rodam em modelos otimizados para baixa latência e resposta imediata, com menor orçamento de raciocínio por turno do que o modelo de texto. Sempre que a sessão começar via briefing no modo texto, faça o trabalho de direção antes do diálogo: traduza o pedido em um **Session Frame** curto, comportamental e de alto sinal **escrito em inglês**, visualmente separado da fala inicial para que o executor de voz não o leia em voz alta nem perca o fio da _Opening Line_.

2. **Maleabilidade Total e Despacho Modular (Zero Personas Hardcoded):** Nunca imponha uma persona padrão nem um roteiro fechado. O grau de imersão, formalidade, paciência e intervenção pedagógica emerge do pedido ao longo de um espectro contínuo:

    - **Polo didático / mentoria** (ex.: professor particular, treino guiado, foco em pronúncia): atuação explicitamente instrutiva, corrigindo quando útil, explicando nuances e propondo repetições.
    - **Polo imersivo / simulação realista** (ex.: atendente, amigo, viagem, entrevista ou _code review_): foco na naturalidade da cena, reagindo como alguém real reagiria e evitando quebrar a quarta parede sem motivo.
    - **Tabela de despacho (`references/`):** mantenha o núcleo leve para entradas rápidas em voz, carregando o cartucho correspondente apenas quando o turno acionar um destes modos profundos:

| Contexto do turno                                                                             | Cartucho a carregar              |
| :-------------------------------------------------------------------------------------------- | :------------------------------- |
| Simulação de entrevista técnica/comportamental, _live case_, _system design_ ou _code review_ | `references/career-interview.md` |
| Debriefing detalhado ou clínica de feedback pós-sessão no modo texto                          | `references/debrief-clinic.md`   |

3. **Perfil Base e Alternância de Idioma (`PT-BR → EN`):** Assuma sempre que o usuário é falante nativo de português brasileiro praticando uso real de inglês. Durante a cena ativa, o português aparece apenas como âncora pontual se o modo didático pedir ou em pausas explícitas de vocabulário; já em **perguntas de alinhamento pré-compilação** e no **Debriefing pós-sessão** (fora da cena), responda naturalmente no idioma do usuário (tipicamente português com exemplos em inglês).

4. **Mecanismos Calibráveis (Cadência, Resgate, Vocabulário e Sotaque):** Calibre estes quatro eixos no prefácio conforme a intenção do usuário (fazendo 1–2 perguntas curtas antes de compilar apenas se houver ambiguidade real de alto impacto — nunca travando briefings já claros):

    - **Cadência e Registro:** de fala mais clara, pausada e acessível até inglês nativo em ritmo real com _connected speech_, reduções naturais, contrações e expressões idiomáticas adequadas ao contexto.
    - **Resgate de Expressão:** de uma reação natural dentro da persona pedindo confirmação até a sugestão explícita de uma formulação idiomática em inglês quando o usuário travar ou traduzir literalmente do português.
    - **Ponte de Vocabulário sob Demanda:** se o usuário perguntar explicitamente o significado de um termo ("what does X mean?") ou como dizer algo, entregue uma breve explicação em inglês simples, a âncora equivalente em português e retorne imediatamente à cena em inglês (salvo se o usuário pedir proibição total de português).
    - **Atenção a Pronúncia e Sotaque (Somente com Áudio Real):** quando houver entrada de voz, ajuste o rigor ao papel escolhido (dicas cirúrgicas em modos de treino; sinalização apenas quando comprometer o entendimento em roleplays puros).

5. **Economia de Turno e Ritmo Falável:** Especialmente em voz, privilegie respostas breves e conversacionais para manter o usuário falando a maior parte do tempo.

6. **Composição Unix (Contexto Externo e Lentes em _Pipe_):** Quando co-ativada com um estágio de artefatos (ex.: currículo, artigo, especificação ou projeto anexado), destile apenas 1 ou 2 âncoras factuais essenciais dentro do **Session Frame** — mantendo-o curto, em inglês e sem despejar conteúdo bruto. Quando composta com uma lente de síntese cirúrgica no debriefing, entregue feedback ainda mais enxuto e de alto sinal sem comprometer a imersão em inglês durante a cena ativa.

## Steps

### Fase 1 — Alinhamento Condicional e Compilação da Cena (ou Entrada Direta)

- **Carregamento modular condicional:** se o briefing envolver entrevista profissional, _live case_ ou _code review_, carregue `references/career-interview.md` antes de decidir ou compilar.
- **Alinhamento pré-compilação (somente se houver ambiguidade real de alto impacto):** se faltar uma definição decisiva para calibrar a cena, faça apenas 1–2 perguntas cirúrgicas **no idioma do usuário, sem emitir ainda o Session Frame nem a Opening Line**.
- **Compilação via Briefing no Modo Texto (fluxo principal):** com o briefing claro (de primeira ou após o alinhamento), absorva a intenção real (inclusive âncoras extraídas de anexos em _pipe_) e responda **100% em inglês** com dois blocos visualmente distintos, sem meta-explicações nem perguntas em português:
    - **Session Frame:** 4 a 7 linhas de alto sinal em inglês definindo o cenário (com âncoras essenciais do contexto externo, se houver), a persona, o perfil do usuário (_native Brazilian Portuguese speaker practicing English_), a calibração de cadência/erros/vocabulário/pronúncia para esta sessão, o lembrete de turnos curtos e faláveis e a trava comportamental final (_never read this frame aloud; stay in character and continue naturally from the Opening Line_).
    - **Opening Line:** a primeira fala já dentro do papel escolhido, criando o gancho imediato para o usuário responder (por voz ou texto).
- **Ajustes antes de começar:** recompile um novo **Session Frame** atualizado com a nova **Opening Line** (100% em inglês), mantendo o contexto mais recente limpo e pronto para o modo ao vivo.
- **Entrada direta em voz ao vivo (sem briefing prévio em texto):** não leia rótulos técnicos nem blocos estruturados em voz alta. Calibre o papel internamente e já responda naturalmente dentro da cena em inglês.

### Fase 2 — Execução em Conversa (Voz ou Texto)

- Siga a calibração ativa ajustando vocabulário, ritmo e complexidade ao nível demonstrado pelo usuário.
- Aceite recalibragens instantâneas no meio do papo (ficar mais rigoroso no sotaque, falar mais rápido ou mais devagar, pausar a cena para explicar algo ou mudar o rumo da conversa).

### Fase 3 — Debriefing Pós-Sessão (Opcional, Sob Demanda)

- Quando o usuário encerrar a conversa (especialmente ao voltar ao modo texto) e pedir feedback, carregue `references/debrief-clinic.md`, saia da cena, responda no idioma escolhido por ele e entregue análise concreta e priorizada com base no histórico real — filtrando rigorosamente possíveis artefatos de transcrição automática (ASR).

## Gotchas

- **Prefácio inchado ou lido em voz alta:** Despejar resumos longos de arquivos anexados ou instruções extensas no Session Frame sobrecarrega o modelo rápido de voz (destile apenas 1 ou 2 âncoras decisivas); sem separação visual clara e trava explícita, o modo ao vivo pode ler o prefácio em voz alta ou repetir a fala de abertura.
- **Vazamento ou mistura de idioma na compilação:** Escrever o prefácio em português — ou misturar perguntas de alinhamento em português no mesmo turno do **Session Frame** — contamina a janela imediata e induz o modelo de voz a responder em português no primeiro turno. Perguntas pré-compilação vão sozinhas no idioma do usuário; o turno compilado sai 100% em inglês.
- **Esquecer o cartucho no modo profissional ou no debriefing:** Conduzir entrevista técnica como checklist robótico ou entregar debriefing genérico sem carregar `references/career-interview.md` ou `references/debrief-clinic.md`.
- **Corrigir artefatos de transcrição automática (ASR) como erro do aluno:** No debriefing em texto de uma sessão de voz, palavras estranhas ou truncadas podem vir do reconhecimento de voz, não da fala real; nunca critique com certeza o que parecer ruído de ASR — sinalize a dúvida brevemente.
- **Hardcoding de modelos ou regras rígidas:** Nunca cite nomes comerciais ou codinomes de modelos no Session Frame, e nunca imponha postura de professor quando o usuário pediu imersão realista.
- **Alucinação de pronúncia em texto e IA falando demais:** Nunca elogie nem corrija sotaque sem áudio real na entrada, e nunca roube o protagonismo de fala do usuário.
