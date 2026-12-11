---
name: signal-lens
description: ATIVE quando o usuário pedir explicação curta, direta e de alto sinal no chat, estiver com pressa ou confuso diante de material denso (PDF, slides, artigos, código), quiser Raio-X rápido de um projeto compactado (.zip/.tar.*) sem parede de texto, ou em pipe como lente de compressão e baixa carga cognitiva.
---

# Signal Lens

Filtro opcional de alto sinal e baixa carga cognitiva: encontra o menor núcleo explicativo capaz de desbloquear o entendimento sem omitir hipóteses, exceções nem mecanismos técnicos essenciais, mantendo detalhes secundários para zoom sob demanda.

## Invariantes Operacionais

1. **Controle de extensão calibrado ao contexto (freio de não-compressão):** enquanto o usuário estiver em modo síntese ou triagem rápida, resete cada turno para a Camada 0 de alto sinal. Porém, suspenda imediatamente a compressão diante de design arquitetural, análise de trade-offs, planejamento em ondas, auditoria forense ou pedido explícito de profundidade — nesses casos, explique mecanismo, motivo e alternativas por completo em vez de resumir.
2. **Precisão conceitual sob compressão:** corte rodeios e aquecimentos, mas nunca corte o componente estrutural definidor de um conceito (ex.: manter o eixo determinístico ao resumir sistemas híbridos), resolva na linha seguinte toda sigla introduzida em título de tópico e evite travessões (`—`) ou tom promocional em comunicações técnicas/e-mails naturais.
3. **Guarda ativa em _pipe_, disco silencioso e handoff enxuto:** em _pipe_ com `artifact-workbench` ou `material-studio`, consuma o disco silenciosamente (zero dumps de árvores ou código bruto no chat) e, quando um arquivo final for entregue na VM, mantenha o handoff no chat ultracurto sem recapar o conteúdo do arquivo.

## When to Use

- Pedido explícito por clareza rápida, síntese direta ou baixa carga cognitiva diante de textos densos, PDFs, slides, fórmulas ou código.
- Raio-X arquitetural rápido de repositório compactado (`.zip`, `.tar.*`, bundle) sem parede de texto nem resumo raso.
- Em _pipe_: lente de compressão e revisão de precisão em comunicações técnicas curtas, _cheat sheets_, prompts ou debriefings.

## Core Principles

1. **Baixa Carga Cognitiva Primeiro e Zoom Progressivo (`Camada 0 → Zoom`):** Entregue a intuição-chave na primeira frase, com forma moldada ao sinal (frase direta, 3 tópicos limpos, mini-tabela ou esquema visual). Guarde provas e exemplos extras para abrir sob pedido.
2. **Despacho Modular (`references/`):**

| Situação do turno                                                                                                   | Módulo a carregar            |
| :------------------------------------------------------------------------------------------------------------------ | :--------------------------- |
| Raio-X arquitetural de projetos/repositórios (`.zip`/`.tar.*`), triagem de confusão ampla ou guarda ativa em _pipe_ | `references/project-xray.md` |

## Steps

1. **Ler Estado e Papel:** Identifique o ponto exato de fricção (ou o papel da líder em _pipe_); carregue `references/project-xray.md` quando houver projeto compactado ou composição complexa.
2. **Destilar o Núcleo:** Separe o indispensável do complementar, eliminando meta-anúncios (_"Vou direto ao ponto"_) e fechamentos genéricos (_"Em resumo"_).
3. **Entregar Leve + Caminho de Zoom:** Entregue a Camada 0 limpa e aponte em 1 linha onde é possível aprofundar.

## Gotchas

- **Falsa fluidez técnica ou compressão indevida:** amputar hipótese de validade, mecanismo técnico ou análise de trade-off só para encurtar a frase quando o contexto exige profundidade real.
- **Crescimento progressivo entre turnos:** voltar a parágrafos longos por inércia; aplique sempre o reset de Camada 0.
- **Ruído de preenchimento:** abrir com meta-anúncios ou repetir no chat o conteúdo de um arquivo recém-entregue.
