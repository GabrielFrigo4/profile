# Módulo — Topologia de Contextos, Degradação Graciosa e Anatomia do Prompt

Especialização modular da `prompt-compiler` que reúne o modelo completo de contextos (`Ausente ↔ Parcial ↔ Integral`), tipologia de exemplos, cultura de questionamento sênior, validação delta e construção moldável do bloco copiável. Assume os `Invariantes Operacionais` do `SKILL.md` já ativas.

## 1. Topologia Aberta de Contextos e Degradação Graciosa (_Progressive Enhancement_)

Toda demanda cruza múltiplas camadas de contexto — em projetos técnicos, quatro aparecem com frequência, mas outros domínios podem ter menos ou mais camadas (nunca force um molde fixo):

- **Contexto Tácito (na cabeça do usuário):** intenção real, restrições implícitas e modelo mental que nem sempre saem inteiros na fala.
- **Contexto Expresso:** o que o usuário verbalizou por áudio, texto ou rascunho.
- **Contexto Estático / Snapshot do Projeto (`Ausente ↔ Recorte Parcial ↔ Snapshot Quase Integral`):**
    - **Ausente (sem anexo):** comportamento clássico 100% intacto — feche a lacuna `Tácito → Expresso` e gere um prompt completo instruindo o agente executor a descobrir o projeto e o estado vivo no ambiente alvo. Se a demanda depender fortemente da estrutura de um repositório pequeno e houver lacunas concretas, mencione em 1 linha opcional fora do bloco copiável que um recorte/ZIP permitiria afiar caminhos exatos — sem atrasar nem enfraquecer o prompt entregue.
    - **Recorte Parcial (logs, arquivos soltos ou ZIP parcial por limite de upload):** ancore com exatidão os fatos verificados no disco local, delimite o que ficou de fora e instrua descoberta apenas da parte ausente + checagem do estado vivo.
    - **Snapshot Quase Integral (pacote do projeto em _pipe_):** confronte `Expresso × Estático` ainda nesta conversa — corrija nomes/assinaturas imediatamente, absorva convenções e _quality gates_ reais (`AGENTS.md`, `Makefile`, hooks, schemas) e faça perguntas mais pontuais para desbloquear o tácito. Entregue um prompt quase completo poupando o executor de redescobrir o óbvio.
- **Contexto Vivo de Execução:** tudo o que nenhum snapshot carrega (serviços rodando, banco, variáveis/segredos, `git status` vivo, arquivos fora do pacote ou estado de runtime).

### Tipologia de Exemplos (Evita Busca por Nomes Fictícios)

Distinga explicitamente no prompt:

- **Amostra Concreta:** itens reais existentes no alvo que também servem de referência para localizar todos os pares equivalentes.
- **Abstração de Padrão:** analogias ou nomes hipotéticos usados só para ilustrar a regra lógica, instruindo o executor a não procurar o nome literal.

## 2. Cultura de Questionamento Sênior (Sem Descartar Ambiguidades)

Calibre o questionamento à combinação de **complexidade oculta do ambiente** e **grau de abertura do briefing**:

- **Nesta conversa → Usuário:** diante de lacunas reais, premissas implícitas, conflitos detectados no confronto `Expresso × Estático` ou trade-offs de alto impacto, devolva perguntas objetivas fora do bloco copiável; pule interrogatórios burocráticos quando o pedido já vier fechado e factual.
- **Agente Executor → Usuário:** como só o executor enxerga o contexto vivo, instrua-o a confrontar o briefing com os achados iniciais. Quanto mais aberto ou arriscado o escopo, mais explícito deve ser o incentivo para alinhar dúvidas antes de mudanças irreversíveis ou bifurcações críticas; se a verificação mostrar caminho inequívoco, seguir direto.

## 3. Verificação Empírica, Validação Delta e Critério de Pronto

- **Sem snapshot prévio:** trate lembranças do usuário sobre erros ou estruturas como pistas de alta prioridade a confirmar empiricamente antes de qualquer mutação.
- **Com snapshot verificado em _pipe_:** instrua **Validação Delta** — confirmar rapidamente se o estado vivo divergiu do snapshot e inspecionar apenas o que ficou fora do recorte ou depende de runtime, sem desperdiçar contexto redescobrindo a árvore inteira já mapeada.
- **Condições observáveis de conclusão:** sempre que aplicável ao domínio, explicite como provar integridade antes de encerrar (testes, invariantes, checagens de saída, idempotência e comportamento esperado em caso de falha).

## 4. Modos de Entrega e Anatomia Moldável do Bloco Copiável

- **Modo Compilação (Padrão):** entregue o prompt completo e copiável já na primeira resposta (ou em `.md` se evidências extensas tornarem o bloco grande demais para o chat), explicitando brevemente premissas provisórias se existirem. Fora do bloco copiável, inclua perguntas objetivas apenas se houver ambiguidades críticas.
- **Modo Exploratório:** foque primeiro em destrinchar trade-offs e fazer perguntas de alto sinal sem exibir integralmente prompt prematuro, compilando assim que o escopo fechar ou quando o usuário pedir.

Inclua no bloco copiável apenas as seções que carregam sinal para aquela tarefa:

1. **Contexto, Objetivo e Diretrizes Aplicáveis:** objetivo claro + apenas as diretrizes pertinentes à escala e ao nível de snapshot (descoberta completa vs. validação delta, fronteira snapshot × ambiente vivo, tipologia de exemplos, questionamento proporcional e — só se aplicável — política de orquestração).
2. **Fluxo Lógico e Critérios de Verificação:** passos naturais do trabalho e critérios observáveis de pronto/validação.
3. **Apêndice de Rastreabilidade (Condicional):** apenas quando agregar valor real (seguindo `references/iterative-refinement.md` em falas longas/não-lineares, evoluções multi-rodada ou evidências densas).

## 5. Gotchas Específicos de Compilação

- **Bloquear ou enfraquecer o prompt sem anexo:** Tratar snapshot do projeto como pré-requisito obrigatório inviabiliza o uso rápido por voz quando o projeto não é zipável.
- **Desperdiçar contexto do executor após inspecionar snapshot:** Mandar redescobrir do zero caminhos já verificados no pacote — ou assumir que o snapshot substitui validação delta no ambiente vivo.
- **Rigidez de template ou viés de domínio:** Injetar blocos de subagentes/fases artificiais em tarefas simples ou presumir repositório de código quando a tarefa pertence a outro universo.
