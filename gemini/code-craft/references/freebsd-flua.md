# Módulo — Automação Nativa no FreeBSD com `flua`

Especialização modular da `code-craft` para escrever scripts administrativos, ferramentas de sistema e automação de jails no FreeBSD usando **`/usr/libexec/flua`** (o interpretador Lua embutido no base system). Assume os princípios universais do `SKILL.md` já ativos — reconhecendo `flua` como exceção nativa e legítima ao POSIX puro sempre que o alvo for o ecossistema FreeBSD.

## 1. Papel do `flua` e Convenção Oficial (`style.lua(9)`)

O **`flua`** (`/usr/libexec/flua`) é o interpretador **Lua** mantido oficialmente no base system do FreeBSD, dispensando instalação de ports ou pacotes de terceiros para automação estruturada do sistema operacional. Embora tenha se originado da adoção de Lua no ecossistema do FreeBSD, hoje evolui continuamente em userland como alternativa mais segura, expressiva e estruturada a scripts `/bin/sh` complexos — especialmente para gerenciar jails, ler/emitir configurações UCL/JSON/YAML e executar subprocessos sem fragilidade de _word splitting_ ou _shell injection_.

Ao escrever código em `flua`, combine o Clean Code integral do `SKILL.md` com a convenção oficial `style.lua(9)` do FreeBSD:

- **Shebang explícito:** use sempre `#!/usr/libexec/flua` (nunca `#!/usr/bin/env lua`, que falha em um FreeBSD base sem ports).
- **Escopo exclusivamente `local`:** declare toda variável e função auxiliar como `local` para não poluir o ambiente global `_G`.
- **Nomes descritivos e tratamento explícito de erro:** capture e verifique o par `result, error_message` retornado pelas bibliotecas nativas do base system em vez de assumir sucesso silencioso.

## 2. Módulos do Base System e Postura _Probe-First_

Estes módulos fazem parte do ecossistema nativo do `flua` no FreeBSD moderno:

| Módulo                                | Documentação / Base                               | Finalidade principal                                                                                                                                                                                                                                  |
| :------------------------------------ | :------------------------------------------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `jail`                                | `jail(3lua)` (`libjail`)                          | Controle programático nativo de jails: `jail.getid`, `jail.getname`, `jail.list`, `jail.allparams`, `jail.getparams`, `jail.setparams`, `jail.attach`, `jail.remove` e flags como `jail.CREATE` e `jail.UPDATE`.                                      |
| `ucl`                                 | `libucl`                                          | Parsing e serialização nativa de UCL e JSON (formato de configuração nativo do FreeBSD e `pkg`).                                                                                                                                                      |
| `lyaml`                               | `libyaml`                                         | Leitura e emissão de arquivos YAML sem dependências externas.                                                                                                                                                                                         |
| `fbsd`                                | Base system                                       | Execução assíncrona via `fbsd.exec({"programa", ...})`: retorna `userdata` (`fbsd_process_t*` com `stdin`/`stdout`/`close`, sem exit code inteiro) e herda stdout. Para comandos síncronos com exit code real, use `os.execute` com quoting `q(...)`. |
| `lfs`                                 | LuaFileSystem                                     | Navegação de diretórios, estatísticas e manipulação de atributos de arquivos.                                                                                                                                                                         |
| `posix.*`                             | Subconjunto POSIX                                 | Chamadas de sistema essenciais (`posix.unistd`, `posix.sys.stat`, `posix.sys.utsname`, `posix.sys.wait`, `posix.libgen`, `posix.stdlib`).                                                                                                             |
| `hash`                                | `hash(3lua)` (`libmd`)                            | Cálculo de hashes suportados pela `libmd` do base system.                                                                                                                                                                                             |
| `freebsd.kenv` e `freebsd.sys.linker` | `freebsd.kenv(3lua)` / `freebsd.sys.linker(3lua)` | Leitura de variáveis de ambiente do kernel e inspeção de módulos carregados no kernel.                                                                                                                                                                |

### Evolução Contínua (_Probe-First_, Sem Lista Fechada)

O `flua` recebe novos módulos e expansões entre releases do FreeBSD. Nunca trate a tabela acima como lista fechada nem afirme que um módulo não existe sem verificação no host alvo:

- **Descoberta no host FreeBSD:** oriente `man 1 flua` e `apropos 3lua` para conferir os bindings disponíveis na versão exata instalada.
- **Carregamento defensivo em runtime:** em scripts que podem rodar em diferentes releases do FreeBSD, carregue módulos opcionais ou recentes via `pcall(require, module_name)` exibindo diagnóstico claro se o módulo não estiver presente naquela versão.

## 3. Padrões Limpos para Gestão de Jails e Subprocessos

- **Inspeção estruturada antes de mutar:** liste jails ativas com `jail.list` e consulte parâmetros específicos com `jail.getparams` em vez de fazer _parsing_ frágil da saída textual de `jls`.
- **Criação e atualização idempotentes:** ao configurar parâmetros via `jail.setparams`, combine explicitamente flags como `jail.CREATE | jail.UPDATE` conforme a intenção real (criar somente se não existir, atualizar existente ou garantir estado desejado) e verifique o retorno `jail_id, error_message`.
- **Execução síncrona com exit code real:** no FreeBSD 15.2, `fbsd.exec(argv)` retorna `userdata` (`fbsd_process_t*` com `stdin`/`stdout`/`close`, sem exit code inteiro/booleano) e escreve no stdout herdado. Para comandos síncronos que exigem código de saída confiável ou silenciamento de stdout, use `os.execute` com helper POSIX de escaping `q(...)` e `>/dev/null 2>&1` (e reserve `io.popen` para capturar stdout).
- **Privilégios e fronteira de validação:** operações de criação, remoção e `jail.attach` exigem privilégios adequados (`root` ou permissões delegadas no host/jail). Como o sandbox não roda kernel FreeBSD nem `/usr/libexec/flua`, sinalize sempre que a execução real das chamadas `jail(3lua)` precisa ser validada no host FreeBSD.

Exemplo em `flua` seguindo Clean Code integral, carregamento defensivo com `pcall`, variáveis exclusivamente `local` e saída estruturada via `ucl`:

```lua
#!/usr/libexec/flua

local function require_module(module_name)
    local loaded, module_or_error = pcall(require, module_name)
    if not loaded then
        io.stderr:write(string.format("missing flua module '%s': %s\n", module_name, tostring(module_or_error)))
        os.exit(1)
    end
    return module_or_error
end

local jail = require_module("jail")
local ucl = require_module("ucl")

local function collect_active_jails()
    local requested_parameters = { "jid", "name", "host.hostname", "path" }
    local active_jails = {}

    for jail_parameters in jail.list(requested_parameters) do
        active_jails[#active_jails + 1] = {
            id = jail_parameters.jid,
            name = jail_parameters.name,
            hostname = jail_parameters["host.hostname"],
            root_path = jail_parameters.path,
        }
    end

    return active_jails
end

local function main()
    local active_jails = collect_active_jails()
    local serialized_output = ucl.to_json({ jails = active_jails })
    io.write(serialized_output, "\n")
end

main()
```

## 4. Automação Serial PTY e Bhyve Headless

Ao automatizar provisionamento via console serial (ex.: OpenBSD/NetBSD em Bhyve usando Python `pty.openpty()`):

- Coloque o `slave_fd` em modo bruto (`tty.setraw`) para evitar eco duplicado e tradução indevida de `\r`/`\n`.
- Remova sequências ANSI do buffer antes de aplicar _pattern matching_ de prompts do instalador.
- Desabilite `graphics` e `xhci_mouse` durante o provisionamento serial _headless_ para manter o fluxo determinístico no console.
- Em caso de _timeout_ ou falha, emita os últimos blocos saneados da saída serial como diagnóstico objetivo.

## 5. Gotchas Específicos de `flua`

- **Usar shebang `#!/usr/bin/env lua`:** Em uma instalação base limpa do FreeBSD, o binário é `/usr/libexec/flua`; `lua` só existe se um port for instalado separadamente.
- **Confundir `/boot/lua` com `/usr/libexec/flua`:** O loader de boot usa ambiente Lua próprio com bindings de boot; scripts administrativos de userland rodam em `/usr/libexec/flua` com outra biblioteca de módulos (`jail`, `ucl`, `fbsd`, `posix.*`).
- **Esquecer `local` nas declarações:** Variáveis sem `local` vazam para o escopo global, dificultam depuração e violam `style.lua(9)`.
- **Ignorar erros retornados em múltiplas variáveis:** Módulos Lua do base system seguem o idioma `value, error_message`; não checar o erro transforma falhas de permissão ou parâmetro inválido em exceções crípticas adiante.
- **Tratar `fbsd.exec` como síncrono com exit code inteiro:** No FreeBSD 15.2, `fbsd.exec` retorna `fbsd_process_t*` (`userdata`), não um exit code inteiro; comparar `rc == 0` retorna sempre `false` e vaza stdout herdado. Prefira `os.execute` com escaping `q(...)` quando precisar de exit code síncrono ou `io.popen` para captura.
- **Presumir paridade fixa de módulos entre releases:** Entre releases do FreeBSD a lista de módulos nativos evolui continuamente; use `pcall(require, ...)` e `apropos 3lua` para confirmar suporte no host alvo.
