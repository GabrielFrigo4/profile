---
name: artifact-workbench
description: ATIVE SEMPRE que houver anexo compactado (.zip, .tar.*, .ar/.deb), Collection Metadata, prévia truncada/binária ou arquivo/lote/trecho estruturado (PDF, EPUB, HTML, DOCX, PPTX, Org, LaTeX, Markdown) — mesmo só para debug, análise ou planejamento — atuando sozinha ou em pipe como bancada silenciosa de I/O, build determinístico e auditoria.
---

# Artifact Workbench

Bancada silenciosa e agnóstica a formato para inspecionar, diagnosticar, editar, converter, compilar e auditar artefatos no disco local e trechos textuais nos 3 Regimes de Capacidade.

## Invariantes Operacionais

1. **Passo 0 Dual-Mode (3 Regimes) + continuidade pós-expansão:** siga a Camada 0 sem encerrar em texto após expandir:
    - _Regime 1:_ declare ausência de runtime local, dispense `archive-core.md`, carregue `references/document-audit.md` (e módulos de parceiras em _pipe_) em PDF/HTML e aplique ceticismo de extrator PDF/OCR.
    - _Regime 2:_ sonde `.` e `/mnt/data` (16 _magic bytes_) com `chr(96) * 3`, `find_spec` e `stdout` curto.
    - _Regime 3:_ use caminhos de upload, rode `unzip -DD`/`touch` ao extrair e leia anexos `> 45 MiB` via Python (por bloco) ou multimodal.
2. **Despacho em 2 níveis + _pipe_ em livros empacotados:** resolva `.zip`/`.tar.gz` corriqueiros pelo núcleo; carregue `references/` antes da 1ª ação em áudio, codecs, TAR complexo, symlinks, Org, LaTeX/PDF, `Makefile`, CI ou engenharia reversa. Em edição substantiva ou auditoria editorial de livro em `.zip`, atue em _pipe_ sob `material-studio` (e `code-craft` com código/pseudocódigo).
3. **Batching adaptativo e `probe-first`:** no Regime 2, mantenha 2 fases; no Regime 3, execute por marcos (`Diagnóstico → Build + Render PNG → Correção Única`, máx. 3 compilações). Em LaTeX, leia `Makefile` e `.sty`/preâmbulo, valide pacotes (incluindo `kpsewhich tikz.sty`) e fontes (`fc-list`) em 1 passo, e execute `make all && make check` quando houver `Makefile`.
4. **Motor LaTeX padrão e auditoria real:** use **`lualatex`** por padrão (`pdflatex` só sob pedido ou ausência). Audite o exportado final (PNG obrigatório no Regime 3 após cada polimento visual; fronteira humana declarada nos Regimes 1 e 2).

## When to Use

- Pacotes compactados (`.zip`, `.tar.*`, `.ar`/`.deb`), lotes de áudio, bundles textuais ou anexos com `Collection Metadata`/prévia truncada — inclusive só para análise ou planejamento.
- Edição pontual, templates, conversão, engenharia reversa, build determinístico (`lualatex`, Chromium/WeasyPrint, Pandoc, `Makefile`) ou auditoria documental.
- Em _pipe_: bancada de I/O silencioso, ancoragem factual, build e auditoria sob outra skill líder (`material-studio`, `code-craft`).

## Core Principles

1. **Patch Cirúrgico de `.zip` / `.tar.gz`:** copie entradas intocadas preservando `ZipInfo`/bytes originais (`zin.infolist()`), grave editados com UTF-8 (`0x800`) e valide `testzip()` + SHA-256 (`references/archive-core.md`).
2. **Despacho de Módulos (`references/` — obrigatório sob demanda):**

| Necessidade especializada                                                         | Módulo                              |
| :-------------------------------------------------------------------------------- | :---------------------------------- |
| `.tar.*` (`.xz`/`.bz2`/`.lzma`/`.br`), `.ar`/`.deb`, symlinks e bundles textuais  | `references/archive-core.md`        |
| Streaming `.zst`/`.tar.zst` ou `.lz4`/`.tar.lz4` (Python → CLI → `ctypes`)        | `references/archive-codecs.md`      |
| Áudio solto ou lote compactado (`.mp3`, `.opus`, `.wav`, `.m4a`, `.amr`, `.zip`)  | `references/audio-workflow.md`      |
| Auditoria avançada de TAR, symlinks, hardlinks ou permissões                      | `references/package-audit.md`       |
| Auditoria de `.log` LaTeX, `Makefile` POSIX, PDF/PNG (VM), Beamer, Chromium e OCR | `references/document-audit.md`      |
| Criar, editar, preencher templates ou exportar Org Mode (`.org`)                  | `references/org-workflow.md`        |
| Engenharia reversa / reconstrução de PDF/DOCX/pacote para fonte editável          | `references/reverse-engineering.md` |
| Gerar `Makefile` POSIX moderno (`.POSIX:`, `help`, `lualatex`, `check`, `clean`)  | `references/posix-build.md`         |
| Estruturar CI LaTeX (`latex-pdf.yml`), ganchos e higiene de repositório           | `references/template-repo.md`       |

## Steps

1. **Passo 0, _Pipe_ e Despacho:** detecte o regime (1, 2 ou 3), acione a skill líder editorial (`material-studio`) quando aplicável e carregue os módulos de `references/` no mesmo turno.
2. **Execução Consolidada (`probe-first`):** diagnostique (`Makefile`, `kpsewhich`, `fc-list`) antes de editar; compile em workspace isolado e rode auditoria programática (+ PNG no Regime 3).
3. **Entrega Limpa (3 Regimes):** nos Regimes 2/3, edite e valide na sandbox (zero scripts de patch locais em projetos) e entregue `.zip` atualizado pareado ao bloco único de overlay, testes e logs; no Regime 1, entregue inline declarando ausência de runtime (`references/archive-core.md`).

## Gotchas

- **Rodar `lualatex` avulso ignorando `Makefile`:** valide pacotes via `kpsewhich`/`fc-list` e execute `make all && make check` quando houver `Makefile`.
- **Confiar em `pypdf`/`pdftotext` em PDF LuaLaTeX (`fontspec`):** use `build/*.toc`/`build/*.aux` para mapa de páginas e pixels do PNG para páginas-toco (`document-audit.md`).
- **Recriar `.zip` zerando `ZipInfo` ou vazar temporários:** preserve entradas intocadas (`archive-core.md`) e limpe `.aux`/`.log`/`__pycache__`.
