# Módulo — Fluxo e Idiomatismo em Org Mode

Especialização modular da `artifact-workbench` para criar, preencher templates, editar, converter, estruturar ou preparar para exportação/compilação arquivos `.org` e trechos Org Mode. Assume os princípios universais do `SKILL.md` já ativos (incluindo a restrição contra saída integral para arquivos inteiros e o modo trecho para fragmentos solicitados no chat) e foca exclusivamente nos invariantes e no repertório idiomático do ecossistema Emacs / Org Mode — sem restringir casos de uso específicos.

## 1. Invariantes de Sintaxe Org Pura (Zero Vazamento de Markdown)

Org Mode tem sintaxe própria que não tolera mistura silenciosa com Markdown. Todo texto produzido ou convertido para Org deve obedecer exclusivamente aos seguintes invariantes:

- **Hierarquia:** use asteriscos seguidos de espaço (`*`, `**`, `***`) para headings — nunca `#`.
- **Ênfase inline:** use `*negrito*`, `/itálico/`, `_sublinhado_`, `+tachado+`, `~código~` e `=verbatim=` — nunca `**negrito**` ou crases.
- **Links:** use `[[destino][rótulo]]` (ou `[[destino]]` sem rótulo) — nunca `[rótulo](url)`.
- **Blocos estruturados:** use `#+begin_src <lang>` / `#+end_src`, `#+begin_example` / `#+end_example`, `#+begin_quote` / `#+end_quote` — nunca cercas de crases triplas.
- **Tabelas:** alinhe colunas com `| célula |` e linha separadora `|-` (ou `|---+---|`).
- **Matemática (LaTeX nativo):** preserve fielmente expressões, limites, subscritos e operadores usando delimitadores LaTeX nativos do Org (`\(...\)`, `\[...\]` ou `$...$`/`$$...$$`), mantendo o estilo já adotado no arquivo ou pedido pelo usuário.
- **Escape estrutural em blocos literais:** dentro de `#+begin_example` ou `#+begin_src`, qualquer linha que comece com `*` ou `#+` deve ser escapada com vírgula inicial (`,*`, `,#+`) para não quebrar a árvore de headings ou diretivas no Emacs.

## 2. Contrato de Template e Preservação Estrutural

Quando o usuário enviar um arquivo ou esqueleto `.org` (seja de estudo, registro, projeto, lista ou automação), trate a estrutura recebida como um contrato:

- **Preenchimento pontual:** preencha apenas os espaços/slots previstos pelo template ou pedidos pelo usuário, preservando intactos a ordem das seções, cabeçalhos `#+keywords`, tags, macros, `#+NAME:`, comentários e drawers (`:PROPERTIES:`, `:LOGBOOK:`) existentes.
- **Zero invenção editorial:** não adicione introduções, seções didáticas, resumos ou notas fora do escopo solicitado (exceto quando em composição _pipe_ com uma skill produtora de material didático que lidera a estrutura).
- **Blocos literais para dados brutos:** conteúdo que não pode ser reinterpretado como marcação nem ter espaços/quebras colapsados (entradas/saídas literais, logs, saídas de terminal, amostras brutas de texto) deve ir em `#+begin_example` ... `#+end_example`, nunca em parágrafo corrido.

## 3. Blocos de Código e Org Babel (Sob Demanda)

Org Mode suporta tanto blocos ilustrativos quanto execução literária via Org Babel. Calibre o bloco ao nível real de uso sem poluir código simples com parâmetros desnecessários:

- **Identificador de linguagem:** use nomes reconhecidos pelo Emacs/Org Babel (`C++`, `python`, `sh`, `emacs-lisp`, `latex`, `sql`, `json`, `yaml`, etc.).
- **Header arguments sob demanda:** inclua cabeçalhos Babel (`:results`, `:exports`, `:stdin`, `:tangle`, `:flags`, `:var`, `:session`) apenas quando o template já os empregar ou a tarefa pedir execução, redirecionamento de entrada/saída, captura de resultado ou geração de arquivo externo.
- **Encadeamento nomeado:** quando um bloco de código precisar consumir um bloco literal de entrada ou dados nomeado no mesmo buffer, combine `#+NAME:` com `:stdin` (ou `:var`), mantendo o bloco de dados separado em `#+begin_example`.

Exemplo de composição limpa entre bloco de dados nomeado e bloco executável em Org Babel:

```org
#+NAME: sample-input
#+begin_example
3
10 20 30
#+end_example

#+begin_src python :stdin sample-input :results output :exports both
import sys

tokens = sys.stdin.read().split()
item_count = int(tokens[0])
numbers = [int(token) for token in tokens[1 : item_count + 1]]
print(sum(numbers))
#+end_src
```

## 4. Planejamento, Tarefas, Agenda e Metadados

Quando o arquivo ou trecho envolver organização, tarefas, cronogramas ou bases de conhecimento (como `org-agenda` ou `org-roam`), aplique as convenções nativas do Emacs sem quebrar fluxos existentes:

- **Estados e prioridades:** use `TODO`/`DONE` (ou respeite a sequência customizada declarada em `#+TODO:` no próprio arquivo), prioridades opcionais (`[#A]`, `[#B]`, `[#C]`), tags no final do heading (`:tag1:tag2:`) e checkboxes (`- [ ]` / `- [X]`) com contadores (`[/]` ou `[%]`) quando houver subtarefas.
- **Timestamps ativos vs. inativos (distinção crítica):** use timestamps **ativos** `<YYYY-MM-DD Day>` (ou `<YYYY-MM-DD Day HH:MM>`) apenas para itens que devem aparecer na `org-agenda` (`SCHEDULED:`, `DEADLINE:` ou compromissos reais); use timestamps **inativos** `[YYYY-MM-DD Day]` para registros históricos, datas de criação ou logs que não devem poluir a agenda.
- **Posicionamento de drawers:** blocos `:PROPERTIES:` ... `:END:` devem vir **imediatamente** após a linha do heading (ou da linha `SCHEDULED:`/`DEADLINE:` logo abaixo dele) — ou na primeira linha do arquivo quando se tratar de propriedades de documento (ex.: `:ID:` em Org-roam). Inserir texto comum antes do drawer invalida o reconhecimento pelo Emacs.

Exemplo de entrada de tarefa com drawer, planejamento e checkboxes válidos:

```org
* TODO [#A] Revisar entrega do projeto [1/2] :faculdade:entrega:
DEADLINE: <2026-12-05 Sat>
:PROPERTIES:
:CREATED: [2026-11-28 Sat]
:END:
- [X] Validar build local
- [ ] Conferir anexos finais
```

## 5. Exportação e Compilação Profissional (PDF/LaTeX, HTML e Afins)

Quando o usuário quiser transformar um `.org` em um documento bem acabado (PDF via LaTeX, HTML, DOCX ou outro formato exportável), concentre o controle visual nos cabeçalhos do documento em vez de poluir o corpo do texto com comandos avulsos:

- **Metadados e idioma:** defina `#+TITLE:`, `#+AUTHOR:`, `#+DATE:` e `#+LANGUAGE:` (ex.: `pt_BR` ou `en`).
- **Controle de exportação (`#+OPTIONS:`):** ajuste explicitamente sumário (`toc:t` ou `toc:nil`), numeração (`num:t` ou `num:nil`) e, como boa prática quase universal em documentos técnicos, defina `^:{}` para impedir que sublinhados em identificadores (como `max_value` ou `foo_bar`) virem subscritos indesejados fora de chaves ou matemática.
- **Polimento para PDF via LaTeX:** combine `#+LATEX_COMPILER:` (`lualatex` ou `xelatex` para fontes modernas e UTF-8 nativo; `pdflatex` para máxima portabilidade padrão), `#+LATEX_CLASS:` e `#+LATEX_HEADER:` enxutos para margens (`geometry`), idioma (`babel`), microtipografia (`microtype`), hiperlinks discretos (`hyperref`) e blocos de código legíveis (`listings` ou `minted`, lembrando que `minted` exige `-shell-escape` no compilador).
- **Compilação e auditoria no ambiente:** quando o pedido incluir gerar o PDF/HTML final diretamente, compile de forma determinística no workspace isolado (via `emacs --batch` + exportador Org, `pandoc` ou pipeline LaTeX equivalente disponível no ambiente), garanta que o `.org` fonte continua íntegro e recompilável localmente no Emacs do usuário e passe o artefato final por `references/document-audit.md`.

Exemplo de cabeçalho limpo para exportação de `.org` para PDF via LaTeX:

```org
#+TITLE: Título do Documento
#+AUTHOR: Nome do Autor
#+LANGUAGE: pt_BR
#+OPTIONS: toc:nil num:t ^:{}
#+LATEX_COMPILER: lualatex
#+LATEX_CLASS: article
#+LATEX_CLASS_OPTIONS: [11pt,a4paper]
#+LATEX_HEADER: \usepackage[margin=2.2cm]{geometry}
#+LATEX_HEADER: \usepackage[brazil]{babel}
#+LATEX_HEADER: \usepackage{microtype}
#+LATEX_HEADER: \usepackage[hidelinks]{hyperref}
#+LATEX_HEADER: \usepackage{parskip}
```

## 6. Gotchas Específicos de Org Mode

- **Vazamento silencioso de Markdown:** Escapar `**negrito**`, `# título`, ` ``` ` ou `[texto](url)` dentro de um arquivo ou bloco `.org` corrompe a renderização e a exportação no Emacs.
- **Subscrito acidental em identificadores (`^:t`):** Omitir `^:{}` em `#+OPTIONS:` faz qualquer `nome_com_underscore` fora de `~código~` virar subscrito na exportação para PDF/HTML.
- **Asterisco ou `#+` sem escape dentro de blocos:** Deixar uma linha iniciada por `*` ou `#+` dentro de `#+begin_example` ou `#+begin_src` sem vírgula de escape (`,*`, `,#+`) quebra o _folding_ e o parser da árvore no Emacs.
- **Timestamp ativo onde deveria ser inativo:** Usar `<...>` em notas de log ou datas de criação entope a `org-agenda` do usuário com entradas fantasmas; reserve `<...>` apenas para eventos/prazos agendáveis.
- **Drawer `:PROPERTIES:` deslocado:** Colocar qualquer linha de texto comum entre o heading e `:PROPERTIES:` faz o Emacs tratar o drawer como texto literal em vez de metadado da árvore.
- **Quebrar o contrato do template ou super-configurar Babel:** Inventar seções extras num esqueleto recebido ou entupir blocos de código simples com _header arguments_ que o usuário não pediu.
