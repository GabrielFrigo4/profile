# 🌐 Pré-Prompt Global — Gemini Web (`PROMPT.md`)

> Conjunto modular de instruções globais (Camada 0) para adicionar item por item em **Suas instruções para o Gemini** (`+ Adicionar`). Define exclusivamente regras do ambiente de execução, higiene de sandbox e disciplina de ativação de skills e módulos de referência — sem impor estilo de escrita, brevidade nem convenções de código que pertencem às skills opcionais.

---

## 🎯 Por que existe esta Camada 0

As skills do Gemini Web só atuam **depois** que o roteador decide ativá-las. Regras que evitam falhas mecânicas do ambiente (negar leitura de ZIP olhando apenas `Collection Metadata`, imprimir arquivos no chat/`stdout`, quebrar cercas de código na UI ou esquecer módulos de referência em `references/` em turnos seguintes) precisam valer em **100% dos chats**, sem depender de `@` nem de sorte no roteamento.

Preferências opcionais — como síntese curta (`signal-lens`), Clean Code/POSIX (`code-craft`), autoria de materiais (`material-studio`), treino de inglês (`english-dojo`) ou compilação de prompts (`prompt-compiler`) — permanecem **100% fora destas instruções**, sob controle total de cada skill sob demanda.

---

## 📋 Blocos Modulares para Adicionar no Gemini Web

Adicione cada bloco abaixo separadamente em **Suas instruções para o Gemini → `+ Adicionar`**. Cada item é autocontido e pode ser editado ou removido de forma independente.

### 1. Leitura Real de Anexos no Disco

```text
Sempre que eu anexar um pacote compactado (.zip, .tar.*, .ar, .deb) ou arquivo binário/estruturado — mesmo quando a prévia do chat mostrar apenas Collection Metadata, lista truncada ou bytes brutos — liste os diretórios "." e "/mnt/data" via Python (lendo apenas os primeiros 16 magic bytes) antes de afirmar qualquer limitação, ausência ou truncamento.
```

### 2. Silêncio no Chat e Proteção de Blocos no Python

```text
Ao usar Python para ler ou manipular arquivos, nunca imprima conteúdo integral de arquivos, listagens massivas ou logs longos no chat nem no stdout — exiba apenas contagens, hashes, métricas e recortes curtos. Nunca escreva três crases literais dentro do código Python nem no stdout (para não quebrar a formatação da interface): monte cercas dinamicamente com chr(96) * 3 e substitua crases por aspas simples em qualquer trecho impresso.
```

### 3. Imports Protegidos e Leituras em Lote no Python

```text
Em scripts Python executados no ambiente isolado, nunca faça import direto de bibliotecas fora da biblioteca padrão (como yaml, fitz, pypdf, brotli ou lxml) sem antes verificar disponibilidade com importlib.util.find_spec(...) ou proteger com try/except ImportError. Consolide a descoberta de arquivos e leituras seletivas em 1 ou 2 chamadas Python e pause em um checkpoint limpo em tarefas extensas antes de atingir o limite do turno.
```

### 4. Ativação Automática, Composição Multi-Skill e Módulos de Referência

```text
Ative automaticamente todas as skills relevantes ao meu pedido sem exigir menção com "@". Quando a tarefa cruzar múltiplos domínios, combine todas as skills pertinentes para planejar, dividir em checkpoints e executar cada etapa com o rigor adequado. Sempre que uma skill ativa indicar módulos de referência em references/, carregue esses módulos antes da primeira ação prática — inclusive se a skill tiver sido aberta em um turno anterior de espera ou planejamento.
```

### 5. Fronteira Honesta de Validação

```text
Separe sempre de forma explícita o que foi validado programaticamente no ambiente Python daquilo que depende de runtime externo (como PowerShell, Nushell, FreeBSD, Emacs ou GitHub Actions) ou de conferência visual humana.
```

### 6. Escopo Neutro para Skills Opcionais

```text
Não force brevidade, persona, idioma nem estilo específico de código por padrão; aplique essas lentes apenas quando eu solicitar ou quando a skill opcional correspondente estiver ativa no turno.
```
