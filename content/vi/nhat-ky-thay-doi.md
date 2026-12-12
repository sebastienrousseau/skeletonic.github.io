---
title: "Nhat ky thay doi"
description: "Ghi chu phat hanh cho Skeletonic Stylus, voi v2.0.0 day du."
layout: page
language: vi
permalink: https://skeletonic.com/vi/nhat-ky-thay-doi/
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "nhat ky thay doi skeletonic, ghi chu phat hanh, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (hien tai)

Dot ra soat "san sang phat hanh": tro nang, chuoi cung ung, ve sinh kho.

### Tro nang (WCAG 2.2)
- **`$primary` duoc lam dam** thanh `hsl(210, 100%, 42%)` cho do tuong
  phan AA voi chu trang trong nut bam / huy hieu / lien ket.
- **`$secondary` duoc lam dam** thanh `hsl(195, 100%, 33%)`.
- Them vong **focus-visible** tren moi phan tu tuong tac.
- Them bo boc **`@media (prefers-reduced-motion)`** xung quanh mo-dun
  hieu ung dong.
- Them chuyen doi token **`prefers-color-scheme: dark`**.
- Them mixin **target-size(24px)** de dap ung WCAG 2.2 SC 2.5.8.
- Them tro giup scroll-margin **focus-not-obscured** cho header dinh.

### Build &amp; chuoi cung ung
- **Cascade layers** — moi khoi hien nam trong
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** duoc tao nhu mot phan cua tarball npm.
- **Ngan sach `size-limit`** duoc thuc thi trong CI: gioi han 8 KB gzip
  cho stylesheet chinh.
- **CVE-2023-44270** (phan tich dong tra ve postcss) duoc va qua `pnpm.overrides`.
- Provenance + ky tren quy trinh xuat ban npm
  (`--provenance --access public`).
- Xoa plugin `stylelint-a11y` da luu tru khoi cau hinh lint.

### Ve sinh kho &amp; goi nguoi dung
- Thu muc `package/` cu da bi xoa; `dist/` hien la nguon duy nhat
  cho nguoi dung.
- README duoc viet lai phan anh duong cai dat v2.0.0.
- `dist/` duoc commit; `debug/` duoc tao va gitignore.
- `.github/workflows/npm-publish.yml` moi chay theo tag.

### Sua loi (P0)
- **Hoi quy bo chon cha `row $:after`** — thay the ky tu `$` lac boi
  `&` trong `src/stylus/components/_grid.styl`.
- **`.alternate`** nham ap dung `animation-direction: reverse`
  thay vi `alternate`.
- **Dat ten `.alert-*`** — `.alert.success` → `.alert.alert-success`
  de tranh xung dot voi cac lop trang thai.

[Ghi chu phat hanh v2.0.0 day du tren GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Lich su">

## Cac ban phat hanh truoc

- **v1.1.6** — don dep noi bo, cap nhat phu thuoc.
- **v1.1.5** — them bang mau Material.
- **v1.1.0** — bang mau Tachyons + tai cau truc luoi.
- **v1.0.5** — ban phat hanh "ke thua" cuoi cung truoc dot quet WCAG 2.2.
- **v1.0.0** — ban phat hanh cong khai dau tien (2018).

De xem lich su commit-by-commit, truy cap
[trang GitHub Releases ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
