# Módulo — Resoluções Guiadas em Leitura Única Contínua

Especialização modular da `material-studio` para quando o pedido envolver listas de exercícios, problemas técnicos, questões de prova ou resoluções guiadas. Assume os princípios universais do `SKILL.md` e oferece um repertório de ingredientes combináveis — não um formulário fixo de caixas, cores ou número de páginas.

## Filosofia: Unidade Atômica de Leitura Única Contínua

- **1 problema = 1 unidade autocontida** projetada para ser absorvida do início ao fim em uma única leitura, com **localidade linear** (tudo aparece na ordem exata em que o leitor precisa, sem remissões externas nem saltos para a web).
- **Calibragem de nível base:** respeite a base elementar da disciplina (ou o recorte informado pelo usuário: _"domino X, estou bruto em Y"_). Não desperdice espaço explicando trivialidades já dominadas, mas abra por completo toda ponte intermediária, ferramenta avançada e jargão não trivial.
- **Pronto como _payload_ de chat:** o material não precisa antecipar todas as dúvidas marginais possíveis (o que causaria _context overflow_). Feche o caminho principal com clareza pontual para que, se sobrar alguma fissura pontual, o leitor possa anexar o próprio arquivo num chat e destravá-la em segundos.

## Ingredientes Combináveis (Adapte à Natureza do Problema)

1. **Decodificação do Enunciado:** Apresente o enunciado fiel seguido de uma tradução limpa — o que entra, o que precisa ser provado ou construído, quais hipóteses/condições estão escondidas nos símbolos e qual é o verdadeiro alvo do problema.
2. **Bullets de Conhecimento _Just-in-Time_:** Inclua apenas as definições, propriedades, teoremas ou padrões que **este exercício realmente usa**, inseridos exatamente antes de entrarem em ação. Nunca carregue teoria órfã de capítulos anteriores só "por segurança".
3. **Engajamento Ativo (Micro-Pausas):** Antes de revelar um passo decisivo, provoque o raciocínio com uma pergunta curta e concreta (_"Como você calcularia a chance de falhar?"_, _"Que quantidade não pode piorar a cada iteração?"_) para tirar o leitor da leitura passiva.
4. **Contraste de Rota ("Por que NÃO usar X?"):** Em 1–2 linhas, descarte o caminho tentador ou a ferramenta famosa da disciplina que **não** funciona (ou é excessiva) aqui — evitando confusões antes que nasçam.
5. **Raciocínio Guiado com Âncoras Concretas:** Conduza a dedução sem saltos mágicos. Sempre que surgir uma passagem abstrata (desigualdade, relaxação, transformação algébrica, desaleatorização ou recorrência), ancore-a imediatamente num micro-teste numérico, tabela de casos ou rastro executável curto.
6. **Paralelos de Ecossistema:** Quando o exercício pertencer a uma lista ou série, traga uma ponte breve ligando-o a uma versão mais simples, mais difícil ou a um problema-irmão (ex.: o que mudou em relação ao caso base) — transferindo intuição sem criar dependência obrigatória de leitura externa.
7. **Fronteira Nítida — Como Pensar vs. O que Entregar:** Separe visualmente a camada explicativa didático (tradução, intuição, dicas, exemplos e rastro mental) do **núcleo mínimo rigoroso** que basta escrever na folha da prova ou implementar na prática. Deixe claro o que pode ser citado como fato imediato e o que exige justificativa explícita (como condições de validade, não negatividade ou complexidade).
8. **Síntese Final Ultracompacta (Micro-Resumo em Tópicos):** Feche o material com um bloco ultracompacto em bullets curtos reunindo as peças móveis essenciais, condições decisivas e pontos de falha fáceis de esquecer — desenhado tanto para capturar detalhes que passaram batido na leitura quanto para revisão relâmpago em 30 segundos.

## Calibragem de Extensão, Rotas e Ergonomia

- **Extensão elástica real:** Nunca comprima um problema complexo num teto artificial de páginas só para igualá-lo ao tamanho de um exercício simples. Um aquecimento cabe leve em 1–2 páginas; um problema denso merece 4–5 páginas com mais bullets de conhecimento, exemplos numéricos e espaçamento visual real.
- **Rota base vs. rota completa:** Quando um enunciado admitir uma solução simples válida e também uma solução mais forte/canônica esperada pela disciplina, explicite claramente as duas rotas (e quando cada uma basta) em vez de ocultar uma delas.
- **Leitura confortável (inclusive mobile):** Evite blocos paredão e páginas entupidas de caixas coladas. Prefira hierarquia visual clara, espaçamento visual entre passos e tabelas enxutas.

## Gotchas Específicos

- **Comprimir questão complexa em limite fixo de páginas:** Forçar simetria artificial de tamanho entre problemas fáceis e avançados compromete o espaçamento visual e força saltos justamente onde o leitor mais precisa de apoio.
- **Teoria desconectada dos exercícios:** Gerar guias teóricos prévios ou blocos cheios de fórmulas da matéria que não aparecem em nenhuma das questões-alvo drena a bateria cognitiva do leitor (_context overflow_).
- **Misturar camada explicativa didático com redação final:** Explicar muito bem a lógica, mas deixar o leitor sem saber se precisa abrir certa conta, provar certo lema ou escrever pseudocódigo na entrega formal.
- **Saltos abstratos sem âncora concreta:** Enunciar uma desigualdade ou passagem algorítmica apenas em símbolos quando um teste numérico de 1 linha ou uma tabelinha de casos faria o conceito ficar claro imediatamente.
- **Omitir ou alongar o fechamento:** Esquecer o micro-resumo em tópicos no final — ou transformá-lo num parágrafo corrido — desperdiça o ganho de consolidação e revisão rápida.
