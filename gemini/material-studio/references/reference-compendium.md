# Módulo — Compêndio de Consulta e Livro Matriz Antifrágil

Especialização modular da `material-studio` para obras longas, multi-capítulo e de alta longevidade: livros técnicos, documentação arquitetural viva (**Livro Matriz**) e manuais de referência.

**Fronteira crítica de escopo:** este módulo governa obras **desacopladas de implementação volátil**. Quando o objetivo for explicar um repositório concreto linha por linha com ponteiros `arquivo:linha` e roteiro de arguição oral, **não use este módulo** — carregue `references/code-walkthrough.md`.

## 1. Filosofia do Livro Matriz Antifrágil

Um Livro Matriz sobrevive a refatorações de código sem ficar obsoleto na semana seguinte:

- **Fronteira Rígida Teoria × Código Volátil:** eternize no corpo do livro os **princípios, contratos, invariantes, trade-offs, fórmulas, fronteiras arquiteturais e evidências validadas**; **proíba** hardcodar nomes voláteis de arquivos-fonte (`.py`, `.kt`, `.ts`, `.db`, `.json`), nomes internos de classes, caminhos de diretórios locais ou imports de frameworks no texto principal.
- **Apêndice em Pseudocódigo Conceitual Limpo:** quando o livro precisar ilustrar algoritmos ou fluxos, coloque-os em apêndice como pseudocódigo conceitual limpo, desacoplado de bibliotecas voláteis e sem comentários narrativos redundantes (em _pipe_ com `code-craft`).
- **Regra Anti-Backlog:** nunca polua títulos de capítulos ou seções com tags de status (_"[PENDENTE]"_, _"[EM DESENVOLVIMENTO]"_). Concentre o estado de maturidade em uma única tabela de abertura (_Mapa de Maturidade_).
- **Os 4 Vetos Permanentes de Antifragilidade:**
    1. _Zero bastidor editorial ou changelog:_ nunca inclua tabelas de histórico de versões (`v1`/`v2`/`v3`), notas de diagramação, receitas de `make` ou nuvem (`Google Drive`) no miolo do livro (isso pertence ao Git/`README`).
    2. _Zero detalhes voláteis de implementação (sem apagar a identidade âncora):_ nomes literais de arquivos, funções, dimensões/limiares descartáveis ou refatorações ficam nos repositórios; porém plataformas ou ecossistemas âncora que definem a identidade estratégica do projeto podem permanecer nomeados quando relevantes.
    3. _Zero contagens vivas mutáveis fora de experimentos datados:_ preserve números de benchmarks concluídos e datados, mas nunca chumbe na prosa totais mutáveis de bancos em crescimento (ex.: quantos nós/passagens existem hoje).
    4. _Fonte única para horizonte aberto:_ nunca espalhe status efêmeros ("contato futuro", "ainda não conversado") pelo prefácio ou capítulos; concentre decisões vivas em uma única seção assumidamente móvel (Quadro-Radar).

## 2. Arquitetura de Compêndio Multi-Capítulo

1. **Mapa da Obra e Glossário Unificado:** sumário hierárquico e glossário unificado de termos/siglas. Um guia rápido de leitura por perfil é **opcional** (dispense em obras curtas projetadas para leitura linear contínua).
2. **Base Visual e Convenções Globais:** compartilhe uma única base (`style/book-style.tex` ou CSS comum), travando notação, níveis de título e caixas padronizadas.
3. **Capítulos com Autonomia Parcial:** cada capítulo abre com `Mapa do capítulo`, usa referências cruzadas precisas (`Seção X.Y`) e fecha com síntese curta (_Cola Mental em 3 Linhas_).
4. **Produção Segura:** em obras grandes, feche primeiro o sumário e 1 capítulo-piloto antes de escalar; no Regime 3 (VM), grave `style-contract.md` para proteger estilo e regras após compactação.

## 3. Gotchas Específicos

- **Vazar rastreabilidade forense para dentro do livro vivo:** confundir relatório de auditoria de ZIP (que exige nomes literais de arquivos) com Livro Matriz (que deve permanecer válido após renomeações de código).
- **Deriva de notação ou rótulos entre capítulos:** manter tabela de convenções fixa desde o capítulo 1.
