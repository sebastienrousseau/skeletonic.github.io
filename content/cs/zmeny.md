---
title: "Seznam zmen — Skeletonic Stylus"
description: "Poznamky k vydanim Skeletonic Stylus, s kompletnim popisem v2.0.0."
layout: page
permalink: https://skeletonic.com/cs/zmeny/
author: Sebastien Rousseau
language: cs
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic seznam zmen, poznamky k vydani, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (aktualni)

Pruchod „pripravenost k vydani": pristupnost, dodavatelsky retezec, hygiena repozitare.

### Pristupnost (WCAG 2.2)
- **`$primary` ztmaveno** na `hsl(210, 100%, 42%)` pro AA kontrast
  vuci bilemu textu v tlacitcich / stitcich / odkazech.
- **`$secondary` ztmaveno** na `hsl(195, 100%, 33%)`.
- Pridana **focus-visible** ohraniceni na kazdy interaktivni element.
- Pridan **`@media (prefers-reduced-motion)`** wrapper kolem modulu
  animaci.
- Pridan **`prefers-color-scheme: dark`** swap tokenu.
- Pridan mixin **target-size(24px)** pro splneni WCAG 2.2 SC 2.5.8.
- Pridany pomocnici **focus-not-obscured** scroll-margin pro fixni zahlavi.

### Build a dodavatelsky retezec
- **Kaskadove vrstvy** — kazdy blok nyni zije v
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** generovan jako soucast npm tarballu.
- **Rozpocty `size-limit`** vynucovany v CI: strop 8 KB gzipped pro
  zakladni stylesheet.
- **CVE-2023-44270** (postcss konec radku) opraveno pres `pnpm.overrides`.
- Provenance + podpis na npm publikacnim workflow
  (`--provenance --access public`).
- Odstranen archivovany plugin `stylelint-a11y` z konfigurace lintu.

### Hygiena repozitare a spotrebitelsky balicek
- Zastaraly adresar `package/` odstranen; `dist/` je nyni jediny zdroj
  pravdy pro spotrebitele.
- README prepsano aby odrazelo instalacni cesty v2.0.0.
- `dist/` je commitovano; `debug/` je generovano a gitignorováno.
- Novy `.github/workflows/npm-publish.yml` je rizeny tagy.

### Opravy chyb (P0)
- **Regrese `row $:after` rodicovskeho selektoru** — bludny `$` nahrazen
  za `&` v `src/stylus/components/_grid.styl`.
- **`.alternate`** omylem aplikoval `animation-direction: reverse`
  misto `alternate`.
- **Jmenne prostory `.alert-*`** — `.alert.success` → `.alert.alert-success`
  pro zamezeni kolizi se stavovymi tridami.

[Kompletni poznamky k vydani v2.0.0 na GitHubu ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Historie">

## Starsi vydani

- **v1.1.6** — interni cisteni, aktualizace zavislosti.
- **v1.1.5** — pridana paleta Material.
- **v1.1.0** — paleta Tachyons + refaktoring mrizky.
- **v1.0.5** — posledni „zastarale" vydani pred prechodem na WCAG 2.2.
- **v1.0.0** — prvni verejne vydani (2018).

Pro historii commit po commitu navstivte
[stranku vydani na GitHubu ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
