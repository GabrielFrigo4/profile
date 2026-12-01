# ✨ Gemini Web Skills (Ecossistema Modular Núcleo + Cartuchos)

> Catálogo de skills moldáveis, desacopladas e componíveis (filosofia Unix) projetadas para o **Gemini Web**, estruturadas no padrão **Núcleo + Cartuchos** (`SKILL.md` + `references/`).

---

### 🤖 Compatibilidade & Padrão

![Google Gemini](https://img.shields.io/badge/Google-Gemini_Web-blue?logo=googlegemini&logoColor=white)
![Architecture](https://img.shields.io/badge/Pattern-Núcleo_%2B_Cartuchos-purple)
![Markdown](https://img.shields.io/badge/Format-SKILL.md_%2B_references%2F-orange?logo=markdown&logoColor=white)

---

## 🎯 Fronteira Arquitetural: `gemini/` vs. `agents/`

O repositório **Profile** mantém dois catálogos distintos de skills de IA conforme o ambiente de execução:

| Catálogo                         | Runtime Alvo                              | Sincronização (`profile.sh sync`) | Arquitetura                                                     |
| :------------------------------- | :---------------------------------------- | :-------------------------------: | :-------------------------------------------------------------- |
| [`agents/`](../agents/README.md) | CLI & IDEs locais (`~/.gemini/config/`)   |     ✅ Automática via symlink     | 19 skills portáteis + 4 rules globais (`always_on`)             |
| **`gemini/`** _(esta pasta)_     | **Gemini Web** (ambiente web com sandbox) |    📦 Versionado (upload/sync)    | 7 skills componíveis em _pipe_ no padrão **Núcleo + Cartuchos** |

As skills em `gemini/` não são linkadas em `~/.gemini/config/` pelo `profile.sh sync`; este diretório funciona como fonte canônica versionada para auditoria, evolução e empacotamento das skills do Gemini Web.

---

## 📚 Catálogo de Skills (7 Skills Modulares)

| Domínio / Papel            | Skill                                                 | Cartuchos (`references/`)                                                                                                                                                                                                                                                                                                                                                | Descrição e Escopo                                                                                                              |
| :------------------------- | :---------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------ |
| **I/O, Build & Auditoria** | [`artifact-workbench`](./artifact-workbench/SKILL.md) | [`archive-io.md`](./artifact-workbench/references/archive-io.md), [`delivery-audit.md`](./artifact-workbench/references/delivery-audit.md), [`org-workflow.md`](./artifact-workbench/references/org-workflow.md), [`posix-build.md`](./artifact-workbench/references/posix-build.md), [`reverse-engineering.md`](./artifact-workbench/references/reverse-engineering.md) | Bancada silenciosa e agnóstica a formato para inspecionar, editar, reconstruir, compilar e auditar arquivos e pacotes no disco. |
| **Engenharia de Código**   | [`code-craft`](./code-craft/SKILL.md)                 | [`emacs-lisp.md`](./code-craft/references/emacs-lisp.md), [`freebsd-flua.md`](./code-craft/references/freebsd-flua.md), [`low-level.md`](./code-craft/references/low-level.md)                                                                                                                                                                                           | Clean Code integral, POSIX moderno por padrão, toolchains C/Assembly, Emacs Lisp idiomático e automação FreeBSD com `flua`.     |
| **Prática de Inglês**      | [`english-dojo`](./english-dojo/SKILL.md)             | [`career-interview.md`](./english-dojo/references/career-interview.md), [`debrief-clinic.md`](./english-dojo/references/debrief-clinic.md)                                                                                                                                                                                                                               | Sessões moldáveis de conversação, escuta, pronúncia, roleplay técnico e debriefing clínico para falantes de português.          |
| **Produção de Materiais**  | [`material-studio`](./material-studio/SKILL.md)       | [`practical-guide.md`](./material-studio/references/practical-guide.md), [`problem-guided.md`](./material-studio/references/problem-guided.md), [`reference-compendium.md`](./material-studio/references/reference-compendium.md), [`study-digest.md`](./material-studio/references/study-digest.md)                                                                     | Transforma temas livres ou fontes densas em guias, sínteses, resoluções guiadas e compêndios em PDF, EPUB, HTML, Org e DOCX.    |
| **Compilação de Prompts**  | [`prompt-compiler`](./prompt-compiler/SKILL.md)       | [`iterative-refinement.md`](./prompt-compiler/references/iterative-refinement.md), [`multi-agent.md`](./prompt-compiler/references/multi-agent.md)                                                                                                                                                                                                                       | Compila áudios, rascunhos não-lineares, evidências e snapshots em prompts estruturados para agentes executores autônomos.       |
| **Síntese de Alto Sinal**  | [`signal-lens`](./signal-lens/SKILL.md)               | — _(núcleo puro sem cartuchos)_                                                                                                                                                                                                                                                                                                                                          | Destila textos densos, PDFs ou repositórios compactados em clareza imediata com baixa carga cognitiva.                          |
| **Meta-Arquitetura**       | [`skill-architect`](./skill-architect/SKILL.md)       | [`modular-blueprint.md`](./skill-architect/references/modular-blueprint.md)                                                                                                                                                                                                                                                                                              | Projeta, compila, evolui e audita skills no padrão Núcleo + Cartuchos mantendo coesão e equilíbrio do ecossistema.              |

---

## 🔗 Composição Unix (_Pipe_ entre Skills)

Cada skill domina um ofício específico e coopera sob demanda sem duplicar responsabilidades:

```mermaid
flowchart LR
    AW["🧰 artifact-workbench<br/>I/O de Disco, Build & Auditoria"]
    CC["⚙️ code-craft<br/>Clean Code, POSIX & Baixo Nível"]
    MS["📘 material-studio<br/>Guias, Compêndios & Slides"]
    PC["🎯 prompt-compiler<br/>Prompts para Agentes"]
    SL["🔎 signal-lens<br/>Síntese de Alto Sinal"]
    ED["🗣️ english-dojo<br/>Conversação & Debriefing"]
    SA["🏛️ skill-architect<br/>Evolução & Auditoria de Skills"]

    AW -.->|contexto fiel / build / auditoria| CC
    AW -.->|contexto fiel / build / auditoria| MS
    AW -.->|inspeção estática / delta| PC
    AW -.->|contexto de anexos| SL
    AW -.->|material de referência| ED
    CC -.->|rigor de código| MS
    CC -.->|rigor de código| PC
    SL -.->|compressão de sinal| ED
    SL -.->|compressão de sinal| PC
    SA -.->|governa & evolui| AW
```

---

## 🏗️ Anatomia Canônica (`Núcleo + Cartuchos`)

```text
gemini/<domínio>-<ofício>/
├── SKILL.md          # Núcleo universal (YAML frontmatter + Leis de Ferro + workflow, <= 128 linhas)
└── references/       # Cartuchos especializados 100% Markdown carregados sob demanda
```

---

## 🚀 Validação & Formatação

```sh
make format
make audit
```
