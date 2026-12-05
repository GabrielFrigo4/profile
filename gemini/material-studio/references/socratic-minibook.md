# Módulo — Mini-Livro Didático Autocontido (Destilação de Livros, Notas e Slides)

Especialização modular da `material-studio` para transformar fontes longas ou densas — livros técnicos (200 a 1000+ páginas, inclusive em inglês e PDFs acima de 45 MB), notas de aula extensas ou conjuntos de slides Beamer — em um **mini-livro em português fluido, autocontido e prazeroso de ler**, preservando rigor conceitual e inserindo pausas ativas nos pontos difíceis.

**Fronteira de escopo:** use `study-digest.md` para resumos curtos de 10–15 min ou glossários de definições; use `problem-guided.md` para listas de exercícios resolvidos; use `reference-compendium.md` para livros matriz arquiteturais de longa vida. Use **`socratic-minibook.md`** quando o leitor quer absorver uma obra longa ou coleção de aulas com didática ativa em 1 volume (ou dupla de volumes sobre base compartilhada).

## 1. Ingestão Segura de Fontes Longas (Regime 3 / VM)

1. **PDFs grandes (> 45 MB) e livros de centenas de páginas:** nunca tente ler o PDF inteiro em contexto puro; use Python (`pypdf` / `pdfplumber` / `pdftotext`) em _pipe_ com `artifact-workbench` para extrair primeiro o Sumário, depois indexar cabeçalhos (`Capítulo`, `Seção`, `Definição`, `Teorema`, `Lema`, `Proposição`, `Algoritmo`, `Exemplo`) e fatiar a leitura por capítulo.
2. **Slides Beamer com revelações incrementais (`\pause` / `\onslide`):** antes de destilar, rode desduplicação de overlays (mantendo o último/maior quadro por título consecutivo) para eliminar 40%–60% de ruído sem perder nenhuma fórmula.
3. **Fontes em inglês ou outro idioma:** faça tradução didática natural para português brasileiro, preservando nomes canônicos de algoritmos/teoremas e notação matemática original do autor.

## 2. Arquitetura Pedagógica do Mini-Livro

Estruture o volume com **quebra de página por capítulo como padrão** (`\clearpage` em LaTeX; `page-break-before: always` em HTML/CSS — fluxo contínuo apenas se o usuário pedir modo compacto) e **Anatomia Canônica uniforme** do primeiro ao último capítulo (mesmo contrato de abertura, blocos semânticos e fechamento, sem variar o layout no improviso):

1. **Capa Executiva + Sumário Clicável:** título claro, fonte destilada, data dinâmica e mapa de capítulos (em LuaLaTeX, use `\tableofcontents` com `tocloft` calibrado para evitar colisão de números).
2. **Abertura de Capítulo (`Por que este capítulo existe?`):** 2–4 linhas em português humano situando o problema real antes de qualquer definição formal.
3. **Desenvolvimento Fluido + Blocos Semânticos Sob Demanda:**
    - **`Pare e Pense (Antes de Olhar!)` + `Dica`:** posicione exatamente antes das passagens mais densas (provas-chave, acoplamentos, transformações ou trade-offs) para forçar raciocínio ativo.
    - **`Caixinha Autocontida`:** definições, lemas e fórmulas exatamente no ponto de uso (localidade linear, zero teoria órfã).
    - **`Alerta de Pegadinha`:** erros clássicos de hipótese, casos de borda e confusões recorrentes.
    - **Tabelas Comparativas / Decisórias:** contraste métodos lado a lado e, quando útil, feche o volume com um guia _"Qual ferramenta usar em cada cenário?"_.
4. **`Cola Mental do Capítulo` (Cartão Escuro `#0F172A`):** síntese ultracompacta em 3 pontos no fechamento de cada capítulo.

## 3. Escolha de Motor e Layout

- **WeasyPrint (HTML/CSS → PDF):** ideal para geração rápida de mini-livros de leitura imediata sem necessidade de código-fonte editável.
- **LuaLaTeX (`Template.tex` compartilhado + `Makefile` POSIX):** padrão quando o usuário quer editar/recompilar a coleção localmente, gerar múltiplos volumes sobre a mesma base visual ou exige tipografia matemática de publicação.
- **Identidade visual livre de PDFs de referência:** o sistema de banners coloridos por capítulo e cartões semânticos acima é o padrão natural deste módulo — aplique-o diretamente sem precisar de modelos anexados, salvo se o usuário pedir outra estética.
