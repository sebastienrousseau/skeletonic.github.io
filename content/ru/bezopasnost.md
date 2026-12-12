---
title: "Безопасность и цепочка поставок"
description: "Как Skeletonic Stylus v2.0.0 защищает конвейер сборки, подписывает релизы и поставляет SBOM."
layout: page
permalink: https://skeletonic.com/ru/bezopasnost/
date: 2026-04-08
author: Sebastien Rousseau
language: ru
theme_color: "hsl(210, 100%, 42%)"
keywords: "css безопасность, sbom, cyclonedx, npm провенанс, openssf scorecard, цепочка поставок"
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

## Производительность

- **45,7&nbsp;КБ минифицированный · 8,3&nbsp;КБ gzip · 6,9&nbsp;КБ brotli** для полного основного файла стилей.
- **Без JavaScript** — чистый Stylus → чистый CSS, без затрат времени выполнения.
- **Каскадные слои** — переопределения работают без `!important`.
- **Бюджет `size-limit`** контролируется в CI при каждом коммите.

Производительность — это элемент безопасности. Каждый не отправленный байт — это один байт меньше для аудита, подписания и проверки.

## Краткое резюме по цепочке поставок

| Контроль | Статус v2.0.0 |
|---|---|
| **CycloneDX SBOM** | Генерируется при каждом релизе, включён в `dist/sbom.json` |
| **npm-провенанс** | Включён (`--provenance --access public`) |
| **Подписанные git-теги** | Подписаны SSH-ключом мейнтейнера |
| **Закреплённый Dependabot** | Еженедельные обновления, автоматическая проверка |
| **Бюджеты размера** | `size-limit` — потолок 8 КБ gzip, при превышении CI падает |
| **Линтинг** | `stylelint` + проверки доступности при каждом push |
| **CodeQL** | Включён для `javascript` и конфигурационных файлов |
| **CVE-2023-44270** | **Исправлена** через `pnpm.overrides`, обновляющий `postcss@7` |

<hr class="hr-text" data-content="SBOM">

## CycloneDX SBOM

Каждый опубликованный архив включает CycloneDX SBOM в `dist/sbom.json`. Вы можете проверить свежеустановленный пакет:

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

SBOM генерируется с помощью `cyclonedx-npm` в процессе публикации.

<hr class="hr-text" data-content="Провенанс">

## npm-провенанс

Опубликованный артефакт подписан с использованием
[npm package provenance](https://docs.npmjs.com/generating-provenance-statements).

Вы можете проверить его после установки:

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

Подписанная аттестация связывает архив с конкретным запуском GitHub Actions, который его создал.

<hr class="hr-text" data-content="CVE">

## Известные CVE и патчи

| CVE | Серьёзность | Статус |
|---|---|---|
| **CVE-2023-44270** (парсинг переноса строки postcss) | Умеренная | **Исправлена** в v2.0.0 через `pnpm.overrides`, обновляющий `postcss` до ≥ 8.4.31 |

База данных рекомендаций Snyk и лента GitHub Security Advisories отслеживаются непрерывно; исправления безопасности поставляются как **патч-релизы**.

<hr class="hr-text" data-content="Отчёты">

## Сообщить об уязвимости

Пожалуйста, **не открывайте** публичный issue на GitHub для отчётов о безопасности. Вместо этого воспользуйтесь приватным каналом:

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

Отчёты подтверждаются в течение **72 часов**, исправления выпускаются в течение **14 дней** для умеренных проблем и **48 часов** для критических.

[На главную →](/ru/) · [Читать журнал изменений →](/ru/zhurnal-izmeneniy/)
