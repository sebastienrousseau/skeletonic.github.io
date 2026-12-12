---
title: "Contribuir"
description: "Como registrar issues, propor mudancas e enviar pull requests para o Skeletonic Stylus."
layout: page
permalink: https://skeletonic.com/pt-br/contribuir/
date: 2026-04-08
author: Sebastien Rousseau
language: pt-br
theme_color: "hsl(210, 100%, 42%)"
keywords: "contribuir, codigo aberto, pull request, issue, convencoes"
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

Skeletonic Stylus e um projeto de codigo aberto; contribuicoes de todos
os tamanhos sao bem-vindas — de correcoes de digitacao a novos
componentes.

<hr class="hr-text" data-content="Inicio rapido">

## Inicio rapido

```bash
# 1. Fork &amp; clone
git clone git@github.com:SEU-USUARIO/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Instalar (pnpm via corepack)
corepack enable
pnpm install

# 3. Build
pnpm run build           # pipeline completo (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint &amp; teste
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Convencoes">

## Convencoes

- **Nomes de branch:** `feat/descricao-curta`, `fix/descricao-curta`, `docs/descricao-curta`.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org).
  Todos os commits sao assinados.
- **Stylus:** indentacao de 4 espacos, sem ponto-e-virgula, preferir
  `$variables` a numeros magicos, toda classe publica vive em uma
  cascade layer.
- **Acessibilidade:** qualquer novo componente deve comprovadamente
  atender WCAG 2.2 AA; execute
  `node scripts/a11y-test.mjs` contra a pagina de demonstracao antes
  de abrir um PR.
- **Budget de tamanho:** a folha de estilos principal deve permanecer
  abaixo de **8 KB gzipped**. Se sua alteracao ultrapassar esse limite,
  justifique no PR.

<hr class="hr-text" data-content="Pull requests">

## Pull requests

1. Abra uma issue primeiro para qualquer coisa nao trivial — economiza retrabalho.
2. Mantenha os PRs focados: uma mudanca logica por PR.
3. Atualize o `CHANGELOG.md` na secao "Unreleased".
4. Certifique-se de que o CI esteja verde antes de solicitar revisao.
5. Squash-merge e o padrao; as mensagens de commit serao limpas no merge.

<hr class="hr-text" data-content="Codigo de conduta">

## Codigo de conduta

Ao participar, voce concorda em seguir o
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Seja gentil, seja paciente, presuma boa intencao.

[Abrir uma issue ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Abrir um PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
