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
extra_css_2: "/css/site.css"
tagline: "A modular Stylus CSS framework with a small core and opt-in UI components."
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
headline: "Skeletonic"
lead: "A lightweight CSS starting point for responsive websites."
nav_1_label: "Docs"
nav_1_url: "/getting-started/"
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

<div class="roots-guide">
  <div class="roots-start">
    <a class="roots-button" href="#start">Get started</a>
    <p>2.35 kB gzipped core · No JavaScript required</p>
  </div>
  <nav class="roots-nav" aria-label="On this page">
    <a href="#start">Install</a>
    <a href="#grid">Grid</a>
    <a href="#type">Typography</a>
    <a href="#forms">Forms</a>
    <a href="/examples/">Examples</a>
  </nav>
  <section id="start" aria-labelledby="install-heading">
    <h2 id="install-heading">Get started</h2>
    <p>Add the core stylesheet to your HTML. It gives you a reset, type and layout defaults.</p>
    <pre tabindex="0" aria-label="Stylesheet link"><code>&lt;link rel="stylesheet"
  href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.1/css/core/skeletonic.min.css"&gt;</code></pre>
    <p>For npm, Stylus and the optional UI stylesheet, see the <a href="/getting-started/">installation guide</a>.</p>
  </section>
  <section id="grid" aria-labelledby="grid-heading">
    <h2 id="grid-heading">The grid</h2>
    <p>Use <code>.auto-grid</code> to lay out content in equal columns. The columns stack when space runs out.</p>
    <div class="auto-grid roots-grid">
      <div>First column</div>
      <div>Second column</div>
    </div>
    <p><a href="/examples/#responsive-grid">See the responsive grid example</a></p>
  </section>
  <section id="type" aria-labelledby="type-heading">
    <h2 id="type-heading">Typography</h2>
    <h3 class="roots-type">A little room to read.</h3>
    <p>Headings scale with the viewport. Body copy follows the system font, with styles for <strong>strong text</strong>, <em>emphasis</em> and <code>inline code</code>.</p>
  </section>
  <section id="forms" aria-labelledby="forms-heading">
    <h2 id="forms-heading">Forms</h2>
    <p>Try a text input and select. The <a href="/components/">component reference</a> covers more form controls.</p>
    <div class="roots-fields">
      <div>
        <label for="project">Project name</label>
        <input id="project" type="text" placeholder="Weekend project">
      </div>
      <div>
        <label for="layout">Layout</label>
        <select id="layout">
          <option>Single column</option>
          <option>Two columns</option>
          <option>Three columns</option>
        </select>
      </div>
    </div>
  </section>
</div>
