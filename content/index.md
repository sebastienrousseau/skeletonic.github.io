---
title: "Skeletonic CSS | Lightweight Responsive CSS Framework"
description: "Build responsive sites with Skeletonic Starter under 1 kB gzipped. Get fluid type and flexible layouts, with forms and components available separately."
layout: index
permalink: https://skeletonic.com/
date: 2026-05-01
author: Sebastien Rousseau
theme_color: "#315777"
# The manifest uses these keys for the short name and toolbar colour.
short_name: "Skeletonic"
theme-color: "#315777"
keywords: "css, stylus, css framework, oklch, css grid, container queries, view transitions, css cascade layers, accessible css, wcag 2.2, rtl, no javascript, htmx"
language: en-GB
translation_key: "/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
banner: "https://cloudcdn.pro/skeletonic/v1/banner/skeletonic.webp"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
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
headline: "Responsive CSS. Built to stay light."
lead: "Build with plain HTML and one stylesheet. Get a responsive grid and fluid type, then add components when your project calls for them."
nav_1_label: "Docs"
nav_1_url: "/getting-started/"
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
---

<div class="roots-guide">
  <img class="roots-logo" src="https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg" alt="Skeletonic" width="642" height="565" fetchpriority="high">
  <div class="roots-start">
    <a class="roots-button" href="#start">Add Skeletonic</a>
    <a class="roots-secondary" href="/components/">Explore components</a>
  </div>
  <section class="roots-benefits" aria-label="What you get">
    <div>
      <h2>Under 1 kB gzipped</h2>
      <p>Skeletonic Starter gives you fluid type, responsive layouts and basic controls from one stylesheet.</p>
    </div>
    <div>
      <h2>Optional UI components</h2>
      <p>Add buttons, forms and dialogs with the UI stylesheet. The library runs on CSS.</p>
    </div>
    <div>
      <h2>Theme it with CSS</h2>
      <p>Change colours and spacing with <a href="/tokens/">CSS custom properties</a>. Use the Stylus source when you want more control.</p>
    </div>
  </section>
  <nav class="roots-nav" aria-label="On this page">
    <a href="#start">Install</a>
    <a href="#grid">Grid</a>
    <a href="#type">Typography</a>
    <a href="#forms">Forms</a>
    <a href="/examples/">Examples</a>
  </nav>
  <section id="start" aria-labelledby="install-heading">
    <h2 id="install-heading">Install Skeletonic CSS</h2>
    <p><a href="/css/skeletonic-starter.min.css" download>Download Skeletonic Starter</a> and save it beside your HTML file. Add this link inside your page’s <code>&lt;head&gt;</code>.</p>
    <pre tabindex="0" role="region" aria-label="Stylesheet link"><code>&lt;link rel="stylesheet"
  href="skeletonic-starter.min.css"&gt;</code></pre>
    <p>For the full Core, optional UI bundle or Stylus source, see the <a href="/getting-started/">installation guide</a>.</p>
  </section>
  <section id="grid" aria-labelledby="grid-heading">
    <h2 id="grid-heading">Responsive grid</h2>
    <p>Add <code>.auto-grid</code> to a container. Its columns share the available space and stack on smaller screens.</p>
    <div class="auto-grid roots-grid">
      <div>First column</div>
      <div>Second column</div>
    </div>
    <p><a href="/examples/#responsive-grid">See the responsive grid example</a></p>
  </section>
  <section id="type" aria-labelledby="type-heading">
    <h2 id="type-heading">Fluid typography</h2>
    <h3 class="roots-type">Room to read on every screen.</h3>
    <p>Text, spacing and controls grow together as the viewport changes. Images fit their containers and keep their proportions. Body text uses your device’s system font.</p>
  </section>
  <section id="forms" aria-labelledby="forms-heading">
    <h2 id="forms-heading">Forms</h2>
    <p>See how Skeletonic styles <a href="/components/#form-fields">form controls and validation states</a>.</p>
    <div id="project-demo" hidden>
      <p>Give your project a name and choose how many columns to show.</p>
      <div class="roots-fields">
        <div>
          <label for="project">Project name</label>
          <input id="project" type="text" maxlength="60" placeholder="Weekend project">
        </div>
        <div>
          <label for="layout">Layout</label>
          <select id="layout">
            <option value="1">Single column</option>
            <option value="2">Two columns</option>
            <option value="3">Three columns</option>
          </select>
        </div>
      </div>
      <div class="project-preview" role="group" aria-label="Layout preview">
        <p id="project-preview-name">Weekend project</p>
        <div id="project-preview-grid" class="project-preview-grid" data-columns="1" aria-hidden="true">
          <span></span><span></span><span></span>
        </div>
      </div>
    </div>
    <script src="/js/project-demo.js" defer></script>
  </section>
</div>
