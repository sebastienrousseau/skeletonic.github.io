---
title: "سجل التغييرات"
description: "ملاحظات الإصدار لـ Skeletonic Stylus، مع الإصدار 2.0.0 بالكامل."
layout: page
permalink: https://skeletonic.com/ar/sijil-al-taghyirat/
author: Sebastien Rousseau
language: ar
theme_color: "hsl(210, 100%, 42%)"
keywords: "سجل تغييرات skeletonic, ملاحظات الإصدار, v2.0.0, semver"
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

> **Translation note (2026-04-30).** v2.0.0 adds RTL support and a refreshed
> 2026 framework comparison. The English source is the canonical reference
> while these translations catch up. See <https://skeletonic.com/about/> ·
> <https://skeletonic.com/components/> · <https://skeletonic.com/benchmarks/>.

## الإصدار 2.0.0 — 2026-04 (الحالي)

مرحلة "جاهزية الإصدار": إمكانية الوصول، سلسلة التوريد، نظافة المستودع.

### إمكانية الوصول (WCAG 2.2)
- **تم تغميق `$primary`** إلى `hsl(210, 100%, 42%)` لتباين AA
  مقابل النص الأبيض في الأزرار / الشارات / الروابط.
- **تم تغميق `$secondary`** إلى `hsl(195, 100%, 33%)`.
- أُضيفت حلقات **focus-visible** على كل عنصر تفاعلي.
- أُضيف غلاف **`@media (prefers-reduced-motion)`** حول وحدة الحركات.
- أُضيف تبديل رموز **`prefers-color-scheme: dark`**.
- أُضيفت خلطة **target-size(24px)** لتلبية WCAG 2.2 SC 2.5.8.
- أُضيفت مساعدات **focus-not-obscured** لهوامش التمرير للترويسات الثابتة.

### البناء وسلسلة التوريد
- **طبقات التسلسل** — كل كتلة الآن في
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **قائمة مواد CycloneDX** تُولّد كجزء من حزمة npm.
- **ميزانيات `size-limit`** تُفرض في CI: حد أقصى 8 كيلوبايت مضغوط
  لورقة الأنماط الأساسية.
- **CVE-2023-44270** (سطر الإرجاع في postcss) مرقّعة عبر `pnpm.overrides`.
- المصدر + التوقيع في سير عمل نشر npm
  (`--provenance --access public`).
- أُزيل ملحق `stylelint-a11y` المؤرشف من تكوين الفحص.

### نظافة المستودع وحزمة المستهلك
- أُزيل مجلد `package/` القديم؛ `dist/` هو الآن المصدر الوحيد
  للحقيقة للمستهلكين.
- أُعيدت كتابة README لتعكس مسارات التثبيت في الإصدار 2.0.0.
- `dist/` محفوظ في git؛ `debug/` يُولّد ويُتجاهل.
- سير عمل `.github/workflows/npm-publish.yml` الجديد يعتمد على الوسوم.

### إصلاحات أخطاء (P0)
- **تراجع محدد `row $:after`** — استُبدل `$` الضال بـ `&`
  في `src/stylus/components/_grid.styl`.
- **`.alternate`** كان يطبّق خطأً `animation-direction: reverse`
  بدلًا من `alternate`.
- **تسمية `.alert-*`** — `.alert.success` ← `.alert.alert-success`
  لتجنب التعارض مع فئات الحالة.

[ملاحظات إصدار v2.0.0 الكاملة على GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="التاريخ">

## الإصدارات السابقة

- **v1.1.6** — تنظيف داخلي، ترقية التبعيات.
- **v1.1.5** — أُضيفت لوحة ألوان Material.
- **v1.1.0** — لوحة Tachyons + إعادة هيكلة الشبكة.
- **v1.0.5** — آخر إصدار "قديم" قبل مسح WCAG 2.2.
- **v1.0.0** — الإصدار العام الأول (2018).

للتاريخ التزامًا بالتزام انظر
[صفحة إصدارات GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
