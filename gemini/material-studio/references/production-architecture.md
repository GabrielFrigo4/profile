# Cartucho — Arquitetura Editorial, Ergonomia de Leitura e Empacotamento

Especialização modular da `material-studio` que concentra o sistema completo de decisões editoriais: orçamento cognitivo, polimorfia de meios, eixos narrativos, longevidade (`Descartável ↔ Mantível`), morfologia de famílias com base visual compartilhada, interface proporcional de entrega e calibragem de lotes. Assume as `Leis de Ferro` do `SKILL.md` já ativas.

## 1. Orçamento de Contexto, Localidade Linear e Piso Cognitivo

Trate a atenção do leitor como uma janela de contexto limitada com cache:

- **Nem _cache miss_, nem _context overflow_:** material seco demais ou cheio de remissões preguiçosas (_"veja a seção X"_) expulsa o leitor para pesquisar fora e quebra o foco; despejar teoria sobressalente que não entra em uso afoga o sinal no ruído.
- **Localidade linear (_just-in-time_):** apresente definições, critérios ou ferramentas exatamente no ponto do fluxo em que são necessários, permitindo leitura contínua sem vai-e-vem.
- **Calibragem de piso (Zona de Alavancagem):** respeite a base elementar esperada do leitor (cedendo imediatamente a qualquer sinal do usuário sobre o que já domina ou desconhece) e concentre a energia explicativa nas pontes intermediárias, jargões críticos e saltos avançados.
- **Extensão elástica:** nunca esprema conteúdo complexo num teto artificial de páginas para forçar simetria com itens simples; deixe o tamanho refletir a densidade real com respiro visual.

## 2. Polimorfia de Meio e Ergonomia de Leitura

Nenhum formato é fixo — o meio emerge do uso real e do dispositivo de leitura (celular, tablet, desktop ou impressão):

| Meio / Motor                              | Quando escolher naturalmente                                                                   |
| :---------------------------------------- | :--------------------------------------------------------------------------------------------- |
| **PDF via LaTeX (`pdflatex`/`lualatex`)** | Matemática densa, provas formais, tipografia científica rigorosa e listas acadêmicas           |
| **PDF via HTML/CSS (`WeasyPrint`)**       | Editorial moderno, guias visuais, comparativos, livretos e cards                               |
| **EPUB**                                  | Leitura fluida e confortável em telas pequenas, tablets e e-readers                            |
| **HTML estático ou interativo**           | Navegação rica, referências cruzadas, código copiável e visualizações                          |
| **Org Mode (`.org`)**                     | Materiais estruturados e mantíveis no ecossistema Emacs (carregue `org-workflow.md` em _pipe_) |
| **Slides / DOCX / Markdown**              | Apresentações, colaboração editável direta ou pedidos explícitos de texto                      |

## 3. Os 5 Eixos Narrativos e Rigor com Retenção

Calibre profundidade, ritmo e independência sem moldes rígidos:

1. **Tacada Única ↔ Consulta/Compêndio:** unidades autocontidas para absorção corrida numa sentada (e prontas como _payload_ num chat de dúvidas pontuais) vs. obras amplas multi-capítulo indexadas para consulta recorrente.
2. **Expositivo/Conceitual ↔ Orientado a Problemas/Decisões:** do conceito ao exemplo em guias teóricos; do problema, enunciado ou decisão prática à ferramenta mínima necessária em guias de ação e listas de exercícios.
3. **Teórico/Acadêmico ↔ Engenharia/Implementação:** conceitos, formalizações e demonstrações vs. arquitetura, contratos, fluxos, implementação aderente ao código real e diagnóstico em repositórios.
4. **Terreno Novo ↔ Revisão Consolidada:** intuição, motivação e exemplos guiados vs. síntese, mapas comparativos e armadilhas críticas.
5. **Autocontido ↔ Companheiro da Fonte:** por padrão (cedendo ao pedido), produza materiais autocontidos.

**Rigor, ancoragem e fechamento:** preserve definições, hipóteses, condições de validade, notação unificada e fatos reais da fonte no idioma pedido (português natural mantendo termos técnicos consagrados em inglês quando ajudar). Ancore saltos abstratos em micro-testes numéricos, tabelas de casos, comparações concretas ou rastros executáveis curtos. Quando o material envolver resolver ou entregar algo (prova, código, decisão), separe visualmente o andaime explicativo do núcleo mínimo rigoroso de execução e encerre com fechamento ultracompacto em tópicos (micro-resumo ou veredito direto) destacando pontos decisivos e armadilhas.

## 4. Espectro de Longevidade (`Descartável ↔ Mantível`)

- **Descartável (ler rápido, enviar, descartar):** entregue apenas o(s) artefato(s) renderizado(s). Quando não houver exigência de estilo específico nem recompilação local, vias rápidas são aceitáveis.
- **Mantível (arquivar, corrigir e evoluir):** entregue o(s) artefato(s) renderizado(s) nascidos diretamente do código-fonte editável (garantindo reprodutibilidade local e fidelidade visual) junto dos fontes organizados — e, _apenas quando_ o meio depender de compilação ou pipeline repetível, inclua um `Makefile` em POSIX moderno e portável (compatível com FreeBSD `bmake`, NetBSD `make`, GNU `make` e BusyBox `make`).

## 5. Morfologia, Base Compartilhada e Interface Proporcional (`Unitário ↔ Família ↔ Misto`)

- **Base compartilhada por família (mesmo quando descartável):** ao gerar múltiplos itens que devem compartilhar identidade visual (exercícios de uma lista, capítulos de uma obra), construa-os sobre uma base compartilhada (`Template.tex`, CSS comum, etc.) para eliminar divergências de estilo e notação. No modo descartável, exporte só os renderizados; no mantível, inclua fontes e base compartilhada. Em pedidos **mistos**, agrupe na base apenas os itens da mesma família.
- **Interface proporcional de entrega:**
    - Item único descartável → **solto no chat** (preview nativo).
    - Item único mantível → **solto para preview + pacote consolidado** (`.zip` por padrão, ou `.tar.gz`/`.tar.xz` quando pedido ou mais adequado ao ecossistema técnico) com fonte/build (salvo se pedido só o pacote).
    - Lotes e coleções → **pacote consolidado** limpo.
    - Estilo visual em aberto antes de escalar lote grande ou obra multi-capítulo → valide primeiro com **1 amostra real solta no chat**.
- **Calibragem de sub-lotes:** calibre pela densidade real (fórmulas, compilações, páginas), usando o chat como painel de controle enxuto (plano, inventário ancorado nos checkpoints, status estrutural e ajustes).

## 6. Gotchas Editoriais e de Empacotamento

- **Base copiada à mão em séries homogêneas:** Duplicar preâmbulos ou CSS em cada item gera micro-divergências de notação, margens e títulos que exigem retrabalho depois.
- **Visão de túnel em PDF ou teto artificial de páginas:** Ignorar que EPUB, HTML interativo, Org Mode ou slides servem melhor ao dispositivo real, ou espremer conteúdo denso para forçar simetria.
- **Gerador caixa-preta onde há fonte ou fidelidade visual:** Usar via rápida opaca em entregas mantíveis ou coleções quebra a reprodutibilidade local e altera tipografia e layout.
- **Descasamento de entrega ou falsa validação visual:** Anunciar no chat nomes diferentes dos arquivos realmente exportados, deixar páginas órfãs/estouros de margem ou chamar o layout de "impecável" sem ver a renderização real.
