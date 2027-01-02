# Módulo — Padrões HTML/CSS para PDF, Compatibilidade de Motores e SVGs

Especialização modular da `material-studio` para documentos gerados via HTML/CSS → PDF (Chromium headless ou WeasyPrint) e páginas editoriais com diagramas vetoriais inline.

## 1. Compatibilidade Obrigatória de Motor (`probe-first`)

Antes de gerar o CSS, detecte qual motor HTML→PDF está ativo na máquina e adapte os recursos:

| Recurso CSS Paged Media            | WeasyPrint | Chromium Headless        | Regra segura quando usar Chromium                                                                                                                    |
| :--------------------------------- | :--------- | :----------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------- |
| `target-counter(attr(href), page)` | Suportado  | **Ignorado**             | Nunca deixe coluna fantasma de página no Sumário; use mapa de leitura sem números ou calcule páginas em 2 passadas via script sobre o PDF compilado. |
| `@page` margens e `counter(page)`  | Suportado  | Parcial (`@page` básico) | Teste cabeçalho/rodapé em 1 página piloto antes de escalar o livro inteiro.                                                                          |
| `@footnote`                        | Suportado  | **Ignorado**             | Use notas inline discretas ou notas de fim de seção.                                                                                                 |

## 2. Aproveitamento Integral da Página e Anti-Buraco Branco (WeasyPrint / Chromium)

Vazios extensos no rodapé de PDFs HTML→PDF têm duas causas recorrentes: quebras fixas em capítulos curtos e uso indiscriminado de `break-inside: avoid` em caixas longas. Adote o padrão editorial de preenchimento contínuo:

- **Fluxo contínuo por padrão em capítulos curtos:** reserve `break-before: page; page-break-before: always;` apenas para **aberturas de Parte/seção principal**, provas com 1 questão por página sob pedido ou separação solicitada explicitamente pelo usuário. Em capítulos comuns, mantenha fluxo contínuo protegendo o cabeçalho com `break-inside: avoid; break-after: avoid;`.
- **Proibição de `break-inside: avoid` em caixas de conteúdo longas:** **nunca** aplique `break-inside: avoid` (nem `page-break-inside: avoid`) em cards explicativos, blocos de código extensos, caixas pedagógicas longas ou tabelas com muitas linhas — isso empurra o bloco inteiro para a próxima página e deixa 30%–50% do rodapé em branco.
- **Onde `break-inside: avoid` é permitido:** restrinja estritamente a (a) banners de abertura, (b) figuras/SVGs autocontidos (`figure`), (c) títulos `h2`/`h3` combinados com `break-after: avoid`, (d) linhas individuais `tr` e (e) o cartão final `colamental` (3–5 linhas).
- **Controle de viúvas, órfãs e tabelas quebráveis:** aplique globalmente `p, li, .card-body { orphans: 3; widows: 3; }` e `thead { display: table-header-group; }` para repetir cabeçalhos automaticamente em tabelas que cruzam páginas.
- **Tipografia consistente com o ecossistema:** prefira `Inter` para texto/títulos e `DejaVu Sans Mono` para código (`font-family: "Inter", sans-serif;`).

## 3. Regras de Geometria Segura para Diagramas SVG Inline (100% Vetoriais)

Todo diagrama SVG artesanal embutido em PDF deve ser 100% autoral (zero print/imagem extraída de livro original) e obedecer a quatro regras anti-colisão:

1. **Folga explícita de rótulos:** mantenha distância mínima de `10px–14px` entre texto e setas/bordas de caixas; nunca posicione texto cruzando linhas tracejadas ou eixos de cota.
2. **Alinhamento oposto ao vetor adjacente:** ajuste `text-anchor` (`start`/`end`) para o lado livre do vetor ou caixa, impedindo invasão de fórmulas vizinhas.
3. **Quebra controlada de fórmulas longas:** fórmulas com mais de ~24 caracteres devem ser divididas em 2 elementos `<tspan>` ou colocadas em legenda abaixo do painel, nunca espremidas entre vetores.
4. **Inspeção visual obrigatória (Regime 3):** toda página contendo SVG deve aparecer na folha de contato PNG inspecionada antes da entrega.

## 4. Gotchas Empíricos do WeasyPrint, Paginação CSS e Higiene de Fórmulas HTML

1. **Paginação global unificada (anti-bug `1/1, 1/2, 2/3, 2/4`):** defina uma única regra global `@page` com `content: "Página " counter(page) " de " counter(pages)`. Nunca use `counter-reset: page` em `@page :first`, páginas nomeadas ou containers de capa/seção; para ocultar o número na capa, use apenas `@page :first { @bottom-right { content: none; } }`.
2. **Frações inline (`.frac`):** nunca use `display: inline-flex; flex-direction: column;` no WeasyPrint (quebra linha e desloca a fração para a margem esquerda). Use sempre `display: inline-block; vertical-align: middle; text-align: center;` com filhos `span { display: block; }`.
3. **Cabeçalhos `@top-left` e `@top-right`:** nunca coloque `width: 100%` em `@top-left` (esmaga `@top-right` fazendo o texto empilhar na vertical). Use `white-space: nowrap; vertical-align: bottom;` em ambos.
4. **Banners de capítulo em fluxo contínuo:** aplique `break-inside: avoid;` além de `break-after: avoid;` no container do banner, impedindo que um banner colorido arredondado se parta ao meio na virada de página.
5. **Contraste em fundos escuros:** ao herdar `strong { color: #0f172a; }` globalmente, sobrescreva explicitamente `.dark-box strong { color: #fde68a; }` dentro de capas e cartões escuros.
6. **Varredura anti-vazamento de TeX:** antes de renderizar HTML sem MathJax/KaTeX, cheque via regex se não escaparam tokens brutos (`_{`, `^{`, `\frac`, `\sum`) nos títulos ou parágrafos.

## 5. Paleta Semântica Sugerida (Preset Socrático Sem PDF de Referência)

Quando o usuário pedir resoluções guiadas, provas ou mini-livros socráticos sem anexar modelo visual, adote este preset alinhado às caixas canônicas (ajustável livremente em pedidos abertos):

| Componente                                       | Fundo                             | Borda / Destaque            | Rótulo / Texto                     |
| :----------------------------------------------- | :-------------------------------- | :-------------------------- | :--------------------------------- |
| Banner _Aquecimento_ / _Zona Quente_ / _Desafio_ | `#047857` / `#C2410C` / `#B91C1C` | Gradiente suave             | `#FFFFFF`                          |
| `problema` / _Enunciado Original_                | `#EFF6FF`                         | `#BFDBFE` / barra `#1D4ED8` | `#1E3A8A`                          |
| `intuicao` / _Traduzindo os Termos_              | `#F0FDFA`                         | `#99F6E4` / barra `#0F766E` | `#115E59`                          |
| `autocontida` (_Just-in-Time_)                   | `#F5F3FF`                         | `#DDD6FE` / barra `#6D28D9` | `#5B21B6`                          |
| `passoapasso` / _Teste de Mesa_                  | `#ECFDF5`                         | `#A7F3D0` / barra `#047857` | `#065F46`                          |
| `desafio` / _Pare e Pense_ (+ `\dica` `#FFFFFF`) | `#FFFBEB`                         | `#FDE68A` / barra `#B45309` | `#92400E`                          |
| `pegadinha` / _Alerta de Pegadinha_              | `#FFF1F2`                         | `#FECDD3` / barra `#BE123C` | `#9F1239`                          |
| `proofbox` / `codewalk` / `tradeoff` (Domínio)   | `#F8FAFC`                         | `#CBD5E1` / barra `#334155` | `#0F172A`                          |
| `colamental` / _Cola Mental em 3 Linhas_         | `#0F172A`                         | Sem borda (`radius 8px`)    | Rótulo `#6EE7B7` / texto `#F8FAFC` |
