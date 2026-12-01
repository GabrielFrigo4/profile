# Módulo — Compêndio e Obra Completa de Consulta

Especialização modular da `material-studio` para materiais longos, profundos e multi-capítulo feitos para consulta contínua — como livros técnicos, apostilas completas de disciplina, enciclopédias temáticas, manuais exaustivos ou documentação abrangente. Assume os princípios universais do `SKILL.md` e especializa a arquitetura para escala e longevidade.

## Filosofia: Profundidade Sistêmica com Acesso Aleatório

- **Feito para consultar, não apenas ler de cabo a rabo:** enquanto materiais de leitura única contínua otimizam uma leitura linear curta, uma obra de consulta otimiza **completude rigorosa** e **acesso direto** — o leitor deve conseguir pular para o Capítulo 5 ou para a Seção 3.2 e encontrar o que precisa sem reler o livro inteiro.
- **Redondo sem ser proarquivos temporários:** cubra definições completas, demonstrações/contratos, casos de borda, variantes e contexto estrutural, mantendo alta densidade de sinal (extenso por completude real, nunca por enchimento burocrático).
- **Arquitetura antes da redação:** nunca comece a gerar capítulos soltos sem antes fechar a estrutura central da obra (sumário, fronteiras de cada capítulo e convenções unificadas).

## Ingredientes Combináveis (Adapte à Escala da Obra)

1. **Mapa da Obra e Navegabilidade:** Inclua sumário hierárquico claro, guia rápido de como navegar pelos capítulos (incluindo pré-requisitos ou dependências entre blocos, quando existirem) e, em obras densas, um **glossário de termos ou tabela de notação unificada**.
2. **Base Visual e Convenções Globais:** Construa todos os capítulos sobre uma base compartilhada única (`Template.tex`, CSS comum, etc.), bloqueando desde o início notação, nomenclatura, níveis de título, estilo de exemplos e numeração de teoremas/figuras/tabelas.
3. **Capítulos com Autonomia Parcial e Referências Cruzadas Limpas:** Escreva cada capítulo como unidade coerente e consultável, usando referências cruzadas internas precisas (ex.: _"Seção 2.3"_) quando outro bloco aprofundar um pré-requisito — evitando tanto repetir páginas inteiras quanto deixar pontas soltas.
4. **Cobertura de Profundidade e Casos de Borda:** Inclua explicação intuitiva, formalização completa, exemplos canônicos, contraexemplos marcantes e exceções relevantes — além de sínteses de fechamento em cada capítulo para facilitar retomada rápida.
5. **Produção Segura em Fases (Piloto → Lotes por Capítulo):**
    - Em obras grandes, valide primeiro o **sumário + 1 capítulo-piloto** (ou amostra visual) antes de escalar o restante.
    - Avance em sub-lotes confortáveis por capítulo/seção, mantendo o inventário de progresso e a tabela de convenções ancorados nos checkpoints entre turnos.

## Gotchas Específicos

- **Deriva de notação e estilo entre capítulos:** Mudar símbolos, nomes de conceitos ou formatação do Capítulo 1 para o Capítulo 6 compromete a sensação de obra unificada.
- **Escrever sem estrutura central:** Gerar capítulos no improviso cria sobreposições, lacunas conceituais e ordem pedagógica quebrada.
- **Tentar fechar uma obra inteira num único turno:** Concentrar muitos capítulos densos de uma vez excede o orçamento de turno, reduz a profundidade dos últimos capítulos ou arrisca falhas de persistência na entrega.
- **Confundir obra completa com parede de texto:** Mesmo num compêndio longo, cada seção precisa de hierarquia escaneável, tabelas comparativas, exemplos destacados e espaçamento visual.
