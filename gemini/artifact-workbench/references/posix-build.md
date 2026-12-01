# Guia de Build Portável — Makefile POSIX Moderno

Cartucho de referência da `artifact-workbench` para projetar e gerar arquivos `Makefile` limpos, portáveis e determinísticos em pacotes mantíveis ou coleções compiláveis. Assume os princípios universais do `SKILL.md` já ativos e foca exclusivamente em portabilidade POSIX moderna, Clean Code nas variáveis/receitas, higiene de diretórios e estrutura modular.

No pacote final entregue ao usuário, o arquivo gerado deve se chamar sempre **`Makefile`** (exatamente assim, sem nenhuma extensão).

## 1. Por que POSIX `make` Moderno e Portável

Muitos `Makefile` escritos no Linux usam extensões proprietárias do GNU `make` que quebram imediatamente no FreeBSD `bmake`, no NetBSD `make`, no macOS ou no BusyBox `make`. Para garantir reprodutibilidade em qualquer sistema Unix sob o padrão POSIX mais moderno (sem engessar ano específico), toda receita deve respeitar estes invariantes — salvo quando o usuário pedir explicitamente uma extensão específica de plataforma:

- **Obrigatório:** iniciar o arquivo com a diretiva `.POSIX:` na primeira linha, usar atribuição simples (`=`) para compatibilidade universal (inclusive com implementações minimalistas como BusyBox `make`), iterar lotes via `for` em `/bin/sh` portável (compatível com `dash`, `sh` do FreeBSD e `sh` do NetBSD) e dobrar o cifrão (`$$variable`) em variáveis de shell dentro das receitas.
- **Proibido (extensões fora do padrão POSIX):** `$(shell ...)`, condicionais (`ifeq`, `ifneq`, `ifdef`, `ifndef`), blocos `define`, atribuição `:=` (o equivalente padronizado no POSIX moderno é `::=`) e _pattern rules_ com `%`.
- **Cautela com operadores do POSIX moderno (`+=`, `?=`, `::=`, `!=`):** embora padronizados nas revisões recentes do POSIX, podem falhar em implementações legadas ou minimalistas como BusyBox `make`; evite-os em receitas de portabilidade máxima quando `=` resolver limpo.
- **Portabilidade de shell:** prefira `printf` em vez de `echo -e` (cujo comportamento varia entre shells) e abra receitas multi-linha com `set -e` para abortar imediatamente ao primeiro erro.

## 2. Anatomia do `Makefile` por Seções

Abaixo estão os quatro blocos que compõem um `Makefile` limpo para compilação de documentos LaTeX (com suporte opcional a base visual compartilhada). Monte o arquivo final combinando estas seções na ordem apresentada e ajustando apenas as variáveis do primeiro bloco ao projeto real.

### Cabeçalho e Variáveis de Configuração

Define o padrão POSIX, o motor de compilação (`pdflatex` ou `lualatex`), flags não interativas para evitar travamentos em caso de erro, o diretório temporário que isola arquivos auxiliares (`BUILD_DIRECTORY`), o destino dos artefatos finais (`OUTPUT_DIRECTORY`), a lista de nomes-base sem extensão (`DOCUMENTS`) e, quando houver série homogênea, o diretório da base compartilhada (`SHARED_DIRECTORY`, deixado vazio em documentos independentes).

```makefile
.POSIX:

LATEX_ENGINE     = pdflatex
LATEX_FLAGS      = -interaction=nonstopmode -halt-on-error
BUILD_DIRECTORY  = build
OUTPUT_DIRECTORY = .
DOCUMENTS        = main
SHARED_DIRECTORY =
```

### Alvos de Entrada e Ajuda (`all` e `help`)

O primeiro alvo (`all`) define o comportamento padrão ao rodar apenas `make`. O alvo `help` documenta os comandos disponíveis usando `printf` POSIX, útil especialmente em coleções com múltiplos arquivos ou alvos extras.

```makefile
all: pdf

help:
	@printf 'Alvos disponiveis:\n'
	@printf '  make all       - Compila todos os documentos (padrao)\n'
	@printf '  make pdf       - Gera PDFs em "%s" com intermediarios em "%s"\n' "$(OUTPUT_DIRECTORY)" "$(BUILD_DIRECTORY)"
	@printf '  make clean     - Remove intermediarios de compilacao ("%s")\n' "$(BUILD_DIRECTORY)"
	@printf '  make distclean - Remove intermediarios e PDFs gerados\n'
```

### Receita de Compilação Isolada (`pdf`)

Cria os diretórios necessários, percorre cada item em `DOCUMENTS` e executa **duas passagens** do compilador para resolver referências cruzadas, sumários e paginação (`\ref`, `\pageref`, `lastpage`). Todos os intermediários (`.aux`, `.log`, `.out`) ficam confinados em `BUILD_DIRECTORY`, e apenas o PDF pronto é copiado para `OUTPUT_DIRECTORY`. Quando `SHARED_DIRECTORY` está preenchido, `TEXINPUTS` inclui a pasta compartilhada sem perder os caminhos padrão do sistema (o `:` final em `$${TEXINPUTS:-}` é essencial).

```makefile
pdf:
	@set -e; \
	mkdir -p "$(BUILD_DIRECTORY)" "$(OUTPUT_DIRECTORY)"; \
	for document in $(DOCUMENTS); do \
		printf '[build] %s.tex -> %s/%s.pdf\n' "$$document" "$(OUTPUT_DIRECTORY)" "$$document"; \
		if [ -n "$(SHARED_DIRECTORY)" ]; then \
			TEXINPUTS=".:$(SHARED_DIRECTORY):$${TEXINPUTS:-}" \
				$(LATEX_ENGINE) $(LATEX_FLAGS) -output-directory="$(BUILD_DIRECTORY)" "$$document.tex" >/dev/null; \
			TEXINPUTS=".:$(SHARED_DIRECTORY):$${TEXINPUTS:-}" \
				$(LATEX_ENGINE) $(LATEX_FLAGS) -output-directory="$(BUILD_DIRECTORY)" "$$document.tex" >/dev/null; \
		else \
			$(LATEX_ENGINE) $(LATEX_FLAGS) -output-directory="$(BUILD_DIRECTORY)" "$$document.tex" >/dev/null; \
			$(LATEX_ENGINE) $(LATEX_FLAGS) -output-directory="$(BUILD_DIRECTORY)" "$$document.tex" >/dev/null; \
		fi; \
		cp "$(BUILD_DIRECTORY)/$$document.pdf" "$(OUTPUT_DIRECTORY)/$$document.pdf"; \
	done
```

### Higiene e Limpeza (`clean` e `distclean`)

Separa dois níveis de limpeza: `clean` apaga somente a pasta de intermediários de compilação mantendo os PDFs prontos intactos, enquanto `distclean` remove também todos os artefatos gerados para devolver o diretório ao estado puro de código-fonte.

```makefile
clean:
	rm -rf "$(BUILD_DIRECTORY)"

distclean: clean
	@set -e; \
	for document in $(DOCUMENTS); do \
		rm -f "$(OUTPUT_DIRECTORY)/$$document.pdf"; \
	done
```

## 3. Adaptações para Outros Motores

O mesmo esqueleto POSIX se adapta facilmente quando o pacote não usa LaTeX:

- **HTML/CSS via WeasyPrint:** troque o motor para `weasyprint` e substitua a dupla passagem por uma chamada única `$(PDF_ENGINE) "$$document.html" "$(OUTPUT_DIRECTORY)/$$document.pdf"`, dispensando `BUILD_DIRECTORY` se não houver intermediários.
- **Pandoc (Org Mode `.org` ou Markdown → PDF/EPUB/HTML):** centralize flags comuns em uma variável `PANDOC_FLAGS`, passe o arquivo de estilo/template via opção explícita e mantenha `all`, `help`, `clean` e `distclean` simétricos.
- **Indentação obrigatória:** toda linha de comando dentro de uma receita exige **caractere TAB real** (nunca espaços), pois qualquer implementação de `make` rejeita receitas indentadas com espaços.

## 4. Gotchas Específicos

- **Colocar extensão no arquivo final:** O arquivo entregue no pacote compilável deve ser sempre `Makefile` puro, nunca `Makefile.txt` ou `Makefile.posix`.
- **Esquecer os dois pontos finais no `TEXINPUTS`:** Escrever `TEXINPUTS=".:$(SHARED_DIRECTORY)"` sem o `:` final (ou `:$${TEXINPUTS:-}`) sobrescreve os caminhos padrão do TeX e impede o compilador de encontrar pacotes instalados no sistema.
- **Misturar espaços com TAB nas receitas:** Produz `missing separator` imediato ao rodar `make`.
- **Pular a validação antes de empacotar:** Sempre valide o `Makefile` gerado seguindo `references/delivery-audit.md` e execute uma rodada real de `make && make clean` no workspace isolado antes de fechar o pacote final.
