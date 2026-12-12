---
title: "Änderungsprotokoll"
description: "Release-Hinweise fuer Skeletonic Stylus, mit v2.0.0 im Detail."
layout: page
language: de
permalink: https://skeletonic.com/de/aenderungsprotokoll/
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic aenderungsprotokoll, release notes, v2.0.0, semver"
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

Der Release-Readiness-Durchlauf: Barrierefreiheit, Lieferkette, Repository-Hygiene.

### Barrierefreiheit (WCAG 2.2)
- **`$primary` abgedunkelt** auf `hsl(210, 100%, 42%)` fuer AA-Kontrast
  gegen weissen Text in Buttons, Badges und Links.
- **`$secondary` abgedunkelt** auf `hsl(195, 100%, 33%)`.
- **focus-visible**-Ringe auf jedem interaktiven Element hinzugefuegt.
- **`@media (prefers-reduced-motion)`**-Wrapper um das
  Animationsmodul hinzugefuegt.
- **`prefers-color-scheme: dark`**-Token-Tausch hinzugefuegt.
- **target-size(24px)**-Mixin hinzugefuegt, um WCAG 2.2 SC 2.5.8 zu erfuellen.
- **focus-not-obscured**-scroll-margin-Helfer fuer Sticky-Header hinzugefuegt.

### Build und Lieferkette
- **Cascade Layers** — jeder Block lebt nun in
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** als Teil des npm-Tarballs generiert.
- **`size-limit`-Budgets** in CI erzwungen: 8-KB-gzipped-Obergrenze fuer das
  Core-Stylesheet.
- **CVE-2023-44270** (postcss line return) via `pnpm.overrides` behoben.
- Provenance und Signierung im npm-Publish-Workflow
  (`--provenance --access public`).
- Archiviertes `stylelint-a11y`-Plugin aus der Lint-Konfiguration entfernt.

### Repository-Hygiene und Consumer-Paket
- Legacy-Verzeichnis `package/` entfernt; `dist/` ist nun die einzige
  Quelle der Wahrheit fuer Nutzer.
- README ueberarbeitet, um die v2.0.0-Installationspfade abzubilden.
- `dist/` wird committet; `debug/` wird generiert und per gitignore ausgeschlossen.
- Neuer `.github/workflows/npm-publish.yml` ist Tag-gesteuert.

### Fehlerbehebungen (P0)
- **`row $:after` Parent-Selector-Regression** — versehentliches `$` durch
  `&` in `src/stylus/components/_grid.styl` ersetzt.
- **`.alternate`** wendete faelschlicherweise `animation-direction: reverse`
  statt `alternate` an.
- **`.alert-*`-Namensraeume** — `.alert.success` zu `.alert.alert-success`
  geaendert, um Kollisionen mit Statusklassen zu vermeiden.

[Vollstaendige v2.0.0-Release-Notes auf GitHub](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Historie">

## Aeltere Releases

- **v1.1.6** — interne Bereinigung, Abhaengigkeitsaktualisierungen.
- **v1.1.5** — Material-Palette hinzugefuegt.
- **v1.1.0** — Tachyons-Palette und Grid-Refactoring.
- **v1.0.5** — letzter Legacy-Release vor dem WCAG-2.2-Durchlauf.
- **v1.0.0** — erster oeffentlicher Release (2018).

Eine Commit-fuer-Commit-Historie findet sich auf der
[GitHub-Releases-Seite](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
