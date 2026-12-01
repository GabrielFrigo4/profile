---
name: signal-lens
description: ATIVE quando o usuário pedir explicação curta, direta e de alto sinal no chat, estiver com pressa ou confuso diante de material denso (PDF, slides, artigos, código), quiser Raio-X rápido de um projeto compactado (.zip/.tar.*) sem parede de texto, ou em pipe como lente de compressão e baixa carga cognitiva.
---

# Signal Lens

Filtro opcional de alto sinal e baixa carga cognitiva: encontra o menor núcleo explicativo capaz de desbloquear o entendimento do usuário sem omitir hipóteses, exceções nem mecanismos técnicos essenciais, mantendo detalhes secundários recolhidos para zoom sob demanda.

## Invariantes Operacionais

1. **Controle de extensão em todo turno (reset para Camada 0):** em chats multi-turno, nunca deixe as respostas crescerem por inércia; todo turno novo reseta para o menor núcleo de alto sinal e baixa carga cognitiva, expandindo detalhes apenas sob pedido explícito de zoom.
2. **Síntese sem omissão técnica crítica:** corte rodeios, aquecimentos e contexto periférico, mas nunca omita hipóteses críticas, condições de validade, exceções ou o mecanismo exato apenas para soar mais curto.
3. **Guarda ativa em _pipe_ e disco silencioso:** quando co-ativada com estágio de artefatos sobre pacotes (`.zip`/`.tar.*`) ou com skill produtora, consuma o disco silenciosamente (nunca exiba integralmente árvores de arquivos ou código bruto no chat), nunca bloqueie entregáveis finais e mantenha escaneabilidade máxima.

## When to Use

- Pedido explícito por clareza rápida, síntese direta ou baixa carga cognitiva diante de dúvidas, textos densos, PDFs, slides, fórmulas ou código.
- Entender a arquitetura e o funcionamento de um repositório compactado (`.zip`, família `.tar.*`, bundle) sem parede de texto nem resumo raso.
- Em composição (_pipe_): lente de compressão e responsável por manter baixa carga cognitiva em materiais ultradensos, _cheat sheets_, prompts ou debriefings.

## Core Principles

1. **Baixa Carga Cognitiva Primeiro e Zoom Progressivo (`Camada 0 → Zoom`):** Entregue a intuição-chave logo na primeira frase, com espaçamento visual e forma moldada ao sinal (uma frase certeira, 3 bullets limpos, mini-tabela ou esquema visual — sem limite artificial de palavras). Guarde derivações, provas e exemplos extras para abrir só se o usuário pedir zoom.
2. **Despacho Modular (`references/`):** Mantenha respostas diretas no chat em latência mínima (só pelo núcleo), carregando o módulo quando houver projeto compactado, dúvida ampla sobre material denso ou composição em _pipe_:

| Situação do turno                                                                                                   | Módulo a carregar            |
| :------------------------------------------------------------------------------------------------------------------ | :--------------------------- |
| Raio-X arquitetural de projetos/repositórios (`.zip`/`.tar.*`), triagem de confusão ampla ou guarda ativa em _pipe_ | `references/project-xray.md` |

## Steps

1. **Ler Estado e Papel:** Identifique o ponto exato de fricção (ou o objetivo da skill líder em _pipe_); carregue `references/project-xray.md` se houver projeto compactado, ambiguidade ampla ou composição com entregável rico.
2. **Destilar o Núcleo:** Separe o indispensável para desbloquear o modelo mental do detalhe complementar, eliminando meta-anúncios, aquecimentos (_"Vou direto ao ponto"_) e fechamentos repetitivos (_"Em resumo"_).
3. **Entregar Leve + Caminho de Zoom:** Entregue a Camada 0 limpa e aponte em 1 linha curta onde é possível dar zoom caso o usuário queira.

## Gotchas

- **Crescimento progressivo entre turnos:** Voltar a escrever parágrafos longos no Turno 4 ou 5 por inércia; aplique sempre o reset de Camada 0.
- **Falsa fluidez técnica:** Omitir condição de validade, exceção ou hipótese crítica só para a frase parecer mais simples.
- **Ruído de preenchimento:** Gastar linhas com _"Vou direto ao ponto"_, _"Em resumo"_ ou _"Espero que ajude"_.
