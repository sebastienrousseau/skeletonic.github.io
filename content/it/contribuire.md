---
title: "Contribuire"
description: "Come segnalare problemi, proporre modifiche e inviare pull request a Skeletonic Stylus."
layout: page
permalink: https://skeletonic.com/it/contribuire/
date: 2026-04-08
author: Sebastien Rousseau
language: it
theme_color: "hsl(210, 100%, 42%)"
keywords: "contribuire, open source, pull request, issue, convenzioni"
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

Skeletonic Stylus e un progetto open source; contributi di qualsiasi dimensione sono benvenuti — dalla correzione di errori di battitura ai nuovi componenti.

<hr class="hr-text" data-content="Avvio rapido">

## Avvio rapido

```bash
# 1. Fork &amp; clone
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Installa (pnpm via corepack)
corepack enable
pnpm install

# 3. Build
pnpm run build           # pipeline completa (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint &amp; test
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Convenzioni">

## Convenzioni

- **Nomi dei branch:** `feat/breve-descrizione`, `fix/breve-descrizione`, `docs/breve-descrizione`.
- **Commit:** [Conventional Commits](https://www.conventionalcommits.org).
  Tutti i commit sono firmati.
- **Stylus:** indentazione a 4 spazi, niente punti e virgola, preferire `$variables` ai numeri magici, ogni classe pubblica risiede in un cascade layer.
- **Accessibilita:** ogni nuovo componente deve dimostrabilmente soddisfare WCAG 2.2 AA; esegui `node scripts/a11y-test.mjs` sulla pagina showcase prima di aprire una PR.
- **Budget di dimensione:** il foglio di stile principale deve restare sotto gli **8 KB gzipped**. Se la tua modifica lo supera, giustificalo nella PR.

<hr class="hr-text" data-content="Pull request">

## Pull request

1. Apri prima una issue per qualsiasi modifica non banale — evita lavoro inutile.
2. Mantieni le PR focalizzate: una modifica logica per PR.
3. Aggiorna il `CHANGELOG.md` sotto "Unreleased".
4. Assicurati che la CI sia verde prima di richiedere la review.
5. Lo squash-merge e il default; i messaggi di commit verranno ripuliti al merge.

<hr class="hr-text" data-content="Codice di condotta">

## Codice di condotta

Partecipando, accetti di rispettare il
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Sii gentile, sii paziente, presumi buone intenzioni.

[Apri una issue ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Apri una PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
