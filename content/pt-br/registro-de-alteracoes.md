---
title: "Registro de alteracoes"
description: "Notas de release do Skeletonic Stylus, com a v2.0.0 completa."
layout: page
permalink: https://skeletonic.com/pt-br/registro-de-alteracoes/
author: Sebastien Rousseau
language: pt-br
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic changelog, notas de release, v2.0.0, semver"
name: "Skeletonic Stylus"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui.min.css"
extra_css_2: "/css/site.css"
tagline: "An accessible, modular Stylus CSS library: WCAG 2.2 ready, cascade-layered, about 7.5 KB gzipped."
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2021-2026"
licence_note: "All rights reserved."
software_name: "Skeletonic Stylus"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://github.com/sebastienrousseau/skeletonic-stylus"
software_version: "3.0.0"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "About"
nav_1_url: "/about/index.html"
nav_cta_label: "Get in touch"
nav_cta_url: "/contact/index.html"
foot_a_title: "About"
foot_a_1_label: "About us"
foot_a_1_url: "/about/index.html"
foot_a_2_label: "Made with SSG"
foot_a_2_url: "/made-with-ssg/index.html"
foot_b_title: "Legal"
foot_b_1_label: "Accessibility"
foot_b_1_url: "/accessibility/index.html"
foot_b_2_label: "Terms of use"
foot_b_2_url: "/terms/index.html"
foot_b_3_label: "Privacy Policy"
foot_b_3_url: "/privacy/index.html"
foot_c_title: "Support"
foot_c_1_label: "Contact Us"
foot_c_1_url: "/contact/index.html"
foot_d_title: "Follow Us"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
---

> **Translation note (2026-04-30).** v2.0.0 adds RTL support and a refreshed
> 2026 framework comparison. The English source is the canonical reference
> while these translations catch up. See <https://skeletonic.com/about/> ·
> <https://skeletonic.com/components/> · <https://skeletonic.com/benchmarks/>.

## v2.0.0 — 2026-04 (atual)

A revisao de "prontidao para release": a11y, cadeia de suprimentos,
higiene do repositorio.

### Acessibilidade (WCAG 2.2)
- **`$primary` escurecido** para `hsl(210, 100%, 42%)` para contraste AA
  contra texto branco em botoes / badges / links.
- **`$secondary` escurecido** para `hsl(195, 100%, 33%)`.
- Adicionados aneis **focus-visible** em cada elemento interativo.
- Adicionado wrapper **`@media (prefers-reduced-motion)`** no modulo
  de animacoes.
- Adicionada troca de tokens **`prefers-color-scheme: dark`**.
- Adicionado mixin **target-size(24px)** para atender WCAG 2.2 SC 2.5.8.
- Adicionados helpers **focus-not-obscured** de scroll-margin para
  headers fixos.

### Build &amp; cadeia de suprimentos
- **Cascade layers** — cada bloco agora vive em
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** gerado como parte do tarball npm.
- **Budgets `size-limit`** aplicados no CI: limite de 8 KB gzipped na
  folha de estilos principal.
- **CVE-2023-44270** (retorno de linha do postcss) corrigido via
  `pnpm.overrides`.
- Procedencia + assinatura no workflow de publicacao npm
  (`--provenance --access public`).
- Removido plugin arquivado `stylelint-a11y` da configuracao de lint.

### Higiene do repositorio &amp; pacote para consumidores
- Diretorio legado `package/` removido; `dist/` e agora a unica fonte
  de verdade para consumidores.
- README reescrito para refletir os caminhos de instalacao da v2.0.0.
- `dist/` e commitado; `debug/` e gerado e incluido no gitignore.
- Novo `.github/workflows/npm-publish.yml` acionado por tags.

### Correcoes de bugs (P0)
- **Regressao de seletor pai `row $:after`** — substituido `$` avulso por
  `&` em `src/stylus/components/_grid.styl`.
- **`.alternate`** aplicava erroneamente `animation-direction: reverse`
  em vez de `alternate`.
- **Namespacing `.alert-*`** — `.alert.success` → `.alert.alert-success`
  para evitar colisoes com classes de estado.

[Notas completas do release v2.0.0 no GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Historico">

## Releases anteriores

- **v1.1.6** — limpeza interna, atualizacao de dependencias.
- **v1.1.5** — adicionada paleta Material.
- **v1.1.0** — paleta Tachyons + refatoracao do grid.
- **v1.0.5** — ultimo release "legado" antes da revisao WCAG 2.2.
- **v1.0.0** — release publico inicial (2018).

Para um historico commit por commit, consulte a
[pagina de Releases no GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
