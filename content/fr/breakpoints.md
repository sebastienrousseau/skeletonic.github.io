---
language: "fr"
title: "Points d'arrêt réactifs – typographie et mise en page fluides"
description: "Skeletonic doesn't ship the usual xs/sm/md/lg ladder. The container width adapts continuously through 38 min-width media queries from 220 px to 7680 px."
layout: page
permalink: https://skeletonic.com/fr/breakpoints/
canonical_guide: https://skeletonic.com/breakpoints/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css breakpoints, responsive design, mobile first, container queries, em breakpoints"
name: "Skeletonic"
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
software_name: "Skeletonic"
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

> **La documentation détaillée de cette section est actuellement fournie en anglais ci-dessous. Nous travaillons à sa traduction complète.** <!-- i18n-summary -->

Most CSS frameworks expose a 4–5 step breakpoint ladder
(`xs`, `sm`, `md`, `lg`, `xl`). Skeletonic does not.

Instead, the `.container` width adapts through **38 `min-width` media
queries** from `13.75em` (220 px) to `480em` (7680 px). The container
gradually settles into a comfortable measure at every viewport size,
so layouts work on phones, tablets, laptops, ultrawide monitors, and
projection walls without you defining a single breakpoint yourself.

<hr class="hr-text" data-content="Why">

## Why so many?

Two reasons:

1. **There is no single "right" breakpoint** for every project. Modern
   container queries finally fix this at the component level, but the
   page-level container still needs to choose a measure. Picking 38
   small steps makes the wrong choice less wrong than picking 4 big
   ones.
2. **`em`-based queries adapt to user preference.** Each query is
   `em`-relative – a user who has set their root font-size to 24 px
   gets larger thresholds automatically, so the layout reflows when
   *their* text needs more room, not when your designer thought it
   would.

<hr class="hr-text" data-content="Use">

## You don't have to think about them

The 38 steps are a default the `.container` uses internally. If you
write your own component CSS, prefer **container queries** for
component-level responsiveness – they're now Baseline (Chrome 105+,
Safari 16+, Firefox 110+):

```css
.card {
  container-type: inline-size;
}

@container (min-width: 30em) {
  .card { padding: 2rem; }
}
```

For page-level responsiveness, the standard breakpoints most teams
reach for are `48em` (≈ 768 px, tablet portrait), `64em` (≈ 1024 px,
laptop), and `80em` (≈ 1280 px, desktop). Skeletonic's 38-step ladder
absorbs all of these, plus the cracks between them.

<hr class="hr-text" data-content="Range">

## The full range

The lowest threshold is `13.75em` (220 px – feature phones, smartwatch
detail views). The highest is `480em` (7680 px – 8K projection or
billboard displays). Between them, every sensible web viewport size
has at least one matching step.

If you need to inspect the exact ladder, it's generated from a single
`for` loop in
[`src/stylus/layout/media-queries.styl`](https://github.com/sebastienrousseau/skeletonic-stylus/blob/main/src/stylus/layout/media-queries.styl).

[Container queries primer (MDN) ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) ·
[Cascade layers →](/cascade-layers/) ·
[Browse components →](/components/)
