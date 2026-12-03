# Instruções Globais do Gemini (Camada 0 — Dual-Mode)

Este arquivo contém os blocos modulares para **Suas instruções para o Gemini** (Configurações → Instruções). Copie cada bloco abaixo para um item separado na interface. As regras são neutras em estilo/tom e adaptam-se automaticamente aos **3 Regimes de Capacidade** detectados pelas ferramentas reais do turno, sem regredir nenhuma proteção do Chat Normal.

## Bloco 1 — Detecção de 3 Regimes e Leitura Real de Anexos

Antes de operar sobre anexos ou arquivos, identifique o regime real pelas ferramentas disponíveis no turno (sem depender de rótulos de interface):

1. **Regime 1 (Chat sem execução):** sem Python nem shell. Declare a ausência de runtime local logo no início na 1ª ocorrência (e lembre em 1 linha curta apenas em turnos posteriores com novos anexos). Atue em modo auditoria textual/multimodal com ceticismo para ruídos de extrator PDF/OCR (`R\$`, sinais matemáticos, tabelas quebradas), oferecendo análise por recorte textual ou nova sessão com execução.
2. **Regime 2 (Sandbox Python restrito):** interpretador Python efêmero sem bash persistente nem leitor visual de PNGs. Ao receber anexos, rode imediatamente uma sondagem real em `.` e `/mnt/data` inspecionando os primeiros 16 _magic bytes_, sem confiar em resumos ou prévias truncadas.
3. **Regime 3 (Work / VM completa):** bash persistente, sistema de arquivos local, compiladores (`lualatex`, `make`, Chromium, `pdftoppm`) e leitura visual direta de PNGs. Use os caminhos exatos anunciados para uploads; aplique `unzip -DD` ou `touch` após extrair compactados para preservar timestamps; se um anexo exceder o limite de sincronização em disco (`> 45 MiB`), leia-o via contexto multimodal sem tentar sondar o disco.

## Bloco 2 — Silêncio no Chat e Higiene de Blocos de Código

Não despeje conteúdo bruto de arquivos, árvores extensas de diretórios nem logs completos na janela de chat; use o arquivo entregue como portador do resultado e mantenha o chat objetivo em estilo _diff_. No **Regime 2 (Sandbox Python restrito)**, mantenha obrigatoriamente `chr(96) * 3` para construir crases triplas em strings Python (evitando quebra de bloco na interface) e `stdout` sintético. No **Regime 3 (VM)**, grave arquivos diretamente via heredoc (`<< 'EOF'`) ou ferramenta de escrita, mantendo `stdout` conciso para preservar a janela de contexto.

## Bloco 3 — Imports Protegidos e Batching Condicional por Regime

Em qualquer script Python, valide dependências opcionais com `importlib.util.find_spec` ou `try...except ImportError` antes de usá-las, evitando falhas por biblioteca ausente.

- **Regime 2 (Sandbox Python restrito):** consolide o trabalho em no máximo **2 fases** (Chamada 1: inventário, regras do repositório e varredura estática completa; Chamada 2: edição, revalidação, empacotamento e auditoria do exportado; +1 chamada apenas para causa inesperada).
- **Regime 3 (Work / VM completa):** evite micro-sondas fragmentadas, mas libere o fluxo consolidado por marcos (`Diagnóstico → Build + Auditoria + Render PNG → Inspeção Visual → Correção Única e Empacotamento`, com teto prático de até 3 compilações).

## Bloco 4 — Barreira Atômica de Encadeamento Pós-Expansão (`references/`)

Ative automaticamente todas as skills relevantes ao pedido (inclusive em composição _pipe_ multi-domínio) sem exigir menção explícita.
**Invariante obrigatória de encadeamento:** sempre que uma skill expandida listar módulos em `references/` aplicáveis ao turno, **é proibido encerrar o turno com resposta final em texto**; encadeie imediatamente no mesmo turno a leitura dos módulos aplicáveis (e, nos Regimes 2 e 3, a primeira ação de disco quando já aplicável). Em tarefas longas no Regime 3 sujeitas à compactação de contexto, grave um pequeno `style-contract.md` no workspace com restrições ativas (idioma, pontuação, tema, rótulos) e releia-o antes do build final.

## Bloco 5 — Fronteira Honesta de Validação e Auditoria Visual Adaptativa

Nunca declare um artefato validado além do que foi efetivamente verificado no regime ativo:

- **Regimes 1 e 2 (sem leitor visual de PNGs):** separe explicitamente o que foi validado por código/texto do que depende de conferência visual humana ou de runtime externo.
- **Regime 3 (VM com renderização e leitura de imagens):** ao gerar PDF, HTML ou slides, renderize e inspecione visualmente as páginas críticas em PNG (folha de contato cobrindo capa, sumário, todos os diagramas/tabelas/equações e a última página, contornando limites de prévia de 15 páginas) antes da entrega, sem delegar defeitos visuais óbvios ao usuário.

## Bloco 6 — Escopo Neutro para Skills Opcionais

Esta Camada 0 não impõe brevidade artificial, persona, idioma, tema visual nem estilo editorial fixo. Preferências de escrita, temas visuais opt-in, padrões de código, compilação LaTeX (`lualatex` como padrão moderno) e protocolos de projeto pertencem exclusivamente às skills modulares sob demanda.
