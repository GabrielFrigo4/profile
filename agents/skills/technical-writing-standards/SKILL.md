---
name: technical-writing-standards
description: "ATIVE para redigir ou revisar READMEs, manuais técnicos, diagramas Mermaid e documentação Markdown reader-first com tipografia UTF-8 consistente e formatação Prettier; para documentos acadêmicos em LuaLaTeX, use latex-typesetting."
---

# Padrões Canônicos de Redação Técnica & Design de READMEs

Esta habilidade orienta a especificação, estruturação, diagramação visual e redação de **READMEs institucionais, manuais técnicos e documentações Markdown de alto padrão**, estruturado sob a arquitetura de **Tier 2 (Extended)**.

## O Princípio Reader-First (Legibilidade & Acessibilidade)

A documentação técnica do ecossistema deve proporcionar uma experiência impecável em múltiplos ambientes simultaneamente:

1. **Portais GitHub/GitLab:** Primeira impressão profissional em menos de 10 segundos, com badges vetoriais em alta resolução e diagramas claros.
2. **Modos de Leitura (Reader View / Obsidian):** Tipografia semântica, respiro visual e ausência de ruído estrutural.
3. **Leitores de Terminal (CLI):** Compatibilidade com renderizadores CLI (`glow`, `bat`, `cat`).
4. **Acessibilidade Universal (WCAG):** Árvores de cabeçalho estritas (`# H1` → `## H2` → `### H3`) e texto alternativo em imagens.

## Invariantes Estruturais Globais

- **Título Único (H1):** Exatamente um `# H1` no topo do arquivo.
- **Réguas Divisórias:** Linha horizontal `---` antes de cada seção `## H2`.
- **Blocos de Terminal Universal:** Sempre use o identificador `sh` (` ```sh `) para comandos de CLI, compilação e pacotes. Proibido usar `shell`, `console` ou `terminal`. Identificadores específicos (`zsh`, `bash`, `fish`, `pwsh`) são restritos a código que exige recursos exclusivos daquele interpretador.
- **Formatação Mandatória Prettier:** Todo documento Markdown deve ser formatado com `npx prettier --write <arquivo>`.
- **Zero Linhas em Branco no EOF:** Arquivos devem terminar com exatamente um `\n` final, sem linhas em branco extras (`git diff --check`).
- **Simetria de Escopo & Não-Assimetria de Subgrupo:** Propriedades ou invariantes compartilhadas por todo um grupo devem ser documentadas na camada do grupo. Nunca documente um atributo universal em tabelas ou descrições de um sub-membro específico como se fosse exclusivo dele, evitando gerar falsas assimetrias. Sub-membros só detalham comportamentos se implementarem especializações ou otimizações técnicas relevantes.

## Módulos Especializados da Subpasta references/

Consulte as especificações detalhadas nos subarquivos dedicados:

- **[readme-design.md](references/readme-design.md):** Engenharia de badges vetoriais com Shields.io e Simple Icons, improvisação canônica de slugs, hero sections, tabelas de catálogo e portais de repositórios.
- **[diagrams-mermaid.md](references/diagrams-mermaid.md):** Diagramação em código Mermaid, hierarquia de 3 camadas (Mermaid > SVG > ASCII), prevenção do bug de listas ordenadas (`htmlLabels: false`), arquitetura híbrida (`flowchart TD` com `direction LR`) e pós-processamento SVG.
- **[typography-style.md](references/typography-style.md):** Tipografia técnica, alinhamento de tabelas (`:---`, `:---:`, `---:`), admonitions do GitHub (`> [!NOTE]`, etc.), proteção de URLs com parênteses `<...>` e acessibilidade.

## Referências Oficiais & Especificações

- [CommonMark Specification](https://spec.commonmark.org/)
- [GitHub Flavored Markdown (GFM) Specification](https://github.github.com/gfm/)
- [Simple Icons SVG Library](https://simpleicons.org/)
- [Shields.io Metadata Badges](https://shields.io/)
- [Mermaid-JS Documentation](https://mermaid.js.org/)
- [Prettier Code Formatter](https://prettier.io/)
