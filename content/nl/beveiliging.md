---
title: "Beveiliging &amp; toeleveringsketen"
description: "Hoe Skeletonic Stylus v2.0.0 zijn buildpipeline beveiligt, releases ondertekent en een SBOM levert."
layout: page
permalink: https://skeletonic.com/nl/beveiliging/
date: 2026-04-08
author: Sebastien Rousseau
language: nl
theme_color: "hsl(210, 100%, 42%)"
keywords: "css beveiliging, sbom, cyclonedx, npm herkomst, openssf scorecard, toeleveringsketen"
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

## Prestaties

- **45,7&nbsp;KB geminificeerd · 8,3&nbsp;KB gzipped · 6,9&nbsp;KB brotli** voor het volledige kernstylesheet.
- **Geen JavaScript** — pure Stylus → pure CSS, geen runtime-kosten.
- **Cascade-layered** — overschrijvingen winnen zonder `!important`.
- **`size-limit`-budget afgedwongen** in CI bij elke commit.

Prestaties zijn een beveiligingsmaatregel. Elke byte die niet wordt verstuurd
is een byte minder om te auditen, ondertekenen en verifiëren.

## Toeleveringsketen samenvatting

| Maatregel | v2.0.0-status |
|---|---|
| **CycloneDX SBOM** | Gegenereerd bij elke release, opgenomen onder `dist/sbom.json` |
| **npm-herkomst** | Ingeschakeld (`--provenance --access public`) |
| **Ondertekende git-tags** | SSH-ondertekend door de beheerder |
| **Vastgepinde Dependabot** | Wekelijkse updates, automatisch beoordeeld |
| **Groottebudgetten** | `size-limit` 8 KB gzipped-plafond, faalt CI bij regressie |
| **Lint** | `stylelint` + a11y-controles bij elke push |
| **CodeQL** | Ingeschakeld voor `javascript` en configuratiebestanden |
| **CVE-2023-44270** | **Gepatcht** via `pnpm.overrides` die `postcss@7` verwijdert |

<hr class="hr-text" data-content="SBOM">

## CycloneDX SBOM

Elk gepubliceerd tarball bevat een CycloneDX SBOM op `dist/sbom.json`.
Je kunt een vers geïnstalleerd pakket verifiëren met:

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

De SBOM wordt gegenereerd met `cyclonedx-npm` tijdens de publicatieworkflow.

<hr class="hr-text" data-content="Herkomst">

## npm-herkomst

Het gepubliceerde artefact wordt ondertekend met behulp van
[npm-pakketherkomst](https://docs.npmjs.com/generating-provenance-statements).

Je kunt het na installatie verifiëren met:

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

De ondertekende attestatie koppelt het tarball terug aan de exacte GitHub
Actions-run die het heeft geproduceerd.

<hr class="hr-text" data-content="CVE's">

## Bekende CVE's &amp; patches

| CVE | Ernst | Status |
|---|---|---|
| **CVE-2023-44270** (postcss regelterugloop-parsing) | Gemiddeld | **Gepatcht** in v2.0.0 via `pnpm.overrides` die `postcss` upgradet naar ≥ 8.4.31 |

De Snyk-adviesdatabase en de GitHub Security Advisories-feed worden continu gemonitord;
beveiligingspatches worden geleverd als **patch-level releases**.

<hr class="hr-text" data-content="Melden">

## Een kwetsbaarheid melden

Open **geen** openbaar GitHub-issue voor een beveiligingsrapport.
Gebruik in plaats daarvan het privékanaal op:

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

Meldingen worden binnen **72 uur** bevestigd. Een fix wordt geleverd
binnen **14 dagen** voor gemiddelde problemen, **48 uur** voor
kritieke problemen.

[Terug naar home →](/nl/) · [Lees het wijzigingslogboek →](/nl/wijzigingslogboek/)
