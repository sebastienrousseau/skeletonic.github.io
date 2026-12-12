---
title: "Доступність — WCAG 2.2 у v2.0.0"
description: "Що постачається із коробки у v2.0.0 для відповідності WCAG 2.2 — кільця фокусу, контраст, skip-посилання, рух та темний режим."
layout: page
language: uk
permalink: https://skeletonic.com/uk/dostupnist/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "wcag 2.2, доступність, focus visible, skip link, prefers reduced motion, контраст"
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

> **Skeletonic Stylus v2.0.0 постачає відповідність WCAG 2.2 як
> поведінку за замовчуванням, а не як опціональну тему.** Ця сторінка
> документує те, що вбудовано, та які міксини ви можете підключити для
> тонкого налаштування.

<hr class="hr-text" data-content="Із коробки">

## Що ви отримуєте безкоштовно

| WCAG 2.2 SC | Що робить v2.0.0 | Як перевірити |
|---|---|---|
| **1.4.3 Контраст (Мінімум) — AA** | `--cl-primary` та `--cl-secondary` затемнені до ≥ 4.5:1 відносно білого | DevTools → перевірка контрасту |
| **1.4.11 Нетекстовий контраст — AA** | Рамки форм, кнопки, значки — всі ≥ 3:1 | Аналогічно |
| **2.4.7 Видимий фокус — AA** | Кожен фокусований елемент має кільце `:focus-visible` (жовте на темному тлі, синє на світлому) | `Tab` по будь-якій сторінці |
| **2.4.11 Фокус не перекритий — AA (нове в 2.2)** | Липкий заголовок має зменшену висоту + scroll-margin для фокусу | `Tab` повз липкий заголовок |
| **2.5.8 Розмір цілі — AA (нове в 2.2)** | Кнопки / посилання: ≥ 24×24 CSS пкс зона дотику | DevTools → box model |
| **1.4.12 Інтервали тексту — AA** | Усі елементи поважають користувацькі налаштування line-height / letter-spacing | Перевизначення в DevTools |
| **2.3.3 Анімації від взаємодій — AAA** | Усі класи анімацій загорнуті в `@media (prefers-reduced-motion: no-preference)` | Зменшення руху на рівні ОС |
| **1.4.10 Переплив — AA** | Макет працює при 320 пкс без горизонтальної прокрутки | DevTools → вузький viewport |
| **Темний режим** | `prefers-color-scheme: dark` автоматично перемикає токени | Перемикач темного режиму ОС |

<hr class="hr-text" data-content="Міксини">

## Stylus-міксини, які можна підключити

Якщо ви компілюєте з вихідного коду, наступні міксини доступні в
`src/stylus/utilities/mixins.styl`:

| Міксин | Призначення |
|---|---|
| `focus-ring()` | Висококонтрастне кільце фокусу, що дотримується `:focus-visible` |
| `visually-hidden()` | Текст лише для скрінрідера, що залишається фокусованим |
| `skip-link()` | Якір, що стає видимим при фокусі |
| `reduced-motion()` | Обгортає будь-який блок у `prefers-reduced-motion: no-preference` |
| `forced-colors()` | Коригування для режиму високого контрасту Windows |
| `target-size(24px)` | Додає відступи до будь-якого клікабельного елемента до мінімальної зони дотику |

Приклад:

```stylus
// Застосувати потужне кільце фокусу до користувацької кнопки
.my-button
    focus-ring()
    target-size(28px)
```

<hr class="hr-text" data-content="Skip-посилання">

## Хелпер skip-link

Додайте це **першим елементом усередині `<body>`**:

```html
<a href="#main-content" class="skip-link">Перейти до основного вмісту</a>
```

Цей клас **не** входить до основної таблиці стилів (щоб не збільшувати
вагу сторінки); це 4-рядковий фрагмент, який ви складаєте самостійно
або використовуєте вбудований міксин `skip-link()`. Цей сайт
використовує його — сфокусуйте сторінку та натисніть Tab, щоб побачити
його у верхньому лівому куті.

<hr class="hr-text" data-content="Перевірка">

## Перевірка ваших сторінок

Бібліотека постачає скрипт `a11y-test.mjs` у каталозі `scripts/`, який
запускає [axe-core](https://github.com/dequelabs/axe-core) на кожній
URL-адресі, яку ви йому передасте.

```bash
node scripts/a11y-test.mjs https://example.com
```

CI запускає цей скрипт на сторінці-вітрині `dist/index.html` при
кожному push.

[Дізнатися про реліз v2.0.0 →](/uk/zhurnal-zmin/) ·
[Переглянути сторінку безпеки →](/uk/bezpeka/)
