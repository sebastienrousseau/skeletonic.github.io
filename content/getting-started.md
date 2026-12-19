---
title: "Install Skeletonic CSS | CDN, npm and Stylus"
description: "Install Skeletonic CSS from a CDN or npm. Start with the lightweight core, add UI components and learn how to import or customise the Stylus source."
layout: page
permalink: https://skeletonic.com/getting-started/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "install skeletonic, stylus setup, css cdn, getting started"
language: en-GB
schema_type: "TechArticle"
translation_key: "/getting-started/"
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
nav_4_label: "Templates"
nav_4_url: "/templates/"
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
headline: "Install Skeletonic CSS"
---

For a small CSS foundation, [download Skeletonic Starter](/css/skeletonic-starter.min.css).
The stylesheet is under 1 kB gzipped and includes fluid type, responsive layouts
and basic controls. The instructions below install the full Core or UI bundle.

## Choose a bundle

Start with the core for a reset, fluid type and responsive layout.
Add the UI stylesheet after it for styled controls and components.
Use a CDN link with plain HTML, or install from npm when you want local
stylesheets and access to the Stylus source.

## 0. Create a starter project with the CLI

Generate a working HTML page and a Stylus entry with one command:

```bash
npx @sebastienrousseau/skeletonic-stylus@0.0.17 init
```

Scaffolds `styles/index.styl` + a working `index.html` in the current
directory, both pointing at the CDN bundle. Open `index.html` and
you're running.

```bash
# Add a single component's source to your project tree:
npx @sebastienrousseau/skeletonic-stylus@0.0.17 add card

# List everything available:
npx @sebastienrousseau/skeletonic-stylus@0.0.17 list
```

## 1. Download and install

You can install Skeletonic via **pnpm**, **npm** or **yarn**, or
load it straight from a CDN. You can also self-host the distribution
files locally if you prefer.

### From a package manager (recommended)

```bash
# pnpm
pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17

# npm
npm install @sebastienrousseau/skeletonic-stylus@0.0.17

# yarn
yarn add @sebastienrousseau/skeletonic-stylus@0.0.17
```

### From a CDN

If you only need the compiled CSS, drop one of these into your `<head>`:

```html
<!-- jsDelivr -->
<link
  rel="stylesheet"
  href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css"
  integrity="sha384-+dBUSaihV0pzRzon3KXWX1sRPmtUk2A6yqv7uuNCIwAr8bo/q4yh71BuAgo4ix/n"
  crossorigin="anonymous">

<!-- unpkg -->
<link
  rel="stylesheet"
  href="https://unpkg.com/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css"
  integrity="sha384-+dBUSaihV0pzRzon3KXWX1sRPmtUk2A6yqv7uuNCIwAr8bo/q4yh71BuAgo4ix/n"
  crossorigin="anonymous">
```

The integrity value applies to the pinned 0.0.17 core stylesheet on both
CDNs. Update it when changing the package version.

### Alternate CDN locations

| CDN | URL | HTTPS | Combo |
|---|---|---|---|
| **jsDelivr** | `https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css` | Yes | Yes |
| **unpkg** | `https://unpkg.com/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css` | Yes | No |

### Download the GitHub release

Download the npm tarball attached to [GitHub release v0.0.17][release].
It contains the compiled CSS and Stylus sources at the package version
used throughout this guide.

[release]: https://github.com/sebastienrousseau/skeletonic-stylus/releases/tag/v0.0.17

### Clone the GitHub repository

Clone the main repository to get all source files including the build
scripts:

```bash
git clone https://github.com/sebastienrousseau/skeletonic-stylus.git
cd skeletonic-stylus
pnpm install
pnpm run build
```

> **Tip:** sign your commits – the project enforces signed commits in CI.
> Use `git commit -S -m "..."` (or set `commit.gpgsign = true` in your
> global git config).

## 2. Use the compiled CSS

The npm package ships pre-built bundles under `css/`.

| File | Purpose | Raw / gzip / Brotli |
| --- | --- | --- |
| `core/skeletonic.min.css` | Reset, tokens and layout primitives | 7.36 KiB / 2.44 KiB / 2.06 KiB |
| `core/skeletonic-ui.min.css` | Styled controls, components and utilities | 97.54 KiB / 16.47 KiB / 14.28 KiB |
| `animations/skeletonic-animations.min.css` | Keyframes with reduced-motion support | 225.47 KiB / 7.86 KiB / 4.09 KiB |

Font and palette bundles are also available under `css/`.

## 3. Use it from Stylus

Install the library and Stylus, then import the package's Stylus entry
points into your project's stylesheet.

```sh
npm install -D stylus
```

```stylus
// styles/main.styl
@import '@sebastienrousseau/skeletonic-stylus/stylus/skeletonic'
@import '@sebastienrousseau/skeletonic-stylus/stylus/skeletonic-ui'
```

```sh
npx stylus -I node_modules styles/main.styl
```

## 4. Override the brand colour

Skeletonic exposes its design tokens as **CSS custom properties** so you
can theme it without recompiling Stylus:

```css
:root {
  --cl-primary:   oklch(0.55 0.2 250);
  --cl-secondary: oklch(0.45 0.15 200);
  --cl-tertiary:  #757c8a;
}
```

That's it – every component that uses the primary colour will follow.

## 5. Verify the install

A minimal "did it work?" check:

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <link rel="stylesheet"
          href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css">
    <link rel="stylesheet"
          href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic-ui.min.css">
  </head>
  <body class="container">
    <h1>It works.</h1>
    <button type="button">Hello, world</button>
  </body>
</html>
```

Open the HTML in your browser. The heading scales with the viewport, and
the UI stylesheet styles the button.

## 6. What's included

The package contains the Stylus source, compiled stylesheets, CLI and
CycloneDX SBOM.

```text
@sebastienrousseau/skeletonic-stylus@0.0.17
├── css/
│   ├── core/
│   ├── animations/
│   ├── components/
│   ├── fonts/
│   ├── hebrew-fonts/
│   └── palettes/
├── scripts/cli.mjs
├── stylus/
├── README.md
├── package.json
└── sbom.json
```

## Frequently asked questions

**How do I install Skeletonic?**
Run `pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17`. Or load the
compiled CSS straight from a CDN – no build step required.

**Does it require JavaScript?**
No. The core stylesheet is pure CSS, with zero runtime cost. Components
work without a single line of JS.

**Is it WCAG 2.2 ready?**
Skeletonic includes visible focus styles, reduced-motion support and
light and dark palettes.

**What's the gzipped size?**
Skeletonic Starter is under 1 kB gzipped. The 0.0.17 core is 2.44 KiB
gzipped, and the UI stylesheet adds 16.47 KiB when loaded alongside it.

**What licence does it use?**
Dual-licensed under MIT and Apache 2.0 – pick whichever your project
needs. Free for commercial and personal use.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How do I install Skeletonic?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Run pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17. Or load the compiled CSS straight from a CDN – no build step required."
      }
    },
    {
      "@type": "Question",
      "name": "Does Skeletonic require JavaScript?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No. The core stylesheet is pure CSS, with zero runtime cost. Components work without a single line of JavaScript."
      }
    },
    {
      "@type": "Question",
      "name": "Is Skeletonic WCAG 2.2 ready?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Skeletonic includes visible focus styles, reduced-motion support and light and dark palettes."
      }
    },
    {
      "@type": "Question",
      "name": "What's the gzipped size of Skeletonic?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Skeletonic Starter is under 1 kB gzipped. The 0.0.17 core is 2.44 KiB gzipped, and the UI stylesheet adds 16.47 KiB when loaded alongside it."
      }
    },
    {
      "@type": "Question",
      "name": "What licence does Skeletonic use?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Dual-licensed under MIT and Apache 2.0 – pick whichever your project needs. Free for commercial and personal use."
      }
    }
  ]
}
</script>

[Browse the components →](/components/)
