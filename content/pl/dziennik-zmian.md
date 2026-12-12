---
title: "Dziennik zmian"
description: "Notatki z wydan Skeletonic Stylus, z pelnym opisem v2.0.0."
layout: page
permalink: https://skeletonic.com/pl/dziennik-zmian/
author: Sebastien Rousseau
language: pl
theme_color: "hsl(210, 100%, 42%)"
keywords: "dziennik zmian skeletonic, notatki z wydan, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (aktualna)

Przejscie „gotowosc do wydania": a11y, lancuch dostaw, higiena repozytorium.

### Dostepnosc (WCAG 2.2)
- **`$primary` przyciemniony** do `hsl(210, 100%, 42%)` dla kontrastu AA na bialym tekscie w przyciskach / odznakach / linkach.
- **`$secondary` przyciemniony** do `hsl(195, 100%, 33%)`.
- Dodano pierscienie **focus-visible** na kazdym elemencie interaktywnym.
- Dodano opakowujacy **`@media (prefers-reduced-motion)`** wokol modulu animacji.
- Dodano zamiane tokenow **`prefers-color-scheme: dark`**.
- Dodano mixin **`target-size(24px)`** spelniajacy WCAG 2.2 SC 2.5.8.
- Dodano helpery **focus-not-obscured** scroll-margin dla stalych naglowkow.

### Budowanie &amp; lancuch dostaw
- **Warstwy kaskadowe** — kazdy blok zyje teraz w `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** generowany jako czesc tarballa npm.
- **Budzety `size-limit`** egzekwowane w CI: limit 8 KB gzipped na glownym arkuszu stylow.
- **CVE-2023-44270** (parsowanie znakow nowej linii postcss) poprawione przez `pnpm.overrides`.
- Provenance + podpisywanie w workflow publikacji npm (`--provenance --access public`).
- Usuniety zarchiwizowany plugin `stylelint-a11y` z konfiguracji lint.

### Higiena repozytorium &amp; paczka konsumencka
- Usuniety starszy katalog `package/`; `dist/` jest teraz jedynym zrodlem prawdy dla konsumentow.
- README przepisany, aby odzwierciedlac sciezki instalacji v2.0.0.
- `dist/` jest commitowany; `debug/` jest generowany i gitignorowany.
- Nowy `.github/workflows/npm-publish.yml` oparty na tagach.

### Poprawki bledow (P0)
- **Regresja selektora rodzica `row $:after`** — zastapiono bledny `$` na `&` w `src/stylus/components/_grid.styl`.
- **`.alternate`** blednie stosowal `animation-direction: reverse` zamiast `alternate`.
- **Przestrzenie nazw `.alert-*`** — `.alert.success` → `.alert.alert-success` aby uniknac kolizji z klasami stanu.

[Pelne notatki z wydania v2.0.0 na GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Historia">

## Starsze wydania

- **v1.1.6** — wewnetrzne porzadki, aktualizacje zaleznosci.
- **v1.1.5** — dodano palete Material.
- **v1.1.0** — paleta Tachyons + refaktor siatki.
- **v1.0.5** — ostatnie wydanie „starsze" przed przeglqadem WCAG 2.2.
- **v1.0.0** — pierwsze publiczne wydanie (2018).

Pelna historia commitow dostepna na
[stronie wydan GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
