# Módulo — Rastreabilidade, Consolidação Multi-Rodada e Evidências Pesadas

Especialização modular da `prompt-compiler` para prompts originados de áudios ou falas longas e não-lineares (mesmo no 1º turno), evoluídos ao longo de múltiplas rodadas (áudios complementares, respostas a perguntas, mudanças de direção) ou ancorados em evidências técnicas extensas (logs longos, transcripts de agentes, stack traces, outputs volumosos, recortes parciais ou snapshots de projetos inspecionados). Assume os princípios universais do `SKILL.md` já ativos.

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

- **Recorte pontual em vez de saída integral:** nunca cole logs gigantes, outputs inteiros ou listagens brutas no bloco copiável — filtre o ruído repetitivo e mantenha somente o sinal decisivo que ancora o diagnóstico.
- **Fronteira de formato (`.md`):** quando a consolidação legítima (prompt + evidências essenciais) ficar longa a ponto de prejudicar legibilidade ou arriscar truncamento no chat, entregue o prompt completo em arquivo `.md` limpo (nos Regimes 2 e 3), usando o chat apenas para resumo curto e eventuais perguntas objetivas.
- **Confronto `Expresso × Estático` e Validação Delta em anexos/snapshots:** quando houver recortes parciais ou pacotes do projeto inspecionados silenciosamente direto do disco em _pipe_, incorpore no prompt os fatos verificados (caminhos exatos, assinaturas, convenções e hooks reais) para evitar retrabalho do agente executor, e delimite em poucas linhas o **escopo coberto pelo snapshot** versus o que exige **validação delta** no ambiente vivo. Quando a fala do usuário divergir do snapshot real, corrija com a evidência concreta ou levante pergunta objetiva fora do bloco se a divergência indicar ambiguidade de intenção.
- **Transcripts de sessões anteriores como fonte estática:** ao receber log ou transcript de um agente executor anterior, aplique o mesmo confronto `Expresso × Estático`: extraia caminhos reais, separação bancada × produção, comandos/aliases confirmados, mecanismo de elevação e suíte de CI, substituindo nomes aproximados ditados pelo usuário pelos identificadores reais observados no log (mantendo validação delta no estado vivo).
- **Histórico literal solicitado × cota do executor:** quando o usuário solicitar inclusão literal de histórico extenso (`> ~1.500` palavras) e houver indício de cota apertada ou compactação no executor-alvo, cumpra o pedido, mas emita fora do bloco copiável um aviso objetivo sobre o custo de contexto oferecendo uma variante _Delta Compacta_. No **Regime 1**, sinalize que reemitir históricos literais longos em múltiplas rodadas (`V2 → V3`) eleva o risco de micro-typos; nos **Regimes 2 e 3**, monte o `.md` por concatenação determinística em script em vez de regerar o bloco literal via modelo.

## 4. Retomada Pós-Interrupção (Cota, Erro ou Compactação)

Quando o prompt destinar-se a retomar uma sessão interrompida de agente executor:

- **Âncora exata do corte:** declare explicitamente qual etapa/teste já passou e em qual comando a execução parou, proibindo reexecutar validações pesadas já concluídas se o delta em disco confirmar integridade.
- **Higiene pré-retomada:** instrua auditar e limpar resíduos órfãos deixados pelo corte abrupto (locks, processos, caches, VMs/containers temporários, `git status` sujo) antes de avançar.
- **Checkpoints independentes por frente:** se houver múltiplas frentes, exija concluir, validar e fechar cada frente (com commit quando aplicável) antes de abrir a seguinte, instruindo parada limpa no último checkpoint caso ocorra novo corte de cota.

## 5. Auditoria Estruturada de Rajadas de Áudios / Fala Não-Linear

Quando o usuário enviar múltiplos áudios ou transcrições longas com hesitações, autocríticas ou raciocínios interrompidos, consolide antes de compilar qualquer prompt:

1. **Deduplicação silenciosa:** identifique e ignore anexos repetidos (`*_2.*` ou conteúdo idêntico) sem poluir a resposta.
2. **Mapa de lacunas e correção factual:** liste em itens numerados lacunas lógicas, raciocínios interrompidos por falta de dado e premissas técnicas/factuais equivocadas ditas na fala (corrigindo com candura e cálculo explícito).
3. **Matriz de encaixe por segmento/caso de uso:** cruze cada segmento ou cenário contra os pilares da solução distinguindo requisitos **VITAIS** vs. **BÔNUS** para eliminar incongruências aparentes.
4. **Frase-espinha (1 parágrafo):** sintetize o vetor central consolidado antes de gerar o bloco copiável ou documento derivado.

## 6. Gotchas Específicos

- **Contradição residual na fala ou no apêndice:** atualizar o objetivo no topo do prompt após uma correção de rota, mas deixar o trecho antigo conflitante intacto na _Fala Consolidada_.
- **Excesso de saída por log bruto:** colar logs extensos ou árvores inteiras de snapshot no bloco copiável até truncar o prompt ou causar timeout.
- **Subblocos fantasmas:** manter cabeçalhos de apêndice vazios (_"Decisões Maturadas: nenhuma"_) que só adicionam ruído burocrático.
- **Perda de restrição ao condensar falas longas:** apagar acidentalmente uma condição de borda mencionada de passagem ao reduzir 3–4 turnos seguidos.
- **Misturar snapshot estático com estado vivo:** tratar fatos lidos de um ZIP ou transcript antigo como garantia absoluta do ambiente sem instruir validação delta.
