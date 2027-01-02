# Paginação Editorial 100%, Catálogo Visual Canônico & Equivalência HTML/WeasyPrint

Contrato editorial transversal para livros técnicos, monografias e mini-livros autocontidos com acabamento de editora, aproveitamento integral de página e elementos visuais 100% autorais e vetoriais.

## 1. Aproveitamento de 100% da Página em LuaLaTeX (`\flushbottom` + Floats)

Vazios extensos no rodapé de páginas intermediárias decorrem de `\clearpage` fixo em capítulos curtos, diagramas não-flutuantes e espaçamento vertical rígido. Aplique integralmente:

1. **Geometria e cola vertical elástica:**
    - `\usepackage[a4paper, top=2.1cm, bottom=2.1cm, left=1.85cm, right=1.85cm, headheight=20pt, headsep=10pt, footskip=24pt, heightrounded]{geometry}`
    - `\flushbottom` com `\setlength{\parskip}{5.5pt plus 2.5pt minus 1pt}`
    - `\titlespacing*{\section}{0pt}{11pt plus 4pt minus 2pt}{5pt plus 1.5pt minus 1pt}` e `\titlespacing*{\subsection}{0pt}{8pt plus 3pt minus 1.5pt}{3pt plus 1pt minus 0.5pt}`
    - `before skip=7pt plus 3pt minus 1.5pt` e `after skip=7pt plus 3pt minus 1.5pt` nas `tcolorbox`; `\textfloatsep`, `\intextsep` e `\floatsep` em `10pt plus 4pt minus 2pt`.
2. **Floats calibrados para zero páginas com figura isolada:**
    - Encapsule todo `diagrama` em `figure[htbp]` (com `tcolorbox` interno **sem** `breakable`), carregue `\usepackage{flafter}` e `\usepackage{placeins}` (`\FloatBarrier` antes de cada capítulo/parte) e calibre:
        ```latex
        \renewcommand{\topfraction}{0.85}
        \renewcommand{\bottomfraction}{0.75}
        \renewcommand{\textfraction}{0.12}
        \renewcommand{\floatpagefraction}{0.78}
        \setcounter{topnumber}{2}
        \setcounter{bottomnumber}{2}
        \setcounter{totalnumber}{3}
        ```
3. **Quebra adaptativa, tabelas longas e `lua-widow-control`:**
    - Use `\clearpage` apenas em aberturas de `\part` (ou sob pedido); em `\chapterbanner`, use `\FloatBarrier\needspace{14\baselineskip}\vspace{14pt plus 6pt minus 4pt}`.
    - Todas as caixas de conteúdo/prova/código são `breakable` (somente `colamental`, de 3–5 linhas, fica `unbreakable`). Tabelas com mais de ~12 linhas usam `xltabular` (cabeçalho repetido); tabelas curtas usam `table[htbp]`.
    - Carregue `\usepackage{lua-widow-control}` ao **final do preâmbulo** (após `geometry`, `microtype`, `fancyhdr` e `hyperref`) com `\lwcsetup{disablecmds={chapterbanner,partbanner,colamental}}` e `before upper={\lwcdisable}` em caixas `breakable` caso ocorra conflito de altura.
4. **Fontes portáveis e determinismo:**
    - Use **`Inter`** nativo do TeX Live para corpo e `\DisplayFont` (nunca `Inter Display`) + `DejaVu Sans Mono` para código.
    - Fixe a data de edição via macro de metadado + `SOURCE_DATE_EPOCH` no build para reprodutibilidade byte a byte.

## 2. Catálogo Fechado de 10 Caixas Canônicas (3 Camadas)

Mantenha no máximo **1 a 2 caixas consecutivas** sem prosa fluida entre elas (proibido texto telegráfico ou carnaval cromático):

| Camada                     | Caixa         | Papel Editorial                                                                        | Quebra        |
| :------------------------- | :------------ | :------------------------------------------------------------------------------------- | :------------ |
| **Narrativa / Pedagógica** | `problema`    | Pergunta central / motivação concreta que abre a seção ou capítulo                     | `breakable`   |
| **Narrativa / Pedagógica** | `intuicao`    | Modelo mental, tradução intuitiva e decodificação de notação/jargão                    | `breakable`   |
| **Narrativa / Pedagógica** | `autocontida` | Pré-requisito inserido exatamente no ponto de uso (_just-in-time_)                     | `breakable`   |
| **Narrativa / Pedagógica** | `passoapasso` | Exemplo trabalhado, derivação numérica, execução passo a passo ou caso aplicado        | `breakable`   |
| **Narrativa / Pedagógica** | `desafio`     | Pergunta ativa ou ideia-"eureka" absorvida de exercícios da obra, com `\dica{...}`     | `breakable`   |
| **Narrativa / Pedagógica** | `pegadinha`   | Contraexemplo, antipadrão, vulnerabilidade, comportamento indefinido ou erro clássico  | `breakable`   |
| **Domínio Técnico**        | `proofbox`    | Teoremas, lemas, proposições e provas formais sóbrias com marcador `\qedsymbol`        | `breakable`   |
| **Domínio Técnico**        | `codewalk`    | Código real/pseudocódigo/SQL/VHDL/Assembly sobre `listings` (zero `-shell-escape`)     | `breakable`   |
| **Domínio Técnico**        | `tradeoff`    | Matriz de decisão, invariante arquitetural ou contraste histórico pedagogicamente útil | `breakable`   |
| **Fechamento**             | `colamental`  | Cartão escuro (`#0F172A`) com síntese ultracompacta de 3–5 linhas/invariantes no final | `unbreakable` |

## 3. As 6 Famílias de Imagens 100% Vetoriais (Zero Print de Livro)

É **estritamente proibido** copiar, extrair ou tirar print de figuras raster de livros originais. Toda ilustração nasce autoral e vetorial dentro de 6 famílias:

1. **Conceitual / Arquitetural:** `tikz` (`positioning`, `fit`, `backgrounds`, `arrows.meta`, `shapes.multipart`).
2. **Grafos, Árvores & Autômatos:** `tikz` (`graphs`, `automata`, `calc`) + `forest`.
3. **Quantitativo & Geométrico:** `pgfplots` (`compat=1.18`) + `tikz` geométrico.
4. **Memória, Bits, Pacotes & Hex (`\memlayout` / `\bitfield`):** macros puras em `tikz` (`matrix`) + `tabular` monoespaçado (sem depender de `bytefield.sty`).
5. **Sequência & Protocolos:** `pgf-umlsd` ou macro enxuta em `tikz`.
6. **Hardware, Circuitos & Timing:** `circuitikz` + `tikz-timing`.

## 4. Diretrizes Editoriais & Equivalência HTML/WeasyPrint

- **Fluidez e atualização orgânica (zero apêndice de erratas):** escreva em português brasileiro fluido e contínuo; corrija erratas oficiais e incorpore o estado da arte diretamente no texto corrido onde o conceito aparece, mantendo clássicos atemporais íntegros e sem apêndice burocrático no final.
- **Equivalência em HTML/WeasyPrint / Chromium:** nunca aplique `break-inside: avoid` em caixas longas ou cards explicativos (restrinja a banners, `figure`/SVG, `h2/h3` com `break-after: avoid`, `tr` e `colamental`); use `orphans: 3; widows: 3;`, `thead { display: table-header-group; }`, fluxo contínuo entre capítulos curtos e fonte `Inter` + `DejaVu Sans Mono`.
