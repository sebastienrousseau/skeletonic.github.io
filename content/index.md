---
title: "Skeletonic Stylus | Lightweight Responsive CSS Framework"
description: "Build responsive sites with Skeletonic Stylus. Explore modular CSS, flexible layouts, accessible controls, and live examples to start your project."
layout: index
permalink: https://skeletonic.com/
date: 2026-05-01
author: Sebastien Rousseau
theme_color: "oklch(0.55 0.2 250)"
# manifest.json reads these two keys; theme-color is the sRGB colour
# Chrome paints for oklch(0.55 0.2 250).
short_name: "Skeletonic"
theme-color: "#0071df"
keywords: "css, stylus, css framework, oklch, css grid, container queries, view transitions, css cascade layers, accessible css, wcag 2.2, rtl, no javascript, htmx"
language: en-GB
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
headline: "Skeletonic Stylus, a responsive CSS framework"
---

**Skeletonic Stylus 2.0** — modern CSS for the post-bundler web.
**7.7&nbsp;KB&nbsp;gzip · 6.7&nbsp;KB&nbsp;brotli**. OKLCH colours,
native `@layer`, CSS Grid, container queries, view transitions.
WCAG&nbsp;2.2 AA. RTL-ready. Zero JavaScript. One `<link>` and
you're done.

```bash
npx @sebastienrousseau/skeletonic-stylus init
```

## What's new in 2.0

Six 2026-baseline CSS features the library now ships natively.

| Feature | Where it lives |
|---|---|
| **OKLCH colour system** | every brand / status / grey token, dark-mode included |
| **Native `@layer`** | `skeletonic.{base,layout,elements,components}` — drop unlayered overrides anywhere and they win |
| **CSS Grid layout** | `.grid` + `.grid-cols-1..12` + `.col-span-1..12` |
| **Container queries** | `.card` reflows to its parent's width, not the viewport's |
| **View Transitions API** | `.view-transition-name-{root,header,main,footer,article,section}` |
| **Scroll-driven animation** | `.scroll-timeline`, `.animate-on-scroll` |

[Full v2.0.0 release notes →](/changelog/)

## The Anatomy of Skeletonic

Six paths into the library. Pick what you need.

<nav class="anatomy-grid" aria-label="Library areas">
  <a class="anatomy-card" href="/getting-started/">
    <img class="anatomy-icon" src="/images/icons/content.min.svg" alt="Get started" width="48" height="48" loading="lazy" decoding="async">
    <h3>Get started</h3>
    <p>Install once. Theme in seconds. From CDN to Stylus pipeline.</p>
  </a>
  <a class="anatomy-card" href="/components/">
    <img class="anatomy-icon" src="/images/icons/components.min.svg" alt="Components" width="48" height="48" loading="lazy" decoding="async">
    <h3>Components</h3>
    <p>Buttons, alerts, badges, cards, forms, headers — every snippet copy-paste ready.</p>
  </a>
  <a class="anatomy-card" href="/palettes/">
    <img class="anatomy-icon" src="/images/icons/colors.min.svg" alt="Palettes" width="48" height="48" loading="lazy" decoding="async">
    <h3>Palettes</h3>
    <p>Material, Tachyons and web-safe colour systems. Conformant out of the box.</p>
  </a>
  <a class="anatomy-card" href="/animations/">
    <img class="anatomy-icon" src="/images/icons/animations.min.svg" alt="Animations" width="48" height="48" loading="lazy" decoding="async">
    <h3>Animations</h3>
    <p>Bounce, fade, pulse, shake, vanish &amp; zoom — gated behind <code>prefers-reduced-motion</code>.</p>
  </a>
  <a class="anatomy-card" href="/accessibility/">
    <img class="anatomy-icon" src="/images/icons/accessibility.min.svg" alt="Accessibility" width="48" height="48" loading="lazy" decoding="async">
    <h3>Accessibility &amp; RTL</h3>
    <p>WCAG 2.2 AA. Focus rings. Skip links. Reduced motion. Dark mode. Logical-property RTL — no extra stylesheet.</p>
  </a>
  <a class="anatomy-card" href="/security/">
    <img class="anatomy-icon" src="/images/icons/github.min.svg" alt="Security" width="48" height="48" loading="lazy" decoding="async">
    <h3>Security</h3>
    <p>CycloneDX SBOM. npm provenance. Pinned dependencies. CVE-patched.</p>
  </a>
</nav>

## Numbers, not promises

CDN-served, no purging, measured with `gzip -9` and `brotli -q 11` on
**2026-04-30**. The full table is on [the benchmarks page](/benchmarks/).

| Framework | Version | Brotli | Gzip |
|---|---|---:|---:|
| **Skeletonic Stylus** | 2.0.0 | **6.7 KB** | **7.7 KB** |
| Pico CSS | 2.1.1 | 10.1 KB | 11.6 KB |
| Bootstrap | 5.3.8 | 23.0 KB | 30.9 KB |
| Bulma | 1.0.4 | 36.3 KB | 64.9 KB |
| Tailwind Play CDN (JS) | latest | 104.7 KB | 123.1 KB |

## Built for the post-bundler web

Skeletonic exists for the parts of the web where Tailwind v4's Oxide
pipeline is overkill: HTMX apps, Hotwire and Phoenix LiveView,
Astro MPA, every Hugo / Eleventy / **Shokunin** SSG, server-rendered
Laravel / Django / Rails templates, and AI-scaffolded HTML. One
`<link>`, no JavaScript, no compile step, real RTL, real WCAG 2.2 AA.
No surprises in production.

```html
<link rel="stylesheet"
      href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/core/skeletonic.min.css">
```

That's the whole install.

## Ready when you are

[Browse components ❯](/components/) &nbsp;·&nbsp;
[Framework benchmarks ❯](/benchmarks/) &nbsp;·&nbsp;
[Read the docs ❯](/getting-started/) &nbsp;·&nbsp;
[GitHub ❯](https://github.com/sebastienrousseau/skeletonic-stylus)
