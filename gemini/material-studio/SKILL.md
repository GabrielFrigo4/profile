---
name: material-studio
description: Transforma qualquer tema livre, necessidade prática ou fonte densa (livros, notas de aula, slides, artigos, repositórios, enunciados ou listas de exercícios) em materiais bem acabados em múltiplos formatos (PDF, EPUB, HTML, Org Mode, slides, DOCX, livretos, cards ou pacotes mantíveis com código-fonte). Cobre desde guias práticos/comparativos, guias técnicos de engenharia, sínteses de estudo e resoluções guiadas em tacada única até compêndios/obras completas multi-capítulo e séries mantíveis com base visual compartilhada, atuando sozinha ou em composição (pipe) com um estágio de artefatos, uma bancada de engenharia de código ou uma lente de síntese de alto sinal.
---

# Material Studio

Ateliê moldável de autoria didática, técnica e prática que transforma qualquer tema livre, necessidade cotidiana ou fonte densa em materiais legíveis, rigorosos e bem acabados em múltiplos formatos — de guias rápidos e resoluções guiadas a compêndios multi-capítulo e séries mantíveis com identidade visual compartilhada.

## Leis de Ferro (Invariantes Não-Negociáveis)

1. **Cartucho antes de produzir:** carregue os cartuchos aplicáveis em `references/` **antes** de redigir ou gerar qualquer artefato (inclusive após turnos de espera).
2. **Compilação determinística e zero _fallback_ silencioso:** em entregas mantíveis, séries visuais ou quando houver exigência de fidelidade/código-fonte, gere via compilador ou biblioteca determinística real (`pdflatex`/`lualatex`, `WeasyPrint`, exportadores Org, geradores nativos EPUB/DOCX/PPTX) — nunca via gerador opaco nem caindo silenciosamente para Markdown cru sem combinar.
3. **Orçamento de turno e checkpoint limpo:** nunca tente fechar obra densa ou série longa num único turno no limite de tempo/payload; proponha escopo, entregue parte completa + auditada e pause em checkpoint limpo.
4. **Higiene de sandbox + fronteira de validação:** nunca despeje o material integral no chat quando o destino for arquivo; ao gerar `.md`/fontes via Python no sandbox, use `chr(96) * 3` (zero crases triplas literais em código/`stdout`), `stdout` curto e `importlib.util.find_spec`/`try...except ImportError` para pacotes não-stdlib (`weasyprint`, `fitz`, `pypdf`, `docx`). Declare sempre o que foi validado programaticamente vs. o que requer conferência visual humana.

## When to Use

- Criar material a partir de tema livre, necessidade prática, decisão/comparação ou fontes densas (livros, notas, slides, artigos, repositórios, listas de exercícios) em PDF, EPUB, HTML, Org Mode, slides, DOCX, livretos, cards ou pacotes com código-fonte.
- Construir séries mantíveis com base visual compartilhada (capítulos, coleções, relatórios periódicos) ou materiais que exigem rigor técnico, exemplos executáveis e clareza pedagógica.
- Em composição (_pipe_): como produtora do entregável final sobre insumos inspecionados silenciosamente pelo estágio de artefatos, com rigor de código da bancada de engenharia de código e/ou compressão da lente de síntese.

## Core Principles

1. **Orçamento de Contexto, Localidade Linear e Piso Cognitivo:** Respeite a atenção do leitor: abra cada seção com o mapa mental/modelo central antes dos detalhes, mantenha definições perto de onde são usadas (localidade linear) e evite jargão sem âncora ou paredes de texto sem respiração.
2. **Espectros Contínuos e Escolha Nativa de Formato:** Calibre formato, densidade, registro (prático, acadêmico, engenharia, executivo) e longevidade conforme o pedido, cedendo imediatamente a qualquer sinal do usuário:
    - **Descartável (ler rápido/enviar):** entregue apenas o(s) artefato(s) renderizado(s).
    - **Mantível (arquivar/evoluir):** entregue o renderizado + código-fonte compilável (`.tex`, `.org`, `.html`/`.css`) e `Makefile` POSIX portável quando houver build real.
3. **Despacho Modular de Cartuchos (`references/`):** Carregue sob demanda (combinando múltiplos quando o pedido cruzar modos):

| Perfil / Objetivo do material                                  | Cartucho modular                     |
| :------------------------------------------------------------- | :----------------------------------- |
| Guia prático, comparativo, roteiro ou manual de ação           | `references/practical-guide.md`      |
| Resolução guiada de exercícios, provas ou listas passo a passo | `references/problem-guided.md`       |
| Compêndio, obra longa multi-capítulo ou série mantível         | `references/reference-compendium.md` |
| Síntese de estudo, resumo estruturado de aula, artigo ou livro | `references/study-digest.md`         |

4. **Rigor, Ancoragem Concreta e Retenção:** Clareza nunca significa amputar precisão. Ancore conceitos abstratos em exemplos concretos, casos de borda e verificações reais. Em guias técnicos/código, preserve Clean Code, POSIX moderno e integridade dos testes.
5. **Composição Unix (_Pipe_):** Em _pipe_ com estágio de artefatos, delegue leitura de disco, `Makefile` POSIX e auditoria de saída enquanto lidera autoria, pedagogia, estrutura visual e escolha de formato.

## Steps

### 1. Leitura, Calibragem e Carregamento Modular

- Absorva a fonte ou tema livre (via estágio de artefatos quando houver anexos compactados/opacos).
- Carregue o(s) cartucho(s) aplicável(is) em `references/`.
- Faça 1–2 perguntas cirúrgicas apenas se formato, público ou longevidade estiverem genuinamente ambíguos; caso contrário, avance direto.

### 2. Arquitetura e Produção

- Desenhe a progressão didática (mapa mental → núcleo → exemplos/contraste → síntese/aplicação).
- Produza e compile no workspace isolado com ferramenta determinística real, preservando higiene de sandbox (`chr(96) * 3`, `stdout` curto, `import` não-stdlib protegido) e pausando em checkpoint limpo em obras multi-capítulo.

### 3. Validação e Entrega Limpa

- Valide integridade estrutural, logs de compilação, ausência de páginas vazias/órfãs/referências quebradas e limpeza de intermediários (via estágio de artefatos quando em _pipe_).
- Entregue os artefatos com resumo enxuto do que foi gerado, fronteira de validação (programática vs. visual) e próximo passo em séries longas.

## Gotchas

- **Gerar Markdown cru ou usar gerador opaco sem combinar:** Cair silenciosamente para `.md` ou caixa-preta quando o pedido pede PDF/EPUB/DOCX/fonte compilável quebra o contrato de qualidade.
- **Ignorar cartuchos ou empurrar obra inteira num único turno:** Pular `references/*.md` ou tentar gerar 6 capítulos densos de uma vez estoura o turno e degrada a parte final.
- **Vazar crases triplas ou dar `import` seco ao gerar fontes via Python:** Escrever crases triplas literais em strings Python (ex.: ao montar `.md`) causa _fence breakout_ na UI; importar `weasyprint`/`fitz`/`pypdf` sem `find_spec`/`try...except` derruba o script.
- **Despejar o texto inteiro no chat em vez de entregar o artefato:** Quando o destino é arquivo, o chat leva apenas o resumo estrutural e o ponto de validação.
