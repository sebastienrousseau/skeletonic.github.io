---
title: "Andringslogg"
description: "Releaseanteckningar for Skeletonic Stylus, med v2.0.0 i sin helhet."
layout: page
permalink: https://skeletonic.com/sv/andringslogg/
author: Sebastien Rousseau
language: sv
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic andringslogg, releaseanteckningar, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (aktuell)

Passet for "releaseredskap": a11y, leveranskedja, repohydien.

### Tillganglighet (WCAG 2.2)
- **`$primary` morkad** till `hsl(210, 100%, 42%)` for AA-kontrast
  mot vit text i knappar / marken / lankar.
- **`$secondary` morkad** till `hsl(195, 100%, 33%)`.
- Lagt till **focus-visible**-ringar pa varje interaktivt element.
- Lagt till **`@media (prefers-reduced-motion)`**-wrapper runt
  animationsmodulen.
- Lagt till **`prefers-color-scheme: dark`**-tokenbyte.
- Lagt till **target-size(24px)**-mixin for att uppfylla WCAG 2.2 SC 2.5.8.
- Lagt till **focus-not-obscured** scroll-margin-hjalp for fasta headers.

### Bygg &amp; leveranskedja
- **Cascade layers** — varje block lever nu i
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** genereras som del av npm-tarballen.
- **`size-limit`-budgetar** tillapas i CI: 8 KB gzippat tak pa
  karn-stylesheetet.
- **CVE-2023-44270** (postcss radreturn) patchad via `pnpm.overrides`.
- Proveniens + signering pa npm-publiceringsarbetsfloden
  (`--provenance --access public`).
- Borttagen arkiverad `stylelint-a11y`-plugin fran lint-konfigurationen.

### Repohydien &amp; konsumentpaket
- Arvd `package/`-katalog borttagen; `dist/` ar nu den enda sanningkallan
  for konsumenter.
- README omskriven for att aterspegia v2.0.0-installationsvagar.
- `dist/` ar committad; `debug/` genereras och gitignoreras.
- Ny `.github/workflows/npm-publish.yml` ar taggdriven.

### Buggfixar (P0)
- **`row $:after` overordnad-selektor-regression** — ersatt vilset `$` med
  `&` i `src/stylus/components/_grid.styl`.
- **`.alternate`** satte felaktigt `animation-direction: reverse`
  istallet for `alternate`.
- **`.alert-*` namnrymdsandring** — `.alert.success` → `.alert.alert-success`
  for att undvika kollisioner med tillstandsklasser.

[Fullstandiga v2.0.0-releaseanteckningar pa GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Historik">

## Aldre releaser

- **v1.1.6** — intern uppsnyggning, beroendeuppdateringar.
- **v1.1.5** — lade till Material-palett.
- **v1.1.0** — Tachyons-palett + omarbetning av rutsystem.
- **v1.0.5** — sista "arvda" releasen fore WCAG 2.2-genomgangen.
- **v1.0.0** — forsta offentliga releasen (2018).

For en commit-for-commit-historik, se
[GitHub Releases-sidan ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
