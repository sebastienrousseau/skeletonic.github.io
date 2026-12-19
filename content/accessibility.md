---
title: "Skeletonic CSS Accessibility and WCAG 2.2 Features"
description: "Learn how Skeletonic handles keyboard focus, contrast, skip links, reduced motion and light and dark themes. Review what your site still needs to test."
layout: page
permalink: https://skeletonic.com/accessibility/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "wcag 2.2, accessibility, focus visible, skip link, prefers reduced motion, contrast"
language: en-GB
schema_type: "TechArticle"
translation_key: "/accessibility/"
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
headline: "Accessibility in Skeletonic CSS"
---

Start with semantic HTML. Skeletonic supplies visible focus styles,
reduced-motion support and CSS logical properties for right-to-left layouts.
Use the checks below to verify the colours, labels and keyboard behaviour
of the pages you build.

<hr class="hr-text" data-content="Out of the box">

## Accessibility features

| WCAG 2.2 SC | What the library provides | How to verify |
|---|---|---|
| **1.4.3 Contrast (Minimum) – AA** | `--cl-primary` and `--cl-secondary` darkened to ≥ 4.5:1 against white | DevTools → contrast checker |
| **1.4.11 Non-text Contrast – AA** | Form borders, buttons, badges all ≥ 3:1 | Same |
| **2.4.7 Focus Visible – AA** | Every focusable element has a `:focus-visible` ring (yellow on dark backgrounds, blue on light) | `Tab` through any page |
| **2.4.11 Focus Not Obscured – AA (new in 2.2)** | Sticky header has reduced height + focus scroll-margin | `Tab` past the sticky header |
| **2.5.8 Target Size – AA (new in 2.2)** | Buttons / links: ≥ 24×24 CSS px hit area | DevTools box model |
| **1.4.12 Text Spacing – AA** | All elements honour user line-height / letter-spacing overrides | Override in DevTools |
| **2.3.3 Animation from Interactions – AAA** | All animation classes are wrapped in `@media (prefers-reduced-motion: no-preference)` | OS-level reduce-motion |
| **1.4.10 Reflow – AA** | Layout works at 320 px without horizontal scroll | DevTools narrow viewport |
| **Dark mode** | `prefers-color-scheme: dark` swaps tokens automatically | OS dark-mode toggle |
| **RTL & logical properties (3.1.2 / 1.4.10)** | All directional CSS uses `margin-inline-*`, `padding-inline-*`, `border-inline-*`, `inset-inline-*`, `text-align: start/end`. Sidebars, link reveals, code-block accent stripes flip on `<html dir="rtl">` | `<html dir="rtl">` toggle |
| **`forced-colors: active`** (Windows HCM) | Every focus rule has a `CanvasText` outline fallback. No content disappears in HCM | Edge → Settings → High Contrast |

<hr class="hr-text" data-content="Mixins">

## Stylus mixins you can opt into

If you compile from source, the following mixins are available in
`src/stylus/utilities/mixins.styl`:

| Mixin | Use |
|---|---|
| `focus-ring()` | High-contrast focus ring honouring `:focus-visible` |
| `visually-hidden()` | Screen-reader-only text that stays focusable |
| `skip-link()` | Anchor that becomes visible on focus |
| `reduced-motion()` | Wraps any block in `prefers-reduced-motion: no-preference` |
| `forced-colors()` | Adjustments for Windows High Contrast Mode |
| `target-size(24px)` | Pads any clickable to a minimum tap target |

Example:

```stylus
// Apply a strong focus ring on a custom button
.my-button
    focus-ring()
    target-size(28px)
```

<hr class="hr-text" data-content="Skip link">

## The skip-link helper

Drop this **first thing inside `<body>`**:

```html
<a href="#main-content" class="skip-link">Skip to main content</a>
```

The class is **not** in the core stylesheet (so the page weight doesn't
budge); it's a 4-line snippet you compose yourself or use the included
`skip-link()` mixin. This site uses it – focus the page and press Tab
to see it appear in the top-left.

<hr class="hr-text" data-content="RTL">

## RTL out of the box

Set `dir="rtl"` on `<html>` (or any subtree) and the inline axis flips
without you adding a single line of CSS:

```html
<html lang="ar" dir="rtl">
  …
  <body>
    <a href="#main" class="skip-link">تخطي إلى المحتوى</a>
    …
  </body>
</html>
```

What flips automatically: paddings, margins, borders, alignment of
forms and tables, the off-canvas hamburger sidebar in
`components/navbar.styl`, and the 12 `.link-1`…`.link-12` underline
reveals (these explicitly preserve their "from-start" / "from-end"
semantics under RTL via a `[dir="rtl"]` override block in
`elements/link-effects.styl`). What doesn't flip: `<code>` and `<pre>`
blocks, which keep `direction: ltr` because code is conventionally
left-to-right.

<hr class="hr-text" data-content="Themable headings">

## Themable headings via `--gr-h1`…`--gr-h6`

v2.0.0 wires the `<h1>`–`<h6>` rules to runtime CSS custom properties
so you can retheme typography without recompiling Stylus. The defaults
follow a 1.27 (minor third) ratio:

```css
:root {
  --gr-h1: 4.2rem;
  --gr-h2: 3.3rem;
  --gr-h3: 2.6rem;
  --gr-h4: 2.0rem;
  --gr-h5: 1.6rem;
  --gr-h6: 1.3rem;
}
```

Override on any ancestor:

```css
.my-section {
  --gr-h1: 3.0rem;  /* tighter for an in-page hero */
  --gr-h2: 2.4rem;
}
```

Line heights follow the same pattern: `--gr-lh-h1` … `--gr-lh-h6`.

<hr class="hr-text" data-content="Verification">

## Verifying your own pages

The library ships an `a11y-test.mjs` script under `scripts/` that runs
[axe-core](https://github.com/dequelabs/axe-core) against every URL
you give it.

```bash
node scripts/a11y-test.mjs https://example.com
```

CI runs this script against the `dist/index.html` showcase page on
every push.

[Read about the v2.0.0 release →](/changelog/) ·
[See the security page →](/security/)
