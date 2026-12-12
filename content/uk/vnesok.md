---
title: "Внесок"
description: "Як створювати issue, пропонувати зміни та надсилати pull request до Skeletonic Stylus."
layout: page
language: uk
permalink: https://skeletonic.com/uk/vnesok/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "внесок, відкритий код, pull request, issue, конвенції"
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

Skeletonic Stylus — це проєкт з відкритим кодом; внески будь-якого
масштабу вітаються — від виправлення друкарських помилок до нових
компонентів.

<hr class="hr-text" data-content="Швидкий старт">

## Швидкий старт

```bash
# 1. Fork та clone
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Встановлення (pnpm через corepack)
corepack enable
pnpm install

# 3. Збірка
pnpm run build           # повний пайплайн (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Лінтинг та тестування
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Конвенції">

## Конвенції

- **Назви гілок:** `feat/short-thing`, `fix/short-thing`, `docs/short-thing`.
- **Коміти:** [Conventional Commits](https://www.conventionalcommits.org).
  Усі коміти підписані.
- **Stylus:** 4-пробільний відступ, без крапок з комою, перевага
  `$variables` замість магічних чисел, кожен публічний клас знаходиться
  в каскадному шарі.
- **Доступність:** будь-який новий компонент повинен демонстративно
  відповідати WCAG 2.2 AA; запустіть `node scripts/a11y-test.mjs` на
  сторінці-вітрині перед створенням PR.
- **Бюджет розміру:** основна таблиця стилів повинна залишатися менше
  **8 КБ gzip**. Якщо ваша зміна перевищує ліміт, обґрунтуйте це в PR.

<hr class="hr-text" data-content="Pull request-и">

## Pull request-и

1. Спочатку створіть issue для будь-чого нетривіального — заощадить
   зайву роботу.
2. Зберігайте PR фокусованими: одна логічна зміна на PR.
3. Оновіть `CHANGELOG.md` у розділі «Unreleased».
4. Переконайтесь, що CI зелений, перш ніж запитувати рев'ю.
5. Squash-merge — стандартний підхід; повідомлення комітів будуть
   упорядковані при злитті.

<hr class="hr-text" data-content="Кодекс поведінки">

## Кодекс поведінки

Беручи участь, ви погоджуєтесь дотримуватись
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Будьте ввічливі, терплячі та виходьте з добрих намірів.

[Створити issue ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Створити PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
