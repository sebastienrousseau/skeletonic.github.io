---
title: "Iwe Iyipada"
description: "Awọn akiyesi itusilẹ fun Skeletonic Stylus, pẹlu v2.0.0 ni kikun."
language: yo
layout: page
permalink: https://skeletonic.com/yo/iwe-iyipada/
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "iwe iyipada skeletonic, awọn akiyesi itusilẹ, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (lọwọlọwọ)

Ipari "imurasilẹ-itusilẹ": a11y, ẹwọn ipese, itọju ibi-ipamọ.

### Irayẹ-si (WCAG 2.2)
- **`$primary` ti a ṣe dudu** si `hsl(210, 100%, 42%)` fun iyatọ AA
  si ọrọ funfun ninu awọn bọtini / awọn aami / awọn ọna asopọ.
- **`$secondary` ti a ṣe dudu** si `hsl(195, 100%, 33%)`.
- A fi awọn oruka **focus-visible** kun lori gbogbo ẹya ibaraṣepọ.
- A fi **`@media (prefers-reduced-motion)`** afikun kun si modulu
  ere idasọnu.
- A fi **`prefers-color-scheme: dark`** iyipada ami kun.
- A fi adalu **target-size(24px)** kun lati ni itẹlọrun WCAG 2.2 SC 2.5.8.
- A fi awọn oluranlọwọ scroll-margin **focus-not-obscured** kun fun
  awọn akọle didimu.

### Ikọ &amp; ẹwọn ipese
- **Awọn ipele cascade** — gbogbo bulọọki ngbe ni bayi ninu
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** ti a ṣẹda gẹgẹ bi apakan ti tarball npm.
- **Awọn isuna `size-limit`** ti a fi ipa mu ninu CI: opin 8 KB
  gzipped lori iwe-aṣa ipilẹ.
- **CVE-2023-44270** (postcss line return) ti a ṣe atunṣe nipasẹ
  `pnpm.overrides`.
- Ẹri + fọwọsi lori opo iṣẹ tẹ npm
  (`--provenance --access public`).
- A yọ plugin `stylelint-a11y` ti a fi pamọ kuro ninu iṣeto lint.

### Itọju ibi-ipamọ &amp; package olumulo
- A yọ itọsọna `package/` atijọ kuro; `dist/` ni orisun otitọ kan
  bayi fun awọn olumulo.
- A tun README kọ lati ṣe afihan awọn ọna fifi sori ẹrọ v2.0.0.
- A fi `dist/` sinu adehun; a ṣẹda `debug/` ti a si fi sinu gitignore.
- `.github/workflows/npm-publish.yml` tuntun ni ami-akọle wakọ.

### Awọn atunṣe aṣiṣe (P0)
- **Ipadabọ oluyẹwo obi `row $:after`** — a fi `&` rọpo `$` aṣiṣe
  ninu `src/stylus/components/_grid.styl`.
- **`.alternate`** fi `animation-direction: reverse` ranṣẹ lairotẹlẹ
  dipo `alternate`.
- **Orukọ `.alert-*`** — `.alert.success` → `.alert.alert-success`
  lati yẹra fun ikọlu pẹlu awọn kilasi ipo.

[Gbogbo awọn akiyesi itusilẹ v2.0.0 lori GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Itan">

## Awọn itusilẹ atijọ

- **v1.1.6** — imọtoto inu, awọn igbega igbarale.
- **v1.1.5** — a fi palẹti Material kun.
- **v1.1.0** — palẹti Tachyons + atunṣe grid.
- **v1.0.5** — itusilẹ "atijọ" ti o kẹhin ṣaaju ayẹwo WCAG 2.2.
- **v1.0.0** — itusilẹ gbogbo eniyan akọkọ (2018).

Fun itan adehun-nipasẹ-adehun wo
[Oju-iwe Awọn Itusilẹ GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
