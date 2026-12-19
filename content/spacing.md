---
title: "CSS Spacing Scale | Skeletonic"
description: "Use the Skeletonic CSS spacing scale to set consistent margins, padding and gaps, with examples for layouts, forms, components and utility classes."
layout: page
permalink: https://skeletonic.com/spacing/
date: 2026-05-02
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css spacing scale, golden ratio, padding utility, margin utility, layout system"
language: en-GB
schema_type: "TechArticle"
translation_key: "/spacing/"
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
headline: "CSS Spacing Scale"
---

Give layouts a consistent rhythm with one spacing scale. Skeletonic uses
the same steps for margins, padding and gaps, so small controls and large
sections can share the same set of values.

<hr class="hr-text" data-content="Scale">

## The five steps

| Class | Value | Token | Use it for |
|---|---:|---|---|
| `xs` | ~0.38&nbsp;rem | `var(--gr-small)rem` | Pill icons, badge inset, very tight clusters |
| `sm` | ~0.62&nbsp;rem | `var(--gr-large)rem` | Inline form gaps, button-group separators |
| `md` | 1.62&nbsp;rem | `var(--gr-fsb)rem` | Default body / card padding |
| `lg` | ~2.62&nbsp;rem | `calc(var(--gr-fsb) × Φ)` | Section breathing room |
| `xl` | ~4.24&nbsp;rem | `calc(var(--gr-fsb) × Φ²)` | Hero / landmark separation |

Values are emitted as **`rem` units** so they scale with the user's
root font-size – perfect for accessibility and for matching the type
scale exactly.

<hr class="hr-text" data-content="Visual">

## Visual ladder

<style>
  .spacing-row{
    display:flex;
    align-items:center;
    gap:1rem;
    margin:.25rem 0;
    font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
    font-size:.875rem;
  }
  .spacing-row code{
    flex: 0 0 7.5rem;
    text-align:right;
  }
  .spacing-bar{
    background: oklch(0.55 0.2 250);
    height: 1rem;
    border-radius: 2px;
  }
  .spacing-bar-1 { inline-size: 0.38rem; }
  .spacing-bar-2 { inline-size: 0.62rem; }
  .spacing-bar-3 { inline-size: 1.62rem; }
  .spacing-bar-4 { inline-size: 2.62rem; }
  .spacing-bar-5 { inline-size: 4.24rem; }
</style>

<div class="spacing-row"><code>.padding-xs</code><div class="spacing-bar spacing-bar-1"></div></div>
<div class="spacing-row"><code>.padding-sm</code><div class="spacing-bar spacing-bar-2"></div></div>
<div class="spacing-row"><code>.padding-md</code><div class="spacing-bar spacing-bar-3"></div></div>
<div class="spacing-row"><code>.padding-lg</code><div class="spacing-bar spacing-bar-4"></div></div>
<div class="spacing-row"><code>.padding-xl</code><div class="spacing-bar spacing-bar-5"></div></div>

<hr class="hr-text" data-content="Forms">

## Available class forms

For every step (`xs` / `sm` / `md` / `lg` / `xl`) the library emits:

```text
.padding-{size}            .margin-{size}
.padding-top-{size}        .margin-top-{size}
.padding-bottom-{size}     .margin-bottom-{size}

.padding-start-{size}      .margin-start-{size}     ← logical, RTL-aware
.padding-end-{size}        .margin-end-{size}       ← logical, RTL-aware
                           .margin-auto             ← centring helper
```

The logical (`-start` / `-end`) forms compile to `padding-inline-start`
/ `padding-inline-end` (or `margin-inline-*`) so they auto-flip in
`<html dir="rtl">`. Pair them with the t-shirt size to get
`padding-start-md`, `margin-end-lg`, etc.

> **v1.x → v2.0 migration.** The numeric scale (`.padding-0` through
> `.padding-11`, percentage-based) was replaced with this five-step
> rem-based scale. The new system is shorter, more predictable, and
> easier to reason about. See the [changelog](/changelog/) for the
> full migration list.

[Browse utility classes →](/utilities/) ·
[Design tokens →](/tokens/)
