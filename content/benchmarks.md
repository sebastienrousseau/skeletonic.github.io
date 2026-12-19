---
title: "CSS Bundle Size Benchmarks | Skeletonic"
description: "Compare minified, gzip and Brotli bundle sizes in the dated CSS framework benchmarks and reproduce the measurements from the CDN files."
layout: page
permalink: https://skeletonic.com/benchmarks/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css framework size, brotli benchmark, tailwind v4 size, pico css size, bulma size, bootstrap size, skeletonic stylus size"
language: en-GB
schema_type: "TechArticle"
translation_key: "/benchmarks/"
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
headline: "CSS Bundle Size Benchmarks"
---

<style>
  .calc-row { display: flex; flex-wrap: wrap; align-items: center; gap: 1.5rem; }
  .calc-field { flex: 1; min-inline-size: 200px; }
  .calc-label { display: block; margin-block-end: .5rem; font-weight: 600; }
  .calc-input { inline-size: 100%; padding: .5rem; border: 1px solid var(--line-soft); border-radius: .375rem; background: var(--surface); color: var(--ink); }
</style>

Bundle size depends on what you load. This benchmark records the minified,
gzip and Brotli sizes of the selected CDN bundles on April 30, 2026.
The commands below let you repeat the measurements for the versions you
plan to ship. For the current Skeletonic core and UI sizes, see the
[installation guide](/getting-started/).

<hr class="hr-text" data-content="Calculator">

## Measure Skeletonic Starter

[Download the exact Starter stylesheet](/css/skeletonic-starter.min.css).
Run this command from the folder where you saved it. It counts the bytes
after gzip compression at level 9 and omits the file name and timestamp
from the gzip header.

```sh
gzip -n -9 -c skeletonic-starter.min.css | wc -c
```

The result measures the Starter stylesheet. The table below records the
older benchmark bundles and uses their original versions.

## Live Bandwidth &amp; Savings Calculator

Select a competitor framework and estimate the bandwidth savings Skeletonic delivers to your users across your site.

<div class="calc-card" id="frameworkCalc">
  <div class="calc-row">
    <div class="calc-field">
      <label for="calcFramework" class="calc-label">Compare Against:</label>
      <select id="calcFramework" class="calc-input">
        <option value="bootstrap" selected>Bootstrap 5.3 (30.9 KB gzip)</option>
        <option value="tailwind">Tailwind Play CDN (123.1 KB gzip)</option>
        <option value="bulma">Bulma 1.0 (64.9 KB gzip)</option>
        <option value="pico">Pico CSS 2.1 (11.6 KB gzip)</option>
      </select>
    </div>
    <div class="calc-field">
      <label for="calcPages" class="calc-label">Monthly Pageviews (Thousands):</label>
      <input type="number" id="calcPages" value="50" min="1" max="100000" class="calc-input">
    </div>
  </div>
  <div class="calc-grid">
    <div class="calc-stat">
      <div class="calc-stat-val" id="calcSavedBytes">1.1 GB</div>
      <div class="calc-stat-lbl">Monthly Bandwidth Saved</div>
    </div>
    <div class="calc-stat">
      <div class="calc-stat-val" id="calcSavedPercent">75% lighter</div>
      <div class="calc-stat-lbl">Payload Reduction</div>
    </div>
  </div>
</div>

<hr class="hr-text" data-content="Results">

## Bundle sizes – bytes returned by `wc -c`

| Framework | Version | Raw | gzip −9 | brotli −q 11 |
|---|---|---:|---:|---:|
| **Skeletonic** | 2.0.0 | **40,567** | **7,981** | **6,916** |
| Pico CSS | 2.1.1 | 83,319 | 11,651 | 10,098 |
| Bootstrap | 5.3.8 | 232,111 | 30,887 | 22,970 |
| Bulma | 1.0.4 | 677,931 | 64,854 | 36,338 |
| Beer CSS | 4.0.21 | 90,191 | 16,985 | 14,748 |
| Tailwind Play CDN (JS) | latest | 407,279 | 123,126 | 104,668 |
| Open Props *(tokens only)* | 1.7.23 | 29,566 | 7,682 | 6,250 |
| Shoelace `themes/light.css` *(tokens only)* | 2.20.1 | 19,536 | 4,179 | 3,180 |

All numbers are bytes. **Brotli** is what production CDNs serve over
HTTPS in 2026 – that's the line that matters for real-world transfer.

<hr class="hr-text" data-content="What was measured">

## What was measured

| Key | URL |
|---|---|
| Skeletonic | `https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/core/skeletonic.min.css` |
| Pico CSS | `https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css` |
| Bootstrap | `https://cdn.jsdelivr.net/npm/bootstrap@5.3/dist/css/bootstrap.min.css` |
| Bulma | `https://cdn.jsdelivr.net/npm/bulma@1/css/bulma.min.css` |
| Beer CSS | `https://cdn.jsdelivr.net/npm/beercss@latest/dist/cdn/beer.min.css` |
| Tailwind Play CDN | `https://cdn.tailwindcss.com` |
| Open Props | `https://cdn.jsdelivr.net/npm/open-props@latest/open-props.min.css` |
| Shoelace | `https://cdn.jsdelivr.net/npm/@shoelace-style/shoelace@latest/dist/themes/light.css` |

<hr class="hr-text" data-content="Caveats">

## Reading the numbers honestly

- **Open Props** and **Shoelace `themes/light.css`** are token
  libraries, not component frameworks. They give you `--cl-*`-style
  design tokens; you still write every component yourself. Listing
  them as "smaller" is misleading without that context – they aren't
  solving the same problem as Skeletonic, Bootstrap, Bulma, or Pico.

- **Tailwind Play CDN** (`cdn.tailwindcss.com`) is a JavaScript shim
  that compiles utility classes at runtime. The 407 KB raw / 123 KB
  gzip / 105 KB brotli is the **JS** bundle, not CSS. A production
  Tailwind v4 build is purged and typically ships well under 10 KB
  gzip – but only if you've added the Oxide build pipeline that
  Skeletonic was designed to avoid. **If you want JS-free, no-toolchain
  CSS, the Tailwind Play CDN is the only Tailwind option, and it is
  the largest payload in this table by an order of magnitude.**

- **Bootstrap** numbers above are CSS only. The full
  `bootstrap.bundle.min.js` (Popper + Bootstrap JS, required for
  modals / dropdowns / tooltips) adds **≈ 81 KB gzip** on top.
  Skeletonic ships **zero** JS.

- **Bulma** ships everything by default. A modular Bulma build is
  much smaller, but again costs you a Sass pipeline.

- **Pico CSS** is the closest no-build-step competitor at the same
  weight class. Pico is *classless* – semantic HTML only, no grid
  system, no utility classes, limited customisation surface.
  Skeletonic is class-based; different ergonomic trade-off, similar
  weight.

- **Skeletonic 2.0.0** absorbs the v2.0.0 RTL refactor (95
  logical-property declarations, 19 `[dir="rtl"]` overrides). The
  pre-RTL bundle was ≈ 7.5 KB gzip – that's the historical number you
  may see in older docs.

<hr class="hr-text" data-content="Reproduce">

## Reproduce in 30 seconds

```bash
mkdir -p /tmp/skel-bench && cd /tmp/skel-bench

curl -sL "https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/core/skeletonic.min.css" -o skeletonic.css
curl -sL "https://cdn.jsdelivr.net/npm/bootstrap@5.3/dist/css/bootstrap.min.css"                                   -o bootstrap.css
curl -sL "https://cdn.jsdelivr.net/npm/bulma@1/css/bulma.min.css"                                                  -o bulma.css
curl -sL "https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css"                                           -o pico.css
curl -sL "https://cdn.jsdelivr.net/npm/open-props@latest/open-props.min.css"                                       -o open-props.css
curl -sL "https://cdn.jsdelivr.net/npm/beercss@latest/dist/cdn/beer.min.css"                                       -o beer.css
curl -sL "https://cdn.tailwindcss.com"                                                                              -o tailwind.css
curl -sL "https://cdn.jsdelivr.net/npm/@shoelace-style/shoelace@latest/dist/themes/light.css"                      -o shoelace.css

printf '%-14s %10s %10s %10s\n' FILE RAW GZIP BROTLI
for f in *.css; do
  printf '%-14s %10d %10d %10d\n' "$f" \
    "$(wc -c < "$f")" \
    "$(gzip -9c "$f" | wc -c)" \
    "$(brotli -q 11 -c "$f" | wc -c)"
done
```

If you don't have `brotli` on your system, install it: `brew install
brotli` on macOS, `apt-get install brotli` on Debian/Ubuntu. The
numbers in the table above are exactly what those commands return.

[Read more about positioning in 2026 →](/about/) ·
[How to install Skeletonic →](/getting-started/)
