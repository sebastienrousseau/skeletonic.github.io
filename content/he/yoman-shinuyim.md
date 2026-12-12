---
title: "יומן שינויים"
description: "הערות שחרור עבור Skeletonic Stylus, עם v2.0.0 במלואה."
layout: page
permalink: https://skeletonic.com/he/yoman-shinuyim/
author: Sebastien Rousseau
language: he
theme_color: "hsl(210, 100%, 42%)"
keywords: "יומן שינויים skeletonic, הערות שחרור, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (נוכחית)

סבב "מוכנות לפרסום": נגישות, שרשרת אספקה, היגיינת מאגר.

### נגישות (WCAG 2.2)
- **`$primary` הוכהה** ל-`hsl(210, 100%, 42%)` לניגודיות AA מול
  טקסט לבן בכפתורים / תגיות / קישורים.
- **`$secondary` הוכהה** ל-`hsl(195, 100%, 33%)`.
- נוספו טבעות **focus-visible** על כל אלמנט אינטראקטיבי.
- נוסף עוטף **`@media (prefers-reduced-motion)`** סביב מודול
  האנימציות.
- נוספה החלפת טוקנים **`prefers-color-scheme: dark`**.
- נוסף מיקסין **target-size(24px)** לעמידה ב-WCAG 2.2 SC 2.5.8.
- נוספו עזרי **focus-not-obscured** עם scroll-margin לכותרות
  דביקות.

### בנייה ושרשרת אספקה
- **שכבות קסקייד** — כל בלוק חי כעת ב-
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **SBOM מסוג CycloneDX** נוצר כחלק מארכיון ה-npm.
- **תקציבי `size-limit`** נאכפים ב-CI: תקרת 8 KB בדחיסת gzip על
  גיליון הסגנונות הליבתי.
- **CVE-2023-44270** (ניתוח שורה חדשה ב-postcss) תוקנה דרך
  `pnpm.overrides`.
- מקוריות + חתימה בתהליך פרסום npm
  (`--provenance --access public`).
- הוסר תוסף `stylelint-a11y` המאורכב מתצורת ה-lint.

### היגיינת מאגר וחבילת צרכן
- תיקיית `package/` הישנה הוסרה; `dist/` הוא כעת מקור האמת
  היחיד לצרכנים.
- README נכתב מחדש כדי לשקף נתיבי התקנה של v2.0.0.
- `dist/` מועבר; `debug/` נוצר ומוגדר ב-gitignore.
- תהליך `npm-publish.yml` חדש ב-`.github/workflows/` מונע
  על ידי תגים.

### תיקוני באגים (P0)
- **רגרסיית `row $:after` של בורר האב** — `$` תועה הוחלף
  ב-`&` ב-`src/stylus/components/_grid.styl`.
- **`.alternate`** החיל בטעות `animation-direction: reverse`
  במקום `alternate`.
- **מרחוב שמות `.alert-*`** — `.alert.success` הפך
  ל-`.alert.alert-success` כדי למנוע התנגשויות עם מחלקות מצב.

[הערות שחרור מלאות של v2.0.0 ב-GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="היסטוריה">

## שחרורים ישנים יותר

- **v1.1.6** — ניקיון פנימי, עדכוני תלויות.
- **v1.1.5** — נוספה פלטת Material.
- **v1.1.0** — פלטת Tachyons + שיפוץ רשת.
- **v1.0.5** — שחרור "ישן" אחרון לפני סבב WCAG 2.2.
- **v1.0.0** — שחרור ציבורי ראשון (2018).

להיסטוריית commit-by-commit ראו את
[דף השחרורים ב-GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
