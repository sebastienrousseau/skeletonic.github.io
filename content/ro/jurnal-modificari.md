---
title: "Jurnal de modificări"
description: "Note de lansare pentru Skeletonic Stylus, cu v2.0.0 detaliat complet."
layout: page
permalink: https://skeletonic.com/ro/jurnal-modificari/
author: Sebastien Rousseau
language: ro
theme_color: "hsl(210, 100%, 42%)"
keywords: "jurnal de modificări skeletonic, note de lansare, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (curent)

Runda de „pregătire pentru lansare": accesibilitate, lanț de aprovizionare, igienă depozit.

### Accesibilitate (WCAG 2.2)
- **`$primary` întunecat** la `hsl(210, 100%, 42%)` pentru contrast AA pe text alb în butoane / badge-uri / linkuri.
- **`$secondary` întunecat** la `hsl(195, 100%, 33%)`.
- Adăugat inele **focus-visible** pe fiecare element interactiv.
- Adăugat wrapper **`@media (prefers-reduced-motion)`** în jurul modulului de animații.
- Adăugat comutare token **`prefers-color-scheme: dark`**.
- Adăugat mixin **target-size(24px)** pentru conformitate WCAG 2.2 SC 2.5.8.
- Adăugat helpere **focus-not-obscured** scroll-margin pentru headere sticky.

### Build &amp; lanț de aprovizionare
- **Cascade layers** — fiecare bloc locuiește acum în
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** generat ca parte a tarball-ului npm.
- **Bugete `size-limit`** impuse în CI: limită 8 KB gzipped pe stylesheet-ul principal.
- **CVE-2023-44270** (linie nouă postcss) rezolvat prin `pnpm.overrides`.
- Proveniență + semnare pe workflow-ul de publicare npm
  (`--provenance --access public`).
- Eliminat plugin-ul arhivat `stylelint-a11y` din configurația de lint.

### Igienă depozit &amp; pachet consumator
- Directorul legacy `package/` eliminat; `dist/` este acum singura sursă de adevăr pentru consumatori.
- README rescris pentru a reflecta căile de instalare v2.0.0.
- `dist/` este commis; `debug/` este generat și gitignored.
- Noul `.github/workflows/npm-publish.yml` este bazat pe tag-uri.

### Remedieri de erori (P0)
- **Regresie selectorului părinte `row $:after`** — `$` înlocuit cu `&` în `src/stylus/components/_grid.styl`.
- **`.alternate`** aplica eronat `animation-direction: reverse` în loc de `alternate`.
- **Prefixare `.alert-*`** — `.alert.success` → `.alert.alert-success` pentru a evita coliziunile cu clasele de stare.

[Note complete lansare v2.0.0 pe GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Istoric">

## Lansări anterioare

- **v1.1.6** — curățenie internă, actualizări dependențe.
- **v1.1.5** — adăugată paleta Material.
- **v1.1.0** — paleta Tachyons + refactorizare grid.
- **v1.0.5** — ultima lansare „legacy" înaintea revizuirii WCAG 2.2.
- **v1.0.0** — lansarea publică inițială (2018).

Pentru un istoric commit cu commit, vezi
[pagina GitHub Releases ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
