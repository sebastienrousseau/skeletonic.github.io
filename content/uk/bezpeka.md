---
title: "Безпека та ланцюг постачання"
description: "Як Skeletonic Stylus v2.0.0 захищає свій конвеєр збірки, підписує релізи та постачає SBOM."
layout: page
language: uk
permalink: https://skeletonic.com/uk/bezpeka/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "css безпека, sbom, cyclonedx, npm provenance, openssf scorecard, ланцюг постачання"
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

## Продуктивність

- **45,7&nbsp;КБ мініфіковано · 8,3&nbsp;КБ gzip · 6,9&nbsp;КБ brotli** для повної основної таблиці стилів.
- **Нуль JavaScript** — чистий Stylus → чистий CSS, нульова вартість в рантаймі.
- **Каскадні шари** — перевизначення перемагають без `!important`.
- **Бюджет `size-limit`** контролюється в CI при кожному коміті.

Продуктивність — це елемент безпеки. Кожен невідправлений байт — це
на один байт менше для аудиту, підпису та верифікації.

## Ланцюг постачання: коротко

| Контроль | Статус у v2.0.0 |
|---|---|
| **CycloneDX SBOM** | Генерується при кожному релізі, фіксується у `dist/sbom.json` |
| **npm provenance** | Увімкнено (`--provenance --access public`) |
| **Підписані git-теги** | SSH-підпис ключем мейнтейнера |
| **Закріплений Dependabot** | Щотижневі оновлення, автоматична перевірка |
| **Бюджети розміру** | `size-limit` — обмеження 8 КБ gzip, ламає CI при регресії |
| **Лінтинг** | `stylelint` + a11y-перевірки при кожному push |
| **CodeQL** | Увімкнено для `javascript` та конфігураційних файлів |
| **CVE-2023-44270** | **Виправлено** через `pnpm.overrides`, що оновлює `postcss@7` |

<hr class="hr-text" data-content="SBOM">

## CycloneDX SBOM

Кожен опублікований архів включає CycloneDX SBOM у `dist/sbom.json`.
Ви можете перевірити щойно встановлений пакет за допомогою:

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

SBOM генерується за допомогою `cyclonedx-npm` під час робочого процесу
публікації.

<hr class="hr-text" data-content="Провенанс">

## npm provenance

Опублікований артефакт підписано за допомогою
[npm package provenance](https://docs.npmjs.com/generating-provenance-statements).

Ви можете перевірити це після встановлення:

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

Підписана атестація пов'язує архів з конкретним запуском GitHub Actions,
що його створив.

<hr class="hr-text" data-content="CVE">

## Відомі CVE та виправлення

| CVE | Серйозність | Статус |
|---|---|---|
| **CVE-2023-44270** (postcss — парсинг переносу рядка) | Помірна | **Виправлено** у v2.0.0 через `pnpm.overrides`, що оновлює `postcss` до ≥ 8.4.31 |

База рекомендацій Snyk та стрічка GitHub Security Advisories
моніторяться безперервно; виправлення безпеки виходять як **патч-релізи**.

<hr class="hr-text" data-content="Звітування">

## Повідомлення про вразливість

Будь ласка, **не** створюйте публічний issue на GitHub для звіту
про безпеку. Натомість скористайтесь приватним каналом:

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

Звіти підтверджуються протягом **72 годин**, виправлення випускаються
протягом **14 днів** для помірних проблем та **48 годин** для критичних.

[Повернутися на головну →](/uk/) · [Переглянути журнал змін →](/uk/zhurnal-zmin/)
