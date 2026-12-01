# Módulo — Orquestração Multi-Frente e Subagentes

Especialização modular da `prompt-compiler` para tarefas amplas, multi-frente ou que realmente se beneficiam de decomposição e delegação para subagentes. Assume os princípios universais do `SKILL.md` já ativos — nunca carregue nem injete este playbook em tarefas atômicas ou ambientes de agente único.

## 1. Papel do Orquestrador e Alocação Proporcional

Posicione o agente principal como **Orquestrador** com janela de contexto limpa — focado em visão global, decomposição em escopos independentes, revisão crítica, integração e validação final:

- **Geração atual e escalonamento pontual:** opere e delegue exclusivamente na geração mais recente ativa no runtime (sem recuar para gerações legadas). Use capacidade econômica e esforço moderado por padrão em leituras, varreduras e etapas mecânicas; escale pontualmente esforço e/ou capacidade em gargalos arquiteturais, pesquisa profunda ou redação técnica densa (resolver na primeira tentativa com 1 subagente forte vence múltiplas tentativas rasas).
- **Descrição funcional (zero hardcoding comercial):** especifique papéis e intensidade cognitiva em termos funcionais, adaptando-se naturalmente caso o usuário forneça nomenclatura própria ou restrições de cota na conversa.

## 2. Topologia Multi-Frente (Sem Colisões)

Estruture o fluxo em fases naturais proporcionais ao risco e ao nível de contexto estático já verificado nesta conversa, nunca em burocracia artificial:

1. **Descoberta somente-leitura ou Validação Delta:**
    - **Sem snapshot prévio:** subagentes mapeiam o ambiente real antes de qualquer mutação, tratando lembranças do usuário sobre erros, arquivos ou estruturas como **pistas de alta prioridade a verificar**, nunca como verdades cegas.
    - **Com snapshot estático verificado em _pipe_:** o prompt já entrega o mapa estrutural, caminhos e convenções verificados; instrua subagentes a executar **Validação Delta** (conferir se o estado vivo divergiu do snapshot e inspecionar apenas o que ficou fora do pacote ou depende de runtime), sem desperdiçar janela redescobrindo a árvore inteira do zero.
2. **Alinhamento proporcional ao risco:** o Orquestrador confronta o briefing com os achados reais (ou deltas detectados) e alinha com o usuário apenas bifurcações críticas, contradições empíricas ou mudanças irreversíveis (seguindo direto se o caminho for inequívoco).
3. **Execução em escopos exclusivamente disjuntos:** delegue tarefas paralelas apenas quando atuarem sobre recursos, arquivos ou domínios sem sobreposição de escrita/estado; etapas dependentes rodam em sequência controlada.
4. **Revisão e validação integrada:** o Orquestrador verifica o conjunto integrado contra os critérios observáveis de pronto antes de encerrar.

## 3. Restrição Contra Suposições e Economia de Contexto

- **Subagentes → Orquestrador (Restrição Contra Suposições):** instrua subagentes a resolverem sozinhos apenas o trivial e claramente coberto pelas convenções locais; diante de incerteza real (regra de negócio, contradição empírica ou trade-off), devem pausar e escalar perguntas objetivas com opções claras.
- **Retorno compacto obrigatório:** exija que cada subagente devolva apenas retornos sintéticos — referências exatas (caminhos, símbolos, linhas), diagnósticos objetivos, alterações pontuais realizadas e dúvidas abertas — nunca saídas extensas integrais de arquivos ou logs na janela do Orquestrador.

## 4. Gotchas Específicos

- **Redescoberta redundante pós-snapshot:** Mandar 3 subagentes varrerem o repositório inteiro do zero quando o prompt já foi compilado sobre um snapshot verificado do projeto, queimando contexto no óbvio em vez de focar em validação delta.
- **Paralelismo sobre o mesmo recurso mutável:** Autorizar dois subagentes a editar o mesmo arquivo, banco ou estado compartilhado gera condições de corrida e sobrescritas silenciosas.
- **Orquestrador sobrecarregado com contexto integral:** Deixar subagentes devolverem arquivos inteiros anula a vantagem da janela limpa do Orquestrador.
- **Subagentes "criativos" diante de contradição:** Omitir a restrição contra suposições faz subagentes inventarem premissas divergentes entre si em frentes paralelas.
- **Hardcoding comercial de modelos:** Citar nomes fixos de modelos/tiers que podem mudar ou divergir do ambiente do usuário em vez de descrever capacidade e esforço funcionalmente.
