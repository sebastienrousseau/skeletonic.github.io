---
title: "Responsive CSS Breakpoints | Skeletonic"
description: "See how the Skeletonic CSS container adapts across viewport sizes, and learn which breakpoints to use when your content needs a different layout."
layout: page
permalink: https://skeletonic.com/breakpoints/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css breakpoints, responsive design, mobile first, container queries, em breakpoints"
language: en-GB
schema_type: "TechArticle"
translation_key: "/breakpoints/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "An open-source CSS framework that starts under 1 kB gzipped, with responsive layouts, fluid type and optional UI components."
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2021-2026"
licence_note: "All rights reserved."
software_name: "Skeletonic"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://github.com/sebastienrousseau/skeletonic-stylus"
software_version: "0.0.17"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Get started"
nav_1_url: "/getting-started/"
nav_2_label: "Components"
nav_2_url: "/components/"
nav_3_label: "Examples"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "About"
foot_a_1_label: "About us"
foot_a_1_url: "/about/"
foot_a_2_label: "Made with SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Legal"
foot_b_1_label: "Accessibility"
foot_b_1_url: "/accessibility/"
foot_b_2_label: "Terms of use"
foot_b_2_url: "/terms/"
foot_b_3_label: "Privacy Policy"
foot_b_3_url: "/privacy/"
foot_c_title: "Support"
foot_c_1_label: "Contact Us"
foot_c_1_url: "/contact/"
foot_d_title: "Follow Us"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "Responsive CSS Breakpoints"
---

Start with a `.container` for a readable page width. Skeletonic adjusts
the container as the viewport grows, from phones to large screens.
Use the reference below when a layout needs a breakpoint of its own.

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
