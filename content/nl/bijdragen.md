---
title: "Bijdragen"
description: "Hoe je issues kunt indienen, wijzigingen kunt voorstellen en pull requests kunt insturen voor Skeletonic Stylus."
layout: page
permalink: https://skeletonic.com/nl/bijdragen/
date: 2026-04-08
author: Sebastien Rousseau
language: nl
theme_color: "hsl(210, 100%, 42%)"
keywords: "bijdragen, open source, pull request, issue, conventies"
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

Skeletonic Stylus is een open-sourceproject; bijdragen van elke omvang
zijn welkom — van typecorrecties tot nieuwe componenten.

<hr class="hr-text" data-content="Snel starten">

## Snel starten

```bash
# 1. Fork &amp; kloon
git clone git@github.com:JOUW-GEBRUIKER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Installeren (pnpm via corepack)
corepack enable
pnpm install

# 3. Bouwen
pnpm run build           # volledige pipeline (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Linten &amp; testen
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Conventies">

## Conventies

- **Branchnamen:** `feat/korte-omschrijving`, `fix/korte-omschrijving`, `docs/korte-omschrijving`.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org).
  Alle commits worden ondertekend.
- **Stylus:** 4-spatie-inspringing, geen puntkomma's, voorkeur voor `$variables` boven
  magische getallen, elke publieke klasse bevindt zich in een cascade layer.
- **Toegankelijkheid:** elke nieuwe component moet aantoonbaar voldoen aan WCAG 2.2 AA;
  voer `node scripts/a11y-test.mjs` uit tegen de showcase voordat je een PR opent.
- **Groottebudget:** het kernstylesheet moet onder **8 KB gzipped** blijven.
  Als je wijziging dit overschrijdt, onderbouw het in de PR.

<hr class="hr-text" data-content="Pull requests">

## Pull requests

1. Open eerst een issue voor alles wat niet triviaal is — bespaart herwerk.
2. Houd PR's gefocust: één logische wijziging per PR.
3. Werk de `CHANGELOG.md` bij onder "Unreleased".
4. Zorg dat CI groen is voordat je een review aanvraagt.
5. Squash-merge is de standaard; commitberichten worden opgeschoond bij merge.

<hr class="hr-text" data-content="Gedragscode">

## Gedragscode

Door deel te nemen, ga je akkoord met de
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Wees vriendelijk, wees geduldig, ga uit van goede bedoelingen.

[Open een issue ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Open een PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
