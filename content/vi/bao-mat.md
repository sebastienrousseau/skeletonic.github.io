---
title: "Bao mat &amp; chuoi cung ung"
description: "Cach Skeletonic Stylus v2.0.0 bao mat pipeline build, ky ban phat hanh va cung cap SBOM."
layout: page
language: vi
permalink: https://skeletonic.com/vi/bao-mat/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "bao mat css, sbom, cyclonedx, npm provenance, openssf scorecard, chuoi cung ung"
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

## Hieu suat

- **45,7&nbsp;KB nen · 8,3&nbsp;KB gzip · 6,9&nbsp;KB brotli** cho stylesheet chinh day du.
- **Khong JavaScript** — Stylus thuan → CSS thuan, khong ton chi phi thoi gian chay.
- **Phan tang cascade** — ghi de thang ma khong can `!important`.
- **Ngan sach `size-limit` duoc thuc thi** trong CI moi commit.

Hieu suat la mot kiem soat bao mat. Moi byte khong duoc giao la mot
byte it hon de kiem tra, ky va xac minh.

## Tom tat chuoi cung ung

| Kiem soat | Trang thai v2.0.0 |
|---|---|
| **CycloneDX SBOM** | Duoc tao moi ban phat hanh, luu tru tai `dist/sbom.json` |
| **npm provenance** | Da bat (`--provenance --access public`) |
| **Tag git duoc ky** | Duoc ky SSH boi khoa bao tri |
| **Dependabot ghim** | Cap nhat hang tuan, tu dong xem xet |
| **Ngan sach kich thuoc** | `size-limit` gioi han 8 KB gzip, that bai CI khi vuot |
| **Lint** | `stylelint` + kiem tra a11y moi lan push |
| **CodeQL** | Da bat cho `javascript` va cac tap cau hinh |
| **CVE-2023-44270** | **Da va** qua `pnpm.overrides` loai bo `postcss@7` |

<hr class="hr-text" data-content="SBOM">

## CycloneDX SBOM

Moi tarball xuat ban deu bao gom CycloneDX SBOM tai `dist/sbom.json`.
Ban co the xac minh goi vua cai dat voi:

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

SBOM duoc tao bang `cyclonedx-npm` trong quy trinh xuat ban.

<hr class="hr-text" data-content="Provenance">

## npm provenance

San pham xuat ban duoc ky bang
[npm package provenance](https://docs.npmjs.com/generating-provenance-statements).

Ban co the xac minh sau khi cai dat voi:

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

Chung chi ky lien ket tarball tro lai chinh xac lan chay GitHub Actions
da tao ra no.

<hr class="hr-text" data-content="CVE">

## CVE da biet &amp; ban va

| CVE | Muc do | Trang thai |
|---|---|---|
| **CVE-2023-44270** (phan tich dong tra ve postcss) | Trung binh | **Da va** trong v2.0.0 qua `pnpm.overrides` nang cap `postcss` len ≥ 8.4.31 |

Co so du lieu khuyen cao Snyk va nguon cap GitHub Security Advisories
duoc theo doi lien tuc; cac ban va bao mat duoc phat hanh nhu **ban va
cap patch**.

<hr class="hr-text" data-content="Bao cao">

## Bao cao lo hong

Vui long **khong** mo issue cong khai tren GitHub cho bao cao bao mat.
Thay vao do, su dung kenh rieng tu tai:

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

Bao cao duoc xac nhan trong **72 gio** va ban va duoc phat hanh
trong **14 ngay** cho cac van de trung binh, **48 gio** cho cac van de
nghiem trong.

[Quay ve trang chu →](/vi/) · [Doc nhat ky thay doi →](/vi/nhat-ky-thay-doi/)
