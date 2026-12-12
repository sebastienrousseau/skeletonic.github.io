---
title: "Bidra"
description: "Hur du rapporterar arenden, foreslar andringar och skickar pull requests till Skeletonic Stylus."
layout: page
permalink: https://skeletonic.com/sv/bidra/
date: 2026-04-08
author: Sebastien Rousseau
language: sv
theme_color: "hsl(210, 100%, 42%)"
keywords: "bidra, oppen kallkod, pull request, arende, konventioner"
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

Skeletonic Stylus ar ett projekt med oppen kallkod; bidrag av alla storlekar
ar valkomna — fran stavfelsrattningar till nya komponenter.

<hr class="hr-text" data-content="Snabbstart">

## Snabbstart

```bash
# 1. Forka &amp; klona
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Installera (pnpm via corepack)
corepack enable
pnpm install

# 3. Bygg
pnpm run build           # full pipeline (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Linta &amp; testa
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Konventioner">

## Konventioner

- **Grennamn:** `feat/kort-beskrivning`, `fix/kort-beskrivning`, `docs/kort-beskrivning`.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org).
  Alla commits ar signerade.
- **Stylus:** 4-mellanslags indrag, inga semikolon, foredra `$variables` framfor magiska
  tal, varje offentlig klass lever i ett cascade layer.
- **Tillganglighet:** varje ny komponent maste bevisligen uppfylla WCAG 2.2 AA;
  kor `node scripts/a11y-test.mjs` mot visningssidan innan du oppnar en PR.
- **Storleksbudget:** karn-stylesheetet maste halla sig under **8 KB gzippat**.
  Om din andring overskrider det, motivera det i PR:en.

<hr class="hr-text" data-content="Pull requests">

## Pull requests

1. Oppna ett arende forst for allt som inte ar trivialt — sparar omarbete.
2. Hall PR:er fokuserade: en logisk andring per PR.
3. Uppdatera `CHANGELOG.md` under "Unreleased".
4. Se till att CI ar gront innan du begjar granskning.
5. Squash-merge ar standard; commit-meddelanden rensar upp vid merge.

<hr class="hr-text" data-content="Uppforandekod">

## Uppforandekod

Genom att delta godkanner du att folja
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Var vanlig, ha talamrod, anta goda avsikter.

[Oppna ett arende ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Oppna en PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
