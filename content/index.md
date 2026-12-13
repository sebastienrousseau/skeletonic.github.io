---
title: "Skeletonic Stylus | A modular CSS framework"
description: "Build responsive sites with Skeletonic Stylus. Try the CSS grid, form controls and components, then install the styles you need."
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
software_version: "3.0.1"
software_licence: "https://opensource.org/licenses/MIT"
headline: "CSS for the web you already write"
lead: "Skeletonic Stylus gives you a responsive grid, accessible controls and modular components. Add a stylesheet or customise the Stylus source."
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
headline: "Skeletonic Stylus, a responsive CSS framework"
---

<div class="home-actions">
  <a class="btn btn-primary" href="/getting-started/">Get started</a>
  <a class="btn btn-outline-dark" href="/examples/">Explore examples</a>
</div>

<section class="home-install" aria-labelledby="quick-start">
  <div>
    <h2 id="quick-start">Start with one stylesheet</h2>
    <p>Add the core styles to plain HTML. Bring in the UI bundle when you need more components.</p>
  </div>
  <pre tabindex="0"><code>&lt;link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.1/css/core/skeletonic.min.css"&gt;</code></pre>
</section>

<section class="home-demo" aria-labelledby="demo-heading">
  <div class="demo-copy">
    <h2 id="demo-heading">Try the form controls</h2>
    <p>Tab between controls and open the selector. The fields are styled with Skeletonic.</p>
    <pre tabindex="0"><code>&lt;label for="project"&gt;Project name&lt;/label&gt;
&lt;input id="project" type="text"&gt;
&lt;label for="layout"&gt;Layout&lt;/label&gt;
&lt;select id="layout"&gt;…&lt;/select&gt;</code></pre>
  </div>
  <div class="demo-controls">
    <label for="project">Project name</label>
    <input id="project" type="text" placeholder="Weekend project">
    <label for="layout">Layout</label>
    <select id="layout">
      <option>Single column</option>
      <option>Two columns</option>
      <option>Three columns</option>
    </select>
  </div>
</section>

<section aria-labelledby="library">
  <h2 id="library">Explore the library</h2>
  <ul class="home-topics">
    <li><a href="/components/">Components</a><p>Buttons, cards, alerts and form controls.</p></li>
    <li><a href="/utilities/">Layout and utilities</a><p>Grid, responsive spacing and alignment.</p></li>
    <li><a href="/tokens/">Design tokens</a><p>Colour, typography and spacing values.</p></li>
    <li><a href="/palettes/">Palettes</a><p>Optional Material, Tachyons and web-safe colours.</p></li>
    <li><a href="/animations/">Animations</a><p>Motion utilities with reduced-motion support.</p></li>
    <li><a href="/accessibility/">Accessibility</a><p>Focus, contrast and right-to-left layouts.</p></li>
  </ul>
</section>
