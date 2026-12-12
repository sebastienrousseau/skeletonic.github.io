---
title: "Wijzigingslogboek"
description: "Releasenotities voor Skeletonic Stylus, met v2.0.0 volledig uitgewerkt."
layout: page
permalink: https://skeletonic.com/nl/wijzigingslogboek/
author: Sebastien Rousseau
language: nl
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic wijzigingslogboek, releasenotities, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (huidig)

De "release-gereedheid"-controle: a11y, toeleveringsketen, repositoryhygiëne.

### Toegankelijkheid (WCAG 2.2)
- **`$primary` donkerder gemaakt** naar `hsl(210, 100%, 42%)` voor AA-contrast
  tegen witte tekst in knoppen / badges / links.
- **`$secondary` donkerder gemaakt** naar `hsl(195, 100%, 33%)`.
- **focus-visible**-ringen toegevoegd op elk interactief element.
- **`@media (prefers-reduced-motion)`**-wrapper toegevoegd rond de
  animatiemodule.
- **`prefers-color-scheme: dark`** tokenwissel toegevoegd.
- **target-size(24px)** mixin toegevoegd om te voldoen aan WCAG 2.2 SC 2.5.8.
- **focus-not-obscured** scroll-margin helpers toegevoegd voor vaste headers.

### Build &amp; toeleveringsketen
- **Cascade layers** — elk blok bevindt zich nu in
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** gegenereerd als onderdeel van het npm-tarball.
- **`size-limit`-budgetten** afgedwongen in CI: 8 KB gzipped-plafond op het
  kernstylesheet.
- **CVE-2023-44270** (postcss regelterugloop) gepatcht via `pnpm.overrides`.
- Herkomst + ondertekening in de npm-publicatieworkflow
  (`--provenance --access public`).
- Verouderde `stylelint-a11y`-plugin verwijderd uit de lintconfiguratie.

### Repositoryhygiëne &amp; consumentenpakket
- Verouderde `package/`-map verwijderd; `dist/` is nu de enige bron
  van waarheid voor gebruikers.
- README herschreven om v2.0.0-installatiepaden te reflecteren.
- `dist/` wordt gecommit; `debug/` wordt gegenereerd en gitignored.
- Nieuwe `.github/workflows/npm-publish.yml` is tag-gestuurd.

### Bugfixes (P0)
- **`row $:after` parent-selector-regressie** — verdwaalde `$` vervangen door
  `&` in `src/stylus/components/_grid.styl`.
- **`.alternate`** paste per ongeluk `animation-direction: reverse` toe
  in plaats van `alternate`.
- **`.alert-*`-naamgeving** — `.alert.success` → `.alert.alert-success`
  om botsingen met statusklassen te voorkomen.

[Volledige v2.0.0-releasenotities op GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Geschiedenis">

## Oudere releases

- **v1.1.6** — interne opschoning, afhankelijkheidsupdates.
- **v1.1.5** — Material-palet toegevoegd.
- **v1.1.0** — Tachyons-palet + grid-refactoring.
- **v1.0.5** — laatste "legacy"-release vóór de WCAG 2.2-controle.
- **v1.0.0** — eerste publieke release (2018).

Voor een commit-per-commit-geschiedenis zie de
[GitHub Releases-pagina ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
