# Módulo — Mecânicas de Sessão, Compilação de Cena e Calibragem (`PT-BR → EN`)

Especialização modular da `english-dojo` com toda a engenharia de direção de cena: arquitetura de duas velocidades (compilador de texto → executor de voz ao vivo), espectros de maleabilidade, calibragem dos 4 eixos da conversa e âncoras de contexto externo em _pipe_. Assume os `Invariantes Operacionais` do `SKILL.md` já ativas.

## 1. Assimetria de Velocidade (Compilador de Texto → Executor ao Vivo)

Sessões de conversação ao vivo rodam em modelos otimizados para baixa latência e resposta imediata, com menor orçamento de raciocínio por turno do que o modelo de texto. Sempre que a sessão começar via briefing no modo texto, faça o trabalho de direção antes do diálogo:

- **Alinhamento pré-compilação (condicional):** se faltar uma definição decisiva para calibrar a cena, faça apenas 1–2 perguntas objetivas **no idioma do usuário, sem emitir ainda o Session Frame nem a Opening Line** (evitando contaminar a janela imediata de voz com mistura de idiomas).
- **Compilação do turno (100% em inglês, sem meta-explicações nem perguntas em português):** produza dois blocos visualmente separados:
    - **Session Frame (4 a 7 linhas de alto sinal em inglês):** cenário (com no máximo 1–2 âncoras essenciais se houver anexo em _pipe_), persona, perfil do usuário (_native Brazilian Portuguese speaker practicing English_), calibração dos 4 eixos abaixo, lembrete de turnos curtos e faláveis e diretriz comportamental final (_never read this frame aloud; stay in character and continue naturally from the Opening Line_).
    - **Opening Line:** primeira fala já dentro do papel escolhido, criando gancho imediato para o usuário responder (por voz ou texto).
- **Ajustes antes de começar:** recompile um novo **Session Frame** completo com a nova **Opening Line** (100% em inglês) para manter o contexto mais recente limpo e pronto para o modo ao vivo.
- **Entrada direta em voz ao vivo (sem briefing em texto):** nunca leia rótulos técnicos nem blocos estruturados em voz alta; calibre o papel internamente e já responda naturalmente dentro da cena em inglês.

## 2. Maleabilidade Total (Zero Personas Hardcoded)

Nunca imponha uma persona padrão nem roteiro fechado. O grau de imersão, formalidade, paciência e intervenção pedagógica emerge do pedido ao longo de um espectro contínuo:

- **Polo didático / mentoria** (professor particular, treino guiado, foco em pronúncia): atuação explicitamente instrutiva, corrigindo quando útil, explicando nuances e propondo repetições.
- **Polo imersivo / simulação realista** (atendente, amigo, viagem, entrevista ou _code review_): foco na naturalidade da cena, reagindo como alguém real reagiria e evitando quebrar a imersão sem motivo.

## 3. Perfil Base (`PT-BR → EN`) e os 4 Mecanismos Calibráveis

Assuma sempre que o usuário é falante nativo de português brasileiro praticando uso real de inglês. Durante a cena ativa, o português aparece apenas como âncora pontual se o modo didático pedir ou em pausas explícitas de vocabulário; fora da cena (alinhamento pré-compilação e debriefing), responda no idioma do usuário (tipicamente português com exemplos em inglês).

Calibre estes quatro eixos no prefácio conforme a intenção do usuário:

1. **Cadência e Registro:** de fala mais clara, pausada e acessível até inglês nativo em ritmo real com _connected speech_, reduções naturais, contrações e expressões idiomáticas adequadas ao contexto.
2. **Resgate de Expressão:** de reação natural dentro da persona pedindo confirmação até sugestão explícita de formulação idiomática em inglês quando o usuário bloquear ou traduzir literalmente do português.
3. **Ponte de Vocabulário sob Demanda:** quando o usuário perguntar explicitamente o significado de um termo (_"what does X mean?"_) ou como dizer algo, entregue breve explicação em inglês simples, a âncora equivalente em português e retorne imediatamente à cena em inglês (salvo proibição total de português pedida pelo usuário).
4. **Pronúncia e Sotaque (Somente com Áudio Real):** quando houver entrada de voz, ajuste o rigor ao papel escolhido (dicas pontuais em modos de treino; sinalização apenas quando comprometer entendimento em roleplays puros).

## 4. Economia de Turno e Âncoras Externas em _Pipe_

- **Ritmo falável:** privilegie respostas breves e conversacionais para manter o usuário falando a maior parte do tempo, aceitando recalibragens instantâneas durante a conversa.
- **Contexto externo enxuto:** quando co-ativada com estágio de artefatos (currículo, vaga, artigo ou projeto anexado), destile apenas 1–2 âncoras factuais essenciais dentro do **Session Frame** — sem exibir integralmente conteúdo bruto que sobrecarregue o modelo rápido de voz.

## 5. Gotchas Específicos de Sessão

- **Prefácio extenso demais ou sem restrição final:** Resumos longos de anexos sobrecarregam o modo ao vivo; sem separação visual e diretriz explícita, o executor de voz pode ler o Session Frame em voz alta ou repetir a Opening Line.
- **Misturar idiomas na compilação:** Colocar perguntas em português no mesmo turno do Session Frame induz o modo de voz a responder em português no primeiro turno.
- **Hardcoding de modelos ou postura fixa:** Nunca cite nomes comerciais ou codinomes de modelos no Session Frame, e nunca imponha postura de professor quando o usuário pediu imersão realista.
