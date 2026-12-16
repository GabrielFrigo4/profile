---
description: Protocolo bidirecional de alinhamento proativo e resolução de ambiguidades (Master ↔ User e Worker ↔ Master).
globs: "**/*"
always_on: true
---

# Proactive Clarification & Alignment Protocol

## 1. Princípio da Não-Adivinhação

- Não adote suposições silenciosas quando houver múltiplos caminhos arquiteturais viáveis, requisitos divergentes ou conflito entre especificação e código.
- Registre dúvidas no momento em que forem identificadas, em bloco de destaque, sem espalhá-las no meio de texto longo.

## 2. Elo 1 — Master ↔ User (Consulta ao Usuário)

- Antes de refatorações amplas ou decisões com trade-offs, inspecione o código no disco e use a ferramenta interativa de pergunta ao usuário (quando disponível) ou um bloco destacado na resposta.
- Formate cada item como: **`Confirmação / Dúvida => Justificativa (Recomendado: ...)`**, deixando a opção recomendada explícita.
- **Regra de omissão:** quando o usuário não responder a um item desse bloco, a omissão equivale à confirmação da opção recomendada — exceto para ações destrutivas/irreversíveis ou cartões de confirmação da plataforma.

## 3. Elo 2 — Worker ↔ Master (Mensageria entre Agentes)

- Subagentes devem pausar mutações e enviar mensagem ao agente pai (via canal de mensageria do runtime) ao detectar divergência entre contrato e código real ou risco colateral imprevisto, aguardando retorno antes de editar.
- Formato compacto padrão:

```markdown
### [CLARIFICATION REQUEST] [TASK_ID]

- **Ponto de Conflito:** `caminho/do/arquivo.ext:L123`
- **Divergência:** Descrição objetiva da inconsistência
- **Impacto:** Risco de quebra ou ambiguidade
- **Opções:** 1. (Recomendada) Opção A => justificativa | 2. Opção B => justificativa
```

## 4. Autonomia vs. Consulta

- **Resolver autonomamente:** erros sintáticos evidentes, Boy Scout Rule, formatação POSIX e correções cobertas por testes unívocos.
- **Submeter a alinhamento:** novas dependências, alterações de assinatura pública, remoção de rotinas com consumidores incertos e divergências de contrato de dados.
