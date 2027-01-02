# Módulo — Arquitetura Editorial, Ergonomia de Leitura e Empacotamento

Especialização modular da `material-studio` que concentra o sistema completo de decisões editoriais: orçamento cognitivo, escolha de formatos (`lualatex` como padrão LaTeX), eixos narrativos, longevidade (`Descartável ↔ Mantível`), documentos derivados de pesquisa densa, estrutura de famílias e interface proporcional de entrega.

## 1. Orçamento de Contexto, Definições no Ponto de Uso e Nível Base

- **Nem _cache miss_, nem _context overflow_:** material raso ou cheio de remissões indiretas (_"veja a seção X"_) expulsa o leitor para pesquisar fora; incluir teoria sobressalente não usada dilui o sinal.
- **Definições _just-in-time_:** apresente definições, critérios e pré-requisitos exatamente no ponto do fluxo em que entram em uso.
- **Calibragem de nível base:** respeite a base esperada do leitor (cedendo a qualquer sinal explícito) e concentre energia nas pontes intermediárias, jargões críticos e saltos avançados.
- **Extensão elástica:** nunca comprima conteúdo complexo num teto artificial de páginas para forçar simetria com itens simples.

## 2. Escolha de Formato e Motor Padrão

| Meio / Motor                                 | Quando escolher naturalmente                                                                                                                                                  |
| :------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **PDF via `lualatex` (Padrão LaTeX)**        | Matemática densa, provas formais, livros técnicos, listas acadêmicas e tipografia rigorosa (PDF 2.0, `fontspec`, `\directlua{}`). Use `pdflatex` apenas sob pedido explícito. |
| **PDF via HTML/CSS (Chromium / WeasyPrint)** | Editorial moderno, guias visuais, comparativos, livretos e cards (consulte `references/theme-html.md`).                                                                       |
| **EPUB**                                     | Leitura fluida em celulares, tablets e e-readers.                                                                                                                             |
| **HTML estático ou interativo**              | Navegação rica, referências cruzadas, código copiável e visualizações.                                                                                                        |
| **Org Mode (`.org`)**                        | Materiais estruturados no ecossistema Emacs (componha com `org-workflow.md`).                                                                                                 |
| **Slides / DOCX / Markdown**                 | Apresentações, edição colaborativa direta ou pedidos explícitos.                                                                                                              |

## 3. Os 5 Eixos Narrativos, Rigor e Invariantes Editoriais

1. **Leitura Única Contínua ↔ Consulta/Compêndio:** unidades autocontidas lineares vs. obras multi-capítulo indexadas.
2. **Expositivo/Conceitual ↔ Orientado a Problemas/Decisões:** do conceito ao exemplo vs. do problema à ferramenta mínima necessária.
3. **Teórico/Antifrágil ↔ Acoplado à Implementação:** conceitos e pseudocódigo desacoplados (`reference-compendium.md`) vs. estudo linha a linha de repositório real (`code-walkthrough.md`).
4. **Terreno Novo ↔ Revisão Consolidada:** intuição e exemplos guiados vs. síntese e pontos de falha.
5. **Autocontido ↔ Companheiro da Fonte:** por padrão, produza materiais autocontidos.

**Invariantes transversais de qualidade:**

- **Rigor com fluidez:** preserve definições, hipóteses, condições de validade e notação unificada no idioma pedido em prosa contínua e agradável (nunca telegráfica). Em português natural, evite travessões `—` em prosa quando pontuação comum resolver com mais fluidez, salvo convenção explícita.
- **Zero prints de figuras de livros:** todo diagrama, gráfico ou esquema nasce 100% autoral e vetorial (TikZ, PGFPlots, SVG) — nunca copie, extraia ou tire print de imagem idêntica de livro original, garantindo compartilhamento limpo.
- **Atualização orgânica sem apêndice de erratas:** incorpore correções de erratas oficiais e evoluções técnicas diretamente no texto corrido onde o conceito é tratado, citando o obsoleto apenas quando tiver função didática explícita.
- **Selo honesto separado de meta:** em obras avaliadas por selo de fidelidade, separe explicitamente a meta (`Selo Ouro`) do veredito validado por revisão independente — nunca falsifique o selo ao esgotar iterações.

## 4. Documentos Estratégicos e Defensivos Derivados de Pesquisa Densa

Ao gerar PDFs, dossiês ou planos estratégicos derivados de relatórios de pesquisa profunda (_Deep Research_), bancos de fontes ou editais de fomento, valide em 1 turno curto de planta (ou aplique diretamente sob pedido explícito de emissão imediata):

1. **Simetria taxonômica:** todo componente técnico acoplado (ex.: par Gerador/Consumidor) deve possuir nome próprio coerente antes da redação, sem deixar uma metade nomeada e a outra anônima.
2. **Densidade rastreável:** cifras verificadas, limites técnicos, datas legais e falhas de concorrentes presentes na pesquisa da sessão devem migrar para a narrativa estendida e para os itens de defesa com referência explícita — nunca comprima uma pesquisa extensa em poucos tópicos genéricos.
3. **Camadas de uso:** estruture o material em camadas progressivas (síntese oral/pitch → narrativa fundamentada com dados → base consultiva no formato `Objeção → Resposta com Dado + Fonte`).

## 5. Espectro de Longevidade (`Descartável ↔ Mantível`)

- **Descartável:** entregue apenas o(s) artefato(s) renderizado(s).
- **Mantível:** entregue os renderizados gerados diretamente do código-fonte editável junto dos fontes organizados e, quando houver compilação repetível, um `Makefile` POSIX moderno (`artifact-workbench/references/posix-build.md`).

## 6. Base Compartilhada, Entrega e Execução por Regime

- **Base compartilhada por família:** em séries homogêneas (capítulos, exercícios, volumes de série), compartilhe `Template.tex` ou CSS comum e convenções de notação para eliminar deriva visual.
- **Interface proporcional:** item único descartável → solto no chat; item único mantível → solto para preview + `.zip` com fontes e `Makefile`; lotes/coleções → `.zip` limpo; obra longa com estilo em aberto → valide 1 amostra antes de escalar.
- **Execução por regime:** no Regime 2 (Sandbox), avance em sub-lotes com checkpoints confortáveis; no Regime 3 (VM), execute ponta a ponta salvando `style-contract.md` em pasta persistente para resistir à compactação de contexto.
