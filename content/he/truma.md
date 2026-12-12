---
title: "תרומה"
description: "כיצד לדווח על בעיות, להציע שינויים ולהגיש Pull Requests ל-Skeletonic Stylus."
layout: page
permalink: https://skeletonic.com/he/truma/
date: 2026-04-08
author: Sebastien Rousseau
language: he
theme_color: "hsl(210, 100%, 42%)"
keywords: "תרומה, קוד פתוח, pull request, issue, מוסכמות"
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

Skeletonic Stylus הוא פרויקט קוד פתוח; תרומות בכל גודל מתקבלות
בברכה — מתיקוני שגיאות כתיב ועד רכיבים חדשים.

<hr class="hr-text" data-content="התחלה מהירה">

## התחלה מהירה

```bash
# 1. פצלו ושכפלו
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. התקנה (pnpm via corepack)
corepack enable
pnpm install

# 3. בנייה
pnpm run build           # צינור מלא (stylus → prettier → stylelint → autoprefixer → csso)

# 4. בדיקת איכות ובדיקות
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="מוסכמות">

## מוסכמות

- **שמות ענפים:** `feat/short-thing`, `fix/short-thing`, `docs/short-thing`.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org).
  כל ה-commits חתומים.
- **Stylus:** הזחה של 4 רווחים, ללא נקודה-פסיק, העדפת `$variables`
  על מספרי קסם, כל מחלקה ציבורית חיה בשכבת קסקייד.
- **נגישות:** כל רכיב חדש חייב להוכיח עמידה ב-WCAG 2.2 AA; הריצו
  `node scripts/a11y-test.mjs` מול דף התצוגה לפני פתיחת PR.
- **תקציב גודל:** גיליון הסגנונות הליבתי חייב להישאר מתחת ל-**8 KB
  בדחיסת gzip**. אם השינוי שלכם דוחף מעבר, נמקו זאת ב-PR.

<hr class="hr-text" data-content="Pull Requests">

## Pull Requests

1. פתחו issue קודם לכל דבר שאינו טריוויאלי — חוסך עבודה מחדש.
2. שמרו על PR ממוקד: שינוי לוגי אחד לכל PR.
3. עדכנו את `CHANGELOG.md` תחת "Unreleased".
4. ודאו ש-CI ירוק לפני בקשת סקירה.
5. Squash-merge הוא ברירת המחדל; הודעות commit ינוקו במיזוג.

<hr class="hr-text" data-content="קוד התנהגות">

## קוד התנהגות

בהשתתפותכם, אתם מסכימים לפעול בהתאם
ל-[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
היו אדיבים, סבלניים, והניחו כוונה טובה.

[פתחו issue ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[פתחו PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
