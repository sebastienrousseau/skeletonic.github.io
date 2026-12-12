---
title: "Журнал змін"
description: "Примітки до релізів Skeletonic Stylus з повним описом v2.0.0."
layout: page
language: uk
permalink: https://skeletonic.com/uk/zhurnal-zmin/
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic журнал змін, примітки до релізу, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (поточний)

Прохід «готовність до релізу»: a11y, ланцюг постачання, гігієна
репозиторію.

### Доступність (WCAG 2.2)
- **`$primary` затемнено** до `hsl(210, 100%, 42%)` для контрасту AA
  відносно білого тексту в кнопках / значках / посиланнях.
- **`$secondary` затемнено** до `hsl(195, 100%, 33%)`.
- Додано **кільця focus-visible** на кожному інтерактивному елементі.
- Додано обгортку **`@media (prefers-reduced-motion)`** навколо модуля
  анімацій.
- Додано **`prefers-color-scheme: dark`** — автоматичну заміну токенів.
- Додано міксин **target-size(24px)** для відповідності WCAG 2.2
  SC 2.5.8.
- Додано хелпери **focus-not-obscured** зі scroll-margin для липких
  заголовків.

### Збірка та ланцюг постачання
- **Каскадні шари** — кожен блок тепер знаходиться в
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** генерується як частина npm-архіву.
- **Бюджети `size-limit`** контролюються в CI: обмеження 8 КБ gzip
  для основної таблиці стилів.
- **CVE-2023-44270** (postcss — переноси рядків) виправлено через
  `pnpm.overrides`.
- Провенанс + підпис у робочому процесі npm publish
  (`--provenance --access public`).
- Видалено архівний плагін `stylelint-a11y` з конфігурації лінтинга.

### Гігієна репозиторію та споживчий пакет
- Застарілий каталог `package/` видалено; `dist/` тепер єдине джерело
  істини для споживачів.
- README переписано відповідно до шляхів встановлення v2.0.0.
- `dist/` фіксується; `debug/` генерується та додано до gitignore.
- Новий `.github/workflows/npm-publish.yml` працює за тегами.

### Виправлення помилок (P0)
- **Регресія батьківського селектора `row $:after`** — помилковий `$`
  замінено на `&` у `src/stylus/components/_grid.styl`.
- **`.alternate`** помилково застосовувався
  `animation-direction: reverse` замість `alternate`.
- **Простір імен `.alert-*`** — `.alert.success` → `.alert.alert-success`
  для уникнення конфліктів із класами стану.

[Повні примітки до релізу v2.0.0 на GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Історія">

## Попередні релізи

- **v1.1.6** — внутрішнє очищення, оновлення залежностей.
- **v1.1.5** — додано палітру Material.
- **v1.1.0** — палітра Tachyons + рефакторинг сітки.
- **v1.0.5** — останній «класичний» реліз перед проходом WCAG 2.2.
- **v1.0.0** — перший публічний реліз (2018).

Для покомітної історії дивіться
[сторінку релізів на GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
