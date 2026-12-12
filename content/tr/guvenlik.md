---
title: "Guvenlik ve tedarik zinciri"
description: "Skeletonic Stylus v2.0.0'nin derleme hattini nasil guvence altina aldigi, surumleri nasil imzaladigi ve SBOM nasil gonderdigi."
layout: page
permalink: https://skeletonic.com/tr/guvenlik/
date: 2026-04-08
author: Sebastien Rousseau
language: tr
theme_color: "hsl(210, 100%, 42%)"
keywords: "css guvenlik, sbom, cyclonedx, npm provenance, openssf scorecard, tedarik zinciri"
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

## Performans

- **45,7&nbsp;KB kucultulmus · 8,3&nbsp;KB gzipped · 6,9&nbsp;KB brotli** tam cekirdek stil sayfasi icin.
- **Sifir JavaScript** — saf Stylus → saf CSS, calisma zamani maliyeti yok.
- **Cascade-layered** — gecersiz kilmalar `!important` olmadan kazanir.
- **`size-limit` butcesi** her commit'te CI'da zorunlu kilinir.

Performans bir guvenlik kontroludur. Gonderilmeyen her bayt, denetlenmesi,
imzalanmasi ve dogrulanmasi gereken bir bayt azdir.

## Tedarik zinciri ozeti

| Kontrol | v2.0.0 durumu |
|---|---|
| **CycloneDX SBOM** | Her surumde olusturulur, `dist/sbom.json` altinda commit edilir |
| **npm provenance** | Etkin (`--provenance --access public`) |
| **Imzali git etiketleri** | Bakimci anahtariyla SSH-imzali |
| **Sabitlenmis Dependabot** | Haftalik guncellemeler, otomatik incelenmis |
| **Boyut butceleri** | `size-limit` 8 KB gzipped tavani, gerileme durumunda CI basarisiz |
| **Lint** | `stylelint` + her push'ta erisilebilirlik kontrolleri |
| **CodeQL** | `javascript` ve yapilandirma dosyalari icin etkin |
| **CVE-2023-44270** | **Yamali** — `pnpm.overrides` ile `postcss@7` yukseltildi |

<hr class="hr-text" data-content="SBOM">

## CycloneDX SBOM

Yayinlanan her tarball, `dist/sbom.json` konumunda bir CycloneDX SBOM
icerir. Yeni kurulan bir paketi soyle dogrulayabilirsiniz:

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

SBOM, yayinlama is akisi sirasinda `cyclonedx-npm` ile olusturulur.

<hr class="hr-text" data-content="Provenance">

## npm provenance

Yayinlanan urun,
[npm paket provenance](https://docs.npmjs.com/generating-provenance-statements)
kullanilarak imzalanir.

Kurulumdan sonra soyle dogrulayabilirsiniz:

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

Imzali onay, tarball'i onu ureten GitHub Actions calistirmasina geri
baglar.

<hr class="hr-text" data-content="CVE'ler">

## Bilinen CVE'ler ve yamalar

| CVE | Siddet | Durum |
|---|---|---|
| **CVE-2023-44270** (postcss satir donus ayrisitrma) | Orta | **Yamali** — v2.0.0'de `pnpm.overrides` ile `postcss` ≥ 8.4.31'e yukseltildi |

Snyk danisma veritabani ve GitHub Guvenlik Danisman beslemesi surekli
izlenmektedir; guvenlik yamalari **yama duzeyinde surumler** olarak
gonderilir.

<hr class="hr-text" data-content="Raporlama">

## Bir acik bildirme

Guvenlik raporu icin lutfen **genel** bir GitHub sorunu **acmayin**.
Bunun yerine ozel kanali kullanin:

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

Raporlar **72 saat** icinde kabul edilir ve orta duzey sorunlar icin
**14 gun**, kritik olanlar icin **48 saat** icinde duzeltme gonderilir.

[Ana sayfaya don →](/tr/) · [Degisiklik gunlugunu okuyun →](/tr/degisiklik-gunlugu/)
