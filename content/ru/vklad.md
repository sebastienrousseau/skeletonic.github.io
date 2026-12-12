---
title: "Участие в разработке"
description: "Как создавать issue, предлагать изменения и отправлять pull request в Skeletonic Stylus."
layout: page
permalink: https://skeletonic.com/ru/vklad/
date: 2026-04-08
author: Sebastien Rousseau
language: ru
theme_color: "hsl(210, 100%, 42%)"
keywords: "участие, open source, pull request, issue, соглашения"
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

Skeletonic Stylus — проект с открытым исходным кодом; приветствуются вклады любого масштаба — от исправления опечаток до новых компонентов.

<hr class="hr-text" data-content="Быстрый старт">

## Быстрый старт

```bash
# 1. Форк и клонирование
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Установка (pnpm через corepack)
corepack enable
pnpm install

# 3. Сборка
pnpm run build           # полный конвейер (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Линтинг и тестирование
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Соглашения">

## Соглашения

- **Имена веток:** `feat/short-thing`, `fix/short-thing`, `docs/short-thing`.
- **Коммиты:** [Conventional Commits](https://www.conventionalcommits.org). Все коммиты подписаны.
- **Stylus:** отступ 4 пробела, без точек с запятой, предпочитайте `$variables` вместо магических чисел, каждый публичный класс живёт в каскадном слое.
- **Доступность:** любой новый компонент должен наглядно соответствовать WCAG 2.2 AA; запустите `node scripts/a11y-test.mjs` для демонстрационной страницы перед открытием PR.
- **Бюджет размера:** основной файл стилей должен оставаться **менее 8 КБ gzip**. Если ваше изменение превышает лимит, обоснуйте это в PR.

<hr class="hr-text" data-content="Pull request">

## Pull request

1. Сначала создайте issue для нетривиальных изменений — это экономит время.
2. Делайте PR сфокусированными: одно логическое изменение на PR.
3. Обновите `CHANGELOG.md` в разделе «Unreleased».
4. Убедитесь, что CI успешно завершён, прежде чем запрашивать ревью.
5. Squash-merge используется по умолчанию; сообщения коммитов будут приведены в порядок при слиянии.

<hr class="hr-text" data-content="Кодекс поведения">

## Кодекс поведения

Участвуя в проекте, вы соглашаетесь соблюдать
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Будьте вежливы, будьте терпеливы, предполагайте добрые намерения.

[Создать issue ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Создать PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
