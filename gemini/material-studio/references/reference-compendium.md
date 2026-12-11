# Módulo — Compêndio de Consulta e Livro Matriz Antifrágil

Especialização modular da `material-studio` para obras longas, multi-capítulo e de alta longevidade: livros técnicos, documentação arquitetural viva (**Livro Matriz**) e manuais de referência.

**Fronteira crítica de escopo:** este módulo governa obras **desacopladas de implementação volátil**. Quando o objetivo for explicar um repositório concreto linha por linha com ponteiros `arquivo:linha` e roteiro de arguição oral, **não use este módulo** — carregue `references/code-walkthrough.md`.

## 1. Filosofia do Livro Matriz Antifrágil

Um Livro Matriz sobrevive a refatorações de código sem ficar obsoleto na semana seguinte:

- **Fronteira Rígida Teoria × Código Volátil:** eternize no corpo do livro os **princípios, contratos, invariantes, trade-offs, fórmulas, fronteiras arquiteturais e evidências validadas**; **proíba** hardcodar nomes voláteis de arquivos-fonte (`.py`, `.kt`, `.ts`, `.db`, `.json`), nomes internos de classes, caminhos de diretórios locais ou imports de frameworks no texto principal.
- **Apêndice em Pseudocódigo Conceitual Limpo:** quando o livro precisar ilustrar algoritmos ou fluxos, coloque-os em apêndice como pseudocódigo conceitual limpo, desacoplado de bibliotecas voláteis e sem comentários narrativos redundantes (em _pipe_ com `code-craft`).
- **Regra Anti-Backlog:** nunca polua títulos de capítulos ou seções com tags de status (_"[PENDENTE]"_, _"[EM DESENVOLVIMENTO]"_). Concentre o estado de maturidade em uma única tabela de abertura (_Mapa de Maturidade_).
- **Os 5 Vetos Permanentes de Antifragilidade:**
    1. _Zero bastidor editorial ou changelog:_ nunca inclua tabelas de histórico de versões (`v1`/`v2`/`v3`), notas de diagramação, receitas de `make` ou nuvem (`Google Drive`) no miolo do livro (isso pertence ao Git/`README`).
    2. _Zero detalhes voláteis de implementação e referências genéricas de mercado:_ nomes literais de arquivos, funções, dimensões/limiares descartáveis ou refatorações ficam nos repositórios; plataformas âncora que definem a identidade estratégica podem permanecer nomeadas, mas softwares concorrentes ou paralelos de mercado que não sejam dependências diretas devem ser citados de forma genérica e funcional.
    3. _Zero contagens vivas mutáveis ou placares voláteis de sprint:_ preserve números de benchmarks concluídos e datados, mas nunca chumbe na prosa totais mutáveis de bancos em crescimento, percentuais transitórios de progresso ou placares de sprint.
    4. _Fonte única para horizonte aberto:_ nunca espalhe status efêmeros ("contato futuro", "ainda não conversado") pelo prefácio ou capítulos; concentre decisões vivas em uma única seção assumidamente móvel (Quadro-Radar).
    5. _Refatoração orgânica (zero apêndices remendados):_ ao incorporar novas decisões, produtos ou evoluções arquiteturais em obra existente, integre o conteúdo organicamente no capítulo semanticamente proprietário (respeitando fronteiras de escopo e propriedade intelectual), proibindo apêndices remendados ou seções avulsas encaixadas em capítulos de outro domínio.

## 2. Arquitetura de Compêndio Multi-Capítulo

1. **Prefácio, Mapa da Obra e Glossário Unificado:** o Prefácio deve explicitar por que a obra existe, para quem foi escrita e qual estilo editorial adota. Mantenha sumário hierárquico e glossário unificado de termos/siglas (preferencialmente com siglas clicáveis no texto via `\sigla{...}` apontando para `\phantomsection\label{gloss:...}`). Um guia rápido de leitura por perfil é **opcional** (dispense em obras curtas projetadas para leitura linear contínua).
2. **Base Visual e Convenções Globais:** compartilhe uma única base (`style/book-style.tex` ou CSS comum), padronizando macros genéricas, notação, níveis de título e caixas semânticas.
3. **Capítulos com Autonomia Parcial:** cada capítulo abre com `Mapa do capítulo`, usa referências cruzadas dinâmicas (`\ref{...}`) e fecha com síntese curta (_Cola Mental em 3 Linhas_).
4. **Produção Segura:** em obras grandes, feche primeiro o sumário e 1 capítulo-piloto antes de escalar; no Regime 3 (VM), grave `style-contract.md` para proteger estilo e regras após compactação.

## 3. Gotchas Específicos

- **Vazar rastreabilidade forense para dentro do livro vivo:** confundir relatório de auditoria de ZIP (que exige nomes literais de arquivos) com Livro Matriz (que deve permanecer válido após renomeações de código).
- **Deriva de notação ou rótulos entre capítulos:** manter tabela de convenções fixa desde o capítulo 1.
- **Encaixar ideia nova no capítulo errado por conveniência:** quando um conceito evoluir a partir de um módulo próprio, integre-o ao capítulo dono dessa arquitetura em vez de anexá-lo a um capítulo de terceiro.
