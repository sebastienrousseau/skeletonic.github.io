---
title: "Доступность — WCAG 2.2 в v2.0.0"
description: "Что v2.0.0 предоставляет из коробки для соответствия WCAG 2.2 — кольца фокуса, контраст, skip-ссылки, уменьшенное движение и тёмная тема."
layout: page
permalink: https://skeletonic.com/ru/dostupnost/
date: 2026-04-08
author: Sebastien Rousseau
language: ru
theme_color: "hsl(210, 100%, 42%)"
keywords: "wcag 2.2, доступность, focus visible, skip link, prefers reduced motion, контраст"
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

> **Skeletonic Stylus v2.0.0 обеспечивает соответствие WCAG 2.2 как поведение
> по умолчанию, а не как опциональную тему.** На этой странице описано, что
> встроено, и какие миксины вы можете подключить для более тонкой настройки.

<hr class="hr-text" data-content="Из коробки">

## Что вы получаете бесплатно

| WCAG 2.2 SC | Что делает v2.0.0 | Как проверить |
|---|---|---|
| **1.4.3 Контраст (минимум) — AA** | `--cl-primary` и `--cl-secondary` затемнены до ≥ 4.5:1 на белом фоне | DevTools → проверка контраста |
| **1.4.11 Контраст нетекстовых элементов — AA** | Границы форм, кнопки, бейджи — все ≥ 3:1 | Аналогично |
| **2.4.7 Видимость фокуса — AA** | Каждый фокусируемый элемент имеет кольцо `:focus-visible` (жёлтое на тёмном фоне, синее на светлом) | `Tab` по любой странице |
| **2.4.11 Фокус не перекрыт — AA (новое в 2.2)** | Фиксированный заголовок имеет уменьшенную высоту + scroll-margin для фокуса | `Tab` через фиксированный заголовок |
| **2.5.8 Размер цели — AA (новое в 2.2)** | Кнопки / ссылки: ≥ 24×24 CSS px область нажатия | DevTools — модель блока |
| **1.4.12 Интервалы текста — AA** | Все элементы учитывают пользовательские line-height / letter-spacing | Переопределение в DevTools |
| **2.3.3 Анимация взаимодействий — AAA** | Все классы анимаций обёрнуты в `@media (prefers-reduced-motion: no-preference)` | Уменьшенное движение на уровне ОС |
| **1.4.10 Перекомпоновка — AA** | Макет работает при 320 px без горизонтальной прокрутки | DevTools — узкий viewport |
| **Тёмная тема** | `prefers-color-scheme: dark` автоматически переключает токены | Переключение тёмной темы в ОС |

<hr class="hr-text" data-content="Миксины">

## Stylus-миксины для подключения

Если вы компилируете из исходников, следующие миксины доступны в
`src/stylus/utilities/mixins.styl`:

| Миксин | Назначение |
|---|---|
| `focus-ring()` | Высококонтрастное кольцо фокуса с поддержкой `:focus-visible` |
| `visually-hidden()` | Текст только для экранных читалок, остаётся фокусируемым |
| `skip-link()` | Якорь, становящийся видимым при фокусе |
| `reduced-motion()` | Оборачивает любой блок в `prefers-reduced-motion: no-preference` |
| `forced-colors()` | Корректировки для режима высокой контрастности Windows |
| `target-size(24px)` | Увеличивает область нажатия до минимального размера цели |

Пример:

```stylus
// Применить усиленное кольцо фокуса к пользовательской кнопке
.my-button
    focus-ring()
    target-size(28px)
```

<hr class="hr-text" data-content="Skip-ссылка">

## Хелпер skip-link

Поместите это **первым элементом внутри `<body>`**:

```html
<a href="#main-content" class="skip-link">Перейти к основному содержимому</a>
```

Класс **не входит** в основной файл стилей (поэтому размер страницы не увеличивается); это 4-строчный фрагмент, который вы создаёте самостоятельно или используете встроенный миксин `skip-link()`. Этот сайт использует его — сфокусируйте страницу и нажмите Tab, чтобы увидеть его в левом верхнем углу.

<hr class="hr-text" data-content="Проверка">

## Проверка ваших страниц

Библиотека поставляет скрипт `a11y-test.mjs` в каталоге `scripts/`, который запускает
[axe-core](https://github.com/dequelabs/axe-core) для каждого указанного URL.

```bash
node scripts/a11y-test.mjs https://example.com
```

CI запускает этот скрипт для демонстрационной страницы `dist/index.html` при каждом push.

[Читать о релизе v2.0.0 →](/ru/zhurnal-izmeneniy/) ·
[Страница безопасности →](/ru/bezopasnost/)
