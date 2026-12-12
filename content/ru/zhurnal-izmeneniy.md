---
title: "Журнал изменений"
description: "Заметки о релизах Skeletonic Stylus с полным описанием v2.0.0."
layout: page
permalink: https://skeletonic.com/ru/zhurnal-izmeneniy/
author: Sebastien Rousseau
language: ru
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic журнал изменений, заметки о релизах, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (текущая)

Проход «готовность к публикации»: доступность, цепочка поставок, гигиена репозитория.

### Доступность (WCAG 2.2)
- **`$primary` затемнён** до `hsl(210, 100%, 42%)` для контраста AA на белом тексте в кнопках / бейджах / ссылках.
- **`$secondary` затемнён** до `hsl(195, 100%, 33%)`.
- Добавлены **focus-visible** кольца на каждый интерактивный элемент.
- Добавлена **обёртка `@media (prefers-reduced-motion)`** вокруг модуля анимаций.
- Добавлена **автоматическая замена токенов `prefers-color-scheme: dark`**.
- Добавлен **миксин target-size(24px)** для соответствия WCAG 2.2 SC 2.5.8.
- Добавлены **хелперы scroll-margin для focus-not-obscured** для фиксированных заголовков.

### Сборка и цепочка поставок
- **Каскадные слои** — каждый блок теперь находится в
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** генерируется как часть npm-архива.
- **Бюджеты `size-limit`** контролируются в CI: потолок 8 КБ gzip для основного файла стилей.
- **CVE-2023-44270** (парсинг переноса строки postcss) исправлена через `pnpm.overrides`.
- Провенанс + подписание в процессе npm-публикации (`--provenance --access public`).
- Удалён архивированный плагин `stylelint-a11y` из конфигурации линтинга.

### Гигиена репозитория и потребительский пакет
- Устаревший каталог `package/` удалён; `dist/` теперь единственный источник для потребителей.
- README переписан с учётом путей установки v2.0.0.
- `dist/` коммитится; `debug/` генерируется и добавлен в gitignore.
- Новый `.github/workflows/npm-publish.yml` управляется тегами.

### Исправления ошибок (P0)
- **Регрессия родительского селектора `row $:after`** — заменён ошибочный `$` на `&` в `src/stylus/components/_grid.styl`.
- **`.alternate`** ошибочно применял `animation-direction: reverse` вместо `alternate`.
- **Пространство имён `.alert-*`** — `.alert.success` → `.alert.alert-success` для предотвращения конфликтов с классами состояний.

[Полные заметки о релизе v2.0.0 на GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="История">

## Предыдущие релизы

- **v1.1.6** — внутренняя очистка, обновление зависимостей.
- **v1.1.5** — добавлена палитра Material.
- **v1.1.0** — палитра Tachyons + рефакторинг сетки.
- **v1.0.5** — последний «устаревший» релиз перед обновлением WCAG 2.2.
- **v1.0.0** — первый публичный релиз (2018).

Для истории коммит за коммитом смотрите
[страницу релизов на GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
