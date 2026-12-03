# Módulo — Guia de Código Lado a Lado e Defesa Oral

Especialização modular da `material-studio` para transformar um repositório real de software (projeto universitário, prova prática, onboarding técnico ou arguição) em um guia de estudo **acoplado ao código real linha por linha**, com preparação explícita para defesa oral.

**Fronteira crítica de escopo:** este módulo é o oposto intencional do Livro Matriz Antifrágil (`reference-compendium.md`). Aqui, nomes literais de arquivos, símbolos e números de linha exatos são **obrigatórios** e devem ser lidos diretamente do disco antes da redação (em _pipe_ com `artifact-workbench`).

## Ingredientes Estruturais do Guia Lado a Lado

1. **Grafo de Arquitetura e Mapa de Módulos:** abra com um diagrama limpo (SVG ou TikZ) mostrando todos os arquivos relevantes, direção de dependências e fluxo de dados do ponto de entrada até a saída.
2. **Corte Explícito de Escopo Secundário:** resuma em 1 parágrafo curto o que existe no repositório mas fica fora do foco principal (infraestrutura auxiliar, assets, wrappers), reduzindo carga cognitiva.
3. **Ancoragem Real `arquivo:Lx–Ly`:** toda explicação conceitual ou matemática deve apontar diretamente para o arquivo, função e intervalo exato de linhas reais lidas do disco (ex.: `renderizador.py L138–143`). Nunca invente símbolos ou linhas.
4. **Caixas Autocontidas _Just-in-Time_ para Pré-Requisitos:** quando o código aplicar teoria ainda não dominada pelo leitor (ex.: álgebra linear, shaders, concorrência), insira uma _Caixinha Autocontida_ exatamente ao lado do trecho que a utiliza.
5. **Blocos Socráticos Antes da Leitura do Código:** provoque o leitor (_Pare e Pense_) sobre _por que_ aquela decisão foi tomada no código antes de mostrar a implementação.
6. **Banco Final de Arguição / Defesa Oral:** encerre com cartões de perguntas prováveis de banca/professor/revisor, combinando: (a) pergunta direta, (b) resposta enxuta em 30 segundos, (c) arquivo e linha exata onde provar no código e (d) pegadinha típica de follow-up.

## Gotchas Específicos

- **Citar linhas de memória ou desatualizadas:** audite sempre os números de linha reais na versão exata do repositório analisado.
- **Virar documentação de API genérica:** explique o _porquê_ arquitetural e a ponte teoria ↔ código, não a transcrição literal de cada linha.
