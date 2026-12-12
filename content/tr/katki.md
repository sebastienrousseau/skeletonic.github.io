---
title: "Katki Saglama"
description: "Skeletonic Stylus'a sorun bildirme, degisiklik onerme ve pull request gonderme rehberi."
layout: page
permalink: https://skeletonic.com/tr/katki/
date: 2026-04-08
author: Sebastien Rousseau
language: tr
theme_color: "hsl(210, 100%, 42%)"
keywords: "katki, acik kaynak, pull request, sorun, kurallar"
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

Skeletonic Stylus acik kaynakli bir projedir; yazim hatasi
duzeltmelerinden yeni bilesenlere kadar her boyutta katki
memnuniyetle karsilanir.

<hr class="hr-text" data-content="Hizli baslangic">

## Hizli baslangic

```bash
# 1. Fork ve klonlama
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Kurulum (pnpm via corepack)
corepack enable
pnpm install

# 3. Derleme
pnpm run build           # tam pipeline (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint ve test
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Kurallar">

## Kurallar

- **Dal adlari:** `feat/kisa-aciklama`, `fix/kisa-aciklama`, `docs/kisa-aciklama`.
- **Commit'ler:** [Conventional Commits](https://www.conventionalcommits.org).
  Tum commit'ler imzalidir.
- **Stylus:** 4 bosluk girintisi, noktali virgul yok, sihirli sayilar
  yerine `$variables` tercih edilir, her genel sinif bir cascade layer
  icinde bulunur.
- **Erisilebilirlik:** her yeni bilesen WCAG 2.2 AA'yi kanitlanabilir
  sekilde karsilamalidir; PR acmadan once vitrine karsi
  `node scripts/a11y-test.mjs` calistirin.
- **Boyut butcesi:** cekirdek stil sayfasi **8 KB gzipped** altinda
  kalmalidir. Degisilkiginiz bunu asarsa, PR'da gerekcelendirin.

<hr class="hr-text" data-content="Pull request'ler">

## Pull request'ler

1. Onemli her sey icin once bir sorun acin — gereksiz isi onler.
2. PR'lari odakli tutun: PR basina tek bir mantiksal degisiklik.
3. `CHANGELOG.md` dosyasini "Unreleased" altinda guncelleyin.
4. Inceleme istemeden once CI'nin yesil oldugundan emin olun.
5. Squash-merge varsayilandir; commit mesajlari birlestirme sirasinda temizlenir.

<hr class="hr-text" data-content="Davranis kurallari">

## Davranis kurallari

Katilimda bulunarak
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/)
kurallarini kabul etmis sayilirsiniz. Nazik olun, sabir gosterin, iyi
niyet varsayin.

[Sorun acin ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[PR acin ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
