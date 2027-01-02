# QA Determinístico de PDF & Protocolo de Selo Ouro Recursivo

Barreiras determinísticas obrigatórias antes de qualquer auditoria visual e protocolo de certificação independente para livros e mini-livros técnicos.

## 1. Gates Determinísticos Obrigatórios (`exit != 0` em qualquer violação)

Execute todos os checks abaixo antes de enviar páginas para inspeção visual:

1. **Log estrito do LuaLaTeX:**
    - Zero erros fatais (`! `), zero referências/citações indefinidas (`There were undefined references`, `Reference ... undefined`, `Citation ... undefined`), zero rótulos duplicados e `Overfull \hbox` abaixo do teto (`>= 15pt` é falha imediata; registrar ocorrências menores).
2. **Formato PDF 2.0 & Integridade Textual:**
    - Cabeçalho real `%PDF-2.0` nos primeiros bytes do arquivo.
    - Zero vazamentos `(cid:\d+)` no texto extraído.
    - Zero páginas em branco (sem texto nem desenho vetorial).
    - Presença de bookmarks/outlines coerentes com `build/*.toc` / `build/*.aux`.
3. **Armadilha de UPM da Fonte `Inter` no `PyMuPDF` (Detecção de Micro-Fonte):**
    - Fontes OpenType com `unitsPerEm` diferente de `1000` (como `Inter` sob LuaHBTeX) fazem `span["size"]` no `PyMuPDF` reportar valores artificialmente baixos (~`3.3pt` no corpo), gerando falsos positivos sob limiares absolutos como `< 6.2pt`.
    - **Validação em duas camadas (imune a UPM):**
        - _Na origem (LuaLaTeX):_ meça a largura natural do conteúdo dentro de `diagrama` contra `\linewidth` e emita `[SYNTH-QA] fig=X.Y scale=...` no `.log`; falhe deterministicamente se `scale < 0.72`.
        - _No PDF (`PyMuPDF`):_ calcule a mediana de altura de bounding box (`bbox_h`) do corpo do próprio PDF e sinalize apenas spans legíveis com `bbox_h < 0.55 * median_body_h` (ignorando sub/sobrescritos matemáticos isolados de 1–2 caracteres).
4. **Gate de Preenchimento de Página Intermediária (`<= 28%` de Branco no Rodapé):**
    - Excluindo capa, páginas que precedem `\part` e a última página do documento, meça o maior `y1` entre blocos de texto e desenhos vetoriais dentro da mancha útil (ignorando cabeçalho e rodapé).
    - Qualquer página intermediária com mais de `28%` da altura útil vazia abaixo do último elemento reprova o gate e exige ajuste de floats/caixas.
5. **Colisões Geométricas de Texto & Recortes 240 DPI:**
    - Detecte interseções reais entre bounding boxes de spans distintos (acima da tolerância de kerning/subscrito) e exporte em **240 DPI** apenas capa, páginas com diagramas/alertas geométricos e amostra por parte para o auditor visual.

## 2. Protocolo Recursivo de Selo Ouro (Agnóstico a Modelo)

Separe rigorosamente **execução**, **julgamento** e **inspeção visual**, declarando apenas perfis abstratos de capacidade (`lightweight`, `reasoning-high`, `vision-hi`) — nunca nomes comerciais de modelos:

1. **Meta única:** toda obra busca **Selo Ouro** (cobertura conceitual fiel, fluidez contínua, 0 erros técnicos/erratas antigas, 0 prints de livros, 0 violações geométricas e rodapé preenchido).
2. **Juiz Cego Independente (`reasoning-high`):** avalia a obra compilada sem compartilhar contexto dos redatores, aplicando **amostragem estratificada nos 3 terços do livro** (início, meio, fim) com **teste de reconstrução cega anti-_name-drop_** (um conceito só conta como coberto se o leitor conseguir reconstruir sua mecânica/prova/algoritmo apenas pelo texto sintetizado, não por mera menção nominal).
3. **Auditor Visual (`vision-hi`):** inspeciona PNGs renderizados em 240 DPI verificando capa, legibilidade de diagramas, alinhamento de caixas, ausência de colisões e preenchimento até o rodapé.
4. **Loop Recursivo e Honestidade Absoluta:**
    - Havendo lacuna conceitual, estilo telegráfico ou defeito visual/geométrico, devolva diagnóstico cirúrgico por capítulo, aplique correção, recompile e reavalie.
    - **Regra anti-falsificação:** se a obra atingir o teto de iterações sem cumprir 100% dos critérios de Ouro, **jamais** falsifique o carimbo; grave o selo real merecido (`Prata`, `Bronze` ou `Pedra`) e marque a obra na fila `--below-target` para futuras rodadas.
