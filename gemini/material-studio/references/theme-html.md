# Módulo — Padrões HTML/CSS para PDF, Compatibilidade de Motores e SVGs

Especialização modular da `material-studio` para documentos gerados via HTML/CSS → PDF (Chromium headless ou WeasyPrint) e páginas editoriais com diagramas vetoriais inline.

## 1. Compatibilidade Obrigatória de Motor (`probe-first`)

Antes de gerar o CSS, detecte qual motor HTML→PDF está ativo na máquina e adapte os recursos:

| Recurso CSS Paged Media            | WeasyPrint | Chromium Headless        | Regra segura quando usar Chromium                                                                                                                    |
| :--------------------------------- | :--------- | :----------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------- |
| `target-counter(attr(href), page)` | Suportado  | **Ignorado**             | Nunca deixe coluna fantasma de página no Sumário; use mapa de leitura sem números ou calcule páginas em 2 passadas via script sobre o PDF compilado. |
| `@page` margens e `counter(page)`  | Suportado  | Parcial (`@page` básico) | Teste cabeçalho/rodapé em 1 página piloto antes de escalar o livro inteiro.                                                                          |
| `@footnote`                        | Suportado  | **Ignorado**             | Use notas inline discretas ou notas de fim de seção.                                                                                                 |

## 2. Quebra de Capítulo como Padrão (e Controle de Páginas-Toco)

- **Padrão editorial (livros, mini-livros e provas multi-questão):** inicie cada capítulo ou questão principal em **nova página** (`break-before: page; page-break-before: always;`), garantindo separação limpa entre unidades. Após gerar o PDF, inspecione os PNGs para ajustar espaçamentos se algum capítulo transbordar apenas 2–3 linhas órfãs.
- **Exceção (modo compacto sob pedido):** use fluxo contínuo sem quebra de página entre capítulos somente quando o usuário pedir economia máxima de páginas; nesse caso, proteja o banner com `break-inside: avoid; break-after: avoid;`.

## 3. Regras de Geometria Segura para Diagramas SVG Inline

Todo diagrama SVG artesanal embutido em PDF deve obedecer a quatro regras anti-colisão:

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

Quando o usuário pedir resoluções guiadas, provas ou mini-livros socráticos sem anexar modelo visual, adote este preset de referência (ajustável livremente em pedidos abertos):

| Componente                                       | Fundo                             | Borda / Destaque            | Rótulo / Texto                     |
| :----------------------------------------------- | :-------------------------------- | :-------------------------- | :--------------------------------- |
| Banner _Aquecimento_ / _Zona Quente_ / _Desafio_ | `#047857` / `#C2410C` / `#B91C1C` | Gradiente suave             | `#FFFFFF`                          |
| _Enunciado Original_ / _O Problema_              | `#F8FAFC`                         | `#CBD5E1` / barra `#475569` | `#334155`                          |
| _Traduzindo os Termos_ / _Folha da Prova_        | `#FFFBEB`                         | `#FDE68A` / barra `#D97706` | `#9A5B13`                          |
| _Pare e Pense_ (+ sub-bloco _Dica_ `#E0E7FF`)    | `#EEF2FF`                         | `#C7D2FE` / barra `#4F46E5` | `#3730A3`                          |
| _Caixinha Autocontida_ (+ fórmula `#FFFFFF`)     | `#F0F9FF`                         | `#BAE6FD` / barra `#0284C7` | `#0369A1`                          |
| _Alerta de Pegadinha_                            | `#FFF1F2`                         | `#FECDD3` / barra `#E11D48` | `#BE123C`                          |
| _Por que Não Usamos Isso Aqui?_                  | `#FAF5FF`                         | `#E9D5FF` / barra `#7E22CE` | `#6B21A8`                          |
| _Teste de Mesa_                                  | `#F0FDF4`                         | `#BBF7D0` / barra `#16A34A` | `#15803D`                          |
| _Cola Mental em 3 Linhas_                        | `#0F172A`                         | Sem borda (`radius 8px`)    | Rótulo `#FCD34D` / texto `#F8FAFC` |
