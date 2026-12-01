---
name: artifact-workbench
description: ATIVE SEMPRE que houver anexo compactado (.zip, .tar.*, .ar/.deb), Collection Metadata, prévia truncada/binária ou arquivo/lote/trecho estruturado (PDF, EPUB, HTML, DOCX, PPTX, Org, LaTeX, Markdown) — mesmo só para debug, análise ou planejamento — atuando sozinha ou em pipe como bancada silenciosa de I/O, build determinístico e auditoria.
---

# Artifact Workbench

Bancada silenciosa e agnóstica a formato para inspecionar, diagnosticar, editar, preencher templates, converter, reconstruir, compilar e auditar artefatos digitais no disco local (unitários, compostos, compactados, estruturados ou em lote) e trechos textuais sob demanda.

## Invariantes Operacionais

1. **Disco real + _batching_ (regra bloqueante):** nunca negue leitura ou afirme truncamento sem listar `.` e `/mnt/data` (lendo só 16 _magic bytes_) em **1–2 chamadas Python consolidadas**, reservando o resto do turno para edição/auditoria (pause em checkpoint limpo em lotes grandes).
2. **Prevenção de saída integral e de _fence breakout_:** nunca imprima arquivos inteiros, dumps de pacotes ou logs longos no chat **nem no `stdout` do Python**. Nunca escreva três crases literais no código Python nem no `stdout` — monte cercas com `chr(96) * 3` e sanitize trechos impressos trocando crases por aspas simples.
3. **Módulo incondicional antes da 1ª ação + _probe-first_ não-stdlib:** carregue o(s) módulo(s) aplicável(is) em `references/` **antes** da primeira chamada Python (inclusive após turnos de espera; nunca em paralelo com a expansão inicial). Nunca faça `import` direto de lib não-stdlib (`yaml`, `fitz`, `pypdf`, `brotli`, `lxml`) — use `importlib.util.find_spec(...)` ou `try...except ImportError`.
4. **Auditoria real sobre o exportado final:** rode `references/package-audit.md` (e `references/document-audit.md` em builds/PDFs) sobre o artefato efetivamente gravado e separe validação programática de conferência visual ou de runtime externo.

## When to Use

- Qualquer pacote compactado (`.zip`, família `.tar.*`, `.ar`/`.deb`), bundle textual multi-arquivo ou anexo com `Collection Metadata`/prévia truncada/bytes brutos — inclusive só para debug, análise ou planejamento.
- Edição pontual, templates, conversão, engenharia reversa (PDF/DOCX → fonte editável), build determinístico ou trechos estruturados (Org Mode, LaTeX, Markdown, HTML, JSON, YAML, código).
- Em composição (_pipe_): estágio cooperativo de I/O silencioso, ancoragem factual, build e auditoria sob liderança de outra skill.

## Core Principles

1. **Despacho de Módulos (`references/`):** Carregue apenas os módulos exigidos pelo turno antes de rodar código:

| Necessidade da tarefa                                                                                                                    | Módulo a carregar                   |
| :--------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------- |
| Leitura/escrita de `.zip`, família `.tar.*` (`.gz`/`.xz`/`.bz2`/`.lzma`/`.br`), `.ar`/`.deb`, _probe-first_, symlinks e bundles textuais | `references/archive-core.md`        |
| Streaming de `.zst`/`.tar.zst` ou `.lz4`/`.tar.lz4` (cascata Python → CLI → `ctypes`)                                                    | `references/archive-codecs.md`      |
| Auditoria de pacotes `.zip` e família `.tar.*` (CRC, UTF-8 `0x800`, symlinks, permissões, preservação byte a byte)                       | `references/package-audit.md`       |
| Auditoria de logs LaTeX (`.log`), `Makefile` POSIX, PDF (páginas órfãs/`??`) e varredura recursiva                                       | `references/document-audit.md`      |
| Criar, editar, preencher templates ou exportar em Org Mode (`.org` ou trecho Org)                                                        | `references/org-workflow.md`        |
| Engenharia reversa / reconstrução de PDF/DOCX/pacote fechado para fonte editável                                                         | `references/reverse-engineering.md` |
| Gerar `Makefile` POSIX moderno e portável (`.POSIX:`) para pacote compilável                                                             | `references/posix-build.md`         |

2. **Regras de Ambiente de Execução, Compilação Determinística e Fallback MIME:** Sonde o ambiente vivo (_probe-first_: módulos → CLI → `.so`) sem listas negativas permanentes. Extraia (validando _path traversal_), edite e compile em workspace temporário usando motores determinísticos reais (`pdflatex`/`lualatex`, `WeasyPrint`, exportadores Org, EPUB/DOCX/PPTX nativos), incluindo `Makefile` puro só quando houver pipeline de build. Se o exportador rejeitar `.tar` sem compressão, reempacote em `.tar.gz`, apague o `.tar` rejeitado e declare a troca.
3. **Fronteira de Canal (`Arquivo ↔ Trecho`), Preservação e _Pipe_:** Arquivos, pacotes e debug usam o artefato como portador e o chat como console enxuto (_diff_); pedidos explícitos de trecho curto recebem um único bloco limpo no chat. Preserve ordem, permissões Unix, symlinks, `LF`/`CRLF` e UTF-8 (`0x800`) dos intocados. Em _pipe_, forneça I/O silencioso, rigor técnico e auditoria sem sobrepor forma, meio ou tom da skill líder.

## Steps

1. **Despacho e Sondagem:** Carregue os módulos aplicáveis em `references/`; em 1–2 chamadas Python limpas (`chr(96) * 3`, `find_spec`/`try...except`, `stdout` curto), sonde `.` e `/mnt/data` e leia só o necessário.
2. **Execução Isolada:** Aplique edições, reconstruções ou builds no workspace temporário preservando o resto intacto (com checkpoint limpo em lotes grandes).
3. **Auditoria e Entrega:** Rode a auditoria de entrega sobre o artefato exportado e entregue com relato enxuto separando validação programática de conferência visual/de runtime.

## Gotchas

- **Vazar crases triplas ou imprimir arquivos no `stdout` (_fence breakout_):** Use `chr(96) * 3` no código Python e imprima apenas métricas/recortes sanitizados.
- **`import` direto não-stdlib ou fragmentar inspeções:** Proteja todo `import` não-stdlib com `find_spec`/`try...except` e consolide leituras em 1–2 chamadas.
- **Usar Info-ZIP (`zip`) em nomes acentuados ou vazar arquivos temporários de build:** Prefira `zipfile`, `bsdtar -a` ou `7z -mcu=on` para flag UTF-8 `0x800`, e remova `.aux`/`.log`/`__pycache__` e `.tar` rejeitados.
