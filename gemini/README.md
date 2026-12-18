# Gemini Web Skills (Ecossistema Modular Núcleo + Módulos)

> Catálogo de skills moldáveis, desacopladas e componíveis (filosofia Unix) projetadas para o **Gemini Web**, estruturadas no padrão **Núcleo + Módulos** (`SKILL.md <= 6 KB` + `references/` focados) com pré-prompt global de runtime em [`PROMPT.md`](./PROMPT.md).

### Compatibilidade e Padrão

![Google Gemini](https://img.shields.io/badge/Google-Gemini_Web-blue?logo=googlegemini&logoColor=white)
![Architecture](https://img.shields.io/badge/Pattern-Núcleo_%2B_Módulos-purple)
![Markdown](https://img.shields.io/badge/Format-SKILL.md_%2B_references%2F-orange?logo=markdown&logoColor=white)

## Camada 0 — Pré-Prompt Global ([`PROMPT.md`](./PROMPT.md))

O arquivo [`PROMPT.md`](./PROMPT.md) reúne **7 blocos modulares autocontidos** para adicionar item por item em **Suas instruções para o Gemini (`+ Adicionar`)**. Ele fixa exclusivamente **regras de ambiente de execução, validação e alinhamento**:

1. **Detecção dos 3 Regimes de Capacidade:** chat sem execução (Regime 1, degradação graciosa), Python isolado (Regime 2, disco real acima de `Collection Metadata`) e VM completa (Regime 3, `unzip -DD` e anexos `> 45 MiB`).
2. **Higiene de saída e cercas:** `stdout` conciso, `chr(96) * 3` anti-_fence breakout_ no Python isolado e blocos externos `N+1` crases ao entregar Markdown copiável.
3. **Consolidação e imports protegidos:** `importlib.util.find_spec` / `try/except ImportError`, batching em 2 fases (Regime 2) e execução exaustiva em ondas (Regime 3).
4. **Ativação e continuidade:** ativação automática sem `@`, carregamento de `references/` em lote antes de responder e `style-contract.md` contra compactação na VM.
5. **Fronteira de validação e decisões:** conferência visual em PNG no Regime 3, transparência sobre ferramentas ausentes e formato `Confirmação / Dúvida => Justificativa` (omissão confirma a opção recomendada, salvo ações destrutivas, irreversíveis ou cartões de confirmação da interface).
6. **Escopo neutro:** os 3 regimes governam apenas a mecânica de execução; estilo, brevidade, padrões de código e compilação com `lualatex` permanecem 100% opcionais.

## Fronteira Arquitetural: `gemini/` vs. `agents/`

O repositório **Profile** mantém dois catálogos distintos de skills de IA conforme o ambiente de execução:

| Catálogo                         | Runtime Alvo                              | Sincronização (`profile.sh sync`) | Arquitetura                                                                     |
| :------------------------------- | :---------------------------------------- | :-------------------------------: | :------------------------------------------------------------------------------ |
| [`agents/`](../agents/README.md) | CLI e IDEs locais (`~/.gemini/config/`)   |      Automática via symlink       | 17 skills portáteis + 4 rules globais (`always_on`)                             |
| **`gemini/`** _(esta pasta)_     | **Gemini Web** (ambiente web com sandbox) |     Versionado (upload/sync)      | [`PROMPT.md`](./PROMPT.md) + 7 skills componíveis (32 módulos em `references/`) |

As skills em `gemini/` não são linkadas em `~/.gemini/config/` pelo `profile.sh sync`; este diretório funciona como fonte canônica versionada para auditoria, evolução e empacotamento das skills do Gemini Web.

## Catálogo de Skills (7 Skills Modulares · 32 Módulos)

| Domínio / Papel                                 | Skill                                                                                                                                            | Módulos (`references/`)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Descrição e Escopo                                                                                                              |
| :---------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :------------------------------------------------------------------------------------------------------------------------------ |
| **I/O, Build e Auditoria**                      | [`artifact-workbench`](./artifact-workbench/SKILL.md)                                                                                            | [`archive-core.md`](./artifact-workbench/references/archive-core.md), [`archive-codecs.md`](./artifact-workbench/references/archive-codecs.md), [`package-audit.md`](./artifact-workbench/references/package-audit.md), [`document-audit.md`](./artifact-workbench/references/document-audit.md), [`org-workflow.md`](./artifact-workbench/references/org-workflow.md), [`posix-build.md`](./artifact-workbench/references/posix-build.md), [`audio-workflow.md`](./artifact-workbench/references/audio-workflow.md), [`reverse-engineering.md`](./artifact-workbench/references/reverse-engineering.md), [`template-repo.md`](./artifact-workbench/references/template-repo.md)      | Bancada silenciosa e agnóstica a formato para inspecionar, editar, reconstruir, compilar e auditar arquivos e pacotes no disco. |
| **Engenharia de Código**                        | [`code-craft`](./code-craft/SKILL.md)                                                                                                            | [`posix-cleancode.md`](./code-craft/references/posix-cleancode.md), [`emacs-lisp.md`](./code-craft/references/emacs-lisp.md), [`freebsd-flua.md`](./code-craft/references/freebsd-flua.md), [`low-level.md`](./code-craft/references/low-level.md), [`project-lifecycle.md`](./code-craft/references/project-lifecycle.md)                                                                                                                                                                                                                                                                                                                                                            | Clean Code integral, docstrings/doc-comments agnósticos de linguagem, POSIX moderno, C/Assembly, Emacs Lisp e FreeBSD `flua`.   |
| **Prática de Inglês**                           | [`english-dojo`](./english-dojo/SKILL.md)                                                                                                        | [`session-mechanics.md`](./english-dojo/references/session-mechanics.md), [`career-interview.md`](./english-dojo/references/career-interview.md), [`debrief-clinic.md`](./english-dojo/references/debrief-clinic.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Sessões moldáveis de conversação, escuta, pronúncia, roleplay técnico e debriefing estruturado para falantes de português.      |
| **Produção de Materiais**                       | [`material-studio`](./material-studio/SKILL.md)                                                                                                  | [`production-architecture.md`](./material-studio/references/production-architecture.md), [`practical-guide.md`](./material-studio/references/practical-guide.md), [`problem-guided.md`](./material-studio/references/problem-guided.md), [`socratic-minibook.md`](./material-studio/references/socratic-minibook.md), [`reference-compendium.md`](./material-studio/references/reference-compendium.md), [`study-digest.md`](./material-studio/references/study-digest.md), [`code-walkthrough.md`](./material-studio/references/code-walkthrough.md), [`theme-latex.md`](./material-studio/references/theme-latex.md), [`theme-html.md`](./material-studio/references/theme-html.md) | Transforma temas livres ou fontes densas em guias, sínteses, resoluções guiadas e compêndios em PDF, EPUB, HTML, Org e DOCX.    |
| **Compilação de Prompts**                       | [`prompt-compiler`](./prompt-compiler/SKILL.md)                                                                                                  | [`prompt-blueprint.md`](./prompt-compiler/references/prompt-blueprint.md), [`iterative-refinement.md`](./prompt-compiler/references/iterative-refinement.md), [`multi-agent.md`](./prompt-compiler/references/multi-agent.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Compila áudios, rascunhos não-lineares, evidências e snapshots em prompts estruturados para agentes executores autônomos.       |
| **Síntese de Alto Sinal**                       | [`signal-lens`](./signal-lens/SKILL.md)                                                                                                          | [`project-xray.md`](./signal-lens/references/project-xray.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Destila textos densos, PDFs ou repositórios compactados em clareza imediata com baixa carga cognitiva (100% opcional).          |
| **Meta-Arquitetura**                            | [`subagent-orchestrator`](./subagent-orchestrator/SKILL.md)                                                                                      | Orquestração multi-agente (Paralelismo Assimétrico, Wave-0, contratos compactos e Trava de Soberania)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | `2` módulos (`references/`)                                                                                                     |
| [`skill-architect`](./skill-architect/SKILL.md) | [`design-blueprint.md`](./skill-architect/references/design-blueprint.md), [`audit-protocol.md`](./skill-architect/references/audit-protocol.md) | Projeta, compila, evolui e audita skills no padrão Núcleo + Módulos com realocação sem perda, tom técnico RFC e fronteira com `PROMPT.md`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

## Composição Unix (_Pipe_ entre Skills)

Cada skill domina um ofício específico com núcleo enxuto (`<= 6 KB`), permitindo compor 2 a 4 skills simultâneas para planejar, dividir em checkpoints e executar cada etapa sem sobrecarga:

```mermaid
flowchart LR
    PR["PROMPT.md<br/>Camada 0 (Runtime e Roteamento)"]
    AW["artifact-workbench<br/>I/O de Disco, Build e Auditoria"]
    CC["code-craft<br/>Clean Code, POSIX e Baixo Nível"]
    MS["material-studio<br/>Guias, Compêndios e Slides"]
    PC["prompt-compiler<br/>Prompts para Agentes"]
    SL["signal-lens<br/>Síntese de Alto Sinal"]
    ED["english-dojo<br/>Conversação e Debriefing"]
    SA["skill-architect<br/>Evolução e Auditoria de Skills"]

    PR -.->|ambiente e ativação| AW
    AW -.->|contexto fiel / build / auditoria| CC
    AW -.->|contexto fiel / build / auditoria| MS
    AW -.->|inspeção estática / delta| PC
    AW -.->|contexto de anexos| SL
    AW -.->|material de referência| ED
    CC -.->|rigor de código| MS
    CC -.->|rigor de código| PC
    SL -.->|compressão de sinal| ED
    SL -.->|compressão de sinal| PC
    SA -.->|governa e evolui| AW
```

## Anatomia Canônica (`Núcleo + Módulos`)

```text
gemini/
├── PROMPT.md
├── README.md
└── <domínio>-<ofício>/
    ├── SKILL.md
    └── references/
```

- **`PROMPT.md`:** pré-prompt global de runtime, validação e roteamento (Camada 0).
- **`README.md`:** catálogo e fronteira arquitetural entre `gemini/` e `agents/`.
- **`SKILL.md`:** núcleo enxuto (_Trigger-First_ `<= 360` chars, `<= 6 KB`, `17` a `128` linhas).
- **`references/`:** módulos focados 100% Markdown (`<= 20 KB`) carregados sob demanda.

## Validação e Formatação

```sh
make format
make audit
```
