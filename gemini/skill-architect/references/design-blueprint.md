# Módulo — Blueprint de Design Modular (Núcleo + Módulos)

Especialização modular da `skill-architect` para projetar, evoluir, fatorar e modularizar skills no padrão **Núcleo + Módulos (100% Markdown)** com proteção contra _drift_, degradação graciosa (_Progressive Enhancement_), `description` _Trigger-First_ e realocação sem perda entre núcleo enxuto e módulos focados. Para auditorias, revisões proativas e checklists de validação, carregue `references/audit-protocol.md`.

## 1. Por que "Tudo Textual = Markdown"

Neste ambiente, os arquivos dentro de uma skill não são executados diretamente pelo sistema operacional nem copiados por caminho de disco — são lidos como contexto pelo modelo. Além disso, o empacotador rejeita arquivos sem extensão (`application/octet-stream`) e o runtime bloqueia a ativação inteira de qualquer skill que contenha scripts executáveis (`.py`, `.sh`, `.js`).

Padronizar **toda informação textual auxiliar em `references/*.md`** elimina falhas de carregamento, evita extensões artificiais e entrega mais contexto ao agente do que arquivos crus soltos (porque cada trecho técnico vem acompanhado da explicação do seu propósito e dos seus invariantes).

## 2. Matriz de Decisão (Criação e Atualização)

Ao receber uma nova demanda ou evolução de uma skill existente, decida o destino adequado antes de editar:

| Natureza da demanda                                                                                                                                                                                                                                                                       | Movimento ideal                                                                   | Por quê                                                                                                                                                       |
| :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Regra universal de ambiente de execução, sandbox ou ativação que precisa valer em 100% dos chats sem impor estilo/brevidade                                                                                                                                                               | Adicionar bloco autocontido em `PROMPT.md` (Camada 0 global)                      | Evita depender do roteador para evitar falhas mecânicas de ambiente, preservando 100% da opcionalidade das skills.                                            |
| Restrição crítica sujeita a _drift_ multi-turno (quebra runtime, corrompe entrega ou compromete o propósito central se esquecida turnos depois)                                                                                                                                           | Elevar para `## Invariantes Operacionais` no topo do `SKILL.md` (teto: 2–4 itens) | Garante máxima saliência na janela de atenção sem transformar o resto do `SKILL.md` em lista rígida.                                                          |
| Evolução para aproveitar contexto rico opcional (ZIP/snapshot, anexos, logs, mídia)                                                                                                                                                                                                       | Evoluir por **Degradação Graciosa** (espectro `Ausente ↔ Parcial ↔ Integral`)     | Eleva o teto quando o insumo está presente preservando 100% do fluxo base sem anexo sem exigir anexo nem bloquear o uso direto.                               |
| Princípio universal que melhora **todos** os usos da skill                                                                                                                                                                                                                                | Evoluir `Core Principles` do `SKILL.md`                                           | Pertence à classe base; deve orientar julgamento sem inflar as regras críticas.                                                                               |
| Subdomínio, modo profundo, guia de build/infra, protocolo de I/O de pacotes, molde de código/estilo ou rotina determinística de auditoria (ex.: listas de exercícios, `Makefile` POSIX, I/O de arquivos compactados, auditoria de entregas, baixo nível, Emacs Lisp, `flua`, entrevistas) | Criar ou atualizar `references/<escopo>-<modo>.md`                                | Entrega alta especialização "na primeira tentativa" com contexto e trechos limpos em Markdown, sem poluir o `SKILL.md` nem acionar bloqueios de runtime/MIME. |
| Mídia ou binário de referência indispensável (imagem, logo, PDF de formulário ou anexo do Drive)                                                                                                                                                                                          | Adicionar em `assets/` (usando `source_filename` se vier de anexo do usuário)     | Preserva ativos genuinamente não-textuais sem tentar convertê-los artificialmente em texto.                                                                   |
| Universo funcional distinto, com ofício e ciclo de vida próprios (ex.: engenharia de código separada de I/O de artefatos)                                                                                                                                                                 | Criar nova skill (`<domínio>-<ofício>`)                                           | Evita transformar uma skill em skill monolítica de escopo difuso e garante ativação automática mesmo fora de contextos de arquivo.                            |
| Skill leve, rápida ou de resposta imediata em baixa latência                                                                                                                                                                                                                              | **Não modularizar** (manter só `SKILL.md`)                                        | Evita latência extra e fragmentação artificial sem ganho real.                                                                                                |

## 3. Anatomia da Árvore Canônica, Proteção Contra _Drift_ e Evolução Aditiva

Crie apenas as pastas que a skill realmente precisa — nunca diretórios vazios ou especulativos.

### Proteção Contra _Drift_ no `SKILL.md` (`## Invariantes Operacionais`)

Em conversas longas, a skill ativada no Turno 1 compete com dezenas de mensagens posteriores, fazendo regras diluídas em sub-bullets perderem força justamente quando o usuário entra em modo urgência, debug ou continuidade prolongada.

- **Posicionamento fixo:** imediatamente após `# <Título>` e o parágrafo de identidade, antes de `## When to Use`.
- **Teste de corte (2 a 4 itens curtos no máximo):** só entra o que, se esquecido turnos depois, provoca falha grave de runtime, corrupção de artefato, vazamento de canal ou perda do propósito central da skill (ex.: ler disco antes de negar, restrição contra saída integral, mutação serializada, restrição de imersão em roleplay, teto rígido de controle de extensão numa lente de síntese onde o texto tende a crescer aos poucos).
- **Regra de concisão e remoção pós-promoção:** nunca resuma o `SKILL.md` inteiro em `Invariantes Operacionais` e, ao promover uma regra para o topo, pode repetições literais em `Core Principles` (deixando o topo com a restrição curta e o corpo apenas com o _porquê_ e os espectros). Se um item descreve preferência, estilo ou espectro contínuo, ele pertence a `Core Principles`.
- **Regra anti-boilerplate:** se a skill for puramente de turno único, já ultra-enxuta e sem histórico ou risco concreto de _drift_, omita o bloco em vez de inseri-lo por formalismo.

### Evolução Aditiva / Degradação Graciosa (_Progressive Enhancement_)

Quando uma skill que já resolve bem um fluxo clássico (ex.: briefing falado, dúvida direta no chat, rascunho textual) recebe suporte a insumos ricos opcionais (ex.: `.zip`/`.tar.*` de projeto em _pipe_, logs volumosos, mídia ou documentos de referência):

- **Compatibilidade preservada no modo sem anexo:** o modo sem anexo continua operando exatamente com a mesma força, velocidade e autonomia — sem bloqueios pedindo anexo antes de entregar e zero degradação de qualidade por falta de upload (projetos podem exceder limites da interface ou simplesmente não ser empacotáveis).
- **Espectro explícito (`Ausente ↔ Parcial ↔ Integral`):** documente como o comportamento escala conforme o que chega no turno (descoberta completa no ambiente alvo quando ausente → ancoragem parcial quando recorte → confronto direto + validação delta quando snapshot quase integral).

### `references/<escopo>-<modo>.md` (Destino Único de Arquivos Textuais Auxiliares)

- **Nome:** exatamente duas palavras em `kebab-case`, espelhando o padrão `<domínio>-<ofício>` do ecossistema (ex.: `problem-guided.md`, `posix-build.md`, `package-audit.md`, `archive-core.md`, `low-level.md`, `freebsd-flua.md`, `emacs-lisp.md`, `multi-agent.md`, `career-interview.md`).
- **Herança sem repetição:** o módulo assume que o `SKILL.md` já está ativo. Nunca reescreva princípios da classe base — acrescente apenas o que especializa aquele modo (ingredientes combináveis, critérios de decisão, calibragens próprias e _gotchas_ específicos).
- **Continua sendo guia de princípios, não formulário:** mesmo mais específico que o `SKILL.md`, o módulo define repertório adaptável, nunca caixas visuais fixas ou tetos rígidos artificiais.
- **Guias técnicos com Clean Code integral, docstrings idiomáticas e POSIX moderno:** quando um módulo documentar I/O, build, moldes técnicos, linguagens ou rotinas determinísticas (incluindo alvos que no pacote final do usuário serão `Makefile`, `.tex`, `.css`, `.el`, scripts `sh` ou código temporário no workspace), **nunca** crie um Markdown contendo apenas um bloco de código solto. Estruture-o como guia elaborado: título claro, descrição do propósito, seções em prosa explicando cada parte (porquês, invariantes, variações, nome exato do artefato final a gerar e _gotchas_) acompanhadas de **trechos em Clean Code completo** — nomes explícitos sem abreviações crípticas, funções coesas, **zero comentários redundantes** (preservando docstrings idiomáticas de contrato em Python/Emacs Lisp/Lisp e diretivas semânticas de runtime como `#!/bin/sh`, `#!/usr/libexec/flua`, `lexical-binding: t` e `;;;###autoload`) e **POSIX mais moderno** por padrão para shell (`sh`), CLI, `Makefile` e C (salvo exceção explícita de recurso próprio de SO ou ambiente).
- **Longevidade técnica (efêmeros vs. pilares canônicos):** em módulos que lidam com formatos ou ferramentas, documente as famílias técnicas estáveis efetivamente validadas e inclua sondagem empírica (_probe-first_) para o desconhecido — nunca grave listas negativas permanentes ("formato X não funciona") nem acoplamentos a ferramentas passageiras da moda. Por outro lado, **pilares canônicos consolidados por décadas** (como compiladores C clássicos, assemblers consagrados ou módulos oficiais do base system de um SO) são referências duráveis válidas, sempre mantendo abertura para evolução futura.

### `assets/` (Opcional — Exclusivamente Não-Textual)

- **Escopo fechado:** restrita a imagens, ícones, diagramas, formulários PDF ou arquivos binários/visuais compartilhados pelo usuário que não podem ser representados fielmente em Markdown.
- **Proibição de código/texto solto:** nunca use `assets/` como atalho para guardar `.py`, `.sh`, `.tex`, `.css`, `.el`, `.txt` ou arquivos sem extensão.

### Fronteira Camada 0 (`PROMPT.md`) ↔ Skills Opcionais

Separe claramente o que pertence às instruções globais da conta (`PROMPT.md`, adicionadas como itens independentes em _Suas instruções para o Gemini_) do que pertence às skills:

- **Pertence à Camada 0 (`PROMPT.md`):** exclusivamente física operacional do ambiente (leitura real de anexos no disco antes de negar, prevenção de saída integral e de _fence breakout_ com `chr(96) * 3`, _probe-first_ para imports não-stdlib, ativação automática multi-skill/módulos e transparência de validação).
- **Pertence exclusivamente às skills opcionais:** qualquer preferência de estilo, brevidade, persona, idioma, convenção de código ou fluxo de domínio — garantindo que o comportamento padrão permaneça neutro quando a skill não estiver ativa.
- **Desduplicação leve (fonte única + ponteiro curto):** mantenha o protocolo detalhado na Camada 0 e use apenas um ponteiro de 1 linha nos `SKILL.md` que executam Python — evitando repetição pesada que induz o modelo a pular `references/`, mas preservando resiliência se algum bloco da Camada 0 for desativado.

### Tom Técnico Sóbrio (Estilo RFC) e Higiene Lexical

Toda skill criada ou atualizada (incluindo `SKILL.md`, `references/*.md`, `README.md` e `PROMPT.md`) deve adotar redação técnica clara, neutra e objetiva:

- **Proibido na prosa:** termos marciais, viscerais ou que geram falsos positivos em filtros de política da plataforma (`cartucho`, `gatilho`, `disparo`, `guilhotina`, `golpe`, `mutilação`, `sequestro`, `Leis de Ferro`, `blindagem`, `escudo`, `trava`); metáforas poéticas ou teatrais (`favo de mel`, `ateliê`, `bússola`, `chat virgem`, `lar`, `respiro`, `andaime`, `canivete suíço`); coloquialismos/gírias (`despejar`, `tacada única`, `chute`, `no escuro`, `pente-fino`, `matutar`, `picotar`, `muleta`, `seco`/`cru`); e hipérboles (`implacável`, `inviolável`, `honestidade radical`, `jamais`).
- **Permitido (vocabulário técnico padrão):** termos consolidados de engenharia que aumentam precisão (`pipe`, `sandbox`, `batching`, `probe-first`, `drift`, `fence breakout`, `boilerplate`, `hardcoded`, `cache miss`, `context overflow`, `AST`, `POSIX`).
- **Terminologia canônica do ecossistema:** use sempre **`Núcleo + Módulos`**, **`## Invariantes Operacionais`**, **condição de ativação** e **módulos de referência** (`references/`).

## 4. Tabela de Despacho e Verificação de Ativação Sem Histórico

Um módulo só funciona em um chat novo se a skill ser ativada automaticamente na situação certa e o `SKILL.md` apontar exatamente **quando** carregá-lo:

- **Frontmatter (`description` concisa dentro do teto vigente do runtime):** concentre alto sinal mantendo a descrição curta e respirável, com folga abaixo do limite aplicado pela plataforma (teto rígido da plataforma observado em 1024 caracteres, mas **meta operacional _Trigger-First_ `<= 360` caracteres** abrindo com a condição principal de ativação na primeira frase e deixando listas exaustivas de extensões/ferramentas no miolo da skill ou nos módulos). Em skills ligadas a arquivos, pacotes ou mídias, cubra tanto ações explícitas (_editar, converter, reempacotar_) quanto **condições de ativação para entradas passivas/opacas** (quando o usuário apenas anexa um pacote ou binário pedindo debug, análise ou confirmação de leitura, e a prévia inline vem truncada, como `Collection Metadata` ou em bytes brutos).
- **Despacho em 2 níveis (Fluxo Comum no Núcleo ↔ Especialidade Obrigatória):** quando uma skill tiver um fluxo rotineiro muito frequente (ex.: `.zip` simples ou edição rotineira de CI/config), embuta um mini-checklist enxuto no núcleo para economizar 1 rodada de tool call e reserve o carregamento obrigatório de `references/` para domínios especializados (ex.: codecs `.zst`/`.lz4`, TAR complexo, LaTeX/PDF, C/Assembly, `flua`, Elisp). Em composição multi-skill (_pipe_), explicite que a degradação parcial de uma skill (ex.: ausência de Python na sessão) nunca dispensa o carregamento dos módulos das skills parceiras que permanecem atuando.
- **Tabela de despacho no `SKILL.md`:** mapeie condições concretas do pedido → caminho exato do módulo em `references/` (ex.: `references/archive-core.md`, `references/low-level.md`, `references/freebsd-flua.md`, `references/emacs-lisp.md`, `references/package-audit.md`).
- **Carregamento explícito antes de agir:** reforce no passo inicial de `Steps` a instrução de carregar o(s) módulo(s) aplicável(is) **antes** de inspecionar/estruturar/auditar — inclusive após turnos de espera (_ativação adiada_) e permitindo combinar múltiplos módulos quando o pedido cruzar escopos sem carregar tudo indiscriminadamente.
- **Teste mental de 5 cenas (antes de salvar):** verifique se a skill acertaria em uma sessão nova sem histórico em: (1) pedido mínimo/informal **sem anexo** e sem citar o nome da skill (confirmando fluxo base sem anexo intacto); (2) anexo opaco ou prévia truncada sem verbo explícito de edição (quando aplicável); (3) pedido denso que exige combinar 2+ módulos; (4) conversa longa com 5+ turnos ou pressão emocional (resistência a _drift_); (5) composição em _pipe_ cedendo liderança à skill dona do entregável final.

## 5. Orçamento de Topologia (Realocação Sem Perda)

- **Núcleo (`SKILL.md`):** meta operacional **`<= 6 KB`** (`<= 128` linhas, ideal 45–80 linhas) — funciona como hub de identidade, `Invariantes Operacionais`, ativação, despacho e fluxo. Nunca corte conteúdo valioso só para bater meta de tamanho: **realoque** detalhes profundos, tabelas longas e rotinas para módulos focados em `references/`.
- **Módulos (`references/<escopo>-<modo>.md`):** foque cada módulo em um subdomínio ou frequência de uso coesa (ideal `<= 12–20 KB`; quando um módulo passa de ~25 KB misturando caso comum + caso raro, dividir em dois módulos economiza milhares de tokens em todo turno comum).
- **`description` (_Trigger-First_):** meta operacional **`<= 360` caracteres** (teto duro da plataforma 1024) iniciando pela condição principal de ativação para maximizar ativação automática sem `@` e minimizar o imposto fixo de contexto em todos os chats.

- **Tom técnico uniforme:** mantenha 100% da prosa em estilo técnico sóbrio (RFC), livre de metáforas literárias, gírias e vocabulário sensível a filtros de política — preservando legibilidade tanto para humanos quanto para roteamento e execução em modelos leves ou avançados.

## 6. Gotchas de Design e Modularização

- **Diluir regras críticas ou sobrecarregar `## Invariantes Operacionais`:** Deixar invariantes críticos diluídos em sub-bullets (onde falham após 3–5 turnos de conversa) — ou, no extremo oposto, listar 7–8 regras de estilo no bloco `Invariantes Operacionais` até ele perder saliência por completo.
- **Regressão do fluxo base sem anexo em evoluções aditivas:** Adicionar suporte a ZIP/snapshot ou anexos e transformar esse insumo em pré-requisito que restrição, cobra upload ou enfraquece a resposta quando o usuário opera sem anexo.
- **Qualquer executável dentro da skill:** Salvar `.py`, `.sh`, `.js` (mesmo "só como exemplo") bloqueia a carga inteira da skill no ambiente; transforme a rotina em guia modular em `references/<escopo>-<modo>.md`.
- **Arquivos sem extensão ou extensões textuais soltas/artificiais:** Tentar salvar `Makefile` sem extensão, `.tex`/`.css`/`.el` avulso ou inventar `.txt` falso (como `Makefile.txt`) em vez de criar um guia em `references/*.md` especificando o nome final a gerar no workspace.
- **Markdown "bloco de código sem contexto", código críptico ou remoção indiscriminada de docstrings:** Criar arquivo em `references/*.md` com código exibe integralmentedo sem prosa, identificadores abreviados ou comentários redundantes — ou, no extremo oposto, cortar docstrings idiomáticas de contrato (Python, Emacs Lisp, Lisp) e diretivas semânticas de runtime.
- **Condição de ativação dependente de verbo explícito ou `description` acima do limite:** Escrever `description` que só ativa com "edite/converta" (falhando diante de anexos opacos em pedidos de debug/leitura) ou ultrapassar o teto vigente do runtime causando rejeição no salvamento.
- **Listas negativas permanentes ou ferramentas passageiras hardcoded:** Declarar no módulo que tal formato "não funciona" (em vez de sondar o ambiente _probe-first_) ou fixar nomes efêmeros da moda — diferenciando-os sempre dos pilares canônicos estáveis.
- **Módulo órfão ou duplicação da classe base:** Criar arquivo auxiliar sem apontamento claro no `SKILL.md`, ou repetir nele os princípios universais da classe base.
- **Overengineering por estética ou duplicação entre skills:** Fragmentar uma skill simples sem necessidade, ou copiar o mesmo guia técnico em duas skills diferentes em vez de compor em _pipe_.

## Matriz de 3 Regimes de Capacidade (Padrão Dual-Mode)

Toda skill com impacto em I/O, build, auditoria ou orquestração deve modelar comportamento condicional por capacidade real detectada no turno (sem depender de rótulos de UI):

| Regime                                 | Assinatura técnica                                                                                               | Comportamento preservado / habilitado                                                                                                                                      |
| :------------------------------------- | :--------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Regime 1 — Chat sem execução**       | Sem Python e sem shell                                                                                           | Aviso honesto de ausência de runtime, degradação limpa mantendo módulos de skills parceiras, auditoria inline com ceticismo de extrator PDF/OCR.                           |
| **Regime 2 — Sandbox Python restrito** | Python efêmero (`/mnt/data`), sem bash persistente nem leitor visual PNG                                         | 100% das proteções de Chat Normal (`chr(96) * 3`, `stdout` curto, `find_spec`, batching em 2 fases, conferência visual humana declarada).                                  |
| **Regime 3 — Work / VM completa**      | Bash persistente, filesystem local, compiladores (`lualatex`, `make`, Chromium, `pdftoppm`) e leitura visual PNG | Fluxo por marcos (máx. 3 compilações), `unzip -DD`, leitura multimodal para anexos `> 45 MiB`, `style-contract.md` anti-compactação e auditoria visual obrigatória em PNG. |

**Princípio de Ortogonalidade (`Tema ≠ Estilo`, `Opt-In ≠ Padrão`):** nunca funda eixos independentes (ou opostos) no mesmo módulo de `references/`. Recursos opinativos como temas visuais devem ser opt-in por nome genérico, mantendo a liberdade criativa no comportamento padrão.
