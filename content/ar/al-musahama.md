---
title: "المساهمة"
description: "كيفية تقديم المشكلات واقتراح التغييرات وإرسال طلبات السحب إلى Skeletonic Stylus."
layout: page
permalink: https://skeletonic.com/ar/al-musahama/
date: 2026-04-08
author: Sebastien Rousseau
language: ar
theme_color: "hsl(210, 100%, 42%)"
keywords: "المساهمة, مفتوح المصدر, طلب سحب, مشكلة, اتفاقيات"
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

Skeletonic Stylus هو مشروع مفتوح المصدر؛ نرحب بالمساهمات من جميع
الأحجام — من إصلاحات الأخطاء المطبعية إلى المكوّنات الجديدة.

<hr class="hr-text" data-content="بداية سريعة">

## بداية سريعة

```bash
# 1. انسخ واستنسخ
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. التثبيت (pnpm via corepack)
corepack enable
pnpm install

# 3. البناء
pnpm run build           # خط الأنابيب الكامل (stylus → prettier → stylelint → autoprefixer → csso)

# 4. الفحص والاختبار
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="الاتفاقيات">

## الاتفاقيات

- **أسماء الفروع:** `feat/short-thing`، `fix/short-thing`، `docs/short-thing`.
- **الالتزامات:** [التزامات تقليدية](https://www.conventionalcommits.org).
  جميع الالتزامات موقّعة.
- **Stylus:** مسافة بادئة من 4 مسافات، بدون فواصل منقوطة، يُفضّل استخدام
  `$variables` بدلًا من الأرقام السحرية، كل فئة عامة تعيش في طبقة تسلسل.
- **إمكانية الوصول:** أي مكوّن جديد يجب أن يلبي بشكل واضح WCAG 2.2 AA؛
  شغّل `node scripts/a11y-test.mjs` على صفحة العرض قبل فتح طلب سحب.
- **ميزانية الحجم:** يجب أن تبقى ورقة الأنماط الأساسية تحت **8 كيلوبايت مضغوط**.
  إذا تجاوز تغييرك هذا الحد، برّره في طلب السحب.

<hr class="hr-text" data-content="طلبات السحب">

## طلبات السحب

1. افتح مشكلة أولًا لأي تغيير غير بسيط — يوفّر إعادة العمل.
2. اجعل طلبات السحب مركّزة: تغيير منطقي واحد لكل طلب سحب.
3. حدّث `CHANGELOG.md` تحت "غير مُصدر".
4. تأكد أن CI أخضر قبل طلب المراجعة.
5. الدمج بالضغط هو الافتراضي؛ سيتم تنظيف رسائل الالتزام عند الدمج.

<hr class="hr-text" data-content="مدونة السلوك">

## مدونة السلوك

بمشاركتك، توافق على الالتزام بـ
[ميثاق المساهم 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
كن لطيفًا، كن صبورًا، افترض حسن النية.

[افتح مشكلة ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[افتح طلب سحب ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
