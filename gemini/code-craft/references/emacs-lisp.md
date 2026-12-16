# Módulo — Emacs Lisp (Elisp) Idiomático e Moderno

Especialização modular da `code-craft` para escrever, refatorar e revisar código em **Emacs Lisp** — tanto em configurações pessoais (`init.el`) quanto em pacotes e bibliotecas reutilizáveis (`.el`). Assume os princípios universais do `SKILL.md` já ativos (Clean Code integral, zero abreviações crípticas, zero comentários redundantes e docstrings idiomáticas de contrato) e foca nas convenções nativas do ecossistema Emacs moderno.

## 1. Escopo Léxico Obrigatório (`lexical-binding: t`)

Todo arquivo `.el` deve iniciar com a diretiva de variável local de arquivo `lexical-binding: t` na primeira linha (`;;; <arquivo>.el --- <resumo> -*- lexical-binding: t; -*-`). Sem essa diretiva, o Emacs recorre ao escopo dinâmico legado, que introduz bugs sutis em closures, timers e hooks e impede otimizações do byte-compiler e da compilação nativa (`native-comp`).

Essa linha de cabeçalho — assim como `;;;###autoload` e `;;; <arquivo>.el ends here` em pacotes — é uma **diretiva semântica executável/estrutural** interpretada pelo Emacs e pelo empacotador, nunca um comentário redundante. Em snippets isolados voltados para colar em `init.el`, presuma ou lembre explicitamente de manter `lexical-binding: t` no topo do arquivo.

## 2. Espectro `Configuração Pessoal (init.el) ↔ Pacote Reutilizável`

Adapte a cerimônia estrutural ao destino real do código:

- **Configuração pessoal (`init.el`):** enxuta e com carregamento preguiçoso. Use `setopt` no Emacs moderno (ou `customize-set-variable` em versões sem `setopt`) para ajustar opções `defcustom`, garantindo que setters customizados sejam executados ao contrário de `setq`, aproveite `use-package` nativo quando alinhado ao estilo da configuração do usuário e evite `require` ansioso no startup que atrasa a abertura do Emacs.
- **Pacote ou biblioteca reutilizável (`.el`):** siga a estrutura canônica (`defgroup`, `defcustom` com `:type` rigoroso, `;;;###autoload` apenas nos pontos de entrada interativos, `declare-function` para funções carregadas sob demanda sem inflar `require`, `(provide '<pacote>)` e rodapé `;;; <pacote>.el ends here` quando entregar o arquivo completo).

## 3. Namespaces, Nomes e Clean Code em Elisp

Como o Emacs Lisp compartilha um único espaço global de símbolos (obarray), disciplina de nomenclatura é parte central da arquitetura:

- **Prefixos de namespace:** todo símbolo global de um pacote ou módulo deve carregar o prefixo `<pacote>-<nome>` para a API pública e `<pacote>--<nome>` (duplo hífen) para funções e variáveis internas.
- **Nomes explícitos sem abreviações crípticas:** prefira `target-directory`, `trimmed-title`, `buffer-name` e `line-count` em vez de `dir`, `str`, `buf`, `fn` ou `pt`. Respeite apenas sufixos idiomáticos universais do Lisp (`-p` para predicados, `-hook` para hooks normais, `-functions` para hooks anormais que recebem argumentos, `-mode` para modos).
- **Estado isolado por buffer:** prefira `defvar-local` e `setq-local` para dados específicos de buffer em vez de mutar variáveis globais.

## 4. Docstrings Idiomáticas e Regras do `checkdoc`

Em Emacs Lisp, docstrings não são texto acessório: elas alimentam diretamente `C-h f` (`describe-function`), `C-h v` (`describe-variable`), `apropos` e a auditoria nativa do `checkdoc`. Toda função pública, comando interativo, macro, `defcustom` e `defvar` significativo deve trazer docstring obedecendo às convenções oficiais:

- **Primeira linha autocontida (≤ 80 colunas):** frase completa, em modo imperativo e terminada por ponto final — é o resumo exibido em listas de comandos e `apropos`.
- **Parâmetros em MAIÚSCULAS:** cite exatamente o nome de cada argumento da assinatura em letras maiúsculas (`NOTE-TITLE`, `DIRECTORY`, `BUFFER`), para que o buffer `*Help*` os destaque automaticamente.
- **Referências cruzadas vivas:** envolva nomes de símbolos Lisp com aspas curvas do Emacs (`` `project-notes-directory' ``, `` `user-error' ``) para virar link clicável no `*Help*`, e cite atalhos de tecla dinamicamente via `\\[nome-do-comando]` em vez de hardcodar teclas fixas.
- **Contrato, não narração:** escreva na terceira pessoa ou imperativo (nunca _"I return..."_), descrevendo comportamento, argumentos, valor de retorno e efeitos colaterais sem repetir o código linha a linha.

## 5. Idiomas Modernos de Elisp

- **Bibliotecas modernas da distribuição padrão:** use `cl-lib` (`cl-defun`, `cl-loop`, `cl-defstruct`), `subr-x` (`string-trim`, `string-empty-p`, `when-let*`, `if-let*`), `seq` e `pcase`/`pcase-let` — nunca o pacote legado obsoleto `cl`.
- **Preservação de estado de edição:** envolva movimentação de cursor, narrowing e troca de buffer em `save-excursion`, `save-restriction`, `with-current-buffer` e `with-temp-buffer` para nunca vazar cursor, região ou buffer ativo.
- **Keymaps e hooks limpos:** prefira `keymap-set` / `keymap-global-set` em vez de combinações verbosas com `define-key` + `kbd` quando o alvo for Emacs moderno; registre sempre funções nomeadas em `add-hook` (nunca `lambda` anônima) para permitir `remove-hook` limpo e rastreamento claro no `*Help*`.
- **Erros de usuário vs. bugs internos:** use `user-error` para entradas inválidas ou pré-condições de uso (sem acionar stack trace quando `debug-on-error` está ligado) e `error` apenas para falhas reais de invariante.

Exemplo completo de módulo `.el` aderente a `lexical-binding: t`, Clean Code integral, prefixo de namespace e regras do `checkdoc`:

```elisp
;;; project-notes.el --- Quick project note helpers -*- lexical-binding: t; -*-

(require 'subr-x)

(defgroup project-notes nil
  "Manage plain-text project notes inside a chosen directory."
  :group 'files
  :prefix "project-notes-")

(defcustom project-notes-directory (expand-file-name "~/notes")
  "Directory where project note files are stored."
  :type 'directory
  :group 'project-notes)

(defun project-notes--slugify-title (note-title)
  "Convert NOTE-TITLE into a filesystem-safe lowercase slug.
Signals a `user-error' if NOTE-TITLE has no alphanumeric characters."
  (let* ((normalized-title (downcase (string-trim note-title)))
         (raw-slug (replace-regexp-in-string "[^[:alnum:]_-]+" "-" normalized-title))
         (clean-slug (string-trim raw-slug "[_-]+" "[_-]+")))
    (when (string-empty-p clean-slug)
      (user-error "Note title must contain alphanumeric characters"))
    clean-slug))

;;;###autoload
(defun project-notes-open (note-title)
  "Open or create the project note named NOTE-TITLE.
Uses `project-notes-directory' as the target folder and ensures the
directory exists before visiting the file."
  (interactive "sNote title: ")
  (let* ((target-directory (file-name-as-directory project-notes-directory))
         (file-name (concat (project-notes--slugify-title note-title) ".org")))
    (unless (file-directory-p target-directory)
      (make-directory target-directory t))
    (find-file (expand-file-name file-name target-directory))))

(provide 'project-notes)
;;; project-notes.el ends here
```

## 6. Validação no Ambiente Alvo e Gotchas

Quando o sandbox não tiver `emacs` instalado, declare claramente que apenas a checagem estática foi executada aqui e recomende validação no Emacs real do usuário com:

- **Byte-compilation limpa (zero warnings):** `emacs -Q --batch --eval '(setq byte-compile-error-on-warn t)' -f batch-byte-compile <arquivo>.el`
- **Auditoria de docstrings e estilo:** `M-x checkdoc` (e `package-lint` para pacotes distribuíveis)
- **Testes automatizados (quando houver suíte ERT):** `emacs -Q --batch -l ert -l <testes>.el -f ert-run-tests-batch-and-exit`

### Gotchas Específicos de Emacs Lisp

- **Omitir `-*- lexical-binding: t; -*-`:** Deixa o arquivo preso ao escopo dinâmico legado, quebrando closures e gerando warnings no byte-compiler.
- **Usar `setq` em opções `defcustom` com setter customizado:** Ignora a lógica `:set` do pacote e deixa o estado interno dessincronizado; use `setopt` no Emacs moderno (ou `customize-set-variable` quando ausente).
- **Registrar `lambda` anônima em hooks:** Torna quase impossível remover a função com `remove-hook` e polui `C-h v <hook>` com closures ilegíveis.
- **Vazar estado de buffer ou cursor:** Mover o ponto ou chamar `set-buffer` sem `save-excursion` / `with-current-buffer` corrompe o estado do editor do usuário.
- **Usar `(require 'cl)` em vez de `(require 'cl-lib)`:** O pacote `cl` é obsoleto e polui o namespace global com nomes sem prefixo `cl-`.
- **Violar regras do `checkdoc` nas docstrings:** Escrever primeira linha com mais de 80 caracteres, sem ponto final, sem colocar argumentos em MAIÚSCULAS ou usando primeira pessoa gera alertas imediatos de auditoria.
