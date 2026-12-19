---
title: "CSS Colour Palettes and Brand Tokens | Skeletonic"
description: "Explore the Material, Tachyons and web-safe colour palettes in Skeletonic. Find colour tokens and examples for choosing colours with readable contrast."
layout: page
permalink: https://skeletonic.com/palettes/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css palette, material, tachyons, websafe, design tokens"
language: en-GB
schema_type: "TechArticle"
translation_key: "/palettes/"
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
software_version: "0.0.16"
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
headline: "CSS colour palettes and brand tokens"
---

<style>
  .swatch-grey-100 { background-color: var(--cl-grey-100); }
  .swatch-grey-200 { background-color: var(--cl-grey-200); }
  .swatch-grey-300 { background-color: var(--cl-grey-300); }
  .swatch-grey-400 { background-color: var(--cl-grey-400); }
  .swatch-grey-500 { background-color: var(--cl-grey-500); color: #fff; }
  .swatch-grey-600 { background-color: var(--cl-grey-600); color: #fff; }
  .swatch-grey-700 { background-color: var(--cl-grey-700); color: #fff; }
  .swatch-grey-900 { background-color: var(--cl-grey-900); color: #fff; }
  .swatch-primary { background-color: hsl(210, 100%, 42%); color: #fff; }
  .swatch-secondary { background-color: hsl(195, 100%, 33%); color: #fff; }
  .swatch-tertiary { background-color: #757c8a; color: #09090b; }
  .prose pre.oklch-output { margin-block-start: 1rem; }
</style>

Pick the colour palette that suits your project. Material, Tachyons and
web-safe colours are available as separate stylesheets, ready to load
alongside the core.

| Palette | File | Size (min) |
|---|---|---|
| Material | `css/palettes/material/skeletonic-material.min.css` | ≈17.4 KB |
| Tachyons | `css/palettes/tachyons/skeletonic-tachyons.min.css` | 7.3 KB |
| Web-safe | `css/palettes/websafe/skeletonic-websafe.min.css` | ≈3.5 KB |

This page is loading the **Tachyons** palette so the colour utility
classes below render correctly.

<hr class="hr-text" data-content="OKLCH Customiser">

## Interactive OKLCH Theme Customiser

Tune your brand lightness, chroma, and hue sliders below to generate WCAG AAA conformant OKLCH colour definitions live.

<div class="oklch-builder" id="oklchBuilder">
  <div class="oklch-control">
    <label for="oklchL">Lightness (L):</label>
    <input type="range" id="oklchL" min="0.2" max="0.9" step="0.01" value="0.45">
  </div>
  <div class="oklch-control">
    <label for="oklchC">Chroma (C):</label>
    <input type="range" id="oklchC" min="0.01" max="0.35" step="0.01" value="0.20">
  </div>
  <div class="oklch-control">
    <label for="oklchH">Hue (H):</label>
    <input type="range" id="oklchH" min="0" max="360" step="1" value="250">
  </div>
  <div class="oklch-preview" id="oklchPreview">oklch(0.45 0.20 250)</div>
  <pre class="oklch-output"><code id="oklchCode" class="language-css">:root {
  --cl-primary: oklch(0.45 0.20 250);
}</code></pre>
</div>

<hr class="hr-text" data-content="Greys">

## Skeletonic core greys

The core stylesheet ships an accessible 11-step grey scale exposed as
`--cl-grey-100` … `--cl-grey-1000`.

<div class="row">
  <div class="flex-3 padding-3 text-center swatch-grey-100">
    100
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-300">
    300
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-500">
    500
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-700">
    700
  </div>
</div>

<div class="row">
  <div class="flex-3 padding-3 text-center swatch-grey-200">
    200
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-400">
    400
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-600">
    600
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-900">
    900
  </div>
</div>

<hr class="hr-text" data-content="Brand">

## Brand colours (v2.0.0 – AA contrast)

In v2.0.0 the primary and secondary tokens were darkened to meet
**WCAG 4.5:1** contrast against white text out of the box.

<div class="row margin-top-3">
  <div class="flex-4 padding-3 text-center swatch-primary">
    <strong>--cl-primary</strong><br>hsl(210 100% 42%)
  </div>
  <div class="flex-4 padding-3 text-center swatch-secondary">
    <strong>--cl-secondary</strong><br>hsl(195 100% 33%)
  </div>
  <div class="flex-4 padding-3 text-center swatch-tertiary">
    <strong>--cl-tertiary</strong><br>#757c8a
  </div>
</div>

> **Note.** `--cl-tertiary` (#757c8a) achieves a 4.71:1 contrast ratio
> against white – AA-conformant for **large text** (≥ 18 px bold /
> ≥ 24 px regular) but not for body text. Pair it with darker
> backgrounds or use it only for non-essential decorative elements.

<hr class="hr-text" data-content="Tachyons">

## Tachyons palette utility classes

When you load `skeletonic-tachyons.min.css` you get a full set of
single-purpose colour classes – same shipped artefact, opt-in module.

```html
<span class="bg-blue white pa2">.bg-blue .white</span>
<span class="bg-light-green dark-green pa2">.bg-light-green .dark-green</span>
<span class="bg-washed-yellow dark-gray pa2">.bg-washed-yellow .dark-gray</span>
```

The full Tachyons palette spec is documented at
[tachyons.io/docs/themes/skins](https://tachyons.io/docs/themes/skins/);
the version shipped here is the one Skeletonic compiles.

[Back to components →](/components/)
