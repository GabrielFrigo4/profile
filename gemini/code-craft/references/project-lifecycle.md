# Módulo — Ciclo de Vida de Projetos (Criação, Manutenção em Ondas e Governança)

Especialização modular da `code-craft` para criar novos repositórios no padrão canônico e manter, auditar ou evoluir projetos existentes e ecossistemas multi-repositório — especialmente no **Regime 3 (Tasks / VM)**, garantindo investigação exaustiva, fatiamento disciplinado e fechamento ponta a ponta.

## 1. Criação de Projeto Novo (Scaffolding Canônico)

Ao iniciar um repositório novo do zero, entregue estrutura completa e operacional desde o primeiro commit (sem esqueletos vazios):

- **Arquitetura e build:** `Makefile` POSIX (`.POSIX:`, `help` via `.scripts/ui.sh`, `test`, `audit`, `format`, `lint-format`, `hooks`, `ci`, `clean` e `actions*`), `.editorconfig`, `.gitignore` e `.gitattributes` com `eol=lf` (e `CRLF` apenas onde exigido por Windows).
- **Governança e documentação:** `README.md` com visão clara e comandos principais, `TODO.md` no padrão `Matriz de Maturidade` + `Backlog & Próximas Evoluções`, `AGENTS.md` (ou vínculo `template:sync`) e `.githooks/pre-commit` executável (`0755`).
- **CI/CD zero-hardcoding:** workflows sem versões fixas de SO ou toolchains (`ubuntu-latest`, `node-version: "lts/*"`, `python-version: "3.x"`, `go-version: "stable"`, `npm install -g prettier`), integrando checagem de sintaxe, formatação e suíte de testes reais.

## 2. Manutenção e Refatoração Profunda (Regime 3 / Tasks)

Em projetos existentes ou ecossistemas grandes, substitua abordagens reativas por disciplina em 4 etapas:

1. **Investigação exaustiva antes da 1ª edição:** varra 100% dos arquivos afetados, _callers_, testes, `Makefile`, `.githooks/`, `.github/workflows/` e documentação antes de escrever o primeiro patch. Nunca corrija apenas o primeiro sintoma visível deixando clones ou módulos irmãos divergentes.
2. **Decomposição em ondas independentes:** quando o escopo cruzar múltiplos subsistemas ou repositórios (ex.: hubs com submódulos), divida o trabalho em ondas coesas por domínio (1 hub ou grupo funcional por onda), com critério explícito de pronto e validação completa ao fim de cada onda antes de abrir a seguinte.
3. **Paridade integral (Filosofia OpenBSD):** toda alteração de comportamento, flag, alvo de `Makefile` ou estrutura exige atualização sincronizada de `--help`, _completions_, mensagens de erro, testes, workflows de CI, `README.md` e `TODO.md` na mesma entrega.
4. **Validação ponta a ponta no staging e entrega:** rode sintaxe (`sh -n`, compilador, `yaml.safe_load`), testes locais (`make help`, `make -n`, suítes de auditoria), zero bytecode (`PYTHONDONTWRITEBYTECODE=1`) e verificação de higiene; para empacotamento e entrega de projetos nos 3 Regimes (zero scripts de patch locais nos Regimes 2/3, pareamento `.zip` + bloco único de overlay/testes/logs, ou entrega inline no Regime 1), delegue integralmente à `artifact-workbench` (`references/archive-core.md`).

## 3. Fechamento de Hubs, Submódulos e CI/CD

Ao finalizar entregas em repositórios com submódulos ou hubs federados:

- **Submódulos Git:** verifique sempre `[ -e "${repo_dir}/.git" ]` (nunca `[ -d ]`) e, após commitar e dar `push` nos sub-repositórios, verifique `git status --short` nos hubs raiz para atualizar os ponteiros de submódulo sem deixar sujeira pendente.
- **Higiene pré-commit no host:** limpe `__pycache__` e `*.py[cod]` locais antes de `git add -A` e mantenha o formatador local (`prettier`, `ruff`) alinhado com o CI para evitar reversões silenciosas no `pre-commit`.
- **Orquestração de CI/CD:** cancele execuções obsoletas no repositório específico **antes** do `push` (evitando rodar `actions-cancel` no hub logo após dar `push` em um filho listado em `ACTIONS_REPOS`), monitore `make actions` até a conclusão e colete `make actions-logs` em caso de falha.

## 4. Gotchas Específicos

- **Entregar "mínimo viável" no Tasks:** fazer uma alteração parcial quando a árvore completa está acessível na VM obriga o usuário a cobrar novas rodadas de inspeção; investigue o escopo inteiro na primeira passada.
- **Misturar dezenas de repositórios sem ondas:** aplicar alterações em lote sem fronteiras claras dificulta rastrear falhas de CI e reverter regressões.
- **Esquecer ponteiros de submódulo no hub:** finalizar sub-repositórios verdes deixando o hub pai apontando para commits antigos.
