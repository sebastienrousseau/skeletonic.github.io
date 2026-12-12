---
title: "Catatan Perubahan"
description: "Catatan rilis untuk Skeletonic Stylus, dengan v2.0.0 secara lengkap."
layout: page
permalink: https://skeletonic.com/id/catatan-perubahan/
author: Sebastien Rousseau
language: id
theme_color: "hsl(210, 100%, 42%)"
keywords: "catatan perubahan skeletonic, catatan rilis, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (terkini)

Tahap "kesiapan rilis": a11y, rantai pasokan, kebersihan repositori.

### Aksesibilitas (WCAG 2.2)
- **`$primary` digelapkan** ke `hsl(210, 100%, 42%)` untuk kontras AA terhadap teks putih di tombol / badge / tautan.
- **`$secondary` digelapkan** ke `hsl(195, 100%, 33%)`.
- Ditambahkan cincin **focus-visible** pada setiap elemen interaktif.
- Ditambahkan pembungkus **`@media (prefers-reduced-motion)`** di sekitar modul animasi.
- Ditambahkan pertukaran token **`prefers-color-scheme: dark`**.
- Ditambahkan mixin **target-size(24px)** untuk memenuhi WCAG 2.2 SC 2.5.8.
- Ditambahkan pembantu **focus-not-obscured** scroll-margin untuk header sticky.

### Build &amp; rantai pasokan
- **Cascade layers** — setiap blok sekarang berada di `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** dibuat sebagai bagian dari tarball npm.
- **Anggaran `size-limit`** ditegakkan di CI: batas 8 KB gzipped pada stylesheet inti.
- **CVE-2023-44270** (line return postcss) dipatch melalui `pnpm.overrides`.
- Provenance + penandatanganan pada alur kerja npm publish (`--provenance --access public`).
- Plugin `stylelint-a11y` yang diarsipkan dihapus dari konfigurasi lint.

### Kebersihan repositori &amp; paket konsumen
- Direktori legacy `package/` dihapus; `dist/` sekarang menjadi satu-satunya sumber kebenaran bagi konsumen.
- README ditulis ulang untuk mencerminkan jalur instal v2.0.0.
- `dist/` di-commit; `debug/` dihasilkan dan di-gitignore.
- `.github/workflows/npm-publish.yml` baru berbasis tag.

### Perbaikan bug (P0)
- **Regresi parent-selector `row $:after`** — `$` yang tersesat diganti dengan `&` di `src/stylus/components/_grid.styl`.
- **`.alternate`** salah menerapkan `animation-direction: reverse` alih-alih `alternate`.
- **Namespace `.alert-*`** — `.alert.success` → `.alert.alert-success` untuk menghindari tabrakan dengan kelas state.

[Catatan rilis v2.0.0 lengkap di GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Riwayat">

## Rilis sebelumnya

- **v1.1.6** — pembersihan internal, pembaruan dependensi.
- **v1.1.5** — ditambahkan palet Material.
- **v1.1.0** — palet Tachyons + refaktor grid.
- **v1.0.5** — rilis "legacy" terakhir sebelum penyapuan WCAG 2.2.
- **v1.0.0** — rilis publik awal (2018).

Untuk riwayat commit-by-commit, lihat
[halaman GitHub Releases ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
