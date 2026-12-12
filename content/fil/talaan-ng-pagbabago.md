---
title: "Talaan ng Pagbabago"
description: "Mga release note para sa Skeletonic Stylus, kasama ang buong v2.0.0."
layout: page
permalink: https://skeletonic.com/fil/talaan-ng-pagbabago/
author: Sebastien Rousseau
language: fil
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic changelog, release note, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (kasalukuyan)

Ang "release-readiness" pass: a11y, supply chain, repo hygiene.

### Aksesibilidad (WCAG 2.2)
- **`$primary` pinaitim** sa `hsl(210, 100%, 42%)` para sa AA contrast
  laban sa puting text sa mga button / badge / link.
- **`$secondary` pinaitim** sa `hsl(195, 100%, 33%)`.
- Idinagdag ang **focus-visible** ring sa bawat interactive na element.
- Idinagdag ang **`@media (prefers-reduced-motion)`** na wrapper sa
  module ng animasyon.
- Idinagdag ang **`prefers-color-scheme: dark`** na token swap.
- Idinagdag ang **target-size(24px)** mixin upang matugunan ang WCAG 2.2 SC 2.5.8.
- Idinagdag ang **focus-not-obscured** na scroll-margin helper para sa mga sticky header.

### Build &amp; supply chain
- **Cascade layer** — bawat bloke ay nasa
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** na ginagawa bilang bahagi ng npm tarball.
- **`size-limit` budget** na ipinatutupad sa CI: 8 KB gzipped na limitasyon sa
  core stylesheet.
- **CVE-2023-44270** (postcss line return) na-patch sa pamamagitan ng `pnpm.overrides`.
- Provenance + signing sa npm publish workflow
  (`--provenance --access public`).
- Inalis ang arkibadong `stylelint-a11y` plugin mula sa lint config.

### Repo hygiene &amp; consumer package
- Inalis ang legacy na `package/` directory; ang `dist/` na ngayon ang tanging source
  of truth para sa mga consumer.
- Naisulat muli ang README upang ipakita ang v2.0.0 na mga install path.
- Ang `dist/` ay kinokompromiso; ang `debug/` ay ginagawa at naka-gitignore.
- Bagong `.github/workflows/npm-publish.yml` na tag-driven.

### Mga pag-aayos ng bug (P0)
- **`row $:after` parent-selector regression** — pinalitan ang naligaw na `$` ng
  `&` sa `src/stylus/components/_grid.styl`.
- **`.alternate`** nagkamaling nag-apply ng `animation-direction: reverse`
  sa halip na `alternate`.
- **`.alert-*` namespacing** — `.alert.success` → `.alert.alert-success`
  upang maiwasan ang mga collision sa mga state class.

[Buong v2.0.0 release note sa GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Kasaysayan">

## Mga naunang release

- **v1.1.6** — panloob na paglilinis, pag-update ng dependency.
- **v1.1.5** — idinagdag ang Material palette.
- **v1.1.0** — Tachyons palette + grid refactor.
- **v1.0.5** — huling "legacy" release bago ang WCAG 2.2 sweep.
- **v1.0.0** — unang pampublikong release (2018).

Para sa kasaysayan ng commit-by-commit tingnan ang
[GitHub Releases page ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
