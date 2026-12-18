---
description: Protocolo bidirecional de alinhamento proativo (Master <-> User e Worker <-> Master) e bloqueio duro da Trava de Soberania.
globs: "**/*"
always_on: true
---

# Proactive Clarification & Alignment Protocol

## 1. Princípio da Não-Adivinhação

- Não adote suposições silenciosas quando houver múltiplos caminhos arquiteturais viáveis, requisitos divergentes ou conflito entre especificação e código.
- Registre dúvidas no momento em que forem identificadas, em bloco de destaque, sem espalhá-las no meio de texto longo.

## 2. Elo 1: Master <-> User (Consulta ao Usuário)

- Antes de refatorações amplas ou decisões com trade-offs, inspecione o código no disco e use a ferramenta interativa de pergunta ao usuário (quando disponível) ou um bloco destacado na resposta.
- Formate cada item como: **`Confirmação / Dúvida => Justificativa (Recomendado: ...)`**, deixando a opção recomendada explícita.
- **Regra de omissão:** quando o usuário não responder a um item desse bloco, a omissão equivale à confirmação da opção recomendada, **exceto** para ações destrutivas/irreversíveis, cartões de confirmação da plataforma ou qualquer item da **Trava de Soberania do Dono**.

## 3. Elo 2: Worker <-> Master (Mensageria entre Agentes)

- Subagentes devem pausar mutações e enviar mensagem ao agente pai ao detectar divergência entre contrato e código real, colisão de ownership ou risco colateral imprevisto, aguardando retorno antes de editar.
- Formato compacto padrão:

```markdown
### [CLARIFICATION REQUEST] [TASK_ID]

- **Ponto de Conflito:** `caminho/do/arquivo.ext:L123`
- **Divergência:** Descrição objetiva da inconsistência
- **Impacto:** Risco de quebra ou ambiguidade
- **Opções:** 1. (Recomendada) Opção A => justificativa | 2. Opção B => justificativa
```

## 4. Autonomia vs. Bloqueio Duro (Trava de Soberania)

- **Resolver autonomamente:** erros sintáticos, bugs objetivos, vulnerabilidades, violações de portabilidade, regressões de latência (`bsh`), testes faltantes e código morto sem consumidor dentro do escopo aprovado.
- **Bloqueio duro (Trava de Soberania):** qualquer mudança que toque um item declarado na seção **Trava de Soberania do Dono** do `AGENTS.md` (global ou local do repositório) **nunca** entra em autonomia nem em omissão = confirmada. Preserve o design atual, exponha o diagnóstico objetivo e exija aprovação explícita do dono.
