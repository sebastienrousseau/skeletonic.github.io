---
title: "CSS Design Tokens and Custom Properties | Skeletonic"
description: "Customise Skeletonic CSS colours, typography, spacing and focus styles with CSS custom properties, and see how to scope changes to one section."
layout: page
permalink: https://skeletonic.com/tokens/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css custom properties, design tokens, theme, dark mode, css variables, retheme"
language: en-GB
schema_type: "TechArticle"
translation_key: "/tokens/"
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
headline: "CSS Design Tokens and Custom Properties"
---

Change your theme with CSS. Skeletonic exposes its design tokens as custom
properties. Set them on `:root` for the whole page or on a single section
to style that part of your site.

```css
.my-section {
  --cl-primary: oklch(0.55 0.20 280);   /* purple */
  --gr-h1: 3.6rem;
}
```

Every component that resolves these tokens through the cascade picks
up the override automatically.

> **OKLCH since v2.0.** Every brand, status, and grey token is
> defined in [oklch()](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch) –
> perceptually uniform contrast, native wide-gamut (P3) support, and
> a single colour space that behaves the same way under
> `prefers-color-scheme: dark`.

<hr class="hr-text" data-content="Brand">

## Brand and status colours

Click any swatch to copy the token name. Hover to preview the live
value resolved against the current palette + colour-scheme.

<style>
  .token-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(11rem, 1fr));
    gap: .75rem;
    margin: 1rem 0 1.5rem;
    padding: 0;
    list-style: none;
  }
  .prose .token-grid > li { margin: 0; }
  .token-grid .token-card {
    display: grid;
    grid-template-columns: 1fr;
    justify-content: stretch;
    align-content: start;
    align-items: start;
    gap: .375rem;
    inline-size: 100%;
    min-block-size: 0;
    padding: .875rem;
    border: 1px solid var(--line-soft);
    border-radius: .625rem;
    background: var(--surface);
    color: var(--ink);
    font: inherit;
    line-height: 1.3;
    text-align: start;
    cursor: pointer;
  }
  .token-grid .token-card:hover { border-color: color-mix(in oklch, var(--swatch) 65%, var(--line-soft)); }
  .token-swatch {
    block-size: 3rem;
    border: 1px solid color-mix(in oklch, var(--swatch) 40%, transparent);
    border-radius: .375rem;
    background: var(--swatch);
  }
  .token-name { font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; font-size: .8125rem; font-weight: 600; overflow-wrap: anywhere; }
  .token-use { color: var(--ink-muted); font-size: .75rem; line-height: 1.4; }
  .token-card[data-token="--cl-primary"] { --swatch: var(--cl-primary); }
  .token-card[data-token="--cl-secondary"] { --swatch: var(--cl-secondary); }
  .token-card[data-token="--cl-success"] { --swatch: var(--cl-success); }
  .token-card[data-token="--cl-info"] { --swatch: var(--cl-info); }
  .token-card[data-token="--cl-warning"] { --swatch: var(--cl-warning); }
  .token-card[data-token="--cl-danger"] { --swatch: var(--cl-danger); }
  .token-card[data-token="--cl-grey-300"] { --swatch: var(--cl-grey-300); }
  .token-card[data-token="--cl-grey-700"] { --swatch: var(--cl-grey-700); }
</style>
<ul class="token-grid" data-token-grid>
  <li><button type="button" class="token-card" data-token="--cl-primary" aria-label="Copy --cl-primary"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-primary</span><span class="token-use">Primary buttons, badges, links</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-secondary" aria-label="Copy --cl-secondary"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-secondary</span><span class="token-use">Secondary buttons, code accent</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-success" aria-label="Copy --cl-success"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-success</span><span class="token-use">Success alert, <code>code.success</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-info" aria-label="Copy --cl-info"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-info</span><span class="token-use">Info alert, <code>.alert-info</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-warning" aria-label="Copy --cl-warning"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-warning</span><span class="token-use">Warning alert, <code>code.warning</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-danger" aria-label="Copy --cl-danger"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-danger</span><span class="token-use">Error alert, <code>.input-error</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-grey-300" aria-label="Copy --cl-grey-300"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-grey-300</span><span class="token-use">Borders, dividers</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-grey-700" aria-label="Copy --cl-grey-700"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-grey-700</span><span class="token-use">Body text on light surface</span></button></li>
</ul>

Each colour has a paired background token (`--bg-primary`,
`--bg-secondary`, …) for tinted surfaces.

## Surface and text

| Token | Light default | Dark default |
|---|---|---|
| `--background-color` | `#ffffff` | `#0d0d10` |
| `--foreground-color` | `#000000` | `#f5f5f7` |
| `--focus-ring-color` | `var(--link-color, #007aff)` | `var(--link-color, #4ea1ff)` |

Dark values are applied automatically inside
`@media (prefers-color-scheme: dark)`. `color-scheme: light dark` is
declared on `:root` so native form controls and scrollbars also flip.

## Greyscale (10 stops)

`--cl-grey-100` … `--cl-grey-1000` – single-hue ladder used for borders,
shadows, neutral backgrounds.

## Link colours

| Token | Default | When |
|---|---|---|
| `--link-color` | brand blue | Default link colour |
| `--link-color-active` | red | `:active` state |
| `--link-color-focus` | red | `:focus-visible` ring base |
| `--link-color-hover` | red | `:hover` state |
| `--link-color-visited` | purple | `:visited` |

<hr class="hr-text" data-content="Typography">

## Type scale

| Token | Default | Notes |
|---|---|---|
| `--gr-fsb` | `1.62rem` | Body large |
| `--gr-fsl` | `2.01rem` | Body extra-large |
| `--gr-fsm` | `1.62rem` | Body medium |
| `--gr-fss` | `1.23rem` | Body small |

## Heading scale (consumed by `<h1>`–`<h6>`)

These are the tokens that actually drive heading sizes in v2.0.0 – set
them on any ancestor to retheme typography.

| Token | Default |
|---|---|
| `--gr-h1` | `4.2rem` |
| `--gr-h2` | `3.3rem` |
| `--gr-h3` | `2.6rem` |
| `--gr-h4` | `2.0rem` |
| `--gr-h5` | `1.6rem` |
| `--gr-h6` | `1.3rem` |

The default scale uses a 1.27 (minor third) ratio – chosen for visual
rhythm at every size, not for Φⁿ purity.

## Line heights

Body and heading line-height tokens, paired with the size tokens above:

`--gr-lh`, `--gr-lhl`, `--gr-lhm`, `--gr-lhs`,
`--gr-lh-h1`, `--gr-lh-h2`, `--gr-lh-h3`, `--gr-lh-h4`, `--gr-lh-h5`, `--gr-lh-h6`.

<hr class="hr-text" data-content="Constants">

## Golden-ratio constants

Used by the spacing scale, radius utilities, and wherever a "natural"
proportion is needed.

| Token | Value | Purpose |
|---|---|---|
| `--gr` | `1.62` | Φ (the golden ratio) |
| `--gr-large` | `0.62` | 1/Φ |
| `--gr-medium` | `0.50` | midpoint of `gr-small` and `gr-large` |
| `--gr-small` | `0.38` | 1 − 1/Φ |

[Read about the components →](/components/) ·
[See the utility classes →](/utilities/) ·
[Spacing ladder →](/spacing/)
