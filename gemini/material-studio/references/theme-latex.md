# Módulo — Catálogo Opt-In de Temas Visuais e Paginação Editorial em LuaLaTeX (PDF 2.0)

Catálogo de temas visuais e base de diagramação editorial da `material-studio` para documentos LuaLaTeX. **Regra de ativação dos temas nomeados: 100% OPT-IN** (use um tema nomeado somente sob pedido explícito ou ao reutilizar o padrão de uma coleção). A **Base Universal de Paginação Editorial 100%** abaixo vale para todo livro, monografia ou mini-livro em LuaLaTeX.

## 1. Base Universal LuaLaTeX & Paginação Editorial 100%

Todo documento LaTeX adota **`lualatex`** como motor padrão (sem `inputenc` nem `fontenc` legados), emitindo **PDF 2.0 nativo** antes de `\documentclass` via `\directlua{pdf.setmajorversion(2); pdf.setminorversion(0); pdf.setcompresslevel(9); pdf.setobjcompresslevel(3)}` (não habilite `\DocumentMetadata{pdfversion=2.0}` em TeX Live Debian/Ubuntu devido a conflito de `pdfmanagement-testphase` com `tcolorbox` + `hyperref`):

- **Fontes nativas portáveis do TeX Live (zero `Inter Display`):** use **`Inter`** (Regular/Bold/Italic/BoldItalic do pacote `inter` do TeX Live) para corpo e títulos (`\DisplayFont` sobre `Inter` em peso `Bold`/`SemiBold`), `DejaVu Sans Mono` para código e `TeX Gyre Pagella` / `Latin Modern` quando serifado for solicitado. Nunca declare `Inter Display`, pois não acompanha o TeX Live nem o `ubuntu-latest`.
- **Aproveitamento de 100% da página até o rodapé (`\flushbottom` + `heightrounded`):**
    - Declare `\usepackage[a4paper, ..., heightrounded]{geometry}` para que `\textheight` seja múltiplo exato de `\baselineskip`, acompanhado de `\flushbottom`.
    - Forneça micro-elasticidade vertical controlada (sem abrir vazios entre parágrafos): `\setlength{\parskip}{5.5pt plus 2.5pt minus 1pt}`, `\titlespacing*{\section}{0pt}{11pt plus 4pt minus 2pt}{5pt plus 1.5pt minus 1pt}`, `\titlespacing*{\subsection}{0pt}{8pt plus 3pt minus 1.5pt}{3pt plus 1pt minus 0.5pt}`, `before skip=7pt plus 3pt minus 1.5pt` e `after skip=7pt plus 3pt minus 1.5pt` nas `tcolorbox`, e `\textfloatsep`/`\intextsep` em `10pt plus 4pt minus 2pt`.
    - **Diagramas sempre como float (`figure[htbp]`):** nunca renderize `diagrama` como bloco não-flutuante indivisível. Envolva o container `tcolorbox` (sem `breakable`) dentro de `figure[htbp]`, carregue `\usepackage{flafter}` e `\usepackage{placeins}` (`\FloatBarrier` antes de cada capítulo/parte) e recalibre frações de float para evitar páginas com figura isolada: `\topfraction=0.85`, `\bottomfraction=0.75`, `\textfraction=0.12`, `\floatpagefraction=0.78`, `topnumber=2`, `bottomnumber=2`, `totalnumber=3`.
    - **Caixas quebráveis + tabelas longas + `lua-widow-control`:** todas as caixas de texto/prova/código usam `breakable` (apenas `colamental`, de 3–5 linhas, permanece `unbreakable`); tabelas com mais de ~12 linhas usam `xltabular` (quebrável com cabeçalho repetido) e tabelas curtas usam `table[htbp]`. Carregue `\usepackage{lua-widow-control}` ao **final do preâmbulo** (após `geometry`, `microtype`, `fancyhdr`, `hyperref`) com `\lwcsetup{disablecmds={chapterbanner,partbanner,colamental}}` e `before upper={\lwcdisable}` em pills `breakable` se houver conflito de altura.
    - **Quebra de capítulo adaptativa:** use `\clearpage` apenas em aberturas de `\part` (obras longas) ou quando solicitado explicitamente; em capítulos comuns, use `\FloatBarrier\needspace{14\baselineskip}\vspace{14pt plus 6pt minus 4pt}` para eliminar páginas intermediárias semi-vazias.
- **Determinismo e higiene técnica:**
    - **Data determinística:** prefira `\BookEditionDate` fixa vinda do metadado/selo e `SOURCE_DATE_EPOCH` no build (evite data mutável do relógio em coleções versionadas).
    - Quebra de URLs: `\def\UrlBreaks{\do\/\do-\do_\do.\do=\do?\do&}`; notas íntegras: `\interfootnotelinepenalty=10000`; `listings` com `literate={-}{{-}}1 {=}{{=}}1` (zero `minted` / zero `-shell-escape`).
    - Auto-numeração segura: `\chapterbanner` chama `\refstepcounter` (nunca número literal), `\renewcommand{\theHsection}{\thechapter.\arabic{section}}` para evitar `duplicate destination` no `hyperref`, `headheight=20pt` no `geometry`, `\usepackage{tocloft}` calibrado e `\AtEndDocument{\immediate\write\@auxout{\string\newlabel{DocLastPage}{{}{\thepage}{}{}{}}}}`.
    - **Medidor de escala via Lua no `diagrama`:** meça a largura natural do conteúdo contra `\linewidth` dentro de `diagrama` e emita `[SYNTH-QA] fig=X.Y scale=...` no `.log` antes de aplicar `adjustbox`, permitindo barrar reduções excessivas (`< 0.72`) sem depender de heurística frágil de fonte.

## 2. Catálogo Canônico de 10 Caixas (3 Camadas) & 6 Famílias 100% Vetoriais

Em livros técnicos e mini-livros didáticos, mantenha o vocabulário visual fechado (máximo de **1 a 2 caixas consecutivas** sem prosa fluida entre elas):

1. **Camada Narrativa & Pedagógica (6 pills `breakable`, 6 acentos controlados):** `problema` (azul — motivação/pergunta central), `intuicao` (teal — modelo mental e tradução de jargão/notação, absorve `traduzindo`), `autocontida` (roxo — pré-requisito no ponto de uso), `passoapasso` (verde — derivação numérica, execução ou estudo de caso), `desafio` (âmbar — pergunta ativa / ideia-"eureka" de exercício com `\dica{...}` embutida, evolui `parepense`) e `pegadinha` (carmim — contraexemplo, UB, falha clássica ou vulnerabilidade).
2. **Camada de Domínio Técnico (3 ambientes `breakable` sóbrios na paleta da trilha/ardósia):** `proofbox` (teoremas, lemas e demonstrações com `\qedsymbol`), `codewalk` (sobre `listings`, cobrindo C/C++/Python/SQL/VHDL/Shell e Assembly via perfil de linguagem) e `tradeoff` (matriz de decisão, invariante arquitetural ou contraste pontual de evolução histórica quando pedagogicamente essencial).
3. **Camada de Fechamento (1 cartão escuro `unbreakable`):** `colamental` (`#0F172A` + rótulo claro, 3–5 linhas de síntese por capítulo).
4. **6 Famílias de Imagens 100% Vetoriais e Autorais (zero print/extração raster de livros originais):**
    - **Conceitual / Arquitetural:** `tikz` (`positioning`, `fit`, `backgrounds`, `arrows.meta`, `shapes.multipart`).
    - **Grafos, Árvores & Autômatos:** `tikz` (`graphs`, `automata`, `calc`) + `forest`.
    - **Quantitativo & Geométrico:** `pgfplots` (`compat=1.18`) + `tikz` geométrico.
    - **Memória, Bits, Pacotes & Hex (`\memlayout` / `\bitfield`):** macros em `tikz` (`matrix`) + `tabular` monoespaçado (sem depender de `bytefield.sty`).
    - **Sequência & Protocolos:** `pgf-umlsd` ou macro enxuta em `tikz`.
    - **Hardware, Circuitos & Timing:** `circuitikz` + `tikz-timing`.

## 3. Os 4 Temas Visuais Genéricos (Opt-In, Nomes Agnósticos a Assunto)

Qualquer tema abaixo aplica-se a qualquer disciplina quando solicitado explicitamente:

### Tema 1: `slate-cards` (Cartões Estruturados Serifados)

- **Perfil:** rigor acadêmico de referência e consulta rápida (`TeX Gyre Pagella` no corpo, `Inter` nos títulos).
- **Paleta:** `navy` `#1B365D`, `boxbg` `#F5F7FA`, `muted` `#475569`, `teal` `#246A73`, `tealbg` `#F2F8F9`, `rulegray` `#CBD5E1`.
- **Componentes:** `chapterbanner` sólido azul-marinho, `defbox{Título}{Ref}` `breakable` com barra esquerda de `3pt`, `notebox{Título}`, cabeçalho minimalista cinza e rodapé `Página X de Y`.

### Tema 2: `cobalt-pills` (Pílulas Flutuantes Sans-Serif)

- **Perfil:** moderno e escaneável para resumos autocontidos (`Inter`, `linespread=1.14`, `parskip=5.5pt plus 2.5pt minus 1pt`).
- **Paleta:** `navy` `#1B365D`, `teal` `#0F766E`, `amber` `#B45309`, `slate` `#475569`, `border` `#CBD5E1`.
- **Componentes:** `bannerbox` + `mapbox`, pílulas flutuantes (`conceptbox`, `toolbox`, `alertbox`) e `algobox`.

### Tema 3: `emerald-socratic` (Trilha Socrática em Caixas Semânticas)

- **Perfil:** didático e guiado passo a passo para resoluções comentadas e tutoriais ativos (`Inter` + `DejaVu Sans Mono`).
- **Paleta:** esmeralda (`#047857` → `#10B981`), azul `#1D4ED8`, teal `#0F766E`, roxo `#6D28D9`, âmbar `#B45309`, carmim `#BE123C` e ardósia escuro `#0F172A`.
- **Componentes:** banner esmeralda com _badge_ de nível e o catálogo das 10 caixas canônicas (ou 9 camadas de `problem-guided.md`).

### Tema 4: `editorial-matrix` (Livro Técnico Híbrido Publicável)

- **Perfil:** livro técnico/mini-livro multi-capítulo combinando autoridade editorial e ritmo pedagógico ativo sobre `Inter` nativo + `DejaVu Sans Mono` (capa executiva vetorial, selo de fidelidade, front matter limpo e corpo `Página X de Y`).
- **Componentes:** `\partbanner`, `\chapterbanner` adaptativo com paletas por trilha, catálogo das 10 caixas canônicas, tabelas zebra via `etoolbox` (`\aboverulesep=0pt`, `\belowrulesep=0pt`, `\extrarowheight=2.8pt`) e siglas clicáveis `\sigla[alvo]{texto}` ligadas a `\phantomsection\label{gloss:...}`.

## 4. Acabamento de Precisão em Cartões (`tcolorbox` e TikZ Puro)

1. **Barra lateral recortada na curva + sombra sem `Overfull \hbox`:** em `tcolorbox`, desenhe a barra esquerda via `underlay={\begin{tcbclipframe}\fill[cor] (frame.north west) rectangle ([xshift=3.8pt]frame.south west);\end{tcbclipframe}}`. Em TikZ puro, use camada `cardbg` com `\clip[rounded corners=5.5pt]` e envolva sombras em `pgfinterruptboundingbox`.
2. **Contraste em cartões escuros (`colorlinks=true`):** aplique localmente `\hypersetup{linkcolor=MintHeader}` dentro de `colamental` (`#0F172A`) para preservar contraste de links.
3. **Sub-blocos arredondados e ordem semântica:** envolva `\dica{...}` em mini-`tcolorbox` arredondado (`arc=4pt`, borda `0.45pt`); aplique `\MakeUppercase` apenas ao rótulo da categoria, preservando capitalização técnica do título; feche `\everypar{\hangindent=1.15em\hangafter=1\relax}` com `\relax`; envolva matemática/setas em títulos com `\texorpdfstring{...}{...}` e evite hifenização em nós TikZ.
