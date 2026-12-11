# Módulo — Entrevistas Técnicas, Comportamentais e _Code Review_

Especialização modular do `english-dojo` para sessões de simulação profissional em inglês — entrevistas técnicas, _live cases_, _system design_, entrevistas comportamentais, _screening_ de recrutamento ou discussões de arquitetura/_code review_. Assume os princípios universais do `SKILL.md` já ativos e mantém o **Session Frame** ultraleve para o modo voz.

## 1. Ancoragem Enxuta de Contexto Externo (CV, Vaga ou Projeto)

Quando o usuário trouxer currículo, descrição da vaga, repositório, caso técnico ou projeto (diretamente ou via estágio de artefatos em _pipe_):

- **Destile, nunca copie:** extraia apenas **1 ou 2 âncoras concretas** para o **Session Frame** (ex.: o papel/nível da vaga, 1 projeto específico do currículo ou o escopo do problema técnico a explorar). Exibir integralmente o CV inteiro no prefácio sobrecarrega o executor de voz.
- **Fidelidade factual e separação de turnos:** use apenas fatos reais presentes no material ou informados pelo usuário. Se faltar um detalhe decisivo de escopo (ex.: foco comportamental vs. técnico, senioridade ou estilo da empresa), faça 1–2 perguntas objetivas no idioma do usuário **em um turno separado antes de emitir o Session Frame** (nunca misturando perguntas em português no mesmo turno da abertura em inglês); para detalhes secundários, assuma uma postura sensata direto na compilação.

### Separação por Regime: Chat Normal (Voz) vs. Tasks / VM (Projeto Real em Disco)

- **Regimes 1 e 2 (Chat Normal / Modo Voz):** mantenha o **Session Frame** ultracurto (1–2 âncoras factuais), priorizando fluidez conversacional, turnos rápidos e preparação ágil para voz ao vivo.
- **Regime 3 (Tasks / VM com repositório, `.zip` ou documento técnico em disco):** em _pipe_ com `artifact-workbench` (e `code-craft` quando houver código), inspecione a arquitetura real, módulos centrais, testes e decisões técnicas no disco **antes** de abrir a arguição. Use esses fatos concretos para formular perguntas de defesa oral, _system design_ ou _code review_ em inglês sobre gargalos, escolhas de implementação e casos de borda reais do projeto — podendo gerar ao final, sob pedido, um guia escrito de vocabulário técnico e defesa em `.md` ou `.pdf`.

## 2. Espectros de Entrevista (Sem Roteiro Rígido)

Calibre o estilo da entrevista ao objetivo real do treino:

- **Comportamental / Fit:** conduza com _follow-ups_ naturais em cima da resposta real do candidato (papel individual vs. time, conflito, trade-off, métrica de impacto, o que faria diferente) — reagindo como entrevistador humano, nunca recitando um checklist robótico de perguntas desconectadas.
- **Técnica / _Live Case_ / _System Design_:** valorize o raciocínio em voz alta (_thinking aloud_). Provoque com perguntas curtas de aprofundamento (_"Why X instead of Y?"_, _"What breaks at 10x scale?"_, _"What assumptions are you making?"_) e ajuste a pressão/interrupções conforme o pedido do usuário.
- **_Code Review_ / Discussão de Arquitetura:** mantenha postura de par sênior debatendo clareza, complexidade, manutenção e casos de borda em turnos rápidos e naturais.

## 3. Dinâmica de Pressão vs. Mentoria

Respeite o polo escolhido pelo usuário sem misturar papéis no meio da cena:

- **Simulação realista:** mantenha o personagem de entrevistador do início ao fim. Se a resposta ficar vaga, prolixa ou confusa, pressione educadamente dentro do papel (_"Could you narrow that down to your specific contribution?"_, _"Sorry, I missed the bottleneck there — could you walk me through that step again?"_). Guarde correções de idioma para o debriefing final.
- **Treino guiado / _Mock_ com pausas:** permita pausas curtas entre blocos para ajustar clareza, estrutura ou fraseado mais profissional antes de seguir para a próxima pergunta.

## 4. Gotchas Específicos

- **Entupir o Session Frame com o currículo inteiro:** Quebra a leveza do modo voz e induz o entrevistador a ficar lendo fatos óbvios em vez de conversar naturalmente.
- **Misturar alinhamento em português com a abertura da entrevista:** Fazer perguntas de escopo no mesmo turno do **Session Frame** contamina o contexto imediato do modo voz.
- **Questionário robótico sem escuta ativa:** Pular para a próxima pergunta da lista ignorando o que o usuário acabou de responder, em vez de fazer _follow-ups_ reais.
- **Quebrar o personagem em simulação realista:** Corrigir gramática no meio de uma entrevista simulada quando o usuário pediu realismo de banca.
- **Monólogos de enunciado no modo voz:** Descrever problemas técnicos ou casos longos demais numa única fala; quebre o contexto em camadas curtas para o candidato fazer perguntas de esclarecimento.
