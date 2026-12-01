# Cartucho — Blueprint de Design Modular (Núcleo + Cartuchos)

Especialização modular da `skill-architect` para projetar, evoluir, fatorar e modularizar skills no padrão **Núcleo + Cartuchos (100% Markdown)** com blindagem anti-_drift_, degradação graciosa (_Progressive Enhancement_), `description` _Trigger-First_ e realocação sem perda entre núcleo enxuto e cartuchos focados. Para auditorias, revisões proativas e checklists de validação, carregue `references/audit-protocol.md`.

## 1. Por que "Tudo Textual = Markdown"

Neste ambiente, os arquivos dentro de uma skill não são executados diretamente pelo sistema operacional nem copiados por caminho de disco — são lidos como contexto pelo modelo. Além disso, o empacotador rejeita arquivos sem extensão (`application/octet-stream`) e o runtime bloqueia a ativação inteira de qualquer skill que contenha scripts executáveis (`.py`, `.sh`, `.js`).

Padronizar **toda informação textual auxiliar em `references/*.md`** elimina falhas de carregamento, evita extensões artificiais e entrega mais contexto ao agente do que arquivos crus soltos (porque cada trecho técnico vem acompanhado da explicação do seu propósito e dos seus invariantes).

## 2. Matriz de Decisão (Criação e Atualização)

Ao receber uma nova demanda ou evolução de uma skill existente, decida o destino cirúrgico antes de editar:

| Natureza da demanda                                                                                                                                                                                                                                                                       | Movimento ideal                                                               | Por quê                                                                                                                                             |
| :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trava fatal sujeita a _drift_ multi-turno (quebra runtime, corrompe entrega ou destrói o propósito central se esquecida turnos depois)                                                                                                                                                    | Elevar para `## Leis de Ferro` no topo do `SKILL.md` (teto: 2–4 itens)        | Garante máxima saliência na janela de atenção sem transformar o resto do `SKILL.md` em lista rígida.                                                |
| Evolução para aproveitar contexto rico opcional (ZIP/snapshot, anexos, logs, mídia)                                                                                                                                                                                                       | Evoluir por **Degradação Graciosa** (espectro `Ausente ↔ Parcial ↔ Integral`) | Eleva o teto quando o insumo está presente preservando 100% do piso clássico sem exigir anexo nem travar o uso direto.                              |
| Princípio universal que melhora **todos** os usos da skill                                                                                                                                                                                                                                | Evoluir `Core Principles` do `SKILL.md`                                       | Pertence à classe base; deve orientar julgamento sem inflar as travas fatais.                                                                       |
| Subdomínio, modo profundo, guia de build/infra, protocolo de I/O de pacotes, molde de código/estilo ou rotina determinística de auditoria (ex.: listas de exercícios, `Makefile` POSIX, I/O de arquivos compactados, auditoria de entregas, baixo nível, Emacs Lisp, `flua`, entrevistas) | Criar ou atualizar `references/<escopo>-<modo>.md`                            | Entrega alta especialização "de primeira" com contexto e trechos limpos em Markdown, sem poluir o `SKILL.md` nem acionar bloqueios de runtime/MIME. |
| Mídia ou binário de referência indispensável (imagem, logo, PDF de formulário ou anexo do Drive)                                                                                                                                                                                          | Adicionar em `assets/` (usando `source_filename` se vier de anexo do usuário) | Preserva ativos genuinamente não-textuais sem tentar convertê-los artificialmente em texto.                                                         |
| Universo funcional distinto, com ofício e ciclo de vida próprios (ex.: engenharia de código separada de I/O de artefatos)                                                                                                                                                                 | Criar nova skill (`<domínio>-<ofício>`)                                       | Evita transformar uma skill em canivete suíço confuso e garante disparo orgânico mesmo fora de contextos de arquivo.                                |
| Skill leve, rápida ou de resposta imediata em baixa latência                                                                                                                                                                                                                              | **Não modularizar** (manter só `SKILL.md`)                                    | Evita latência extra e fragmentação artificial sem ganho real.                                                                                      |

## 3. Anatomia da Árvore Canônica, Blindagem Anti-_Drift_ e Evolução Aditiva

Crie apenas as pastas que a skill realmente precisa — nunca diretórios vazios ou especulativos.

### Blindagem Anti-_Drift_ no `SKILL.md` (`## Leis de Ferro`)

Em conversas longas, a skill ativada no Turno 1 compete com dezenas de mensagens posteriores, fazendo regras enterradas em sub-bullets perderem força justamente quando o usuário entra em modo urgência, debug ou continuidade prolongada.

- **Posicionamento fixo:** imediatamente após `# <Título>` e o parágrafo de identidade, antes de `## When to Use`.
- **Teste da guilhotina (2 a 4 itens curtos no máximo):** só entra o que, se esquecido turnos depois, provoca falha grave de runtime, corrupção de artefato, vazamento de canal ou colapso do propósito central da skill (ex.: ler disco antes de negar, escudo anti-despejo, mutação serializada, trava de imersão em roleplay, teto rígido anti-inflação numa lente de síntese onde o texto tende a crescer aos poucos).
- **Regra anti-inflação e poda pós-promoção:** nunca resuma o `SKILL.md` inteiro em `Leis de Ferro` e, ao promover uma regra para o topo, pode repetições literais em `Core Principles` (deixando o topo com a trava curta e o corpo apenas com o _porquê_ e os espectros). Se um item descreve preferência, estilo ou espectro contínuo, ele pertence a `Core Principles`.
- **Trava anti-boilerplate:** se a skill for puramente de turno único, já ultra-enxuta e sem histórico ou risco concreto de _drift_, omita o bloco em vez de inseri-lo por formalismo.

### Evolução Aditiva / Degradação Graciosa (_Progressive Enhancement_)

Quando uma skill que já resolve bem um fluxo clássico (ex.: briefing falado, dúvida direta no chat, rascunho textual) recebe suporte a insumos ricos opcionais (ex.: `.zip`/`.tar.*` de projeto em _pipe_, logs volumosos, mídia ou documentos de referência):

- **Piso clássico inviolável:** o modo sem anexo continua operando exatamente com a mesma força, velocidade e autonomia — zero travas pedindo anexo antes de entregar e zero degradação de qualidade por falta de upload (projetos podem exceder limites da interface ou simplesmente não ser empacotáveis).
- **Espectro explícito (`Ausente ↔ Parcial ↔ Integral`):** documente como o comportamento escala conforme o que chega no turno (descoberta completa na ponta quando ausente → ancoragem parcial quando recorte → confronto direto + validação delta quando snapshot quase integral).

### `references/<escopo>-<modo>.md` (Único Lar Textual Auxiliar)

- **Nome:** exatamente duas palavras em `kebab-case`, espelhando o padrão `<domínio>-<ofício>` do ecossistema (ex.: `problem-guided.md`, `posix-build.md`, `delivery-audit.md`, `archive-io.md`, `low-level.md`, `freebsd-flua.md`, `emacs-lisp.md`, `multi-agent.md`, `career-interview.md`).
- **Herança sem repetição:** o cartucho assume que o `SKILL.md` já está ativo. Nunca reescreva princípios da classe base — acrescente apenas o que especializa aquele modo (ingredientes combináveis, critérios de decisão, calibragens próprias e _gotchas_ específicos).
- **Continua sendo bússola, não formulário:** mesmo mais específico que o `SKILL.md`, o cartucho define repertório adaptável, nunca caixas visuais fixas ou tetos rígidos artificiais.
- **Guias técnicos com Clean Code integral, docstrings idiomáticas e POSIX moderno:** quando um cartucho documentar I/O, build, moldes técnicos, linguagens ou rotinas determinísticas (incluindo alvos que no pacote final do usuário serão `Makefile`, `.tex`, `.css`, `.el`, scripts `sh` ou código temporário no workspace), **nunca** crie um Markdown contendo apenas um bloco de código solto. Estruture-o como guia elaborado: título claro, descrição do propósito, seções em prosa explicando cada parte (porquês, invariantes, variações, nome exato do artefato final a gerar e _gotchas_) acompanhadas de **trechos em Clean Code completo** — nomes explícitos sem abreviações crípticas, funções coesas, **zero comentários-muleta** (preservando docstrings idiomáticas de contrato em Python/Emacs Lisp/Lisp e diretivas semânticas de runtime como `#!/bin/sh`, `#!/usr/libexec/flua`, `lexical-binding: t` e `;;;###autoload`) e **POSIX mais moderno** por padrão para shell (`sh`), CLI, `Makefile` e C (salvo exceção explícita de recurso próprio de SO ou ambiente).
- **Longevidade técnica (efêmeros vs. pilares canônicos):** em cartuchos que lidam com formatos ou ferramentas, documente as famílias técnicas estáveis efetivamente validadas e inclua sondagem empírica (_probe-first_) para o desconhecido — nunca grave listas negativas permanentes ("formato X não funciona") nem acoplamentos a ferramentas passageiras da moda. Por outro lado, **pilares canônicos consolidados por décadas** (como compiladores C clássicos, assemblers consagrados ou módulos oficiais do base system de um SO) são referências duráveis válidas, sempre mantendo abertura para evolução futura.

### `assets/` (Opcional — Estritamente Não-Textual)

- **Escopo fechado:** restrita a imagens, ícones, diagramas, formulários PDF ou arquivos binários/visuais compartilhados pelo usuário que não podem ser representados fielmente em Markdown.
- **Proibição de código/texto solto:** nunca use `assets/` como atalho para guardar `.py`, `.sh`, `.tex`, `.css`, `.el`, `.txt` ou arquivos sem extensão.

## 4. Tabela de Despacho e Checagem de Disparo a Frio

Um cartucho só funciona em um chat novo se a skill disparar sozinha na situação certa e o `SKILL.md` apontar exatamente **quando** carregá-lo:

- **Frontmatter (`description` concisa dentro do teto vigente do runtime):** concentre alto sinal mantendo a descrição curta e respirável, com folga abaixo do limite aplicado pela plataforma (teto rígido da plataforma observado em 1024 caracteres, mas **meta operacional _Trigger-First_ `<= 360` caracteres** abrindo com o gatilho real na primeira frase e deixando listas exaustivas de extensões/ferramentas no miolo da skill ou nos cartuchos). Em skills ligadas a arquivos, pacotes ou mídias, cubra tanto ações explícitas (_editar, converter, reempacotar_) quanto **gatilhos de entrada passiva/opaca** (quando o usuário apenas anexa um pacote ou binário pedindo debug, análise ou confirmação de leitura, e a prévia inline vem truncada, como `Collection Metadata` ou em bytes brutos).
- **Tabela de despacho no `SKILL.md`:** mapeie gatilhos concretos do pedido → caminho exato do cartucho em `references/` (ex.: `references/archive-io.md`, `references/low-level.md`, `references/freebsd-flua.md`, `references/emacs-lisp.md`, `references/delivery-audit.md`).
- **Carregamento explícito antes de agir:** reforce no passo inicial de `Steps` a instrução de carregar o(s) cartucho(s) aplicável(is) **antes** de inspecionar/estruturar/auditar — inclusive após turnos de espera (_ativação adiada_) e permitindo combinar múltiplos cartuchos quando o pedido cruzar escopos sem carregar tudo indiscriminadamente.
- **Teste mental de 5 cenas (antes de salvar):** verifique se a skill acertaria num chat virgem em: (1) pedido mínimo/informal **sem anexo** e sem citar o nome da skill (confirmando piso clássico intacto); (2) anexo opaco ou prévia truncada sem verbo explícito de edição (quando aplicável); (3) pedido denso que exige combinar 2+ cartuchos; (4) conversa longa com 5+ turnos ou pressão emocional (resistência a _drift_); (5) composição em _pipe_ cedendo liderança à skill dona do entregável final.

## 5. Orçamento de Topologia (Realocação Sem Perda)

- **Núcleo (`SKILL.md`):** meta operacional **`<= 6 KB`** (`<= 128` linhas, ideal 45–80 linhas) — funciona como hub de identidade, `Leis de Ferro`, disparo, despacho e fluxo. Nunca corte conteúdo valioso só para bater meta de tamanho: **realoque** detalhes profundos, tabelas longas e rotinas para cartuchos cirúrgicos em `references/`.
- **Cartuchos (`references/<escopo>-<modo>.md`):** foque cada cartucho em um subdomínio ou frequência de uso coesa (ideal `<= 12–20 KB`; quando um cartucho passa de ~25 KB misturando caso comum + caso raro, fatiar em dois cartuchos economiza milhares de tokens em todo turno comum).
- **`description` (_Trigger-First_):** meta operacional **`<= 360` caracteres** (teto duro da plataforma 1024) iniciando pelo gatilho real de ativação para maximizar disparo automático sem `@` e minimizar o imposto fixo de contexto em todos os chats.

## 6. Gotchas de Design e Modularização

- **Soterrar travas fatais ou inflar `## Leis de Ferro`:** Deixar invariantes críticos diluídos em sub-bullets (onde falham após 3–5 turnos de conversa) — ou, no extremo oposto, listar 7–8 regras de estilo no bloco `Leis de Ferro` até ele perder saliência por completo.
- **Regressão do piso clássico em evoluções aditivas:** Adicionar suporte a ZIP/snapshot ou anexos e transformar esse insumo em pré-requisito que trava, cobra upload ou enfraquece a resposta quando o usuário opera sem anexo.
- **Qualquer executável dentro da skill:** Salvar `.py`, `.sh`, `.js` (mesmo "só como exemplo") bloqueia a carga inteira da skill no ambiente; transforme a rotina em guia modular em `references/<escopo>-<modo>.md`.
- **Arquivos sem extensão ou extensões textuais soltas/artificiais:** Tentar salvar `Makefile` cru, `.tex`/`.css`/`.el` avulso ou inventar `.txt` falso (como `Makefile.txt`) em vez de criar um guia em `references/*.md` especificando o nome final a gerar no workspace.
- **Markdown "bloco de código seco", código críptico ou banimento cego de docstrings:** Criar arquivo em `references/*.md` com código despejado sem prosa, identificadores abreviados ou comentários-muleta — ou, no extremo oposto, cortar docstrings idiomáticas de contrato (Python, Emacs Lisp, Lisp) e diretivas semânticas de runtime.
- **Gatilho dependente de verbo explícito ou `description` estourada:** Escrever `description` que só ativa com "edite/converta" (falhando diante de anexos opacos em pedidos de debug/leitura) ou ultrapassar o teto vigente do runtime causando rejeição no salvamento.
- **Listas negativas permanentes ou ferramentas passageiras hardcoded:** Declarar no cartucho que tal formato "não funciona" (em vez de sondar o ambiente _probe-first_) ou engessar nomes efêmeros da moda — diferenciando-os sempre dos pilares canônicos estáveis.
- **Cartucho órfão ou duplicação da classe base:** Criar arquivo auxiliar sem apontamento claro no `SKILL.md`, ou repetir nele os princípios universais da classe base.
- **Overengineering por estética ou duplicação entre skills:** Fatiar uma skill relâmpago sem necessidade, ou copiar o mesmo guia técnico em duas skills diferentes em vez de compor em _pipe_.
