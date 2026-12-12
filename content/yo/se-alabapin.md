---
title: "Ṣe Alabapin"
description: "Bawo ni o ṣe le fi awọn ọran silẹ, dabaa awọn iyipada, ati fi awọn ibeere fa silẹ si Skeletonic Stylus."
language: yo
layout: page
permalink: https://skeletonic.com/yo/se-alabapin/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "ṣe alabapin, orisun-ṣiṣi, ibeere fa, ọran, awọn apejọ"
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

Skeletonic Stylus jẹ iṣẹ-akanṣe orisun-ṣiṣi; awọn ilowosi gbogbo iwọn
ni a kaabo — lati atunṣe aṣiṣe kikọ si awọn paati tuntun.

<hr class="hr-text" data-content="Ibẹrẹ kiakia">

## Ibẹrẹ kiakia

```bash
# 1. Ṣe Fork ati ṣe daakọ
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Fi sori ẹrọ (pnpm nipasẹ corepack)
corepack enable
pnpm install

# 3. Kọ
pnpm run build           # opo pipe (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint ati idanwo
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Awọn apejọ">

## Awọn apejọ

- **Awọn orukọ ẹka:** `feat/nkan-kukuru`, `fix/nkan-kukuru`, `docs/nkan-kukuru`.
- **Awọn adehun:** [Conventional Commits](https://www.conventionalcommits.org).
  Gbogbo awọn adehun ni a fọwọsi.
- **Stylus:** aye-4 indent, ko si semicolons, fẹ `$variables` ju awọn
  nọmba idan lọ, gbogbo kilasi gbogbo eniyan ngbe ninu ipele cascade.
- **Irayẹ-si:** eyikeyi paati tuntun gbọdọ jẹrisi ibamu WCAG 2.2 AA;
  ṣiṣẹ `node scripts/a11y-test.mjs` si ifihan ṣaaju ṣiṣi PR.
- **Isuna iwọn:** iwe-aṣa ipilẹ gbọdọ wa labẹ **8 KB gzipped**.
  Ti iyipada rẹ ba ti o lọ, ṣe alaye ninu PR.

<hr class="hr-text" data-content="Awọn ibeere fa">

## Awọn ibeere fa

1. Ṣii ọran kan ni akọkọ fun ohunkohun ti kii ṣe kekere — o fi agbara
   pamọ fun atunṣe.
2. Jẹ ki awọn PR dojukọ: iyipada ọgbọn kan fun PR kan.
3. Ṣe imudojuiwọn `CHANGELOG.md` labẹ "Ti a ko ti tu silẹ".
4. Ri daju pe CI jẹ alawọ ewe ṣaaju beere fun atunyẹwo.
5. Squash-merge ni aiyipada; awọn ifiranṣẹ adehun ni a yoo ṣe mimọ ni
   ọna asopọ.

<hr class="hr-text" data-content="Koodu iwa">

## Koodu iwa

Nipa kopa, o gba lati tẹle
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Jẹ onirẹlẹ, jẹ onisuuru, ro ero rere.

[Ṣii ọran ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Ṣii PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
