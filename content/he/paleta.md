---
title: "פלטות"
description: "פלטות צבעים של Material, Tachyons ו-web-safe הנשלחות עם Skeletonic Stylus v2.0.0."
layout: page
permalink: https://skeletonic.com/he/paleta/
date: 2026-04-08
author: Sebastien Rousseau
language: he
theme_color: "hsl(210, 100%, 42%)"
keywords: "פלטת css, material, tachyons, websafe, טוקני עיצוב"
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
text_dir: "rtl"
---

Skeletonic Stylus v2.0.0 מגיעה עם **שלוש פלטות צבעים אופציונליות**,
כל אחת מופצת כגיליון סגנונות ממוזער נפרד כך שאתם משלמים רק על מה
שאתם משתמשים.

| פלטה | קובץ | גודל (min) |
|---|---|---|
| Material | `dist/css/palettes/material/skeletonic-material.min.css` | כ-8 KB |
| Tachyons | `dist/css/palettes/tachyons/skeletonic-tachyons.min.css` | 7.3 KB |
| Web-safe | `dist/css/palettes/websafe/skeletonic-websafe.min.css` | כ-4 KB |

דף זה טוען את פלטת **Tachyons** כך שמחלקות שירות הצבע למטה
מוצגות כראוי.

<hr class="hr-text" data-content="אפורים">

## אפורי ליבה של Skeletonic

גיליון הסגנונות הליבתי מגיע עם סולם אפור נגיש בן 11 שלבים, חשוף
כ-`--cl-grey-100` עד `--cl-grey-1000`.

<div class="row">
  <div class="flex-3 padding-3 text-center" style="background-color: var(--cl-grey-100);">
    100
  </div>
  <div class="flex-3 padding-3 text-center" style="background-color: var(--cl-grey-300);">
    300
  </div>
  <div class="flex-3 padding-3 text-center" style="background-color: var(--cl-grey-500); color: #fff;">
    500
  </div>
  <div class="flex-3 padding-3 text-center" style="background-color: var(--cl-grey-700); color: #fff;">
    700
  </div>
</div>

<div class="row">
  <div class="flex-3 padding-3 text-center" style="background-color: var(--cl-grey-200);">
    200
  </div>
  <div class="flex-3 padding-3 text-center" style="background-color: var(--cl-grey-400);">
    400
  </div>
  <div class="flex-3 padding-3 text-center" style="background-color: var(--cl-grey-600); color: #fff;">
    600
  </div>
  <div class="flex-3 padding-3 text-center" style="background-color: var(--cl-grey-900); color: #fff;">
    900
  </div>
</div>

<hr class="hr-text" data-content="מותג">

## צבעי מותג (v2.0.0 — ניגודיות AA)

ב-v2.0.0 טוקני הראשי והמשני הוכהו כדי לעמוד ביחס ניגודיות
**WCAG 4.5:1** מול טקסט לבן ישירות מהקופסה.

<div class="row margin-top-3">
  <div class="flex-4 padding-3 text-center" style="background-color: hsl(210, 100%, 42%); color: #fff;">
    <strong>--cl-primary</strong><br>hsl(210 100% 42%)
  </div>
  <div class="flex-4 padding-3 text-center" style="background-color: hsl(195, 100%, 33%); color: #fff;">
    <strong>--cl-secondary</strong><br>hsl(195 100% 33%)
  </div>
  <div class="flex-4 padding-3 text-center" style="background-color: #757c8a; color: #fff;">
    <strong>--cl-tertiary</strong><br>#757c8a
  </div>
</div>

> **הערה.** `--cl-tertiary` (#757c8a) משיג יחס ניגודיות של 4.71:1
> מול לבן — עומד בדרישות AA עבור **טקסט גדול** (≥ 18 px מודגש /
> ≥ 24 px רגיל) אך לא עבור טקסט גוף. שלבו אותו עם רקעים כהים יותר
> או השתמשו בו רק לאלמנטים דקורטיביים לא חיוניים.

<hr class="hr-text" data-content="Tachyons">

## מחלקות שירות של פלטת Tachyons

כשאתם טוענים את `skeletonic-tachyons.min.css` אתם מקבלים סט מלא של
מחלקות צבע חד-תכליתיות — אותו ארטיפקט נשלח, מודול הצטרפות.

```html
<span class="bg-blue white pa2">.bg-blue .white</span>
<span class="bg-light-green dark-green pa2">.bg-light-green .dark-green</span>
<span class="bg-washed-yellow dark-gray pa2">.bg-washed-yellow .dark-gray</span>
```

מפרט פלטת Tachyons המלא מתועד ב-
[tachyons.io/docs/themes/skins](https://tachyons.io/docs/themes/skins/);
הגרסה הנשלחת כאן היא זו ש-Skeletonic מהדרת.

[חזרה לרכיבים &larr;](/he/rekhivim/)
