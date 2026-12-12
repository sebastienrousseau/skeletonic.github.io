---
title: "Tarihin canje-canje"
description: "Bayanan sakin Skeletonic Stylus, tare da cikakken bayani na v2.0.0."
layout: page
permalink: https://skeletonic.com/ha/tarihin-canje-canje/
author: Sebastien Rousseau
language: ha
theme_color: "hsl(210, 100%, 42%)"
keywords: "tarihin canje-canje na skeletonic, bayanan sakin, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (na yanzu)

Aikin "shirye-shiryen sakin": samun dama, sarkar samarwa, tsaftar ma'ajiya.

### Samun dama (WCAG 2.2)
- **An duhunta `$primary`** zuwa `hsl(210, 100%, 42%)` don bambancin AA akan farin rubutu a cikin maballin / alamomi / hanyoyi.
- **An duhunta `$secondary`** zuwa `hsl(195, 100%, 33%)`.
- An ƙara zoben **focus-visible** a kan kowane abun hulɗa.
- An ƙara nannaɗar **`@media (prefers-reduced-motion)`** a kusa da module na motsin rai.
- An ƙara sauyin alamar **`prefers-color-scheme: dark`**.
- An ƙara mixin na **target-size(24px)** don biyan WCAG 2.2 SC 2.5.8.
- An ƙara taimakon **focus-not-obscured** scroll-margin don kanun shafi masu manne.

### Gini &amp; sarkar samarwa
- **Cascade layers** — kowane tubali yanzu yana cikin `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** an ƙirƙira shi a matsayin wani ɓangare na tarball ɗin npm.
- **Kasafin `size-limit`** an tilasta su a CI: iyakar 8 KB gzipped a kan stylesheet na tushe.
- **CVE-2023-44270** (sakin layin postcss) an gyara ta hanyar `pnpm.overrides`.
- Tabbaci + sanya hannu a kan aikin bugawa na npm (`--provenance --access public`).
- An cire plugin ɗin `stylelint-a11y` da aka adana daga daidaitawar lint.

### Tsaftar ma'ajiya &amp; fakitin masu amfani
- An cire tsohon jakar `package/`; `dist/` yanzu ita ce tushe guda ɗaya na gaskiya don masu amfani.
- An sake rubuta README don nuna hanyoyin shigarwa na v2.0.0.
- An adana `dist/`; an ƙirƙira `debug/` kuma an ɓoye shi daga git.
- Sabon `.github/workflows/npm-publish.yml` yana gudana ta alamar.

### Gyaran kurakurai (P0)
- **Rashin daidaituwar `row $:after` parent-selector** — an maye gurbin `$` da bai dace ba da `&` a cikin `src/stylus/components/_grid.styl`.
- **`.alternate`** da kuskure ya sanya `animation-direction: reverse` maimakon `alternate`.
- **Sunan yankin `.alert-*`** — `.alert.success` → `.alert.alert-success` don guje wa karo da azuzuwan yanayi.

[Cikakken bayanan sakin v2.0.0 a GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Tarihi">

## Tsofaffin sakinsu

- **v1.1.6** — tsaftacewa na ciki, sabuntar abubuwan dogaro.
- **v1.1.5** — an ƙara tsarin launuka na Material.
- **v1.1.0** — tsarin launuka na Tachyons + sake fasalin grid.
- **v1.0.5** — sakin "na gargajiya" na ƙarshe kafin tsaftacewar WCAG 2.2.
- **v1.0.0** — sakin farko na jama'a (2018).

Don tarihin commit-da-commit duba [Shafin Sakinsu na GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
