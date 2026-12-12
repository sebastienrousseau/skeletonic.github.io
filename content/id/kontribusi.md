---
title: "Kontribusi"
description: "Cara mengajukan isu, mengusulkan perubahan, dan mengirimkan pull request ke Skeletonic Stylus."
layout: page
permalink: https://skeletonic.com/id/kontribusi/
date: 2026-04-08
author: Sebastien Rousseau
language: id
theme_color: "hsl(210, 100%, 42%)"
keywords: "kontribusi, sumber terbuka, pull request, isu, konvensi"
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

Skeletonic Stylus adalah proyek sumber terbuka; kontribusi dalam berbagai ukuran dipersilakan — dari perbaikan typo hingga komponen baru.

<hr class="hr-text" data-content="Mulai cepat">

## Mulai cepat

```bash
# 1. Fork &amp; clone
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Instal (pnpm via corepack)
corepack enable
pnpm install

# 3. Build
pnpm run build           # pipeline lengkap (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint &amp; uji
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Konvensi">

## Konvensi

- **Nama branch:** `feat/deskripsi-singkat`, `fix/deskripsi-singkat`, `docs/deskripsi-singkat`.
- **Commit:** [Conventional Commits](https://www.conventionalcommits.org). Semua commit ditandatangani.
- **Stylus:** indentasi 4 spasi, tanpa titik koma, utamakan `$variables` daripada angka ajaib, setiap kelas publik berada dalam cascade layer.
- **Aksesibilitas:** setiap komponen baru harus terbukti memenuhi WCAG 2.2 AA; jalankan `node scripts/a11y-test.mjs` terhadap showcase sebelum membuka PR.
- **Anggaran ukuran:** stylesheet inti harus tetap di bawah **8 KB gzipped**. Jika perubahan Anda melebihi batas, berikan justifikasi di PR.

<hr class="hr-text" data-content="Pull request">

## Pull request

1. Buka isu terlebih dahulu untuk hal yang tidak sepele — menghemat pengerjaan ulang.
2. Jaga PR tetap fokus: satu perubahan logis per PR.
3. Perbarui `CHANGELOG.md` di bawah "Unreleased".
4. Pastikan CI hijau sebelum meminta review.
5. Squash-merge adalah default; pesan commit akan dibersihkan saat merge.

<hr class="hr-text" data-content="Kode etik">

## Kode etik

Dengan berpartisipasi, Anda setuju untuk mematuhi
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Bersikap baik, bersabar, berasumsi niat baik.

[Buka isu ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Buka PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
