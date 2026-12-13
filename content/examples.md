---
title: "Responsive CSS Examples | Skeletonic"
description: "Try working Skeletonic CSS examples for responsive grids, native form fields and status messages, with HTML you can copy into your project."
layout: page
permalink: https://skeletonic.com/examples/
date: 2026-12-13
author: Sebastien Rousseau
theme_color: "oklch(0.55 0.2 250)"
keywords: "skeletonic examples, responsive grid, form controls, alerts"
language: en-GB
name: "Skeletonic Stylus"
logo: "/images/logo.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui.min.css"
extra_css_2: "/css/site.css"
tagline: "An open-source CSS framework for responsive layouts, fluid type and optional UI components."
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2021-2026"
licence_note: "All rights reserved."
software_name: "Skeletonic Stylus"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://github.com/sebastienrousseau/skeletonic-stylus"
software_version: "3.0.1"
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
headline: "Responsive CSS Examples"
---

See how a few lines of HTML turn into a responsive grid, a form field or a
status message. Start with the [core and UI stylesheets](/getting-started/),
then copy the example you need.

<h2 id="responsive-grid">Responsive grid</h2>

The outer grid sets the query container. The three columns stack when that container is 48 em wide or less.

<div class="grid">
  <div class="grid grid-cols-3 example-grid">
    <p>Design</p>
    <p>Build</p>
    <p>Ship</p>
  </div>
</div>

```html
<div class="grid">
  <div class="grid grid-cols-3">
    <p>Design</p>
    <p>Build</p>
    <p>Ship</p>
  </div>
</div>
```

## Native form controls

<label for="example-email">Email address</label>
<input id="example-email" type="email" autocomplete="email" placeholder="you@example.com">

```html
<label for="email">Email address</label>
<input id="email" type="email" autocomplete="email">
```

## Status message

<div class="alert alert-success">
  <p>Your changes have been saved.</p>
</div>

```html
<div class="alert alert-success">
  <p>Your changes have been saved.</p>
</div>
```
