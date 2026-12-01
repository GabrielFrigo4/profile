# Módulo — Rastreabilidade, Consolidação Multi-Rodada e Evidências Pesadas

Especialização modular da `prompt-compiler` para prompts originados de áudios ou falas longas e não-lineares (mesmo no 1º turno), evoluídos ao longo de múltiplas rodadas (áudios complementares, respostas a perguntas, mudanças de direção) ou ancorados em evidências técnicas extensas (logs longos, stack traces, outputs volumosos, recortes parciais ou snapshots de projetos inspecionados). Assume os princípios universais do `SKILL.md` já ativos.

## 1. Higiene Anti-Contradição e Limpeza Fiel de Fala

Seja numa única fala longa em que o usuário muda de ideia no meio do raciocínio, seja ao longo de várias rodadas, o agente executor nunca pode receber instruções conflitantes:

- **Corpo principal 100% vigente:** redija o corpo do prompt refletindo **exclusivamente** a decisão final atual. Nunca deixe diretrizes antigas no corpo seguidas de ajustes acumulados do tipo _"atualização: desconsidere o item anterior"_.
- **Expurgo ou marcação no histórico:** no apêndice de rastreabilidade, remova trechos superados por decisões posteriores ou marque-os explicitamente como revogados, preservando 100% das restrições e nuances ainda válidas.
- **Limpeza fiel de fala:** ao consolidar áudios longos ou transcrições não-lineares (de 1 ou mais turnos), elimine apenas cacoetes, hesitações e repetições — nunca suavize nem perca requisitos, exceções ou restrições sutis trazidos pelo usuário.

## 2. Apêndice de Rastreabilidade Condicional

Inclua o apêndice apenas quando agregar valor real de auditoria para o agente executor (ex.: fala longa cheia de nuances, múltiplos turnos ou evidências técnicas), **omitindo completamente qualquer subbloco vazio**:

- **Fala Consolidada:** síntese limpa das instruções originais vigentes (sem contradições residuais, inclusive quando vier de um único áudio extenso no 1º turno).
- **Decisões Maturadas no Diálogo:** lista enxuta das escolhas, cortes de escopo e restrições fechadas nas trocas de perguntas e respostas (omita se o prompt nasceu em turno único).
- **Evidências Brutas Decisivas:** apenas os recortes literais indispensáveis (mensagens de erro exatas, trechos de stack trace, contratos ou assinaturas) acompanhados de referências precisas (arquivo, linha, comando ou contexto).

## 3. Evidências Pesadas, Snapshots em _Pipe_ e Fronteira de Saída

- **Recorte pontual em vez de saída integral:** nunca cole logs gigantes, outputs inteiros ou dumps brutos no bloco copiável — filtre o ruído repetitivo e mantenha somente o sinal decisivo que ancora o diagnóstico.
- **Fronteira de formato (`.md`):** quando a consolidação legítima (prompt + evidências essenciais) ficar longa a ponto de prejudicar legibilidade ou arriscar truncamento no chat, entregue o prompt completo em arquivo `.md` limpo, usando o chat apenas para resumo curto e eventuais perguntas objetivas.
- **Confronto `Expresso × Estático` e Validação Delta em anexos/snapshots:** quando houver recortes parciais ou pacotes do projeto inspecionados silenciosamente direto do disco em _pipe_, incorpore no prompt os fatos verificados (caminhos exatos, assinaturas, convenções e hooks reais) para evitar retrabalho do agente executor, e delimite em poucas linhas o **escopo coberto pelo snapshot** versus o que exige **validação delta** no ambiente vivo (divergências locais, arquivos fora do pacote, serviços e runtime). Quando a fala do usuário divergir do snapshot real (ex.: nome aproximado de função ou arquivo), corrija com a evidência concreta ou levante pergunta objetiva fora do bloco se a divergência indicar ambiguidade de intenção.

## 4. Gotchas Específicos

- **Contradição residual na fala ou no apêndice:** Atualizar o objetivo no topo do prompt após uma correção de rota (no meio do mesmo áudio ou em nova rodada), mas deixar o trecho antigo conflitante intacto na _Fala Consolidada_, confundindo o agente executor.
- **Excesso de saída por saída integral bruta:** Colar logs extensos ou árvores inteiras de snapshot no bloco copiável até truncar o prompt ou causar timeout na resposta.
- **Subblocos fantasmas:** Manter cabeçalhos de apêndice vazios (_"Decisões Maturadas: nenhuma"_ ou _"Evidências: nenhuma"_) que só adicionam ruído burocrático.
- **Perda de restrição ao "reduzir" falas longas:** Ao condensar um áudio extenso ou 3–4 turnos seguidos, apagar acidentalmente uma condição de borda mencionada de passagem.
- **Misturar snapshot estático com estado vivo:** Tratar fatos lidos de um ZIP como garantia absoluta do ambiente em execução sem instruir validação delta (ou ignorar divergências entre a fala e o snapshot real).
