---
name: artifact-workbench
description: ATIVE SEMPRE que houver anexo compactado (.zip, .tar.*, .ar/.deb), Collection Metadata, prévia truncada/binária ou arquivo/lote/trecho estruturado (PDF, EPUB, HTML, DOCX, PPTX, Org, LaTeX, Markdown) — mesmo só para debug, análise ou planejamento — atuando sozinha ou em pipe como bancada silenciosa de I/O, build determinístico e auditoria.
---

# Artifact Workbench

Bancada silenciosa e agnóstica a formato para inspecionar, diagnosticar, editar, preencher templates, converter, reconstruir, compilar e auditar artefatos no disco local e trechos textuais sob demanda.

## Invariantes Operacionais

1. **Passo 0 (runtime Python) + continuidade pós-expansão:** confirme se há Python disponível/expansível na sessão. Se houver, nunca encerre em texto após expandir a skill — encadeie no mesmo turno a sondagem de `.` e `/mnt/data` (16 _magic bytes_) seguindo a higiene da Camada 0 (`chr(96) * 3`, `find_spec`/`try...except`, `stdout` curto). Se realmente não houver Python, declare a ausência de runtime local sem negar o arquivo, dispense `archive-core.md`, **mantenha** os módulos das skills parceiras no _pipe_ e ofereça duas rotas: sessão com Python ativo ou recorte textual concatenado / arquivos-alvo.
2. **Despacho em 2 níveis (Fluxo Comum no Núcleo ↔ Especialidade):** execute `.zip`/`.tar.gz` corriqueiros pelo mini-checklist do núcleo; carregue `references/` antes da 1ª ação em codecs, TAR complexo, symlinks, Org, LaTeX/PDF, `Makefile` ou engenharia reversa (inclusive após turnos de espera).
3. **Batching em 2 fases + checkpoint limpo:** Chamada 1 = inventário, regras do repo e varredura estática/sintática completa num único script; Chamada 2 = edição pontual, revalidação, empacotamento e auditoria final (+1 chamada só se a Chamada 1 revelar causa inesperada; pause em checkpoint limpo em lotes grandes).
4. **Auditoria real do exportado:** valide o artefato gravado para entrega e separe validação programática de conferência visual ou de runtime externo.

## When to Use

- Pacotes compactados (`.zip`, família `.tar.*`, `.ar`/`.deb`), bundles textuais ou anexos com `Collection Metadata`/prévia truncada/bytes brutos — inclusive só para debug, análise ou planejamento.
- Edição pontual, templates, conversão, engenharia reversa (PDF/DOCX → fonte editável), build determinístico ou trechos estruturados (Org, LaTeX, Markdown, HTML, JSON, YAML, código).
- Em _pipe_: estágio cooperativo de I/O silencioso, ancoragem factual, build e auditoria sob outra skill líder.

## Core Principles

1. **Fluxo Comum no Núcleo (`.zip` / `.tar.gz` sem symlinks complexos):** Sem abrir `references/`, garanta: (a) leitura direta do disco preservando arquivos fora do escopo byte a byte (ordem, `LF`/`CRLF`, modos Unix `external_attr`), (b) escrita `.zip` via `zipfile` (flag UTF-8 `0x800`), (c) auditoria final de _path traversal_, `testzip()`, 0 arquivos vazios novos e SHA-256 exato dos intocados.
2. **Despacho de Módulos Especializados (`references/` — obrigatório sob demanda):**

| Necessidade especializada da tarefa                                                                                        | Módulo a carregar                   |
| :------------------------------------------------------------------------------------------------------------------------- | :---------------------------------- |
| Família `.tar.*` (`.xz`/`.bz2`/`.lzma`/`.br`), `.ar`/`.deb`, symlinks complexos, _probe-first_ avançado e bundles textuais | `references/archive-core.md`        |
| Streaming de `.zst`/`.tar.zst` ou `.lz4`/`.tar.lz4` (cascata Python → CLI → `ctypes`)                                      | `references/archive-codecs.md`      |
| Auditoria avançada de pacotes TAR, symlinks, hardlinks ou permissões complexas                                             | `references/package-audit.md`       |
| Auditoria de logs LaTeX (`.log`), `Makefile` POSIX, PDF (páginas órfãs/`??`) e varredura recursiva                         | `references/document-audit.md`      |
| Criar, editar, preencher templates ou exportar em Org Mode (`.org` ou trecho Org)                                          | `references/org-workflow.md`        |
| Engenharia reversa / reconstrução de PDF/DOCX/pacote fechado para fonte editável                                           | `references/reverse-engineering.md` |
| Gerar `Makefile` POSIX moderno e portável (`.POSIX:`) para pacote compilável                                               | `references/posix-build.md`         |

3. **Build Determinístico, Fallback MIME e Canal:** Sonde o ambiente (_probe-first_) sem listas negativas permanentes. Compile em workspace isolado com motores determinísticos (`pdflatex`/`lualatex`, `WeasyPrint`, Org, EPUB/DOCX/PPTX nativos), incluindo `Makefile` sem extensão só com build real. Se `.tar` sem compressão for rejeitado, reempacote em `.tar.gz`, remova o `.tar` e informe. Use o arquivo como portador e o chat em estilo _diff_ (salvo pedido explícito de trecho curto), sem sobrepor forma, meio ou tom da líder em _pipe_.

## Steps

1. **Passo 0 e Despacho:** Confirme disponibilidade de Python (aplicando contingência se ausente) e carregue `references/` apenas se o escopo exigir especialidade.
2. **Fase 1 (Diagnóstico) → Fase 2 (Execução e Auditoria):** Rode Chamada 1 consolidada (disco + regras + varredura) e Chamada 2 consolidada (edição + revalidação + empacotamento + auditoria do exportado).
3. **Entrega Limpa:** Entregue o artefato com relato conciso em estilo _diff_ separando validação programática de conferência visual/de runtime.

## Gotchas

- **Encerrar em texto após `expand_skills` ou fragmentar em 5+ chamadas Python:** Engate a Chamada 1 no mesmo turno e consolide inspeções antes de editar.
- **Curto-circuito em _pipe_ sem Python:** Falta de Python dispensa `archive-core.md`, mas nunca dispensa os módulos das skills parceiras ativas no turno.
- **Info-ZIP (`zip`) em nomes acentuados ou artefatos temporários:** Use `zipfile`, `bsdtar -a` ou `7z -mcu=on` para flag UTF-8 `0x800`, e remova `.aux`/`.log`/`__pycache__` e `.tar` rejeitados.
