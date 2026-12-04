# Módulo — Padrões HTML/CSS para PDF, Compatibilidade de Motores e SVGs

Especialização modular da `material-studio` para documentos gerados via HTML/CSS → PDF (Chromium headless ou WeasyPrint) e páginas editoriais com diagramas vetoriais inline.

## 1. Compatibilidade Obrigatória de Motor (`probe-first`)

Antes de gerar o CSS, detecte qual motor HTML→PDF está ativo na máquina e adapte os recursos:

| Recurso CSS Paged Media            | WeasyPrint | Chromium Headless        | Regra segura quando usar Chromium                                                                                                                    |
| :--------------------------------- | :--------- | :----------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------- |
| `target-counter(attr(href), page)` | Suportado  | **Ignorado**             | Nunca deixe coluna fantasma de página no Sumário; use mapa de leitura sem números ou calcule páginas em 2 passadas via script sobre o PDF compilado. |
| `@page` margens e `counter(page)`  | Suportado  | Parcial (`@page` básico) | Teste cabeçalho/rodapé em 1 página piloto antes de escalar o livro inteiro.                                                                          |
| `@footnote`                        | Suportado  | **Ignorado**             | Use notas inline discretas ou notas de fim de seção.                                                                                                 |

## 2. Fluxo Contínuo vs. Quebra de Capítulo (Zero Páginas-Toco)

- **Capítulos curtos (2 a 3 páginas cada):** evite `.chapter { break-before: page; }` rígido, pois capítulos curtos frequentemente transbordam 2 ou 3 linhas para uma página quase vazia (`3%–5%` de ocupação) logo antes da quebra forçada. Prefira fluxo contínuo com separador visual forte + `break-after: avoid` nos cabeçalhos.
- **Capítulos densos (5+ páginas):** quebras de capítulo são aceitáveis desde que validadas visualmente em PNG para eliminar páginas-toco (`< 25%` de ocupação).

## 3. Regras de Geometria Segura para Diagramas SVG Inline

Todo diagrama SVG artesanal embutido em PDF deve obedecer a quatro regras anti-colisão:

1. **Folga explícita de rótulos:** mantenha distância mínima de `10px–14px` entre texto e setas/bordas de caixas; nunca posicione texto cruzando linhas tracejadas ou eixos de cota.
2. **Alinhamento oposto ao vetor adjacente:** ajuste `text-anchor` (`start`/`end`) para o lado livre do vetor ou caixa, impedindo invasão de fórmulas vizinhas.
3. **Quebra controlada de fórmulas longas:** fórmulas com mais de ~24 caracteres devem ser divididas em 2 elementos `<tspan>` ou colocadas em legenda abaixo do painel, nunca espremidas entre vetores.
4. **Inspeção visual obrigatória (Regime 3):** toda página contendo SVG deve aparecer na folha de contato PNG inspecionada antes da entrega.

## 4. Gotchas Empíricos do WeasyPrint e Higiene de Fórmulas HTML

1. **Frações inline (`.frac`):** nunca use `display: inline-flex; flex-direction: column;` no WeasyPrint (quebra linha e desloca a fração para a margem esquerda). Use sempre `display: inline-block; vertical-align: middle; text-align: center;` com filhos `span { display: block; }`.
2. **Cabeçalhos `@top-left` e `@top-right`:** nunca coloque `width: 100%` em `@top-left` (esmaga `@top-right` fazendo o texto empilhar na vertical). Use `white-space: nowrap; vertical-align: bottom;` em ambos.
3. **Banners de capítulo em fluxo contínuo:** aplique `break-inside: avoid;` além de `break-after: avoid;` no container do banner, impedindo que um banner colorido arredondado se parta ao meio na virada de página.
4. **Contraste em fundos escuros:** ao herdar `strong { color: #0f172a; }` globalmente, sobrescreva explicitamente `.dark-box strong { color: #fde68a; }` dentro de capas e cartões escuros.
5. **Varredura anti-vazamento de TeX:** antes de renderizar HTML sem MathJax/KaTeX, cheque via regex se não escaparam tokens brutos (`_{`, `^{`, `\frac`, `\sum`) nos títulos ou parágrafos.
