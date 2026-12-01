---
name: artifact-workbench
description: Bancada silenciosa e agnóstica a formato para ler direto do disco, inspecionar, diagnosticar, editar, preencher templates, converter, limpar, renomear, transformar, fazer engenharia reversa, validar ou reempacotar artefatos digitais, lotes, trechos estruturados (PDF, EPUB, HTML, DOCX, PPTX, Org Mode, LaTeX, Markdown, planilhas, dados, bundles textuais multi-arquivo) e pacotes compactados (.zip, .tar, .tar.gz/.tgz, .tar.xz/.txz, .tar.bz2/.tbz2, .tar.lzma/.tlz, .tar.br, .tar.zst/.tzst, .tar.lz4, .ar/.deb) sem despejar conteúdo no chat nem no stdout. Use sempre que o usuário anexar pacotes compactados ou arquivos binários/estruturados — mesmo só para debug, análise, planejamento ou confirmar leitura quando a prévia vier como Collection Metadata, lista truncada ou bytes brutos — atuando sozinha ou em pipe como estágio silencioso de I/O, build determinístico e auditoria.
---

# Artifact Workbench

Bancada silenciosa e agnóstica a formato para operar sobre artefatos digitais no disco local (unitários, compostos, compactados, estruturados ou em lote) e trechos estruturados sob demanda. Atua sozinha devolvendo artefatos auditados com relato cirúrgico em estilo _diff_, ou em _pipe_ como estágio de I/O, build determinístico e auditoria.

## Leis de Ferro (Invariantes Não-Negociáveis)

1. **Disco real + orçamento de chamadas (trava bloqueante):** nunca afirme ausência de sandbox, truncamento ou ilegibilidade sem listar `.` e `/mnt/data` (lendo só 16 _magic bytes_) em **1–2 chamadas Python consolidadas** (_batching_), reservando o restante do turno (1–2 chamadas) para edição e auditoria — pause em checkpoint limpo antes de esgotar o turno.
2. **Escudo anti-despejo e anti-_fence breakout_ (chat + `stdout` + código Python):** nunca imprima conteúdo integral de arquivos, dumps de pacotes ou logs longos no chat **nem no `stdout` do Python** (imprima só métricas, hashes e recortes curtos). **Nunca** escreva três crases literais no código Python nem no `stdout` (a UI envolve ambos em cercas de três crases e vaza tudo no chat): monte cercas com `chr(96) * 3` e sanitize qualquer trecho impresso substituindo crases por aspas simples.
3. **Cartucho incondicional antes da 1ª ação + _probe-first_ de imports:** carregue os cartuchos aplicáveis em `references/` **antes** da primeira chamada Python de inspeção/edição (nunca em paralelo com a expansão inicial da skill, inclusive após turnos de espera). Nunca execute `import` seco de pacote Python não-stdlib (`yaml`, `fitz`, `pypdf`, `brotli`, `lxml`, etc.) — use sempre `importlib.util.find_spec(...)` ou `try...except ImportError` para jamais derrubar o script no meio do turno.
4. **Auditoria real sobre o exportado final:** rode `references/delivery-audit.md` sobre o artefato efetivamente gravado para entrega (integridade, UTF-8 `0x800`, permissões, symlinks e preservação byte a byte dos intocados) e separe validação programática de conferência visual ou de runtime.

## When to Use

- Qualquer anexo compactado (`.zip`, `.tar`, `.tar.gz`/`.tgz`, `.tar.xz`/`.txz`, `.tar.bz2`/`.tbz2`, `.tar.lzma`/`.tlz`, `.tar.br`, `.tar.zst`/`.tzst`, `.tar.lz4`, `.ar`/`.deb`) ou arquivo binário/estruturado — mesmo para debug, análise, planejamento ou confirmação de leitura quando a prévia inline vier como `Collection Metadata`, lista truncada ou bytes brutos.
- Inspeção, edição cirúrgica, preenchimento de templates, limpeza, renomeação, conversão, engenharia reversa (PDF → fonte compilável) ou reempacotamento de arquivos, lotes ou trechos textuais (Org Mode, LaTeX, Markdown, HTML, JSON, YAML, código).
- Em composição (_pipe_): estágio silencioso de I/O direto do disco, ancoragem factual, build determinístico e auditoria de saída sob liderança de outra skill.

## Core Principles

1. **Física das Duas Camadas e Escolha Nativa:** A prévia inline do chat é reduzida; o disco local (`.` e `/mnt/data`) contém os anexos íntegros byte a byte. Sonde o ambiente vivo (_probe-first_: módulos Python → binários no `PATH` → bibliotecas `.so` via `ctypes`) antes de concluir indisponibilidade — nunca grave listas negativas permanentes. Escolha a ferramenta nativa mais limpa por formato sem reduzir tudo a PDF.
2. **Despacho Modular de Cartuchos (`references/`):** Carregue somente os cartuchos exigidos pelo escopo antes de executar:

| Necessidade da tarefa                                                                                                   | Cartucho modular                    |
| :---------------------------------------------------------------------------------------------------------------------- | :---------------------------------- |
| Pacotes compactados (`.zip`, família `.tar.*`, `.ar`/`.deb`), anexos opacos, sondagem _probe-first_ ou bundles textuais | `references/archive-io.md`          |
| Criar, editar, preencher ou exportar Org Mode (`.org` ou trecho Org)                                                    | `references/org-workflow.md`        |
| Engenharia reversa / reconstrução de PDF/DOCX/pacote fechado para código-fonte editável                                 | `references/reverse-engineering.md` |
| Gerar `Makefile` POSIX moderno e portável para pacote compilável                                                        | `references/posix-build.md`         |
| Auditar artefatos finais (ZIP/TAR/UTF-8/symlinks/permissões, logs LaTeX, `Makefile` POSIX, PDF)                         | `references/delivery-audit.md`      |

3. **Compilação Determinística e Build Condicional (`Makefile`):** Em entregas compiláveis ou séries mantíveis, use sempre compiladores/bibliotecas determinísticas reais (`pdflatex`/`lualatex`, `WeasyPrint`, exportadores Org, geradores nativos EPUB/DOCX/PPTX). Só gere `Makefile` puro (sem extensão, `.POSIX:`, compatível com FreeBSD `bmake`, NetBSD `make`, GNU `make` e BusyBox) quando houver pipeline real de build, isolando intermediários em pasta temporária.
4. **Workspace Isolado, Fallback MIME e Efemeridade:** Execute extrações (validadas contra _path traversal_), edições e builds em workspace temporário isolado, verificando colisões de nomes. Se o exportador rejeitar `.tar` cru (`application/octet-stream`), reempacote a árvore exata em `.tar.gz`, remova o `.tar` rejeitado e declare a troca. Nunca assuma que `/tmp` sobrevive entre turnos.
5. **Fronteira de Canal (`Arquivo ↔ Trecho`) e Preservação Cirúrgica:** Pacotes, arquivos inteiros, lotes e inspeções/debug usam o artefato como portador de dados e o chat como console enxuto (_diff_ / fatos pinçados). Quando o usuário pedir explicitamente apenas um trecho curto para copiar/colar, entregue um único bloco limpo no chat. Preserve ordem, permissões Unix, symlinks, finais de linha (`LF`/`CRLF`) e UTF-8 (`0x800` em ZIP) de tudo fora do escopo pedido.
6. **Composição Unix (_Pipe_):** Sozinha, lidera o fluxo e responde em estilo _diff_. Em _pipe_ com outra skill dona do entregável final, fornece I/O silencioso, rigor técnico de formato, build e auditoria sem sequestrar forma, meio ou tom da líder.

## Steps

### 1. Despacho Modular e Reconhecimento Silencioso

- Carregue em lote o(s) cartucho(s) aplicável(is) de `references/` antes de rodar código Python.
- Em 1–2 chamadas Python consolidadas (sem crases triplas literais, sem `import` não-stdlib desprotegido e com `stdout` curto), liste `.` e `/mnt/data`, verifique _magic bytes_ e inspecione apenas o recorte necessário.
- Se houver ambiguidade real, risco destrutivo ou dúvida genuína entre trecho no chat vs. arquivo atualizado, faça 1 pergunta curta; caso contrário, avance direto.

### 2. Transformação ou Build Isolado

- Aplique edições, preenchimentos, reconstruções ou compilações no workspace temporário preservando intacto tudo fora do escopo pedido. Em lotes grandes, feche um checkpoint limpo antes de pressionar o teto do turno.

### 3. Auditoria Final e Entrega

- Execute `references/delivery-audit.md` sobre o(s) artefato(s) efetivamente gravado(s) para entrega.
- Entregue o(s) arquivo(s) + relato enxuto em estilo _diff_ (ou o bloco único no modo trecho), distinguindo validação programática de conferência visual ou de runtime externo.

## Gotchas

- **Vazar crases triplas ou despejar arquivos no `stdout` do Python (_fence breakout_):** Imprimir `.md`/código bruto ou escrever cercas de três crases literais dentro do script quebra a cerca da UI e despeja código + `stdout` no chat. Use `chr(96) * 3` no código e imprima apenas resumos curtos sem crases.
- **`import` seco de pacote não-stdlib derrubando o turno:** Fazer `import yaml` (ou `fitz`/`pypdf`/`brotli`) no topo de um script sem `importlib.util.find_spec` ou `try...except ImportError` gera `ModuleNotFoundError` e pode encerrar o turno sem resposta final.
- **Picotar inspeções ou pular cartuchos:** Disparar 5–8 chamadas Python avulsas ou rodar Python antes de carregar `references/archive-io.md` e `references/delivery-audit.md` queima o orçamento do turno e reintroduz bugs já resolvidos nos cartuchos.
- **Alucinar ausência de sandbox ou usar Info-ZIP (`zip`) em nomes acentuados:** Confiar em `Collection Metadata` sem checar `.` e `/mnt/data`, ou empacotar nomes não-ASCII com Info-ZIP (que grava `flag_bits = 0x0`) em vez de `zipfile`, `bsdtar -a` ou `7z -mcu=on`.
- **Falsa validação ou vazamento de intermediários:** Tratar "compilou sem erro" como garantia de layout/runtime, deixar `.aux`/`.log`/`__pycache__` no pacote final ou esquecer o `.tar` cru rejeitado após fallback para `.tar.gz`.
