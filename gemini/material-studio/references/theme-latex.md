# Módulo — Catálogo Opt-In de Temas Visuais em LuaLaTeX (PDF 2.0)

Catálogo de temas visuais pré-definidos da `material-studio` para documentos LaTeX. **Regra de ativação: 100% OPT-IN.** Nunca aplique um tema deste catálogo automaticamente em pedidos genéricos; use-o somente quando o usuário solicitar o tema pelo nome (ou pedir explicitamente para reutilizar o padrão de uma coleção anterior).

## 1. Base Universal LuaLaTeX (Comum a Todos os Temas)

Todo documento LaTeX gerado adota **`lualatex`** como motor padrão (dispensando `inputenc` e `fontenc` legados):

- **Fontes modernas e cautela com PDF 2.0:** carregue `fontspec` e `microtype`; **não** habilite `\DocumentMetadata{pdfversion=2.0}` por padrão em TeX Live Debian/Ubuntu (`pdfmanagement-testphase` pode entrar em loop infinito no `\end{document}` ao combinar com `tcolorbox` + `hyperref`) — use-o apenas após validar com `timeout 15s` no `probe-first`, e prefira fontes limpas disponíveis no ambiente (ex.: `Inter` ou `TeX Gyre Heros` para sans-serif, `TeX Gyre Pagella` ou `Latin Modern` para serifado, `DejaVu Sans Mono` para código).
- **Datas dinâmicas nativas em PT-BR (sem depender de locale do SO):** utilize macros baseadas em `\day`, `\month` e `\year` (ou `\directlua{}`) para capa e edição atual, preservando datas históricas fixas no corpo do texto.
- **Proteção contra quebras e estouros:**
    - Quebra segura de URLs longas: `\def\UrlBreaks{\do\/\do-\do_\do.\do=\do?\do&}` + `\sloppy` em URLs/monoespaçados longos.
    - Notas de rodapé íntegras: `\interfootnotelinepenalty=10000`.
    - Proteção anti-órfão em títulos de seção: `\needspace{4\baselineskip}` antes de `\section` e `\needspace{3\baselineskip}` antes de `\subsection` (com `\nopagebreak` antes da régua horizontal).
    - Listagens copiáveis: em `listings`, mapeie `literate={-}{{-}}1 {=}{{=}}1` para evitar corrupção de operadores ao copiar do PDF.
    - Auto-numeração de banners e referências dinâmicas: faça `\chapterbanner` prefixar automaticamente `Capítulo \thechapter` após `\refstepcounter{chapter}` (nunca passe número literal de capítulo no argumento do banner) e referencie capítulos/seções sempre via `\label{...}`/`\ref{...}` (nunca `Seção~8.2` hardcoded), garantindo renumeração segura sem dessincronização.
    - Rodapé sem dependência frágil: use `\AtEndDocument{\label{DocLastPage}}` quando `lastpage.sty` não estiver instalado.
    - **Hiperlinks, cabeçalho e sumário sem colisões:** ao reiniciar `\setcounter{section}{0}` em documentos `article` com múltiplos capítulos, redefina também `\renewcommand{\theHsection}{\thechapter.\arabic{section}}` para evitar `duplicate destination` no `hyperref`; use `headheight=20pt` no `geometry` com `fontspec` (`Inter`) para evitar warnings do `fancyhdr`; e ajuste `\usepackage{tocloft}` (`\setlength{\cftsecnumwidth}{2.6em}`) para evitar sobreposição entre números/rótulos e títulos no Sumário.

## 2. Os 4 Temas Visuais Genéricos (Nomes Agnósticos a Assunto)

Qualquer tema abaixo pode ser aplicado a qualquer disciplina ou domínio (engenharia, matemática, direito, negócios, bioquímica).

### Tema 1: `slate-cards` (Cartões Estruturados Serifados)

- **Perfil visual:** rigor acadêmico de referência e consulta rápida (inspirado em compêndios de definições e glossários).
- **Tipografia:** corpo serifado (`TeX Gyre Pagella` / `mathpazo`), títulos e rótulos em sans-serif (`Inter` / `TeX Gyre Heros`).
- **Paleta:** `navy` `#1B365D`, `boxbg` `#F5F7FA`, `muted` `#475569`, `teal` `#246A73`, `tealbg` `#F2F8F9`, `rulegray` `#CBD5E1`.
- **Componentes característicos:**
    - `chapterbanner`: cartão sólido azul-marinho (`arc=3pt`), rótulo superior pequeno em caixa alta, título branco grande e subtítulo suave (`navy!15!white`).
    - `defbox{Título}{Referência}`: caixa `breakable` com borda esquerda de `3pt` em `navy`, barra superior sólida `navy` com título à esquerda e referência de seção/página alinhada à direita (`\hfill`).
    - `notebox{Título}`: caixa complementar em `teal`/`tealbg` para notas, observações e alertas.
    - Cabeçalho superior minimalista cinza (`\headrulewidth=0.4pt`) e rodapé centralizado `Página X de Y`.

### Tema 2: `cobalt-pills` (Pílulas Flutuantes Sans-Serif)

- **Perfil visual:** moderno, limpo e de alta escaneabilidade para resumos autocontidos e apostilas visuais.
- **Tipografia:** corpo integralmente sans-serif (`TeX Gyre Heros` / `Inter`, `linespread=1.14`, `parskip=5pt`) com matemática limpa.
- **Paleta:** `navy` `#1B365D` (`navybg` `#F4F7FA`), `teal` `#0F766E` (`tealbg` `#F0FDFA`), `amber` `#B45309` (`amberbg` `#FFFBEB`), `slate` `#475569`, `border` `#CBD5E1`, `algframe` `#76869E` (`algbg` `#F8FAFC`).
- **Componentes característicos:**
    - `bannerbox` (`navy`) seguido imediatamente de `mapbox` (bloco leve de visão geral / `Mapa do capítulo`).
    - Caixas com **pílula flutuante** (`attach boxed title to top left={xshift=8pt, yshift=-2mm}`) e barra esquerda de `3pt` em 3 famílias semânticas: `conceptbox` (`navy`), `toolbox` (`teal`) e `alertbox` (`amber`).
    - `algobox`: caixa dedicada para algoritmos/pseudocódigo com barra de título suave (`#E8EBEF`).

### Tema 3: `emerald-socratic` (Trilha Socrática em Caixas Semânticas)

- **Perfil visual:** didático, vibrante e guiado passo a passo para resoluções comentadas e tutoriais ativos.
- **Tipografia:** sans-serif limpa (`Inter` / `DejaVu Sans`), espaçamento generoso, tabelas leves sem grades verticais com cabeçalho menta.
- **Paleta:** gradiente/barra esmeralda (`#047857` → `#10B981`), cinza-ardósia (`#475569`), menta (`#ECFDF5`), índigo (`#EEF2FF`), coral (`#FEF2F2`), ciano (`#ECFEFF`), lilás (`#F5F3FF`) e ardósia escuro (`#0F172A`).
- **Componentes característicos:**
    - Banner superior esmeralda com _badge_ arredondado de categoria/nível.
    - Sistema de **8 caixas semânticas** padronizadas em Title Case: _O Problema_, _Traduzindo os Termos_, _Pare e Pense (Antes de Olhar!)_ (com dica interna destacada), _Caixinha Autocontida_, _Alerta de Pegadinha_, _Por que Não Usamos Isso Aqui?_, _Passo a Passo Sem Saltos_ e cartão escuro `#0F172A` _Cola Mental em 3 Linhas_.

### Tema 4: `editorial-matrix` (Livro Técnico Híbrido Publicável)

- **Perfil visual:** livro técnico multi-capítulo combinando autoridade editorial e ritmo pedagógico ativo.
- **Tipografia:** sans-serif moderna (`Inter`) + `DejaVu Sans Mono`, capa executiva com data dinâmica em PT-BR, front matter com paginação romana (`Página i`) e corpo com `Página X de Y`.
- **Componentes característicos:**
    - Abertura de capítulo com banner azul-marinho (`#16385C`) + `Mapa do capítulo` (herdado de `cobalt-pills`).
    - Motor híbrido de caixas: pílulas flutuantes para definições/estruturas + as 8 caixas socráticas em Title Case + cartão escuro _Cola Mental em 3 Linhas_.
    - Tabelas leves (`booktabs` + `colortbl`, cabeçalho menta, zero grades verticais) e diagramas TikZ limpos.

## 3. Acabamento de Precisão em Cartões (`tcolorbox` e TikZ Puro)

1. **Barra lateral recortada na curva (proibido barra reta vazando do canto arredondado):**
    - **TikZ puro (ambientes TeX enxutos sem `tcolorbox`, 100% portável):** declare `\pgfdeclarelayer{cardbg}` e `\pgfsetlayers{cardbg,main}` e desenhe fundo + barra esquerda dentro de `\begin{scope}\clip[rounded corners=5.5pt] (box.south west) rectangle (box.north east); ... \end{scope}` na camada `cardbg`, fechando por fora com `\draw[borda, line width=0.55pt, rounded corners=5.5pt]`. Nunca desenhe `\fill rectangle` ancorado em `box.north west` sem `\clip`.
    - **Com `tcolorbox` (`\usepackage[most]{tcolorbox}` + `breakable`):** desenhe a faixa esquerda dentro de `underlay={\begin{tcbclipframe}\fill[cor] (frame.north west) rectangle ([xshift=3.8pt]frame.south west);\end{tcbclipframe}}` (nunca `borderline west` solto sobre `arc`).
2. **Sub-blocos internos arredondados:** nunca use `\colorbox` ou `\fcolorbox` secos (quinas retas e padding mínimo) para blocos internos como _Dica_ ou _Fórmula_; envolva-os em nós TikZ ou mini-`tcolorbox` com `rounded corners=4pt`, borda fina (`0.45pt`) e padding interno generoso (`inner xsep=9pt, inner ysep=5.5pt`).
3. **Ordem semântica de títulos e capitalização técnica:** integre o título ao topo interno do cartão (evitando pílulas desenhadas após o corpo que invertem a ordem de extração de texto no PDF) e aplique `\MakeUppercase` apenas ao rótulo da categoria, preservando a capitalização técnica do subtítulo (ex.: `mDeBERTa-v3`, `int8`, `LFM2.5-350M`).
4. **Alinhamento exato à margem direita sem `Overfull \hbox`:** fixe `minimum width=\dimexpr\linewidth - 1pt\relax` e `text width=\dimexpr\linewidth - 27pt\relax` no nó do cartão para alinhar à régua dos banners e tabelas com zero overflow.

## 4. Quebra por Capítulo, Tabelas Limpas e Higiene Editorial (`book` / `article`)

- **Quebra de página por capítulo como padrão:** inicie cada capítulo/apêndice em nova página (`\clearpage` no banner), salvo pedido explícito de modo compacto.
- **Tabelas `booktabs` + `\rowcolor` sem fresta branca:** zere `\setlength{\aboverulesep}{0pt}\setlength{\belowrulesep}{0pt}` e compense com `\setlength{\extrarowheight}{2.5pt}` para manter o cabeçalho colorido contínuo.
- **Recuo pendente seguro em listas compactas (`Cola Mental`):** ao usar `\everypar{\hangindent=1.15em\hangafter=1\relax}`, **sempre** feche `\hangafter=1` com `\relax` (sem `\relax`, itens iniciados por dígito como `1.` são absorvidos pelo parser numérico do TeX).
- **Sumário, bookmarks, diagramas e URLs:** estilize `\@makeschapterhead` na classe `book` para integrar o Sumário à paleta (sem vão branco excessivo); envolva setas/matemática em títulos de seção com `\texorpdfstring{...}{...}` (`0` warnings de `hyperref`); evite hifenização dentro de nós de diagramas TikZ; aplique `\raggedright` em apêndices de URLs longas.
