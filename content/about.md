---
title: "About Skeletonic CSS, the Open-Source Framework"
description: "Meet Skeletonic, an open-source CSS framework built with Stylus. Learn how its modular styles support responsive layouts and accessible controls."
layout: page
permalink: https://skeletonic.com/about/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic, about, stylus, css framework, philosophy"
language: en-GB
name: "Skeletonic Stylus"
logo: "/images/logo.svg"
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
headline: "About Skeletonic CSS"
---

<dl class="stat-strip" aria-label="Project facts">
  <div><dt>Version</dt><dd>2.0.0</dd></div>
  <div><dt>Gzip</dt><dd>7.7 KB</dd></div>
  <div><dt>Brotli</dt><dd>6.7 KB</dd></div>
  <div><dt>License</dt><dd>MIT or Apache-2.0</dd></div>
  <div><dt>Standard</dt><dd>WCAG 2.2 AA</dd></div>
</dl>

## The short version

**Skeletonic Stylus** is an open-source [Stylus](https://stylus-lang.com)
CSS library for accessible, fast, modular UI styling.

Born in 2018 as a personal experiment in **shipping less CSS** without
giving up the ergonomics of a real component library. Eight years later,
the goal is unchanged.

## What it gives you

<div class="feature-grid">
  <article class="feature-card">
    <img class="feature-icon" src="/images/icons/thunder.min.svg" alt="Lightning bolt" width="64" height="64" loading="lazy" decoding="async">
    <h3>Lightning fast</h3>
    <p>Design and customise responsive interfaces in minutes. Native CSS variables, predefined classes, a 12-column grid covering every semantic HTML element.</p>
  </article>

  <article class="feature-card">
    <img class="feature-icon" src="/images/icons/lightweight.min.svg" alt="Feather" width="64" height="64" loading="lazy" decoding="async">
    <h3>Lightweight</h3>
    <p>7.7&nbsp;KB gzip, 6.7&nbsp;KB brotli — measured against the actual minified CDN bundle, not a marketing approximation. <a href="/benchmarks/">See the numbers</a>.</p>
  </article>

  <article class="feature-card">
    <img class="feature-icon" src="/images/icons/responsive.min.svg" alt="Responsive devices" width="64" height="64" loading="lazy" decoding="async">
    <h3>Responsive design</h3>
    <p>Crafted for desktop and mobile. Layouts adapt to any device. Touch-optimised, semantic HTML throughout.</p>
  </article>

  <article class="feature-card">
    <img class="feature-icon" src="/images/icons/accessibility.min.svg" alt="Accessibility person" width="64" height="64" loading="lazy" decoding="async">
    <h3>Accessibility</h3>
    <p>WCAG&nbsp;2.2 baked in: focus-visible rings, AA contrast, skip-link helpers, keyboard-friendly components, reduced-motion support — no extra stylesheet, no <code>aria-*</code> boilerplate.</p>
  </article>

  <article class="feature-card">
    <img class="feature-icon" src="/images/icons/components.min.svg" alt="Component blocks" width="64" height="64" loading="lazy" decoding="async">
    <h3>Component library</h3>
    <p>Modular CSS components and Stylus mixins. Buttons, forms, cards, alerts, badges, palettes and animations — clean, modular, ready to drop in.</p>
  </article>

  <article class="feature-card">
    <img class="feature-icon" src="/images/icons/github.min.svg" alt="GitHub mark" width="64" height="64" loading="lazy" decoding="async">
    <h3>Free &amp; open source</h3>
    <p>Designed, built and maintained by Sebastien Rousseau. Dual-licensed under <strong>MIT</strong> or <strong>Apache&nbsp;2.0</strong>. No fees, no licensing costs, even for commercial use.</p>
  </article>
</div>

## How it compares

One self-hosted stylesheet covers typography, buttons, forms, cards,
tables, palettes, animations and utility classes. No JavaScript. No
build step required.

The matrix below is measured, not marketed: gzip and brotli numbers are
from the [framework benchmark](/benchmarks/) (`gzip -9` / `brotli -q 11`
on the canonical jsDelivr bundle as of 2026-04-30). Where rows are
honest losses for Skeletonic, they're called out plainly.

| Capability | Skeletonic Stylus 2.0.0 | Pico CSS 2.1 | Bulma 1.0 | Bootstrap 5.3 | Tailwind v4 |
|---|---|---|---|---|---|
| **Gzip** (canonical CDN bundle) | **7.7&nbsp;KB** | 11.6&nbsp;KB | 64.9&nbsp;KB | 30.9&nbsp;KB | varies (purged build only) |
| **Brotli** | **6.7&nbsp;KB** | 10.1&nbsp;KB | 36.3&nbsp;KB | 23.0&nbsp;KB | varies |
| **No build step required** | ✅ Yes | ✅ Yes | ❌ Sass | ✅ Yes | ❌ Oxide / PostCSS |
| **Class-based authoring** | ✅ Yes | ❌ Classless only | ✅ Yes | ✅ Yes | ✅ Utility-first |
| **JavaScript-free components** | ✅ Yes | ✅ Yes | ✅ Yes | ❌ Popper&nbsp;+&nbsp;BS&nbsp;JS | ✅ CSS-only |
| **Cascade layers** (`@layer`) | ✅ Yes | ❌ No | ❌ No | ❌ No | ✅ v4 |
| **CSS logical properties** (RTL) | ✅ Yes (95 declarations) | ⚠️ Partial | ⚠️ Partial | ⚠️ Partial | ✅ Yes |
| **Auto dark mode** (`prefers-color-scheme`) | ✅ Yes | ✅ Yes | ⚠️ Opt-in | ⚠️ Opt-in | ⚠️ Class-based |
| **`prefers-reduced-motion` honoured** | ✅ Animations gated | ⚠️ Partial | ⚠️ Manual | ⚠️ Partial | ⚠️ Manual |
| **`forced-colors` (Windows HCM)** fallbacks | ✅ Yes | ⚠️ Partial | ❌ No | ❌ No | ⚠️ Manual |
| **CycloneDX SBOM** in release | ✅ `dist/sbom.json` | ❌ No | ❌ No | ❌ No | ❌ No |
| **WCAG 2.2 axe-core CI gate** | ✅ Zero violations | ⚠️ Manual | ⚠️ Manual | ⚠️ Manual | ⚠️ Manual |
| **OKLCH colour system** | ✅ All tokens | ❌ HSL/sRGB | ❌ HSL/Sass | ❌ HSL | ⚠️ Partial |
| **Native CSS Grid utilities** | ✅ `.grid`, `.grid-cols-N`, `.col-span-N` | ❌ Classless | ⚠️ Sass-only | ✅ Yes | ⚠️ via plugins |
| **Container queries** (`@container`) | ✅ `.card` | ❌ No | ❌ No | ❌ No | ⚠️ Plugin |
| **View Transitions / scroll-driven animation** | ✅ Native utilities | ❌ No | ❌ No | ❌ No | ❌ No |
| **License** | **MIT&nbsp;OR&nbsp;Apache‑2.0** | MIT | MIT | MIT | MIT |

**Where Skeletonic loses, honestly.** Pico CSS is smaller in gzip terms
if you're building a content-only site that fits the classless model —
but you give up the grid system, the utility classes, and the option to
mix in your own component styles without specificity wars. Tailwind v4
purged is smaller than Skeletonic in absolute terms, but only after
adding the Oxide build pipeline to your project; the no-build Tailwind
Play CDN (`cdn.tailwindcss.com`) ships **123 KB gzipped** of JS at
runtime, ~15× Skeletonic. Pick the trade-off that matches the project.

## Principles

1. **Accessibility is the floor, not the ceiling.** WCAG 2.2 conformance
   is baked into every component, never bolted on as a "theme".
2. **Bytes matter, but not in isolation.** A single shipped stylesheet
   shouldn't blow your page-weight budget — but every "smaller"
   competitor ships either a build pipeline (Tailwind, Bulma) or
   the wrong shape (Pico is classless, Open Props is tokens-only).
   8&nbsp;KB gzip / 7&nbsp;KB brotli ceilings enforced in CI.
3. **Cascade layers beat specificity wars.** Override anything with
   confidence — no `!important`, no DOM-order tricks.
4. **Stylus is still good.** Terse, expressive, and lets the library
   stay in ~3,000 readable lines.
5. **Boring is a feature.** No JS dependencies. No build-time magic.
   No breaking renames. CSS classes that do exactly what they say.
6. **Themeable in seconds.** Native CSS custom properties for colours,
   spacing, type and radii.
7. **Supply-chain hardened.** Signed npm provenance. Pinned Dependabot
   updates. CVE-2023-44270 patched via overrides.

## Versioning &amp; semver

Skeletonic Stylus follows [Semantic Versioning 2.0](https://semver.org).

| Bump | When | Example |
|---|---|---|
| **Major** | Removing or renaming a public class, mixin, or token | 1.x → 2.0 |
| **Minor** | Adding a new component, mixin, or token | 1.1 → 1.2 |
| **Patch** | Bug fixes, a11y polish, performance, security | 1.1.6 → 2.0.0 |

All public class names, all CSS custom properties, and all exported
Stylus mixins are part of the public API. A breaking change earns a
major bump and a migration guide.

## Stewardship

Skeletonic Stylus is designed, built, and maintained by
[Sebastien Rousseau](https://sebastienrousseau.com). Dual-licensed
under [MIT](https://opensource.org/licenses/MIT) and
[Apache 2.0](https://opensource.org/licenses/Apache-2.0).

Issues, ideas, and contributions welcome —
[see the contribution guide](/contribute/).
