---
title: "אבטחה ושרשרת אספקה"
description: "כיצד Skeletonic Stylus v2.0.0 מאבטחת את צינור הבנייה שלה, חותמת שחרורים ושולחת SBOM."
layout: page
permalink: https://skeletonic.com/he/avtakha/
date: 2026-04-08
author: Sebastien Rousseau
language: he
theme_color: "hsl(210, 100%, 42%)"
keywords: "אבטחת css, sbom, cyclonedx, מקוריות npm, openssf scorecard, שרשרת אספקה"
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

## ביצועים

- **38.8&nbsp;KB ממוזער · 7.7&nbsp;KB בדחיסת gzip · 6.7&nbsp;KB brotli** עבור גיליון הסגנונות הליבתי המלא.
- **אפס JavaScript** — Stylus טהור &larr; CSS טהור, ללא עלות ריצה.
- **מאורגן בשכבות קסקייד** — דריסות מנצחות ללא `!important`.
- **תקציבי `size-limit`** נאכפים ב-CI בכל commit.

ביצועים הם בקרת אבטחה. כל בית שלא נשלח הוא בית פחות לביקורת,
חתימה ואימות.

## שרשרת אספקה בקיצור

| בקרה | סטטוס v2.0.0 |
|---|---|
| **SBOM מסוג CycloneDX** | נוצר בכל שחרור, מועבר תחת `dist/sbom.json` |
| **מקוריות npm** | מופעלת (`--provenance --access public`) |
| **תגי git חתומים** | חתומים ב-SSH על ידי מפתח המתחזק |
| **Dependabot נעוץ** | עדכונים שבועיים, סקירה אוטומטית |
| **תקציבי גודל** | `size-limit` תקרת 8 KB בדחיסת gzip, נכשל CI בנסיגה |
| **Lint** | `stylelint` + הצהרות נגישות בכל push |
| **CodeQL** | מופעל עבור `javascript` וקבצי תצורה |
| **CVE-2023-44270** | **תוקנה** דרך `pnpm.overrides` שמשדרגת `postcss@7` |

<hr class="hr-text" data-content="SBOM">

## SBOM מסוג CycloneDX

כל ארכיון שפורסם כולל SBOM מסוג CycloneDX ב-`dist/sbom.json`.
תוכלו לאמת חבילה שהותקנה זה עתה עם:

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

ה-SBOM נוצר עם `cyclonedx-npm` במהלך תהליך הפרסום.

<hr class="hr-text" data-content="מקוריות">

## מקוריות npm

הארטיפקט שפורסם חתום באמצעות
[מקוריות חבילת npm](https://docs.npmjs.com/generating-provenance-statements).

תוכלו לאמת זאת לאחר ההתקנה עם:

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

האישור החתום מקשר את הארכיון בחזרה להרצת GitHub Actions המדויקת
שייצרה אותו.

<hr class="hr-text" data-content="CVE">

## CVE ידועים ותיקונים

| CVE | חומרה | סטטוס |
|---|---|---|
| **CVE-2023-44270** (ניתוח שורה חדשה ב-postcss) | בינונית | **תוקנה** ב-v2.0.0 דרך `pnpm.overrides` שמשדרגת `postcss` ל-8.4.31 ומעלה |

מאגר ההמלצות של Snyk ועדכוני GitHub Security Advisories מנוטרים
באופן רציף; תיקוני אבטחה נשלחים כ**שחרורי טלאי**.

<hr class="hr-text" data-content="דיווח">

## דיווח על פגיעות

אנא **אל** תפתחו issue ציבורי ב-GitHub לדיווח אבטחה. במקום זאת,
השתמשו בערוץ הפרטי בכתובת:

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

דיווחים מאושרים תוך **72 שעות** ותיקון נשלח תוך **14 יום**
לבעיות בינוניות, **48 שעות** לקריטיות.

[חזרה לדף הבית &larr;](/he/) · [קראו את יומן השינויים &larr;](/he/yoman-shinuyim/)
