---
title: "Bezpecnost a dodavatelsky retezec"
description: "Jak Skeletonic Stylus v2.0.0 zabezpecuje svou build pipeline, podepisuje vydani a dodava SBOM."
layout: page
permalink: https://skeletonic.com/cs/bezpecnost/
date: 2026-04-08
author: Sebastien Rousseau
language: cs
theme_color: "hsl(210, 100%, 42%)"
keywords: "css bezpecnost, sbom, cyclonedx, npm provenance, openssf scorecard, dodavatelsky retezec"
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

## Vykon

- **45,7&nbsp;KB minifikovano · 8,3&nbsp;KB gzipped · 6,9&nbsp;KB brotli** pro kompletni zakladni stylesheet.
- **Zadny JavaScript** — cisty Stylus → ciste CSS, zadne naklady za behu.
- **Kaskadove vrstvy** — prepsani vyhravaji bez `!important`.
- **Rozpocet `size-limit`** vynucovan v CI pri kazdem commitu.

Vykon je bezpecnostni opatreni. Kazdy nedodany bajt je o jeden bajt mene
k auditu, podpisu a overeni.

## Dodavatelsky retezec ve zkratce

| Opatreni | Stav v2.0.0 |
|---|---|
| **CycloneDX SBOM** | Generovano pri kazdem vydani, ulozeno v `dist/sbom.json` |
| **npm provenance** | Povoleno (`--provenance --access public`) |
| **Podepsane git tagy** | SSH podepsane klícem spravce |
| **Fixovany Dependabot** | Tydenni aktualizace, automaticky kontrolovano |
| **Rozpocty velikosti** | `size-limit` strop 8 KB gzipped, selhani CI pri regresi |
| **Lint** | `stylelint` + kontroly pristupnosti pri kazdem pushi |
| **CodeQL** | Povoleno pro `javascript` a konfiguracni soubory |
| **CVE-2023-44270** | **Opraveno** pres `pnpm.overrides` nahrazenim `postcss@7` |

<hr class="hr-text" data-content="SBOM">

## CycloneDX SBOM

Kazdy publikovany tarball obsahuje CycloneDX SBOM v `dist/sbom.json`.
Cerstve nainstalovan balicek muzete overit pomoci:

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

SBOM je generovan nastrojem `cyclonedx-npm` behem publikacniho workflow.

<hr class="hr-text" data-content="Provenance">

## npm provenance

Publikovany artefakt je podepsan pomoci
[npm package provenance](https://docs.npmjs.com/generating-provenance-statements).

Po instalaci jej muzete overit pomoci:

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

Podepsane osvedceni propojuje tarball s presnym behem GitHub Actions,
ktery jej vytvoril.

<hr class="hr-text" data-content="CVE">

## Zname CVE a opravy

| CVE | Zavaznost | Stav |
|---|---|---|
| **CVE-2023-44270** (postcss parsovani konce radku) | Stredni | **Opraveno** ve v2.0.0 pres `pnpm.overrides` aktualizaci `postcss` na ≥ 8.4.31 |

Databaze Snyk a feed GitHub Security Advisories jsou prubezne
sledovany; bezpecnostni opravy jsou dodavany jako **patch vydani**.

<hr class="hr-text" data-content="Nahlaseni">

## Nahlaseni zranitelnosti

Prosime, **neotvirejte** verejny GitHub issue pro bezpecnostni hlasenÍ.
Misto toho pouzijte soukromy kanal na:

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

Hlaseni jsou potvrzovana do **72 hodin** a oprava je dodana behem
**14 dnu** pro stredne zavazne problemy, **48 hodin** pro kriticke.

[Zpet na domovskou stranku →](/cs/) · [Prectete si seznam zmen →](/cs/zmeny/)
