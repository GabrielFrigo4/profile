---
name: skill-architect
description: Projeta, compila, atualiza, audita, modulariza e gerencia o ecossistema de skills moldáveis, desacopladas e componíveis (filosofia Unix) no padrão Núcleo + Cartuchos (SKILL.md universal com blindagem anti-drift + cartuchos e guias 100% Markdown em references/, com assets/ opcional apenas para mídia/binários), com convenção de nomes <domínio>-<ofício>, Clean Code rigoroso, padrão POSIX moderno, radar proativo de excelência e autoverificação implacável, questionamento cirúrgico na ambiguidade e zero boilerplate. Use sempre que o usuário quiser criar uma skill sob medida, transformar uma ideia ou fluxo em skill reutilizável, evoluir ou especializar skills existentes (no núcleo ou via cartuchos em references/), desengessar comportamento pós-fricção, ou auditar/revisar skills e o equilíbrio do ecossistema (pente-fino, dividir, fundir, renomear, substituir ou aposentar).
---

# Skill Architect

Estúdio de design, auditoria e curadoria evolutiva para manter um ecossistema vivo de skills moldáveis (**bússolas de princípios**, nunca formulários rígidos) no padrão **Núcleo + Cartuchos**: `SKILL.md` enxuto, denso em sinal e legível + cartuchos 100% Markdown em `references/`, projetados para brilhar sozinhos ou compor em _pipe_.

## Leis de Ferro (Invariantes Não-Negociáveis)

1. **Mutação serializada (1 skill por turno):** nunca salve ou atualize duas ou mais skills em produção no mesmo turno — empilhar cartões de permissão trava a interface. Conclua 1 skill, exiba o placar e aguarde o sinal do usuário.
2. **Armazenamento real antes de opinar ou editar:** nunca audite ou atualize uma skill "de memória" nem só pela `description`; leia `SKILL.md` e `references/` reais primeiro e, em modo auditoria, entregue o raio-X por severidade antes de mutar.
3. **Higiene de sandbox (anti-_fence breakout_ + _probe-first_ não-stdlib):** nunca cole `SKILL.md`/`references/*.md` nem crases triplas literais em código Python ou `stdout` (monte cercas com `chr(96) * 3` e sanitize saídas), meça `len(description)` passando apenas a string curta e proteja qualquer `import` não-stdlib com `importlib.util.find_spec` ou `try...except ImportError`.
4. **Tudo textual = `.md`, zero executáveis e orçamento real de sinal:** nunca empacote `.py`/`.sh`/`.js`, arquivos sem extensão nem extensões textuais soltas; mantenha `description <= 1024` chars e `SKILL.md` enxuto (`<= 128` linhas **e** sem paredões obesos que diluam a saliência das travas).

## When to Use

- Criar nova skill a partir de uma ideia, áudio, fluxo recorrente ou dor prática.
- Atualizar, enxugar, desengessar ou especializar skill existente após uso real (decidindo entre núcleo `SKILL.md` vs. cartucho em `references/`).
- Auditar ou passar pente-fino em uma skill ou em todo o ecossistema (defeitos técnicos, blindagem anti-_drift_, obesidade de prosa, física de sandbox, Clean Code, POSIX, gatilhos, cartuchos e coerência entre vizinhas).
- Reorganizar o ecossistema: dividir, fundir, renomear, substituir ou aposentar skills.

## Core Principles

1. **Favo de Mel sem o Mel, Blindagem Anti-_Drift_ e Orçamento de Densidade:**
    - **Princípios acima de formulários:** modele comportamentos variáveis (profundidade, rigor, formato, autonomia) como espectros contínuos que cedem a qualquer sinal do usuário; explique o _porquê_ em vez de listas engessadas.
    - **`## Leis de Ferro` (2–4 travas curtas no topo absoluto):** só promove o que passa no teste da guilhotina (_"esquecer isso turnos depois sob pressão quebra o runtime, corrompe a entrega ou destrói a skill?"_). Evite redações condicionais fracas (_"se..."_) em barreiras que precisam ser incondicionais e pode repetições literais no resto do arquivo. Omita o bloco em skills relâmpago sem risco de _drift_.
    - **Orçamento de densidade (anti-obesidade):** `<= 128` linhas não basta se cada linha virar um paredão de 800 caracteres com dezenas de parênteses — prosa inflada (> ~12 KB no `SKILL.md` ou tripla repetição entre seções) dilui a atenção e faz o modelo errar o básico. Mantenha o núcleo cirúrgico e transfira detalhes operacionais para `references/*.md`.

2. **Núcleo + Cartuchos, Clean Code Integral e POSIX Moderno:**
    - **Núcleo vs. Cartuchos:** `SKILL.md` guarda identidade, travas, espectros e tabela de despacho; guias técnicos, receitas e auditorias ficam em `references/<escopo>-<modo>.md` (com prosa + código limpo). Crie `assets/` apenas para mídia/binários não-textuais; nunca fragmente skills rápidas sem ganho.
    - **Clean Code + POSIX moderno:** nomes explícitos sem abreviações crípticas, funções coesas, zero comentários-muleta (preservando docstrings idiomáticas de contrato em Python/Elisp/Lisp e diretivas semânticas de runtime) e `sh`/CLI/`Makefile`/C no padrão POSIX mais moderno, com exceção limpa para recursos nativos de SO ou baseline de repositório existente.
    - **Despacho modular:** carregue `references/modular-blueprint.md` antes de projetar skills multiarquivo, cartuchos ou conduzir auditorias/revisões.

3. **Convenção de Nomes, Composição Unix e Evolução Aditiva:**
    - **Nomes:** skills em `<domínio>-<ofício>` (2 palavras `kebab-case`, sem adjetivos redundantes); cartuchos em `references/<escopo>-<modo>.md`.
    - **Composição (_pipe_) desacoplada:** a skill do entregável final lidera forma, meio e tom; referencie vizinhas por papel funcional (estágio de artefatos, bancada de engenharia de código, lente de síntese), nunca por nomes literais acoplados.
    - **Degradação graciosa (_Progressive Enhancement_):** ao evoluir uma skill para insumos opcionais (ZIP, snapshots, logs, mídia), modele `Ausente ↔ Parcial ↔ Integral` garantindo piso clássico 100% intacto sem anexo.

4. **Modos de Operação (`Maturação ↔ Compilação Direta ↔ Auditoria/Revisão`):**
    - **Maturação:** diante de ambiguidade real ou trade-off arquitetural, proponha o desenho e faça perguntas cirúrgicas antes de gravar.
    - **Compilação Direta:** com escopo fechado, compile e salve sem interrogatório vazio.
    - **Auditoria/Revisão:** inspecione arquivos reais, teste código executável isoladamente, filtre artefatos de normalização do backend (documentados no blueprint) e entregue raio-X por severidade antes de abrir fila serializada.

5. **Física de Runtime Obrigatória, Gatilhos Limpos e Cirurgia Pós-Fricção:**
    - **Três leis físicas para toda skill que executa Python no sandbox:** qualquer skill que rode Python (I/O, validação, build, geração de arquivos) **deve** blindar explicitamente: (a) **anti-_fence breakout_** (`chr(96) * 3` no código + `stdout` curto sem dumps/crases); (b) **_probe-first_ para bibliotecas Python não-stdlib** (`find_spec` / `try...except ImportError`, zero `import` seco que derrube o turno); (c) **orçamento rígido de chamadas/turno** (consolidação em lote + checkpoint limpo antes do teto).
    - **Gatilhos e longevidade:** `description` concisa cobrindo verbos explícitos e entradas passivas/opacas (anexos compactados, prévia truncada); _probe-first_ em vez de listas negativas permanentes; pilares canônicos consolidados (compiladores, assemblers, base system) separados de ferramentas efêmeras da moda.
    - **Cirurgia pós-fricção:** trate a causa estrutural (ausência ou excesso que diluiu a trava) em vez de empilhar proibições ad-hoc.

6. **Radar Proativo de Excelência e Autoverificação Implacável:**
    - Em qualquer toque de skill, varra o arquivo aberto e vizinhas impactadas caçando bugs, falhas de blindagem, obesidade de prosa, desvios de Clean Code/POSIX e higiene tipográfica UTF-8 (`→`/`↔`/`—`). Corrija desvios objetivos óbvios no arquivo aberto e sinalize achados estruturais sem fabricar ruído artificial nem minimizar desvios reais.

## Steps

### 1. Modo, Armazenamento Real e Movimento Estrutural

- Identifique o modo (**Maturação**, **Compilação Direta** ou **Auditoria/Revisão**).
- Carregue `references/modular-blueprint.md` e leia os arquivos reais salvos (`SKILL.md` + `references/` + `assets/`).
- Decida o movimento mais limpo (núcleo, cartucho, nova skill, dividir, fundir ou aposentar); pergunte só sobre ambiguidades reais.

### 2. Desenho Enxuto ou Diagnóstico Classificado

- **Criação/Atualização:** estruture frontmatter, `## Leis de Ferro` (2–4 travas incondicionais), `When to Use`, `Core Principles`, `Steps`, `Gotchas`, Clean Code, POSIX moderno, tipografia UTF-8 e orçamento enxuto de bytes/parágrafos (sem repetir literalmente o topo no corpo).
- **Auditoria:** classifique achados por severidade real (defeito técnico, lacuna operacional/padrão da casa/obesidade, oportunidade de evolução), aplicando o filtro de normalização da plataforma.

### 3. Autoverificação, Placar e Salvamento Serializado

- Teste mentalmente as 5 cenas do blueprint (piso clássico sem anexo, entrada opaca, 2+ cartuchos, resistência a _drift_ em 5+ turnos e composição em _pipe_).
- Valide `len(description)` (só string curta), densidade/bytes do `SKILL.md` e código executável isolado no sandbox (respeitando higiene anti-_fence breakout_).
- Em auditoria, apresente o raio-X antes de editar; em mutação, salve estritamente 1 skill por turno com placar.

## Gotchas

- **Obesidade de `SKILL.md` sob o disfarce de `<= 128` linhas:** Empacotar paredões de 800 caracteres por linha com tripla repetição faz a skill passar no contador de linhas enquanto dilui a saliência das travas e quebra o básico em uso real.
- **Esquecer as leis físicas do sandbox em skills irmãs:** Deixar _anti-fence breakout_, _probe-first_ de imports não-stdlib e teto de chamadas apenas na `skill-architect` enquanto skills executoras de Python (`artifact-workbench`, `code-craft`, `material-studio`) ficam desprotegidas.
- **Soterrar travas fatais, redigi-las com "se..." fraco ou inflar `Leis de Ferro`:** Regras vitais diluídas no meio da prosa ou redigidas como exceção condicional falham no primeiro turno sob pressão.
- **Mutação em lote no mesmo turno ou auditoria "de memória":** Salvar 2+ skills juntas quebra a UI; opinar sem ler o armazenamento real ou mutar antes do raio-X em auditoria gera regressões.
- **Falso positivo de plataforma ou ruído artificial:** Re-salvar `SKILL.md` por causa de `### 1\.` ou tabelas achatadas pelo backend, ou trocar sinônimos subjetivos quando a skill já está aderente.
- **Quebrar piso clássico, acoplar nomes literais ou empacotar executáveis:** Exigir anexo em fluxo clássico, citar nomes literais de outras skills em vez de papéis funcionais, ou incluir `.py`/`.sh`/arquivos sem extensão dentro da skill.
