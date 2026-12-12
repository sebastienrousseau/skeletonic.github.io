---
title: "إمكانية الوصول — WCAG 2.2 في الإصدار 2.0.0"
description: "ما يشحنه الإصدار 2.0.0 مباشرة للتوافق مع WCAG 2.2 — حلقات التركيز، التباين، روابط التخطي، الحركة، والوضع الداكن."
layout: page
permalink: https://skeletonic.com/ar/imkaniyyat-al-wusul/
date: 2026-04-08
author: Sebastien Rousseau
language: ar
theme_color: "hsl(210, 100%, 42%)"
keywords: "wcag 2.2, إمكانية الوصول, focus visible, رابط التخطي, prefers reduced motion, تباين"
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

> **يشحن Skeletonic Stylus الإصدار 2.0.0 التوافق مع WCAG 2.2 كسلوك
> افتراضي، وليس كمظهر اختياري.** هذه الصفحة توثّق ما هو مدمج
> وما هي الخلطات التي يمكنك اختيارها لتحكّم أدق.

<hr class="hr-text" data-content="مباشرة">

## ما تحصل عليه مجانًا

| معيار WCAG 2.2 | ما يفعله الإصدار 2.0.0 | كيفية التحقق |
|---|---|---|
| **1.4.3 التباين (الحد الأدنى) — AA** | تم تغميق `--cl-primary` و`--cl-secondary` إلى ≥ 4.5:1 مقابل الأبيض | أدوات المطور ← فاحص التباين |
| **1.4.11 تباين غير النص — AA** | حدود النماذج والأزرار والشارات جميعها ≥ 3:1 | نفسه |
| **2.4.7 التركيز المرئي — AA** | كل عنصر قابل للتركيز يحتوي على حلقة `:focus-visible` (أصفر على خلفيات داكنة، أزرق على فاتحة) | `Tab` عبر أي صفحة |
| **2.4.11 التركيز غير المحجوب — AA (جديد في 2.2)** | الترويسة الثابتة بارتفاع مخفّض + هامش تمرير التركيز | `Tab` بعد الترويسة الثابتة |
| **2.5.8 حجم الهدف — AA (جديد في 2.2)** | الأزرار / الروابط: ≥ 24×24 بكسل CSS مساحة نقر | نموذج الصندوق في أدوات المطور |
| **1.4.12 تباعد النص — AA** | جميع العناصر تحترم تجاوزات line-height / letter-spacing للمستخدم | التجاوز في أدوات المطور |
| **2.3.3 الحركة من التفاعلات — AAA** | جميع فئات الحركة مغلّفة في `@media (prefers-reduced-motion: no-preference)` | تقليل الحركة على مستوى النظام |
| **1.4.10 إعادة التدفق — AA** | التخطيط يعمل عند 320 بكسل بدون تمرير أفقي | نافذة ضيقة في أدوات المطور |
| **الوضع الداكن** | `prefers-color-scheme: dark` يبدّل الرموز تلقائيًا | تبديل الوضع الداكن في النظام |

<hr class="hr-text" data-content="الخلطات">

## خلطات Stylus التي يمكنك اختيارها

إذا جمّعت من المصدر، الخلطات التالية متاحة في
`src/stylus/utilities/mixins.styl`:

| الخلطة | الاستخدام |
|---|---|
| `focus-ring()` | حلقة تركيز عالية التباين تحترم `:focus-visible` |
| `visually-hidden()` | نص لقارئات الشاشة فقط يبقى قابلًا للتركيز |
| `skip-link()` | مرساة تصبح مرئية عند التركيز |
| `reduced-motion()` | تغلّف أي كتلة في `prefers-reduced-motion: no-preference` |
| `forced-colors()` | تعديلات لوضع التباين العالي في Windows |
| `target-size(24px)` | تضيف حشوًا لأي عنصر قابل للنقر لتحقيق حد أدنى لهدف اللمس |

مثال:

```stylus
// تطبيق حلقة تركيز قوية على زر مخصص
.my-button
    focus-ring()
    target-size(28px)
```

<hr class="hr-text" data-content="رابط التخطي">

## مساعد رابط التخطي

ضع هذا **أول شيء داخل `<body>`**:

```html
<a href="#main-content" class="skip-link">تخطي إلى المحتوى الرئيسي</a>
```

الفئة **ليست** في ورقة الأنماط الأساسية (حتى لا يزيد وزن الصفحة)؛
هي مقتطف من 4 أسطر تكتبه بنفسك أو تستخدم خلطة `skip-link()` المضمّنة.
هذا الموقع يستخدمها — ركّز على الصفحة واضغط Tab لرؤيتها تظهر
في أعلى اليسار.

<hr class="hr-text" data-content="التحقق">

## التحقق من صفحاتك

تشحن المكتبة نص `a11y-test.mjs` تحت `scripts/` يشغّل
[axe-core](https://github.com/dequelabs/axe-core) على كل رابط تقدّمه.

```bash
node scripts/a11y-test.mjs https://example.com
```

يشغّل CI هذا النص على صفحة العرض `dist/index.html` مع كل دفع.

[اقرأ عن إصدار v2.0.0 →](/ar/sijil-al-taghyirat/) ·
[انظر صفحة الأمان →](/ar/al-aman/)
