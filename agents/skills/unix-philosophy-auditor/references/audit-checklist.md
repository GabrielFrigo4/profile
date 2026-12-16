# Checklist de Auditoria UNIX e Formato de Relatório

Módulo de referência da skill `unix-philosophy-auditor` para auditorias estáticas e comportamentais. O texto completo dos 17 princípios UNIX de Eric S. Raymond vive em `PRINCIPLES.md`.

## Resumo Rápido dos 17 Princípios UNIX (Referência de Índice)

1. **Modularidade:** partes simples com interfaces limpas (SRP).
2. **Clareza:** legibilidade acima de truques crípticos.
3. **Composição:** entrada via `stdin`, saída limpa via `stdout`, suporte a pipes.
4. **Separação:** mecanismo separado de política e motor separado de interface.
5. **Simplicidade:** complexidade apenas quando estritamente necessária.
6. **Parcimônia:** programas grandes somente quando nada menor resolver.
7. **Transparência:** estado visível para inspeção e depuração.
8. **Robustez:** consequência de transparência e simplicidade sob falhas.
9. **Representação:** conhecimento dobrado em dados (tabelas/listas) em vez de cadeias `if/elif`.
10. **Menor Espanto:** seguir convenções UNIX (códigos de saída, flags, `/etc/`).
11. **Silêncio:** sem saída surpreendente, sem banners no sucesso.
12. **Reparo:** falhar ruidosamente e cedo (`set -eu`).
13. **Economia:** priorizar tempo do programador sobre ciclos de máquina.
14. **Geração:** gerar código repetitivo em vez de escrevê-lo manualmente.
15. **Otimização:** fazer funcionar antes de otimizar.
16. **Diversidade:** tolerar ambientes e sistemas heterogêneos.
17. **Extensibilidade:** projetar interfaces abertas à evolução.

## Checklist de Auditoria (8 Pontos)

1. **Ruído (Regra do Silêncio):** o comando, build ou loader imprime mensagens prolixas ou banners quando tudo deu certo sem flag `-v`?
2. **Formato de Saída (Regra da Composição):** a saída redirecionada para pipe (`! [ -t 1 ]`) contém sequências ANSI que quebram `grep`, `awk` ou `sed`?
3. **Falha Precoce (Regra do Reparo):** falhas em comandos intermediários são mascaradas? Exija `set -eu` ou verificação explícita de código de retorno.
4. **Soberania e Precedência Local (`Local > Global`):**
    - Respeita `$VAR` > Projeto > `$HOME` > `/usr/local/share`?
    - Força `sudo` cegamente sem verificar `doas` com `doas.conf` (`/etc/doas.conf`, `/usr/local/etc/doas.conf` ou `/usr/pkg/etc/doas.conf`)?
    - Sobrescreve configurações preexistentes sem backup (`.bak`) ou confirmação?
5. **Dados vs. Código (Regra da Representação):** há cascata longa de `if/elif` que cabe em tabela ou lista declarativa?
6. **Autonomia Reentrante e Hermetismo:** o módulo funciona isolado sem erros quando outros módulos estão ausentes? Deletar `.agents/` (`rm -rf .agents`) mantém 100% da operação?
7. **Antifragilidade e Auto-Cura:**
    - Valida existência física (`[ -f "$VAR" ]`) em vez de assumir caminho fixo?
    - Adota cascata ativa (Variável Explícita → Componente → XDG Data → XDG Config → Home → Global FHS)?
    - Aplica `chmod 0600` silencioso em arquivos sensíveis antes de invocar `ssh`/`gpg`?
    - Encaminha todos os argumentos extras (`"$@"`)?
8. **Desacoplamento Dev-Hub:** alterações em dotfiles, perfis, editores e skills foram feitas na bancada `<dev-hub>` e não no clone de runtime (salvo quando a bancada não existir)?

## Formato do Relatório de Auditoria

```markdown
### Relatório de Auditoria Unix — <Nome do Arquivo / Módulo>

- **Pontuação de Aderência:** X / 22 princípios satisfeitos.
- **Violações Detectadas:**
    - **Regra do Silêncio (Regra 11):** script emite 15 linhas de progresso sem flag `-v`.
    - **Regra da Composição (Regra 3):** códigos ANSI emitidos quando `stdout` está em pipe.
    - **Regra da Soberania (Regra 18):** invocação direta de `sudo` sem checar `doas` + `doas.conf`.
- **Ações Corretivas Propostas:**
    1. Proteger saídas visuais com `[ -t 1 ]`.
    2. Adotar cascata de elevação validando `doas.conf` antes de `sudo`.
```

## Literatura e Referências Oficiais

- **The Art of UNIX Programming** (Eric S. Raymond, 2003, Addison-Wesley): <http://www.catb.org/~esr/writings/taoup/> | Texto aberto: <http://www.catb.org/~esr/writings/taoup/html/>
- **The Open Group (POSIX.1-2024 / IEEE 1003.1):** <https://www.opengroup.org/> | Especificações: <https://pubs.opengroup.org/onlinepubs/9699919799/>
- **Antifragile: Things That Gain from Disorder** (Nassim Nicholas Taleb).
- **XDG Base Directory Specification:** <https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html>
