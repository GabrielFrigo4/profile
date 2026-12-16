# Portable AI Agents (Habilidades e Regras Globais para IA)

> Hub central de habilidades portáteis, procedimentos, regras cognitivas e runbooks para agentes de inteligência artificial (Google Antigravity / Gemini, OpenAI / ChatGPT, Claude e assistentes autônomos de código).

### Compatibilidade de Agentes e Modelos

![Google Gemini & Antigravity](https://img.shields.io/badge/Google-Antigravity_%2F_Gemini-blue?logo=googlegemini&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-Codex_%2F_ChatGPT-green?logo=openai&logoColor=white)
![Anthropic Claude](https://img.shields.io/badge/Anthropic-Claude_Code-purple?logo=anthropic&logoColor=white)
![YAML](<https://img.shields.io/badge/Format-SKILL.md_(YAML)-orange?logo=yaml&logoColor=white>)

## Arquitetura de IA no Profile (`agents/`)

No ecossistema do **Quarteto de Produtividade**, o diretório **`agents/`** centraliza as regras e skills universais da estação de trabalho:

1. **`rules/` (4 Regras Globais da Estação):** diretrizes cognitivas transversais aplicadas a todas as sessões e repositórios.
2. **`skills/` (17 Skills Atemporais sob Demanda):** runbooks cognitivos e fluxos de engenharia carregados sob demanda via progressive disclosure (consolidados no padrão Núcleo + Módulos).

| Camada                                                                                                         | Papel Central                          | Tipo de Conteúdo                                                                            | Destinatário / Consumidor                                                             |
| :------------------------------------------------------------------------------------------------------------- | :------------------------------------- | :------------------------------------------------------------------------------------------ | :------------------------------------------------------------------------------------ |
| **[Setup](https://github.com/GabrielFrigo4/setup)**                                                            | **Provisionamento Ativo**              | Receitas atômicas de automação e scripts de sistema (`.sh`, `.cmd`, `.ps1`).                | **Sistema Operacional** (com privilégios elevados).                                   |
| **[`editors/`](../editors/README.md), [`terminals/`](../terminals/README.md), [`tools/`](../tools/README.md)** | **Estado Declarativo**                 | Arquivos estáticos puros (`.json`, `.toml`, `.yaml`, `.el`, `.vim`, `.profile`).            | **Usuário e Aplicações** (espaço do `$HOME`, zero sudo).                              |
| **`agents/`** _(esta pasta)_                                                                                   | **Inteligência de IA Local (CLI/IDE)** | Regras globais (`rules/`) e pacotes modulares de procedimentos (`skills/`).                 | **Agentes Locais** (Antigravity, Gemini CLI, OpenAI, Claude) via `~/.gemini/config/`. |
| **[`gemini/`](../gemini/README.md)**                                                                           | **Gemini Web Skills**                  | 7 skills componíveis no padrão Núcleo + Módulos (`SKILL.md` + 32 módulos em `references/`). | **Gemini Web** (catálogo versionado fora do sync local de `~/.gemini/config/`).       |
| **[`.scripts/audit/`](../.scripts/audit/README.md)**                                                           | **Auditoria e Quality Gates**          | Validação estática de integridade, links e formatos.                                        | **Desenvolvedor** (execução em linha de comando).                                     |
| **[`docs/`](../docs/README.md)**                                                                               | **Documentação Humana**                | Arquitetura, manuais de SO e guias técnicos.                                                | **Desenvolvedor** (leitura técnica e arquitetural).                                   |

## Regras Globais da Estação (4 Rules em `rules/`)

| Regra                                                            | Finalidade                                                                                                                                          | Escopo / Aplicação                           |
| :--------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------- |
| [`tone-and-economy.md`](./rules/tone-and-economy.md)             | Tom técnico sóbrio, densidade de sinal, separação `sh` portável vs. shell interativo e escapes ANSI sem octal.                                      | Universal em todas as sessões (`always_on`). |
| [`clarification-protocol.md`](./rules/clarification-protocol.md) | Protocolo bidirecional de alinhamento (`Master ↔ User` com `Confirmação / Dúvida => Justificativa` e omissão = recomendada; `Worker ↔ Master`).     | Universal em todas as sessões (`always_on`). |
| [`agentic-orchestration.md`](./rules/agentic-orchestration.md)   | Governança de orquestração multi-agente (`multi-agent-orchestration`), herança dinâmica (`Model: 'inherit'`) e restrição `swarm`/`schedule`.        | Universal em todas as sessões (`always_on`). |
| [`zero-hardcoding.md`](./rules/zero-hardcoding.md)               | Proibição de versões, releases, hostnames ou caminhos fixos (com exceção para normas canônicas de especificação); resolução dinâmica _fail-closed_. | Universal em todas as sessões (`always_on`). |

## Catálogo Canônico de Skills Portáteis (17 Runbooks Atemporais em `skills/`)

| Categoria                            | Skill                                                                          | Descrição e Escopo de Ativação                                                                                                                             |
| :----------------------------------- | :----------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Governança Agentic e Repo**        | [`agentic-repo-governance`](./skills/agentic-repo-governance/SKILL.md)         | Tríade `AGENTS.md`/`rules`/`skills`, 2 tiers, curadoria C.A.R.P., hermetismo `rm -rf .agents` e scaffold multi-stack.                                      |
| **C Moderno e POSIX**                | [`c-engineering`](./skills/c-engineering/SKILL.md)                             | C23 (`nullptr`, `constexpr`, `<stdckdint.h>`, `[[nodiscard]]`), sanitizers, POSIX.1-2024, `kqueue`/`epoll`/`poll` e pthreads.                              |
| **Refatoração e Qualidade**          | [`clean-code-refactor`](./skills/clean-code-refactor/SKILL.md)                 | Auditoria multi-linguagem/POSIX, docstrings/doc-comments formais, taxonomia tripartite, guarda `doas.conf`, Clean-Break, Boy Scout Rule e templates.       |
| **C++23 e RAII de Sistemas**         | [`cpp-engineering`](./skills/cpp-engineering/SKILL.md)                         | C++23 (`std::expected`, `<print>`, concepts, ranges), wrappers RAII (`UniqueFd`, `MMapRegion`), `kqueue`/`epoll` e `std::jthread`.                         |
| **Sistemas Multiplataforma**         | [`crossplatform-systems`](./skills/crossplatform-systems/SKILL.md)             | Portabilidade Linux, FreeBSD, Windows, macOS, OpenBSD, NetBSD e illumos, neutralidade de init, PTY em CI (`script -q /dev/null`) e TTYs de kernel.         |
| **GNU Emacs e Elisp**                | [`emacs-engineering`](./skills/emacs-engineering/SKILL.md)                     | GNU Emacs e Elisp lexicalmente vinculado, PGTK Wayland, `libgccjit`, Tree-sitter nativo, Elpaca assíncrono, Eglot LSP e batch tests.                       |
| **Engenharia de Testes**             | [`ironclad-testing`](./skills/ironclad-testing/SKILL.md)                       | Testes adversariais, 5 barreiras de contenção, sanitizers, teste de mutação e exemplos em C23, C++23, POSIX `sh`, Go e Python (`unittest` stdlib).         |
| **Editoração Científica**            | [`latex-typesetting`](./skills/latex-typesetting/SKILL.md)                     | LuaLaTeX (`LuaHBTeX`), PDF 2.0, compilação isolada `-outdir=build`, Makefiles POSIX silenciosos e redação acadêmica.                                       |
| **Orquestração Multi-Agente**        | [`multi-agent-orchestration`](./skills/multi-agent-orchestration/SKILL.md)     | Coordenação Master-Worker (`Model: 'inherit'`), pool 2–8, tecelagem ABI, verificação Red/Blue-Team e torneios em worktrees.                                |
| **Shell POSIX e Makefiles**          | [`posix-shell-standards`](./skills/posix-shell-standards/SKILL.md)             | Separação `sh` portável vs. Classe Ouro, bashismos, escapes ANSI, runtime defensivo e Makefiles `.POSIX: .SILENT:` (`bmake`, `gmake`, `pdpmake`, BusyBox). |
| **Investigação Primária**            | [`primary-source-research`](./skills/primary-source-research/SKILL.md)         | Diagnóstico de causa raiz e checagem ativa de versões contra código-fonte upstream, especificações formais, manpages e release notes.                      |
| **Infraestrutura Soberana**          | [`sovereign-infrastructure`](./skills/sovereign-infrastructure/SKILL.md)       | Cloud-Exit e bare-metal em FreeBSD, Linux, illumos e OpenBSD, além do padrão Single-Binary Embedded Web.                                                   |
| **Redação e Design Técnico**         | [`technical-writing-standards`](./skills/technical-writing-standards/SKILL.md) | Redação técnica Reader-First, READMEs com Shields.io, diagramação Mermaid e formatação Prettier.                                                           |
| **Tipografia e TTY**                 | [`terminal-typography-tty`](./skills/terminal-typography-tty/SKILL.md)         | Nerd Fonts, `wcwidth`, delimitadores de largura zero, máscara XOR `0xee` (`0xee10`), DECSCUSR e mouse GPM/`moused`.                                        |
| **Filosofia UNIX e Antifragilidade** | [`unix-philosophy-auditor`](./skills/unix-philosophy-auditor/SKILL.md)         | Auditoria contra os 22 Princípios UNIX e de soberania, mais auto-cura em voo, cascata ativa XDG/FHS e padrões resilientes multi-shell.                     |
| **VCS e CI/CD**                      | [`vcs-and-ci-governance`](./skills/vcs-and-ci-governance/SKILL.md)             | Coexistência Git + Game of Trees (`got`/`tog`), Conventional Commits, hooks self-healing (`.githooks`) e CI multiplataforma.                               |
| **Governança XDG e Dotfiles**        | [`xdg-dotfiles-governance`](./skills/xdg-dotfiles-governance/SKILL.md)         | Segregação XDG Base Directory, precedência Local > Global, auditoria POSIX de symlinks, JSON/JSONC/YAML/TOML e permissões octais.                          |

## Escopos de Atuação: Global (Home) vs. Local (Projeto)

Os agentes suportam dois níveis de alcance para as skills:

```mermaid
flowchart TD
    subgraph SCOPES ["Escopos de Habilidades"]
        GLOBAL["Escopo Global da Máquina<br/>~/.gemini/config/skills/<br/>• Ferramentas e preferências transversais<br/>• Disponível em qualquer pasta do SO"]
        LOCAL["Escopo Local do Projeto<br/>.agents/skills/<br/>• Regras e build específicos do projeto<br/>• Versionado no Git com o repositório"]
    end

    subgraph PRECEDENCE ["Ordem de Precedência (Override)"]
        PROJ_WIN["1. Projeto (.agents/skills/) → Prioridade Máxima"]
        GLOB_FALL["2. Global (~/.gemini/config/skills/) → Fallback"]
    end

    LOCAL --> PROJ_WIN
    GLOBAL --> GLOB_FALL
```

Precedência quando existe uma skill com o mesmo nome nos dois níveis:

**`.agents/skills/` (Projeto)** > **`~/.gemini/config/skills/` (Global da Home)**

## Fluxo de Descoberta e Progressive Disclosure

Para preservar a janela de contexto dos modelos, as skills operam em **Progressive Disclosure**:

```mermaid
flowchart TD
    subgraph USER ["Desenvolvedor"]
        PROMPT["Pergunta / Tarefa no Chat"]
    end

    subgraph LLM ["Agente de IA"]
        METAS["Lê apenas o Frontmatter (name + description)"]
        DECIDE{"Relevante para a tarefa?"}
        LOAD["Lê SKILL.md sob demanda"]
        EXEC["Executa os passos / referências"]
    end

    subgraph REPO ["Repositório Profile"]
        SKILLS_DIR["agents/skills/skill-name/"]
        SKILL_MD["SKILL.md"]
        SCRIPTS["references/ e resources/"]
    end

    PROMPT --> METAS
    METAS --> DECIDE
    DECIDE -- "Não (Economiza Tokens)" --> EXEC
    DECIDE -- "Sim" --> LOAD
    LOAD -.->|carrega| SKILL_MD
    LOAD -.->|consulta sob demanda| SCRIPTS
    LOAD --> EXEC
```

## Anatomia Canônica de uma Skill Portátil

```text
agents/skills/<nome-da-skill>/
├── SKILL.md
├── scripts/
├── references/
├── examples/
└── resources/
```

- **`SKILL.md` (obrigatório):** frontmatter YAML (`name`, `description` Trigger-First `≤ 360` chars) e workflow (`17` a `128` linhas, `≤ 6.144` B).
- **`references/` (opcional):** manuais técnicos lidos sob demanda.
- **`scripts/`, `examples/`, `resources/` (opcionais):** scripts auxiliares determinísticos, exemplos práticos e templates.

## Instalação e Consumo

### 1. Instalação Dinâmica via Symlink (`profile.sh sync`)

O `profile.sh sync` vincula `agents/skills` e `agents/rules` automaticamente em `~/.gemini/config/`:

```sh
mkdir -p "${HOME}/.gemini/config"
ln -sfn "${HOME}/.local/share/profile/agents/skills" "${HOME}/.gemini/config/skills"
ln -sfn "${HOME}/.local/share/profile/agents/rules" "${HOME}/.gemini/config/rules"
```

### 2. Instalação Pontual em Projeto Local

```sh
mkdir -p .agents/skills
cp -r "${HOME}/.local/share/profile/agents/skills/minha-skill" .agents/skills/
```

## Princípios e Padrões da Camada de Skills

Conforme estabelecido em [`../PRINCIPLES.md`](../PRINCIPLES.md):

1. **Progressive Disclosure:** mantenha `SKILL.md` entre **17 e 128 linhas** (`≤ 6.144` B), movendo tabelas densas e exemplos longos para `references/`.
2. **Permissões Canônicas em 4 Dígitos:** documentos (`.md`, `.yaml`, `.json`) usam `chmod 0644`; scripts executáveis usam `chmod 0755`.
3. **Ativações Determinísticas:** valide estado antes e depois de cada alteração.
4. **Invariante do Hermetismo (`rm -rf .agents`):** código de produção nunca consome ou depende de skills de IA.
