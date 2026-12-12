---
title: "Degisiklik Gunlugu"
description: "Skeletonic Stylus surum notlari, v2.0.0 tamamiyla dahil."
layout: page
permalink: https://skeletonic.com/tr/degisiklik-gunlugu/
author: Sebastien Rousseau
language: tr
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic degisiklik gunlugu, surum notlari, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (guncel)

"Yayinlanma hazirligina" gecis: erisilebilirlik, tedarik zinciri, depo bakimi.

### Erisilebilirlik (WCAG 2.2)
- **`$primary` karartildi** — butonlar / rozetler / baglantilarda beyaz
  metin uzerinde AA kontrast icin `hsl(210, 100%, 42%)`.
- **`$secondary` karartildi** — `hsl(195, 100%, 33%)`.
- Her etkilesimli ogeye **focus-visible** halkalari eklendi.
- Animasyonlar modulune **`@media (prefers-reduced-motion)`** sarici eklendi.
- **`prefers-color-scheme: dark`** token degisimi eklendi.
- WCAG 2.2 SC 2.5.8'i karsilamak icin **target-size(24px)** mixin'i eklendi.
- Yapisan basliklar icin **focus-not-obscured** scroll-margin yardimcilari eklendi.

### Derleme ve tedarik zinciri
- **Cascade layer'lar** — her blok artik
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}` icinde.
- **CycloneDX SBOM** npm tarball'inin bir parcasi olarak olusturulur.
- **`size-limit` butceleri** CI'da zorunlu: cekirdek stil sayfasinda 8 KB gzipped tavani.
- **CVE-2023-44270** (postcss satir donus) `pnpm.overrides` ile yamali.
- npm yayinlama is akisinda provenance + imzalama
  (`--provenance --access public`).
- Arsivlenmis `stylelint-a11y` eklentisi lint yapilandirmasindan kaldirildi.

### Depo bakimi ve tuketici paketi
- Eski `package/` dizini kaldirildi; `dist/` artik tuketiciler icin tek
  dogru kaynak.
- README, v2.0.0 kurulum yollarini yansitacak sekilde yeniden yazildi.
- `dist/` commit edilmis; `debug/` olusturulup gitignore edilmis.
- Yeni `.github/workflows/npm-publish.yml` etiket odakli.

### Hata duzeltmeleri (P0)
- **`row $:after` ust secici gerilemesi** — `src/stylus/components/_grid.styl`
  icindeki yanlis `$` yerine `&` konuldu.
- **`.alternate`** yanlislikla `alternate` yerine
  `animation-direction: reverse` uyguluyordu.
- **`.alert-*` ad alani** — durum siniflariyla catismayi onlemek icin
  `.alert.success` → `.alert.alert-success`.

[GitHub'da tam v2.0.0 surum notlari ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Gecmis">

## Eski surumler

- **v1.1.6** — dahili temizlik, bagimlilik guncellemeleri.
- **v1.1.5** — Material paleti eklendi.
- **v1.1.0** — Tachyons paleti + izgara yeniden duzenleme.
- **v1.0.5** — WCAG 2.2 taramasindan onceki son "eski" surum.
- **v1.0.0** — ilk genel surum (2018).

Commit-commit gecmis icin
[GitHub Surumler sayfasina ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases) bakin.
