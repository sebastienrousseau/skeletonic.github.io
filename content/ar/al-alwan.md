---
title: "لوحات الألوان"
description: "لوحات ألوان Material وTachyons والألوان الآمنة للويب المُشحونة مع Skeletonic Stylus الإصدار 2.0.0."
layout: page
permalink: https://skeletonic.com/ar/al-alwan/
date: 2026-04-08
author: Sebastien Rousseau
language: ar
theme_color: "hsl(210, 100%, 42%)"
keywords: "لوحة ألوان css, material, tachyons, websafe, رموز التصميم"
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

يشحن Skeletonic Stylus الإصدار 2.0.0 **ثلاث لوحات ألوان اختيارية**، كل
منها موزّعة كورقة أنماط مصغّرة خاصة بها حتى لا تدفع إلا ثمن ما تستخدمه.

| اللوحة | الملف | الحجم (min) |
|---|---|---|
| Material | `dist/css/palettes/material/skeletonic-material.min.css` | ≈8 كيلوبايت |
| Tachyons | `dist/css/palettes/tachyons/skeletonic-tachyons.min.css` | 7.3 كيلوبايت |
| الألوان الآمنة للويب | `dist/css/palettes/websafe/skeletonic-websafe.min.css` | ≈4 كيلوبايت |

هذه الصفحة تحمّل لوحة **Tachyons** حتى تُعرض فئات الألوان المساعدة
أدناه بشكل صحيح.

<hr class="hr-text" data-content="الرمادي">

## تدرّج الرمادي الأساسي في Skeletonic

تشحن ورقة الأنماط الأساسية تدرّجًا رماديًا سهل الوصول من 11 مستوى
مكشوفًا كـ `--cl-grey-100` … `--cl-grey-1000`.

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

<hr class="hr-text" data-content="العلامة التجارية">

## ألوان العلامة التجارية (الإصدار 2.0.0 — تباين AA)

في الإصدار 2.0.0 تم تغميق رموز الأساسي والثانوي لتحقيق
**نسبة تباين WCAG بقيمة 4.5:1** مقابل النص الأبيض مباشرة.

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

> **ملاحظة.** `--cl-tertiary` (#757c8a) يحقق نسبة تباين 4.71:1
> على خلفية بيضاء — متوافق مع AA لـ **النص الكبير** (≥ 18 px غامق /
> ≥ 24 px عادي) لكن ليس لنص المتن. استخدمه مع خلفيات أغمق أو
> استخدمه فقط للعناصر الزخرفية غير الأساسية.

<hr class="hr-text" data-content="Tachyons">

## فئات أدوات لوحة Tachyons

عند تحميل `skeletonic-tachyons.min.css` تحصل على مجموعة كاملة من
فئات الألوان أحادية الغرض — نفس الأداة المُشحونة، وحدة اختيارية.

```html
<span class="bg-blue white pa2">.bg-blue .white</span>
<span class="bg-light-green dark-green pa2">.bg-light-green .dark-green</span>
<span class="bg-washed-yellow dark-gray pa2">.bg-washed-yellow .dark-gray</span>
```

مواصفات لوحة Tachyons الكاملة موثّقة في
[tachyons.io/docs/themes/skins](https://tachyons.io/docs/themes/skins/);
والنسخة المُشحونة هنا هي تلك التي يجمّعها Skeletonic.

[العودة إلى المكوّنات →](/ar/al-mukawwinat/)
