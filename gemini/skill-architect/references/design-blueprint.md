# Módulo — Blueprint de Design Modular (Núcleo + Módulos)

Especialização modular da `skill-architect` para projetar, evoluir, fatorar e modularizar skills no padrão **Núcleo + Módulos (100% Markdown)** com proteção contra _drift_, degradação graciosa (_Progressive Enhancement_), `description` _Trigger-First_ e realocação sem perda entre núcleo enxuto e módulos focados. Para auditorias, revisões proativas e checklists de validação, carregue `references/audit-protocol.md`.

## 1. Por que "Tudo Textual = Markdown"

Os arquivos dentro de uma skill não são executados diretamente pelo sistema operacional nem copiados por caminho de disco — são lidos como contexto pelo modelo. Além disso, o empacotador rejeita arquivos sem extensão (`application/octet-stream`) e o runtime bloqueia a ativação inteira de qualquer skill que contenha scripts executáveis (`.py`, `.sh`, `.js`).

Padronizar **toda informação textual auxiliar em `references/*.md`** elimina falhas de carregamento, evita extensões artificiais e entrega mais contexto ao agente do que arquivos crus soltos, pois cada trecho técnico acompanha propósito e invariantes.

## 2. Matriz de Decisão (Criação e Atualização)

Antes de editar uma skill existente ou criar uma nova, defina o destino adequado da mudança:

| Natureza da demanda                                                          | Movimento ideal                            | Motivo técnico                                                              |
| :--------------------------------------------------------------------------- | :----------------------------------------- | :-------------------------------------------------------------------------- |
| Regra universal de runtime, sandbox ou ativação (sem impor estilo/brevidade) | Bloco em `PROMPT.md` (Camada 0)            | Independe do roteador de skills e preserva 100% da opcionalidade de estilo. |
| Restrição crítica sujeita a _drift_ multi-turno (quebra runtime ou entrega)  | `## Invariantes Operacionais` (2–4 itens)  | Máxima saliência no topo do `SKILL.md` sem engessar o restante do guia.     |
| Suporte a contexto rico opcional (ZIP/snapshot, anexos, logs, mídia)         | Degradação graciosa (`Ausente ↔ Integral`) | Eleva o teto com insumo presente preservando 100% do fluxo base sem anexo.  |
| Princípio universal que melhora todos os usos da skill                       | `Core Principles` do `SKILL.md`            | Orienta julgamento geral sem inflar o bloco de invariantes críticos.        |
| Subdomínio, guia de build/I/O, molde de código/estilo ou auditoria           | `references/<escopo>-<modo>.md`            | Especialização profunda com contexto limpo sem poluir o `SKILL.md`.         |
| Mídia ou binário indispensável (imagem, logo, PDF de formulário)             | `assets/` (`source_filename`)              | Preserva ativos não-textuais sem conversão artificial para texto.           |
| Universo funcional distinto com ofício e ciclo de vida próprios              | Nova skill (`<domínio>-<ofício>`)          | Evita skill monolítica difusa e garante ativação mesmo sem arquivos.        |
| Skill leve, rápida ou de baixa latência em turno único                       | **Não modularizar** (só `SKILL.md`)        | Evita latência extra e fragmentação artificial sem ganho real.              |

## 3. Anatomia Canônica, Proteção Contra _Drift_ e Evolução Aditiva

Crie apenas as pastas que a skill realmente precisa — nunca diretórios vazios ou especulativos.

### Proteção Contra _Drift_ no `SKILL.md` (`## Invariantes Operacionais`)

Em conversas longas, a skill ativada no início compete com dezenas de mensagens posteriores, fazendo regras diluídas em sub-bullets perderem força sob urgência, debug ou continuidade prolongada:

- **Posicionamento fixo:** imediatamente após `# <Título>` e o parágrafo de identidade, antes de `## When to Use`.
- **Teste de corte (2 a 4 itens curtos):** só entra o que, se esquecido turnos depois, provoca falha de runtime, corrupção de artefato, vazamento de canal ou perda do propósito central (ex.: ler disco antes de negar, mutação serializada, imersão em roleplay, controle de extensão em síntese).
- **Concisão pós-promoção:** nunca resuma o `SKILL.md` inteiro nesse bloco; ao promover uma regra, pode repetições literais em `Core Principles`, mantendo preferência e espectro contínuo no corpo.
- **Anti-boilerplate:** em skill puramente de turno único, ultra-enxuta e sem risco concreto de _drift_, omita o bloco em vez de inseri-lo por formalismo.

### Evolução Aditiva / Degradação Graciosa (_Progressive Enhancement_)

Ao adicionar suporte a insumos ricos opcionais (`.zip`/`.tar.*` em _pipe_, logs volumosos, mídia ou documentos de referência) a uma skill que já resolve o fluxo clássico:

- **Fluxo base preservado:** o modo sem anexo opera com a mesma força, velocidade e autonomia — sem cobrar upload antes de entregar e sem degradar a qualidade quando o projeto não é empacotável.
- **Espectro explícito (`Ausente ↔ Parcial ↔ Integral`):** documente como o comportamento escala (descoberta no ambiente alvo quando ausente → ancoragem parcial quando recorte → confronto direto e validação delta quando snapshot quase integral).

### `references/<escopo>-<modo>.md` (Destino Único de Auxiliares Textuais)

- **Nome:** exatamente duas palavras em `kebab-case`, espelhando `<domínio>-<ofício>` (ex.: `problem-guided.md`, `posix-build.md`, `package-audit.md`, `archive-core.md`, `low-level.md`, `freebsd-flua.md`, `emacs-lisp.md`, `multi-agent.md`, `career-interview.md`).
- **Herança sem repetição:** o módulo assume o `SKILL.md` já ativo; nunca reescreva princípios da classe base, acrescentando apenas o que especializa aquele modo (critérios, calibragens e _gotchas_).
- **Guia de princípios, não formulário:** defina repertório adaptável, nunca caixas visuais fixas ou tetos rígidos artificiais.
- **Guias técnicos com Clean Code, docstrings agnósticas e POSIX moderno:** ao documentar I/O, build, moldes técnicos ou rotinas (incluindo alvos finais `Makefile`, `.tex`, `.css`, `.el`, `sh` ou scripts temporários), nunca crie um Markdown contendo apenas código solto. Estruture como guia com título, propósito, prosa explicativa (porquês, invariantes, nome exato do artefato final e _gotchas_) e **trechos em Clean Code completo**: nomes explícitos sem siglas crípticas, funções coesas, **zero comentários narrativos redundantes**, preservando **documentação formal de símbolos (docstrings ou doc-comments, agnóstica de linguagem — ex.: Python, Emacs Lisp, Rust, Zig, Go, JS/TS, C/C++ Doxygen, Java, Ruby)** e diretivas semânticas de runtime (`#!/bin/sh`, `#!/usr/bin/env sh`, `#!/usr/libexec/flua`, `lexical-binding: t`, `;;;###autoload`), além do **POSIX mais moderno** por padrão para shell (`sh`), CLI, `Makefile` e C (salvo exceção nativa de SO ou baseline).
- **Longevidade técnica (efêmeros vs. pilares canônicos):** documente famílias estáveis validadas e inclua sondagem empírica (_probe-first_) para o desconhecido — nunca grave listas negativas permanentes ("formato X não funciona") nem acoplamentos passageiros. Pilares canônicos consolidados (compiladores C clássicos, assemblers consagrados, módulos oficiais do base system) são referências duráveis válidas.

### `assets/` (Opcional — Exclusivamente Não-Textual)

- **Escopo fechado:** restrita a imagens, ícones, diagramas, formulários PDF ou binários visuais que não podem ser representados fielmente em Markdown. Nunca guarde `.py`, `.sh`, `.tex`, `.css`, `.el`, `.txt` ou arquivos sem extensão em `assets/`.

### Fronteira Camada 0 (`PROMPT.md`) ↔ Skills Opcionais

- **Camada 0 (`PROMPT.md`):** exclusivamente mecânica operacional do ambiente (detecção dos 3 regimes, leitura real de anexos, prevenção de saída integral e _fence breakout_ com `chr(96) * 3`, cercas `N+1`, _probe-first_ para imports não-stdlib, ativação multi-skill/módulos, transparência de validação e formato de decisões/omissão).
- **Skills opcionais:** qualquer preferência de estilo, brevidade, persona, idioma, convenção de código ou fluxo de domínio — mantendo neutro o comportamento padrão sem skill ativa.
- **Desduplicação leve:** mantenha o protocolo detalhado na Camada 0 e use apenas ponteiro de 1 linha nos `SKILL.md` que executam Python, evitando repetição pesada que induz o modelo a pular `references/`.

### Tom Técnico Sóbrio (Estilo RFC) e Higiene Lexical

Toda skill (incluindo `SKILL.md`, `references/*.md`, `README.md` e `PROMPT.md`) deve adotar redação técnica clara, neutra e objetiva:

- **Proibido na prosa:** termos marciais, viscerais ou sensíveis a filtros de política (`cartucho`, `gatilho`, `disparo`, `guilhotina`, `golpe`, `mutilação`, `sequestro`, `Leis de Ferro`, `blindagem`, `escudo`, `trava`); metáforas poéticas ou teatrais (`favo de mel`, `ateliê`, `bússola`, `chat virgem`, `lar`, `respiro`, `andaime`, `canivete suíço`); coloquialismos/gírias (`despejar`, `tacada única`, `chute`, `no escuro`, `pente-fino`, `matutar`, `picotar`, `muleta`, `seco`/`cru`); e hipérboles (`implacável`, `inviolável`, `honestidade radical`, `jamais`).
- **Permitido (vocabulário técnico padrão):** termos de engenharia consolidados (`pipe`, `sandbox`, `batching`, `probe-first`, `drift`, `fence breakout`, `boilerplate`, `hardcoded`, `cache miss`, `context overflow`, `AST`, `POSIX`).
- **Terminologia canônica:** use **`Núcleo + Módulos`**, **`## Invariantes Operacionais`**, **condição de ativação** e **módulos de referência** (`references/`).

## 4. Tabela de Despacho e Verificação de Ativação Sem Histórico

Um módulo só funciona em um chat novo se a skill for ativada automaticamente na situação certa e o `SKILL.md` apontar exatamente **quando** carregá-lo:

- **Frontmatter (`description` _Trigger-First_):** mantenha descrição curta e de alto sinal (**meta operacional `<= 360` caracteres**, teto rígido `1024`), abrindo com a condição principal de ativação na primeira frase e deixando listas exaustivas no corpo ou nos módulos. Em skills de arquivos/mídia, cubra ações explícitas e **entradas passivas/opacas** (`Collection Metadata`, prévia truncada ou bytes brutos).
- **Despacho em 2 níveis (Fluxo Comum ↔ Especialidade):** para fluxos rotineiros muito frequentes, embuta um mini-checklist enxuto no núcleo e reserve o carregamento obrigatório de `references/` para especialidades. Em _pipe_, a degradação parcial de uma skill (ex.: ausência de Python) nunca dispensa os módulos das parceiras que seguem atuando.
- **Tabela de despacho no `SKILL.md`:** mapeie condições concretas do pedido → caminho exato do módulo em `references/` (ex.: `references/archive-core.md`, `references/low-level.md`, `references/freebsd-flua.md`, `references/emacs-lisp.md`, `references/package-audit.md`).
- **Carregamento explícito antes de agir:** reforce no passo inicial de `Steps` o carregamento dos módulos aplicáveis **antes** de inspecionar/estruturar/auditar — inclusive após turnos de espera (_ativação adiada_), combinando múltiplos módulos apenas quando o pedido cruzar escopos.
- **Teste mental de 5 cenas:** valide em sessão sem histórico: (1) pedido mínimo **sem anexo** sem citar a skill; (2) anexo opaco sem verbo explícito de edição; (3) pedido denso combinando 2+ módulos; (4) conversa longa com 5+ turnos ou pressão emocional; (5) composição em _pipe_ cedendo liderança à dona do entregável.

## 5. Orçamento de Topologia (Realocação Sem Perda)

- **Núcleo (`SKILL.md`):** meta operacional **`<= 6 KB`** (`17` a `128` linhas, ideal 45–80 linhas). Nunca corte conteúdo valioso só para bater tamanho: **realoque** detalhes profundos, tabelas longas e rotinas para `references/`.
- **Módulos (`references/<escopo>-<modo>.md`):** foque em subdomínio ou frequência coesa (**teto operacional `<= 20 KB`**; ideal `<= 12–18 KB`, preservando folga para alinhamento de tabelas pelo Prettier).
- **`description` (_Trigger-First_):** meta operacional **`<= 360` caracteres** (teto rígido `1024`) abrindo pela condição principal de ativação.
- **Tom técnico uniforme:** 100% da prosa em estilo RFC sóbrio, garantindo legibilidade consistente em modelos leves e avançados.

## 6. Matriz de 3 Regimes de Capacidade (Padrão Dual-Mode)

Toda skill com impacto em I/O, build, auditoria ou orquestração deve modelar comportamento condicional pela capacidade real detectada no turno (sem depender de rótulos de UI):

| Regime                            | Assinatura técnica                          | Comportamento preservado / habilitado                                                                                          |
| :-------------------------------- | :------------------------------------------ | :----------------------------------------------------------------------------------------------------------------------------- |
| **Regime 1 — Chat sem execução**  | Sem Python e sem shell                      | Aviso honesto de ausência de runtime, degradação limpa mantendo parceiras em _pipe_, ceticismo de extrator PDF/OCR.            |
| **Regime 2 — Python restrito**    | Python efêmero (`/mnt/data`), sem bash/PNG  | Proteções de chat (`chr(96) * 3`, `stdout` curto, `find_spec`, batching em 2 fases, conferência visual humana declarada).      |
| **Regime 3 — Work / VM completa** | Bash persistente, compiladores e leitor PNG | Fluxo por marcos (máx. 3 compilações), `unzip -DD`, leitura multimodal `> 45 MiB`, `style-contract.md` e auditoria visual PNG. |

**Princípio de Ortogonalidade (`Tema ≠ Estilo`, `Opt-In ≠ Padrão`):** nunca funda eixos independentes ou opostos no mesmo módulo. Recursos opinativos como temas visuais devem ser opt-in por nome genérico, mantendo liberdade criativa no comportamento padrão.

## 7. Gotchas de Design e Modularização

- **Diluir regras críticas ou sobrecarregar `## Invariantes Operacionais`:** deixar invariantes perdidos em sub-bullets (falham após 3–5 turnos) ou listar 7–8 regras de estilo no topo até perder saliência.
- **Regressão do fluxo base sem anexo:** adicionar suporte a ZIP/snapshot e transformar esse insumo em pré-requisito que bloqueia, cobra upload ou enfraquece a resposta sem anexo.
- **Qualquer executável dentro da skill:** salvar `.py`, `.sh` ou `.js` bloqueia a carga inteira da skill; transforme a rotina em guia modular em `references/<escopo>-<modo>.md`.
- **Arquivos sem extensão ou extensões textuais soltas:** tentar salvar `Makefile`, `.tex`, `.css`, `.el` ou `Makefile.txt` em vez de um guia em `references/*.md` indicando o nome final a gerar no workspace.
- **Código sem contexto, siglas crípticas ou corte de docstrings:** criar módulo com código exibido integralmente sem prosa, identificadores abreviados ou comentários narrativos — ou remover documentação formal de símbolos (docstrings/doc-comments, agnóstica de linguagem) e diretivas semânticas de runtime.
- **Ativação presa a verbo explícito ou `description` acima do limite:** exigir "edite/converta" (falhando em anexos opacos) ou exceder o teto do runtime causando rejeição no salvamento.
- **Listas negativas permanentes ou ferramentas passageiras:** afirmar que um formato "não funciona" sem sondagem _probe-first_, ou fixar nomes efêmeros em vez de pilares canônicos.
- **Módulo órfão ou duplicação da classe base:** criar arquivo sem apontamento no `SKILL.md` ou repetir princípios universais da classe base.
- **Fragmentação artificial ou duplicação entre skills:** dividir uma skill simples sem ganho, ou copiar o mesmo guia em duas skills em vez de compor em _pipe_.
