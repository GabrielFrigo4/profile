---
name: artifact-workbench
description: ATIVE SEMPRE que houver anexo compactado (.zip, .tar.*, .ar/.deb), Collection Metadata, prévia truncada/binária ou arquivo/lote/trecho estruturado (PDF, EPUB, HTML, DOCX, PPTX, Org, LaTeX, Markdown) — mesmo só para debug, análise ou planejamento — atuando sozinha ou em pipe como bancada silenciosa de I/O, build determinístico e auditoria.
---

# Artifact Workbench

Bancada silenciosa e agnóstica a formato para inspecionar, diagnosticar, editar, converter, compilar e auditar artefatos no disco local e trechos textuais nos 3 Regimes de Capacidade.

## Invariantes Operacionais

1. **Passo 0 Dual-Mode (3 Regimes) + continuidade pós-expansão:** siga a detecção da Camada 0 sem encerrar em texto após expandir a skill:
    - _Regime 1 (sem execução):_ declare ausência de runtime local, dispense `archive-core.md`, **mantenha** módulos de parceiras em _pipe_ e aplique auditoria inline com ceticismo de extrator PDF/OCR (`document-audit.md`).
    - _Regime 2 (Sandbox Python restrito):_ encadeie sondagem de `.` e `/mnt/data` (16 _magic bytes_) com `chr(96) * 3`, `find_spec` e `stdout` curto.
    - _Regime 3 (Work / VM completa):_ use caminhos anunciados de upload, rode `unzip -DD`/`touch` ao extrair compactados e leia anexos `> 45 MiB` via Python (fatiando por capítulo/bloco) ou multimodal quando não sincronizados no disco.
2. **Despacho em 2 níveis + _pipe_ obrigatório em livros empacotados:** resolva `.zip`/`.tar.gz` corriqueiros pelo núcleo; carregue `references/` antes da 1ª ação em codecs, TAR complexo, symlinks, Org, LaTeX/PDF, `Makefile`, templates CI ou engenharia reversa. Diante de edição substantiva, auditoria editorial ou reestruturação de livro/compêndio recebido em `.zip`, atue em _pipe_ sob liderança editorial de `material-studio` (e `code-craft` quando houver código/pseudocódigo).
3. **Batching adaptativo e `probe-first` prescritivo:** no Regime 2, mantenha 2 fases; no Regime 3, execute por marcos consolidados (`Diagnóstico → Build + Render PNG → Correção Única`, máx. 3 compilações por marco). Antes de compilar LaTeX, leia `Makefile` e arquivos de estilo (`.sty`/preâmbulo), valide todos os `\usepackage`/`\setmainfont` via `kpsewhich` e `fc-list` em 1 passo, e execute sempre o alvo do `Makefile` (`make all && make check`) quando existir.
4. **Motor LaTeX padrão e auditoria real:** adote **`lualatex`** como padrão de LaTeX (`pdflatex` só sob pedido explícito ou ausência de `lualatex`). Audite o exportado final (com inspeção visual PNG obrigatória no Regime 3 e fronteira humana declarada nos Regimes 1 e 2).

## When to Use

- Pacotes compactados (`.zip`, `.tar.*`, `.ar`/`.deb`), bundles textuais ou anexos com `Collection Metadata`/prévia truncada — inclusive só para análise ou planejamento.
- Edição pontual, templates, conversão, engenharia reversa, build determinístico (`lualatex`, Chromium/WeasyPrint, Pandoc, `Makefile`) ou auditoria documental.
- Em _pipe_: bancada de I/O silencioso, ancoragem factual, build e auditoria sob outra skill líder (`material-studio`, `code-craft`).

## Core Principles

1. **Patch Cirúrgico de `.zip` / `.tar.gz` no Núcleo:** ao editar arquivos dentro de um `.zip` existente, itere sobre `zin.infolist()` copiando `ZipInfo` e bytes originais para diretórios e arquivos intocados (`LF`/`CRLF`, `external_attr`, timestamps), grave apenas os editados com flag UTF-8 (`flag_bits |= 0x800`) preservando `external_attr`, e valide _path traversal_, `testzip()`, 0 arquivos vazios novos e asserção automática de SHA-256 dos intocados.
2. **Despacho de Módulos (`references/` — obrigatório sob demanda):**

| Necessidade especializada                                                         | Módulo                              |
| :-------------------------------------------------------------------------------- | :---------------------------------- |
| `.tar.*` (`.xz`/`.bz2`/`.lzma`/`.br`), `.ar`/`.deb`, symlinks e bundles textuais  | `references/archive-core.md`        |
| Streaming `.zst`/`.tar.zst` ou `.lz4`/`.tar.lz4` (Python → CLI → `ctypes`)        | `references/archive-codecs.md`      |
| Auditoria avançada de TAR, symlinks, hardlinks ou permissões                      | `references/package-audit.md`       |
| Auditoria de `.log` LaTeX, `Makefile` POSIX, PDF/PNG (VM), Beamer, Chromium e OCR | `references/document-audit.md`      |
| Criar, editar, preencher templates ou exportar Org Mode (`.org`)                  | `references/org-workflow.md`        |
| Engenharia reversa / reconstrução de PDF/DOCX/pacote para fonte editável          | `references/reverse-engineering.md` |
| Gerar `Makefile` POSIX moderno (`.POSIX:`, `help`, `lualatex`, `check`, `clean`)  | `references/posix-build.md`         |
| Estruturar CI LaTeX (`latex-pdf.yml`), ganchos e higiene de repositório           | `references/template-repo.md`       |

## Steps

1. **Passo 0, _Pipe_ e Despacho:** detecte o regime (1, 2 ou 3), acione a skill líder quando houver edição editorial (`material-studio`) e carregue os módulos aplicáveis de `references/` no mesmo turno.
2. **Execução Consolidada (`probe-first`):** diagnostique por completo (incluindo `Makefile`, `kpsewhich` e `fc-list` em LaTeX) antes de editar; compile em workspace isolado e rode auditoria programática (+ PNG no Regime 3).
3. **Entrega Limpa:** empacote preservando `ZipInfo`/SHA-256 dos intocados e entregue com relato curto em estilo _diff_ declarando o escopo validado no regime ativo.

## Gotchas

- **Rodar `lualatex` avulso na raiz ignorando `Makefile`:** sempre valide pacotes via `kpsewhich`/`fc-list` e execute `make all && make check` quando houver `Makefile`.
- **Confiar em `pypdf`/`pdftotext` para buscar texto em PDF LuaLaTeX (`fontspec`):** use `build/*.toc`/`build/*.aux` para mapa de páginas e ocupação visual de pixels no PNG para páginas-toco (`document-audit.md`).
- **Recriar `.zip` do disco zerando `ZipInfo` ou vazar temporários:** copie entradas intocadas de `zin.infolist()`, use `0x800`, valide SHA-256 e limpe `.aux`/`.log`/`__pycache__`.
