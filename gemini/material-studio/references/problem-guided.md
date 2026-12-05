# Módulo — Resolução Autocontida Socrática (9 Camadas Sem Perda de Contexto)

Especialização modular da `material-studio` para listas de exercícios, questões de prova, problemas técnicos e resoluções guiadas. Projetada para eliminar a troca constante de contexto (lista ↔ notas de aula ↔ busca ↔ chat): o leitor entra com o enunciado e sai com o raciocínio completo, o modelo mental e a resposta pronta para prova ou prática.

## Filosofia: Unidade Atômica Autocontida + Payload de Chat

- **1 problema = 1 unidade autocontida** com **localidade linear**: cada definição, teorema ou truque aparece exatamente no instante em que entra em uso, sem remissões externas.
- **Pronto como _payload_ de perguntas cirúrgicas:** mesmo quando sobrar uma dúvida específica, o leitor leva o PDF estruturado para um chat e faz perguntas precisas com atrito mínimo.
- **Extensão elástica real:** nunca esprema uma questão densa num teto artificial de páginas; um aquecimento cabe em 2 páginas, um problema avançado merece 4–5 páginas respiráveis.

## As 9 Camadas Pedagógicas (Combináveis à Densidade do Problema)

Use os rótulos padronizados em Title Case (quando usar caixas) e inclua todas as camadas que geram sinal real para a questão:

1. **`O Problema` (Enunciado Original Intacto):** reproduza o enunciado fiel (com número da lista/exercício e categoria de dificuldade/tática quando aplicável, ex.: _Aquecimento_, _Zona Quente_, _Desafio_).
2. **`Traduzindo os Termos` (Português → Lógica → Matemática / Domínio):** decodifique o enunciado em linguagem direta: o que entra, o que precisa ser provado/construído, quais hipóteses estão escondidas nos símbolos e qual é o verdadeiro alvo.
3. **`Pare e Pense (Antes de Olhar!)` + Dica Interna:** antes de cada salto decisivo, provoque o leitor com 1–2 perguntas concretas que forcem raciocínio ativo, acompanhadas de uma dica curta imediatamente abaixo para destravar sem entregar a resposta inteira.
4. **Sacada Central + Tabela de Casos / Micro-Teste:** revele a ideia-chave ancorada imediatamente em uma tabela exaustiva de casos, micro-teste numérico ou rastro curto (eliminando saltos abstratos).
5. **`Caixinha Autocontida` (_Just-in-Time_):** pílulas curtas com apenas o pré-requisito, definição, lema ou desigualdade que **este passo realmente usa**, inseridas exatamente onde são necessárias (nunca um apêndice genérico desconectado).
6. **`Alerta de Pegadinha`:** explicite o erro clássico que derruba a maioria (ex.: assumir independência inexistente, esquecer hipótese de peso não negativo, confundir casos de borda ou complexidade).
7. **`Por que Não Usamos Isso Aqui?` (Contraste de Ferramentas):** em 2–3 linhas, descarte a técnica famosa da disciplina que é desnecessária ou falha neste exercício (e, quando existir um bônus ou rota alternativa válida, compare as duas rotas com clareza).
8. **`Passo a Passo Sem Saltos` (Núcleo Rigoroso de Entrega):** separe visualmente a camada didática da redação limpa, completa e sem lacunas que basta escrever na folha da prova (ou implementar), marcando explicitamente hipóteses usadas e análise de complexidade.
9. **`Cola Mental em 3 Linhas`:** fechamento ultracompacto em 3 pontos diretos condensando a mecânica essencial, a condição decisiva e o resultado final para revisão em 20 segundos.

## Gotchas Específicos

- **Empobrecer o método em resumo raso:** pular a tradução do enunciado, as pílulas _just-in-time_ ou o contraste _"Por que não usamos X?"_ reintroduz exatamente a perda de contexto que este modo elimina.
- **Misturar raciocínio didático com texto final de prova:** deixe a fronteira explícita entre entender o problema e o que precisa ser escrito na entrega formal.
- **Teoria órfã fora do ponto de uso:** nunca abra com 3 páginas de revisão genérica de matéria que não entra na questão.

## Padrão Visual e Motor Recomendado

- **Layout socrático pronto de fábrica (sem precisar anexar referência):** ao produzir resoluções por este módulo, aplique diretamente a hierarquia de banner colorido por nível (_Aquecimento_ verde, _Zona Quente_ âmbar, _Desafio_ carmesim), cartões semânticos coloridos com borda esquerda e cartão escuro (`#0F172A`) para a _Cola Mental em 3 Linhas_ — salvo se o usuário pedir outra estética.
- **Escolha de motor e empacotamento:** use **HTML/CSS + WeasyPrint** para lotes rápidos (15–25 PDFs em `.zip`) ou **PDF único multi-capítulo** em provas/listas curtas (2–4 questões: 1 capítulo por questão abrindo em **nova página** com banner colorido próprio e a mesma Anatomia Canônica das 9 camadas); use **LuaLaTeX** com `Template.tex` compartilhado + `Makefile` quando o usuário pedir fontes editáveis ou coleção mantível.
