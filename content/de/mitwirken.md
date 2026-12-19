---
title: "Mitwirken bei Skeletonic CSS | Leitfaden für Entwickler"
description: "So melden Sie Fehler, schlagen Änderungen vor, bauen Skeletonic CSS lokal und führen die Prüfungen aus, bevor Sie einen Pull Request einreichen."
layout: page
permalink: https://skeletonic.com/de/mitwirken/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "mitwirken, Open Source, Pull Request, Issue, Konventionen"
language: de
schema_type: "TechArticle"
translation_key: "/contribute/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "Ein Open-Source-CSS-Framework, das gzippt unter 1 kB beginnt, mit responsiven Layouts, fließender Typografie und optionalen UI-Komponenten."
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2021-2026"
licence_note: "All rights reserved."
software_name: "Skeletonic"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://github.com/sebastienrousseau/skeletonic-stylus"
software_version: "0.0.17"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Erste Schritte"
nav_1_url: "/de/erste-schritte/"
nav_2_label: "Komponenten"
nav_2_url: "/de/komponenten/"
nav_3_label: "Beispiele"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "Über uns"
foot_a_1_label: "Über uns"
foot_a_1_url: "/de/ueber-uns/"
foot_a_2_label: "Erstellt mit SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Rechtliches"
foot_b_1_label: "Barrierefreiheit"
foot_b_1_url: "/de/barrierefreiheit/"
foot_b_2_label: "Nutzungsbedingungen"
foot_b_2_url: "/de/nutzungsbedingungen/"
foot_b_3_label: "Datenschutzerklärung"
foot_b_3_url: "/de/datenschutz/"
foot_c_title: "Support"
foot_c_1_label: "Kontakt"
foot_c_1_url: "/de/kontakt/"
foot_d_title: "Folgen Sie uns"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "Bei Skeletonic CSS mitwirken"
---

Ein klareres Beispiel, eine kleine Korrektur oder eine neue Komponente können Skeletonic für alle verbessern. Beginnen Sie mit einem reproduzierbaren Issue oder bauen und testen Sie eine Änderung lokal mit den Schritten unten.

<hr class="hr-text" data-content="Schnellstart">

## Schnellstart

```bash
# 1. Fork &amp; clone
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Install (pnpm via corepack)
corepack enable
pnpm install

# 3. Build
pnpm run build           # full pipeline (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint &amp; test
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Conventions">

## Konventionen

- **Branch-Namen:** `feat/short-thing`, `fix/short-thing`, `docs/short-thing`.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org). Alle Commits sind signiert.
- **Stylus:** 4 Leerzeichen Einrückung, keine Semikolons, `$variables` statt magischer Zahlen, jede öffentliche Klasse liegt in einem Cascade Layer.
- **Barrierefreiheit:** Jede neue Komponente muss nachweislich WCAG 2.2 AA erfüllen; führen Sie `node scripts/a11y-test.mjs` auf der Showcase-Seite aus, bevor Sie einen PR eröffnen.
- **Größenbudget:** Skeletonic Starter muss unter **1 kB gzippt** (1.000 Byte) bleiben und der Core unter **3 KB gzippt**. Die CI lässt den Build fehlschlagen, wenn eines davon sein Budget überschreitet.

<hr class="hr-text" data-content="Pull requests">

## Pull Requests

1. Eröffnen Sie für alles Nicht-Triviale zuerst ein Issue – das spart Nacharbeit.
2. Halten Sie PRs fokussiert: eine logische Änderung pro PR.
3. Aktualisieren Sie das `CHANGELOG.md` unter „Unreleased“.
4. Sorgen Sie dafür, dass die CI grün ist, bevor Sie ein Review anfordern.
5. Squash-Merge ist Standard; Commit-Nachrichten werden beim Merge bereinigt.

<hr class="hr-text" data-content="Verhaltenskodex">

## Verhaltenskodex

Mit Ihrer Teilnahme verpflichten Sie sich, den [Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/) einzuhalten. Seien Sie freundlich und geduldig und gehen Sie von guten Absichten aus.

[Ein Issue eröffnen ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) · [Einen PR eröffnen ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
