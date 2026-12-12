---
title: "Securitate &amp; lanț de aprovizionare"
description: "Cum Skeletonic Stylus v2.0.0 securizează pipeline-ul de build, semnează lansările și livrează un SBOM."
layout: page
permalink: https://skeletonic.com/ro/securitate/
date: 2026-04-08
author: Sebastien Rousseau
language: ro
theme_color: "hsl(210, 100%, 42%)"
keywords: "securitate css, sbom, cyclonedx, proveniență npm, openssf scorecard, lanț de aprovizionare"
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

## Performanță

- **45,7&nbsp;KB minificat · 8,3&nbsp;KB gzipped · 6,9&nbsp;KB brotli** pentru stylesheet-ul principal complet.
- **Zero JavaScript** — pur Stylus → pur CSS, fără cost la runtime.
- **Cascade-layered** — suprascrierea câștigă fără `!important`.
- **Buget `size-limit` impus** în CI la fiecare commit.

Performanța este un control de securitate. Fiecare octet nelivrat este un octet mai puțin de auditat, semnat și verificat.

## Rezumatul lanțului de aprovizionare

| Control | Stare v2.0.0 |
|---|---|
| **CycloneDX SBOM** | Generat la fiecare lansare, salvat sub `dist/sbom.json` |
| **Proveniență npm** | Activată (`--provenance --access public`) |
| **Tag-uri git semnate** | Semnate SSH de cheia maintainer-ului |
| **Dependabot fixat** | Actualizări săptămânale, auto-revizuite |
| **Bugete de dimensiune** | `size-limit` limită 8 KB gzipped, CI eșuează la regresie |
| **Lint** | `stylelint` + aserțiuni a11y la fiecare push |
| **CodeQL** | Activat pentru `javascript` și fișiere de configurare |
| **CVE-2023-44270** | **Rezolvat** prin `pnpm.overrides` care elimină `postcss@7` |

<hr class="hr-text" data-content="SBOM">

## CycloneDX SBOM

Fiecare tarball publicat include un CycloneDX SBOM la `dist/sbom.json`.
Poți verifica un pachet proaspăt instalat cu:

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

SBOM-ul este generat cu `cyclonedx-npm` în timpul workflow-ului de publicare.

<hr class="hr-text" data-content="Proveniență">

## Proveniență npm

Artefactul publicat este semnat folosind
[proveniența pachetului npm](https://docs.npmjs.com/generating-provenance-statements).

Poți verifica după instalare cu:

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

Atestarea semnată leagă tarball-ul de execuția exactă a GitHub Actions
care l-a produs.

<hr class="hr-text" data-content="CVE-uri">

## CVE-uri cunoscute &amp; patch-uri

| CVE | Severitate | Stare |
|---|---|---|
| **CVE-2023-44270** (parsare linie nouă postcss) | Moderată | **Rezolvat** în v2.0.0 prin `pnpm.overrides` care actualizează `postcss` la ≥ 8.4.31 |

Baza de date a consultanțelor Snyk și feed-ul GitHub Security
Advisories sunt monitorizate continuu; patch-urile de securitate sunt
livrate ca **lansări de nivel patch**.

<hr class="hr-text" data-content="Raportare">

## Raportarea unei vulnerabilități

Te rugăm **să nu** deschizi un issue public pe GitHub pentru un raport de securitate. În schimb, folosește canalul privat la:

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

Rapoartele sunt confirmate în **72 de ore**. Remedierile sunt livrate în **14 zile** pentru probleme moderate și în **48 de ore** pentru cele critice.

[Înapoi la pagina principală →](/ro/) · [Citește jurnalul de modificări →](/ro/jurnal-modificari/)
