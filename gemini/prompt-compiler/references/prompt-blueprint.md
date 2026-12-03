# Módulo — Topologia de Contextos, Perfil do Executor-Alvo e Anatomia do Prompt

Especialização modular da `prompt-compiler` que reúne o modelo de contextos (`Ausente ↔ Parcial ↔ Integral`), perfil do executor-alvo (VM/Task vs. Chat/IDE), tipologia de exemplos, questionamento sênior, validação delta e anatomia do bloco copiável.

## 1. Topologia Aberta de Contextos e Degradação Graciosa

- **Contexto Tácito:** intenção real, restrições implícitas e modelo mental do usuário.
- **Contexto Expresso:** o que foi dito em áudio, texto ou rascunho.
- **Contexto Estático / Snapshot (`Ausente ↔ Parcial ↔ Quase Integral`):**
    - _Ausente:_ feche a lacuna `Tácito → Expresso` e instrua o executor a descobrir o ambiente vivo sem depender de anexo.
    - _Parcial:_ ancore os fatos verificados, delimite o que ficou fora e instrua descoberta apenas da parte ausente.
    - _Quase Integral (em *pipe*):_ confronte `Expresso × Estático` ainda nesta conversa, corrija nomes/assinaturas e absorva `AGENTS.md`/`Makefile`/hooks reais.
- **Contexto Vivo de Execução:** estado dinâmico (serviços, banco, `git status`, arquivos fora do pacote, runtime real).

### Tipologia de Exemplos

- **Amostra Concreta:** item real existente no alvo usado também como referência para localizar pares equivalentes.
- **Abstração de Padrão:** exemplo ilustrativo de regra lógica, instruindo o executor a não procurar o nome literal.

## 2. Perfil do Executor-Alvo (Cláusula Obrigatória de Capacidade)

Sempre adapte as exigências de verificação ao ambiente real do agente que receberá o prompt:

- **Agente em VM / Chat de Task (bash + filesystem + leitor visual):**
    - Exija leitura direta dos arquivos reais em disco (nunca confie apenas em extrações textuais de PDF ou resumos de turnos anteriores).
    - Para qualquer artefato visual (PDF, HTML, slides, gráficos), torne obrigatória a **autoverificação visual na própria VM** (renderizar páginas críticas em PNG / folha de contato e inspecionar visualmente capa, diagramas, tabelas e última página), **proibindo delegar conferências visuais triviais ao usuário**.
    - Em tarefas longas, instrua persistir regras críticas de estilo em arquivo curto de contrato no workspace para sobreviver à compactação de contexto.
- **Agente em CLI / IDE (código local):** exija rodar testes, linters, `git diff` e checagens reais antes de concluir.
- **Agente sem execução (Chat puro):** instrua transparência explícita sobre limites de validação sem runtime local.

## 3. Questionamento Sênior, Validação Delta e Critério de Pronto

- **Nesta conversa → Usuário:** devolva perguntas objetivas fora do bloco copiável apenas para ambiguidades reais ou conflitos críticos.
- **Executor → Usuário:** instrua confrontar o briefing com os achados vivos antes de mutações irreversíveis.
- **Validação Delta:** quando houver snapshot prévio ou versão anterior (`V2 → V3`), instrua verificar rapidamente divergências no estado vivo em vez de reexplorar do zero o que já foi mapeado.
- **Condições observáveis de pronto:** explicite critérios objetivos (comandos, zero erros de log, zero ocorrências proibidas, testes e inspeção visual quando aplicável).

## 4. Anatomia Moldável do Bloco Copiável

Inclua apenas as seções com sinal real para a tarefa:

1. **Contexto, Objetivo e Restrições Críticas:** objetivo direto, perfil de verificação do executor-alvo, fronteira snapshot × vivo e tipologia de exemplos.
2. **Fluxo Lógico e Critérios Observáveis de Pronto:** sequência natural de execução + prova objetiva de integridade.
3. **Apêndice de Rastreabilidade (Condicional):** apenas em falas longas, não-lineares ou multi-rodada (`references/iterative-refinement.md`).

## 5. Gotchas Específicos

- **Delegar checagem visual ao usuário quando o executor tem VM:** transfere trabalho mecânico que a própria VM resolve em segundos.
- **Bloquear o prompt por falta de anexo:** snapshot é acelerador, nunca pré-requisito obrigatório.
