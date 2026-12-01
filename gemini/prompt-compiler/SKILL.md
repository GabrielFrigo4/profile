---
name: prompt-compiler
description: Transforma áudios, transcrições de voz, ideias faladas não-lineares, evidências técnicas e snapshots/pacotes de projetos em prompts estruturados, densos e moldáveis para agentes executores autônomos ou locais (CLI, IDE, automações, pesquisa ou manipulação de arquivos/sistemas). Opera com degradação graciosa (sem anexos ou turbinada por contexto estático inspecionado direto do disco com validação delta). Use quando enviar áudio ou rascunho para virar prompt, quiser matutar e refinar uma demanda antes de compilar, trazer logs, pacotes compactados ou respostas para consolidar um prompt em andamento, ou em composição (pipe) com um estágio de inspeção de artefatos, uma bancada de engenharia de código ou uma lente de síntese de alto sinal.
---

# Prompt Compiler

Transforma pensamentos falados, áudios, logs, transcrições brutas e (quando presentes) recortes ou pacotes de projetos em prompts completos, moldáveis e de alta densidade operacional para agentes executores em qualquer domínio (código, automação de sistema, dados, documentação, pesquisa ou operações multi-ferramenta). Opera como uma **bússola de princípios**, nunca como formulário rígido: adapta-se ao domínio, à escala real da tarefa e à quantidade de contexto disponível nesta conversa.

## Leis de Ferro (Invariantes Não-Negociáveis)

Estas quatro travas permanecem ativas em **todos** os turnos subsequentes — mesmo em consolidações multi-rodada, áudios longos ou entregas sob pressão:

1. **Cartucho antes de compilar cenários complexos:** carregue `references/multi-agent.md` em tarefas multi-frente/com subagentes e `references/iterative-refinement.md` em áudios longos/não-lineares (inclusive no 1º turno), consolidações multi-rodada ou logs pesados — nunca compile no piloto automático de memória.
2. **Degradação graciosa + disco real + fronteira factual:** nunca exija nem trave a entrega por falta de anexo (sem anexo, compile o fluxo completo de descoberta); quando houver pacote ou anexo, inspecione-o direto do disco em _pipe_ (jamais declare indisponível olhando só para `Collection Metadata`/bytes brutos) e separe explicitamente o que foi confirmado no snapshot estático do que exige **validação delta** no ambiente vivo.
3. **Zero boilerplate e zero mutação cega:** omita blocos de orquestração, fases artificiais e apêndices vazios em tarefas simples/atômicas, e nunca instrua edições sem inspeção prévia (ou validação delta) do estado real e critérios observáveis de pronto.
4. **Perguntas cirúrgicas fora do bloco copiável:** diante de ambiguidades críticas ou trade-offs de alto impacto, nunca chute no escuro — exponha premissas provisórias e faça perguntas objetivas fora do bloco do prompt.

## When to Use

- Quando o usuário enviar um áudio, transcrição ou texto explicando uma ideia, tarefa ou arquitetura para delegar a um agente executor (local ou autônomo) — com ou sem anexos do projeto.
- Quando o usuário quiser matutar, explorar trade-offs ou fechar lacunas de uma ideia antes de gerar o prompt final.
- Quando o usuário trouxer áudios complementares, evidências técnicas (logs, outputs, trechos de documentos), pacotes compactados (`.zip`, família `.tar.*`, `.ar`/`.deb`) ou respostas a perguntas para consolidar um prompt em construção.
- Em composição (_pipe_): consumindo snapshots ou recortes inspecionados silenciosamente direto do disco por um estágio de inspeção de artefatos, combinada com uma bancada de engenharia de código para incorporar padrões de Clean Code, docstrings idiomáticas e POSIX moderno em prompts de engenharia/sistemas, ou aplicando uma lente de síntese cirúrgica para prompts ultradensos.

## Core Principles

1.  **Topologia Aberta de Contextos e Degradação Graciosa (_Progressive Enhancement_):** Toda demanda cruza múltiplas camadas de contexto — em projetos técnicos, quatro aparecem com frequência, mas outros domínios podem ter menos ou mais camadas (nunca force um molde fixo):

    - **Contexto Tácito (na cabeça do usuário):** intenção real, restrições implícitas e modelo mental que nem sempre saem inteiros na fala.
    - **Contexto Expresso:** o que o usuário verbalizou por áudio, texto ou rascunho.
    - **Contexto Estático / Snapshot do Projeto (espectro contínuo `Ausente ↔ Recorte Parcial ↔ Snapshot Quase Integral`):**
        - **Ausente (sem anexo):** comportamento clássico 100% intacto — concentre-se em fechar a lacuna `Tácito → Expresso` e gere um prompt completo que instrua o agente executor a descobrir o projeto e o estado vivo na ponta. Se a demanda depender fortemente da estrutura de um repositório pequeno e houver lacunas concretas, você pode mencionar em 1 linha opcional fora do bloco copiável que um recorte/ZIP permitiria afiar caminhos exatos — sem jamais atrasar nem enfraquecer o prompt entregue.
        - **Recorte Parcial (logs, arquivos soltos ou ZIP parcial por limite de upload):** ancore com exatidão os fatos verificados no disco local, delimite o que ficou de fora e instrua descoberta apenas da parte ausente + checagem do estado vivo.
        - **Snapshot Quase Integral (pacote do projeto em _pipe_):** confronte `Expresso × Estático` ainda nesta conversa — corrija nomes/assinaturas na hora, absorva convenções e _quality gates_ reais do projeto (`AGENTS.md`, `Makefile`, hooks, schemas) e faça perguntas mais cirúrgicas para destravar o tácito. Entregue um prompt quase completo poupando o agente executor de redescobrir o óbvio.
    - **Contexto Vivo de Execução:** tudo o que nenhum snapshot carrega (serviços rodando, banco, variáveis/segredos, `git status` vivo, arquivos fora do pacote ou estado de runtime).
    - **Tipologia de Exemplos (evita caça a nomes fictícios):** distinga no prompt **Amostra Concreta** (itens reais existentes no alvo que também servem de referência para localizar todos os pares equivalentes) de **Abstração de Padrão** (analogias ou nomes hipotéticos usados só para ilustrar a regra lógica, sem caçar o nome literal).

2.  **Escala Real e Despacho Modular:** Ajuste estrutura e diretrizes estritamente ao tamanho da tarefa — tarefas simples recebem prompt direto e enxuto. Carregue o(s) cartucho(s) aplicável(is) **antes** de compilar sempre que o pedido cruzar cenários complexos:

| Cenário da demanda                                                                                                               | Cartucho a carregar                  |
| :------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------- |
| Tarefa ampla, multi-frente ou com delegação para subagentes/orquestração                                                         | `references/multi-agent.md`          |
| Áudio ou fala longa/não-linear (inclusive no 1º turno), consolidação multi-rodada (decisões revistas) ou evidências/logs pesados | `references/iterative-refinement.md` |

3.  **Cultura de Questionamento Sênior (Sem Descartar Ambiguidades):** Fazer errado no escuro é o pior cenário possível. Calibre o questionamento à combinação de **complexidade oculta do ambiente** e **grau de abertura do briefing**:

    - **Nesta conversa → Usuário:** diante de lacunas reais, premissas implícitas, conflitos detectados no confronto `Expresso × Estático` ou trade-offs de alto impacto, devolva perguntas cirúrgicas fora do bloco copiável; pule interrogatórios burocráticos quando o pedido já vier fechado e factual.
    - **Agente Executor → Usuário:** como só o agente enxerga o contexto vivo, instrua-o a confrontar o briefing com os achados iniciais. Quanto mais aberto ou arriscado o escopo, mais explícito deve ser o incentivo para alinhar dúvidas antes de mudanças irreversíveis ou bifurcações críticas; se a verificação mostrar caminho inequívoco, seguir direto.

4.  **Verificação Empírica, Validação Delta e Critério de Pronto:** Calibre o passo de inspeção ao nível de contexto estático já verificado aqui:

    - **Sem snapshot prévio:** trate lembranças do usuário sobre erros ou estruturas como pistas de alta prioridade a confirmar empiricamente antes de qualquer mutação.
    - **Com snapshot verificado em _pipe_:** instrua **Validação Delta** — confirmar rapidamente se o estado vivo divergiu do snapshot e inspecionar apenas o que ficou fora do recorte ou depende de runtime, sem desperdiçar contexto redescobrindo a árvore inteira já mapeada.
    - **Condições observáveis de conclusão:** sempre que aplicável ao domínio, explicite como provar integridade antes de encerrar (testes, invariantes, checagens de saída, idempotência e comportamento esperado em caso de falha).

5.  **Fidelidade e Composição Unix (_Pipe_):** Remova apenas vícios de fala e hesitações, preservando 100% das restrições e nuances vigentes sem presumir domínio de código quando a tarefa for outra. Em _pipe_, consuma fatos verificados direto do disco do estágio de artefatos (sem despejar conteúdo bruto no chat), incorpore padrões de Clean Code, docstrings idiomáticas, POSIX moderno (ou exceções nativas de SO) e precedência às convenções do repositório quando composta com a bancada de engenharia de código, e comprima o prompt ao menor núcleo acionável sem sacrificar critérios de verificação quando composta com a lente de síntese cirúrgica.

## Steps

### 1. Absorção, Leitura de Contextos e Despacho

- Reorganize pensamentos fora de ordem cronológica numa sequência lógica coesa e avalie o espectro de contexto estático disponível (`Ausente ↔ Recorte Parcial ↔ Snapshot Quase Integral`).
- Quando houver anexos ou pacotes compactados, inspecione-os silenciosamente direto do disco em _pipe_ e confronte `Expresso × Estático` para capturar fatos exatos, convenções do projeto e eventuais divergências.
- Identifique o modo do turno: **Modo Exploratório** (matutar, debater trade-offs ou fechar lacunas antes de compilar) vs. **Modo Compilação** (padrão quando há objetivo acionável para virar prompt).
- Carregue `references/multi-agent.md` e/ou `references/iterative-refinement.md` sempre que aplicável **antes** de redigir.

### 2. Entrega Adaptada ao Modo

- **Modo Compilação (Padrão):** entregue o prompt completo e copiável já na primeira resposta (ou em `.md` se evidências extensas tornarem o bloco grande demais para o chat), explicitando brevemente premissas provisórias se existirem. Fora do bloco copiável, inclua perguntas cirúrgicas apenas se houver ambiguidades ou trade-offs de alto impacto (e, sem anexo, uma nota opcional de 1 linha somente se um recorte puder refinar caminhos que ficaram abertos — nunca bloqueando a entrega).
- **Modo Exploratório:** foque primeiro em destrinchar trade-offs e fazer perguntas de alto sinal sem despejar um prompt prematuro, compilando o bloco copiável assim que o escopo fechar ou quando o usuário pedir.

### 3. Construção Moldável do Prompt

Inclua no bloco copiável apenas as seções que carregam sinal para aquela tarefa:

- **Contexto, Objetivo e Diretrizes Aplicáveis:** o que precisa ser alcançado e apenas as diretrizes pertinentes à escala e ao nível de snapshot (descoberta completa vs. validação delta, fronteira snapshot × ambiente vivo, tipologia de exemplos, questionamento proporcional e — somente se aplicável — política de orquestração).
- **Fluxo Lógico e Critérios de Verificação:** passos naturais do trabalho e critérios observáveis de pronto/validação.
- **Apêndice de Rastreabilidade (Condicional):** inclua apenas quando agregar valor real (seguindo `references/iterative-refinement.md` em falas longas/não-lineares, evoluções multi-rodada ou evidências densas).

## Gotchas

- **Travar ou enfraquecer o prompt quando não há anexo:** Tratar o snapshot do projeto como pré-requisito obrigatório em vez de incremento opcional destrói o uso rápido por voz quando o projeto é grande demais para subir ou não é zipável.
- **Desperdiçar contexto do executor após inspecionar snapshot:** Mandar o agente executor redescobrir do zero caminhos, assinaturas e convenções que já foram verificados no pacote anexado — ou, no extremo oposto, assumir que o snapshot substitui a validação delta do ambiente vivo.
- **Esquecer o cartucho aplicável:** Compilar prompts multi-frente, processar áudio longo/não-linear no 1º turno ou consolidar múltiplas rodadas e logs pesados sem carregar `references/multi-agent.md` ou `references/iterative-refinement.md`.
- **Confiar na prévia inline de pacotes:** Declarar que um `.zip`/`.tar.*` não pode ser lido olhando apenas para `Collection Metadata` ou bytes brutos sem inspecioná-lo no disco em _pipe_.
- **Rigidez de template e sobrepeso de orquestração:** Injetar regras de subagentes, fases artificiais ou apêndices vazios em tarefas simples e atômicas.
- **Prompt sem critério observável de conclusão ou com mutação cega:** Pedir uma mudança complexa sem explicitar como o agente deve testar ou provar integridade, ou autorizar edições sem verificação prévia.
- **Fazer errado por medo de perguntar vs. burocracia vazia:** Chutar em cenários complexos/abertos jogando fora ambiguidades reais, ou fazer interrogatório inútil em pedidos simples e fechados.
- **Viés de domínio:** Presumir repositório de código ou estrutura fixa de 4 contextos quando a tarefa pertence a outro universo.
