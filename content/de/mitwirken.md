---
title: "Mitwirken"
description: "Issues melden, Aenderungen vorschlagen und Pull Requests fuer Skeletonic Stylus einreichen."
layout: page
language: de
permalink: https://skeletonic.com/de/mitwirken/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "mitwirken, open source, pull request, issue, konventionen"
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

Skeletonic Stylus ist ein Open-Source-Projekt; Beitraege jeder Groesse sind willkommen — von Tippfehler-Korrekturen bis hin zu neuen Komponenten.

<hr class="hr-text" data-content="Schnellstart">

## Schnellstart

```bash
# 1. Fork & Clone
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Installation (pnpm via Corepack)
corepack enable
pnpm install

# 3. Build
pnpm run build           # vollstaendige Pipeline (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint & Test
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Konventionen">

## Konventionen

- **Branch-Namen:** `feat/short-thing`, `fix/short-thing`, `docs/short-thing`.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org).
  Alle Commits werden signiert.
- **Stylus:** 4 Leerzeichen Einrueckung, keine Semikolons, `$variables` statt
  Magic Numbers bevorzugen, jede oeffentliche Klasse lebt in einem Cascade Layer.
- **Barrierefreiheit:** Jede neue Komponente muss nachweislich WCAG 2.2 AA erfuellen;
  `node scripts/a11y-test.mjs` gegen den Showcase ausfuehren, bevor ein PR geoeffnet wird.
- **Groessenbudget:** Das Core-Stylesheet muss unter **8 KB gzipped** bleiben.
  Falls die Aenderung dieses Limit ueberschreitet, ist eine Begruendung im PR erforderlich.

<hr class="hr-text" data-content="Pull Requests">

## Pull Requests

1. Zuerst ein Issue eroeffnen fuer alles, was nicht trivial ist — spart Nacharbeit.
2. PRs fokussiert halten: eine logische Aenderung pro PR.
3. Das `CHANGELOG.md` unter "Unreleased" aktualisieren.
4. Sicherstellen, dass CI gruen ist, bevor ein Review angefordert wird.
5. Squash-Merge ist der Standard; Commit-Nachrichten werden beim Merge bereinigt.

<hr class="hr-text" data-content="Verhaltenskodex">

## Verhaltenskodex

Durch die Teilnahme erklaert sich jeder mit dem
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/) einverstanden.
Freundlich sein, geduldig sein, gute Absichten unterstellen.

[Issue eroeffnen](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[PR eroeffnen](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
