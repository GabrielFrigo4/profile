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
    - _Regime 3 (Work / VM completa):_ use caminhos anunciados de upload, rode `unzip -DD`/`touch` ao extrair compactados e leia anexos `> 45 MiB` não sincronizados via multimodal puro.
2. **Despacho em 2 níveis:** resolva `.zip`/`.tar.gz` corriqueiros pelo núcleo; carregue `references/` antes da 1ª ação em codecs, TAR complexo, symlinks, Org, LaTeX/PDF, `Makefile`, templates CI ou engenharia reversa.
3. **Batching adaptativo:** no Regime 2, mantenha 2 fases (diagnóstico + edição/empacotamento/auditoria, +1 contingência); no Regime 3, execute por marcos consolidados (`Diagnóstico → Build + Render PNG → Correção Única`, máx. 3 compilações).
4. **Motor LaTeX padrão e auditoria real:** adote **`lualatex`** como padrão de LaTeX (PDF 2.0, `fontspec`, `\directlua{}`), usando `pdflatex` só sob pedido explícito ou ausência de `lualatex`. Audite o exportado final (com inspeção visual PNG obrigatória no Regime 3 e fronteira humana declarada nos Regimes 1 e 2).

## When to Use

- Pacotes compactados (`.zip`, `.tar.*`, `.ar`/`.deb`), bundles textuais ou anexos com `Collection Metadata`/prévia truncada — inclusive só para análise ou planejamento.
- Edição pontual, templates, conversão, engenharia reversa, build determinístico (`lualatex`, Chromium/WeasyPrint, Pandoc, `Makefile`) ou auditoria documental.
- Em _pipe_: bancada de I/O silencioso, ancoragem factual, build e auditoria sob outra skill líder.

## Core Principles

1. **Fluxo Comum no Núcleo (`.zip` / `.tar.gz` padrão):** Preserve arquivos intocados byte a byte (`LF`/`CRLF`, `external_attr`), grave `.zip` via `zipfile` (flag UTF-8 `0x800`) e valide _path traversal_, `testzip()`, 0 arquivos vazios novos e SHA-256 dos intocados.
2. **Despacho de Módulos (`references/` — obrigatório sob demanda):**

| Necessidade especializada                                                        | Módulo                              |
| :------------------------------------------------------------------------------- | :---------------------------------- |
| `.tar.*` (`.xz`/`.bz2`/`.lzma`/`.br`), `.ar`/`.deb`, symlinks e bundles textuais | `references/archive-core.md`        |
| Streaming `.zst`/`.tar.zst` ou `.lz4`/`.tar.lz4` (Python → CLI → `ctypes`)       | `references/archive-codecs.md`      |
| Auditoria avançada de TAR, symlinks, hardlinks ou permissões                     | `references/package-audit.md`       |
| Auditoria de `.log` LaTeX, `Makefile` POSIX, PDF/PNG (VM), Chromium e OCR        | `references/document-audit.md`      |
| Criar, editar, preencher templates ou exportar Org Mode (`.org`)                 | `references/org-workflow.md`        |
| Engenharia reversa / reconstrução de PDF/DOCX/pacote para fonte editável         | `references/reverse-engineering.md` |
| Gerar `Makefile` POSIX moderno (`.POSIX:`, `help`, `lualatex`, `check`, `clean`) | `references/posix-build.md`         |
| Estruturar CI LaTeX (`latex-pdf.yml`), ganchos e higiene de repositório          | `references/template-repo.md`       |

3. **Build `probe-first` e Canal:** Sonde motores e pacotes reais antes de redigir fontes (`lualatex` + `fontspec`/`tikz`/`tcolorbox`, Chromium vs. WeasyPrint). Compile em workspace isolado, gerando `Makefile` sem extensão apenas com build real. Reempacote `.tar` rejeitado em `.tar.gz`, remova o `.tar` e informe.

## Steps

1. **Passo 0 e Despacho:** Detecte o regime (1, 2 ou 3) e carregue os módulos aplicáveis de `references/` no mesmo turno.
2. **Execução Consolidada:** Diagnostique por completo antes de editar; compile em workspace isolado e rode auditoria programática (+ PNG no Regime 3).
3. **Entrega Limpa:** Entregue o artefato com relato curto em estilo _diff_ declarando o escopo validado no regime ativo.

## Gotchas

- **Encerrar em texto após expandir ou fragmentar chamadas:** Encadeie módulos/inspeção no mesmo turno e consolide por fase/marco.
- **Usar `pdflatex` por inércia ou esquecer `unzip -DD` na VM:** Padronize `lualatex` e atualize timestamps ao extrair na VM.
- **Sondar anexo `> 45 MiB` no disco da VM ou delegar erro visual óbvio:** Leia via multimodal e audite PNGs no Regime 3.
- **Info-ZIP (`zip`) em acentos ou temporários vazados:** Use `zipfile` (`0x800`), `bsdtar -a` ou `7z -mcu=on` e limpe `.aux`/`.log`/`__pycache__`.
