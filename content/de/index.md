---
title: "Skeletonic CSS | Leichtes, responsives CSS-Framework"
description: "Responsive Websites mit Skeletonic Starter unter 1 kB gzippt: fließende Typografie und flexible Layouts, Formulare und Komponenten separat erhältlich."
layout: index
permalink: https://skeletonic.com/de/
date: 2026-05-01
author: Sebastien Rousseau
theme_color: "#315777"
# The manifest uses these keys for the short name and toolbar colour.
short_name: "Skeletonic"
theme-color: "#315777"
keywords: "CSS, stylus, CSS-Framework, OKLCH, CSS Grid, Container Queries, View Transitions, CSS Cascade Layers, barrierefreies CSS, WCAG 2.2, RTL, kein JavaScript, htmx"
language: de
translation_key: "/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
banner: "https://cloudcdn.pro/skeletonic/v1/banner/skeletonic.webp"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css_2: "/css/site.css"
tagline: "Ein Open-Source-CSS-Framework, das gzippt unter 1 kB beginnt, mit responsiven Layouts, fließender Typografie und optionalen UI-Komponenten."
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
headline: "Responsives CSS. Gebaut, um leicht zu bleiben."
lead: "Bauen Sie mit einfachem HTML und einem Stylesheet. Sie erhalten ein responsives Grid und fließende Typografie und fügen Komponenten hinzu, wenn Ihr Projekt sie braucht."
nav_1_label: "Dokumentation"
nav_1_url: "/de/erste-schritte/"
nav_4_label: "Vorlagen"
nav_4_url: "/templates/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "Über uns"
foot_a_1_label: "Über uns"
foot_a_1_url: "/de/ueber-uns/"
foot_a_2_label: "Erstellt mit SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Rechtliches"
foot_b_1_label: "Barrierefreiheit"
foot_b_1_url: "/de/barrierefreiheit/"
foot_b_2_label: "Nutzungsbedingungen"
foot_b_2_url: "/de/nutzungsbedingungen/"
foot_b_3_label: "Datenschutzerklärung"
foot_b_3_url: "/de/datenschutz/"
foot_c_title: "Support"
foot_c_1_label: "Kontakt"
foot_c_1_url: "/de/kontakt/"
foot_d_title: "Folgen Sie uns"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
---

<div class="roots-guide">
  <img class="roots-logo" src="https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg" alt="Skeletonic" width="642" height="565" fetchpriority="high">
  <div class="roots-start">
    <a class="roots-button" href="#start">Skeletonic einbinden</a>
    <a class="roots-secondary" href="/de/komponenten/">Komponenten entdecken</a>
  </div>
  <section class="roots-benefits" aria-label="Was Sie bekommen">
    <div>
      <h2>Unter 1 kB gzippt</h2>
      <p>Skeletonic Starter liefert fließende Typografie, responsive Layouts und grundlegende Bedienelemente aus einem einzigen Stylesheet.</p>
    </div>
    <div>
      <h2>Optionale UI-Komponenten</h2>
      <p>Fügen Sie mit dem UI-Stylesheet Buttons, Formulare und Dialoge hinzu. Die Bibliothek läuft mit reinem CSS.</p>
    </div>
    <div>
      <h2>Mit CSS gestalten</h2>
      <p>Ändern Sie Farben und Abstände mit <a href="/de/tokens/">CSS Custom Properties</a>. Nutzen Sie den Stylus-Quellcode, wenn Sie mehr Kontrolle möchten.</p>
    </div>
  </section>
  <nav class="roots-nav" aria-label="Auf dieser Seite">
    <a href="#start">Installation</a>
    <a href="#grid">Grid</a>
    <a href="#type">Typografie</a>
    <a href="#forms">Formulare</a>
    <a href="/examples/">Beispiele</a>
  </nav>
  <section id="start" aria-labelledby="install-heading">
    <h2 id="install-heading">Skeletonic CSS installieren</h2>
    <p><a href="/css/skeletonic-starter.min.css" download>Laden Sie Skeletonic Starter</a> herunter und speichern Sie es neben Ihrer HTML-Datei. Fügen Sie diesen Link in den <code>&lt;head&gt;</code> Ihrer Seite ein.</p>
    <pre tabindex="0" role="region" aria-label="Stylesheet-Link"><code>&lt;link rel="stylesheet"
  href="skeletonic-starter.min.css"&gt;</code></pre>
    <p>Den vollständigen Core, das optionale UI-Bundle oder den Stylus-Quellcode finden Sie in der <a href="/de/erste-schritte/">Installationsanleitung</a>.</p>
  </section>
  <section id="grid" aria-labelledby="grid-heading">
    <h2 id="grid-heading">Responsives Grid</h2>
    <p>Geben Sie einem Container <code>.auto-grid</code>. Seine Spalten teilen sich den verfügbaren Platz und stapeln sich auf kleineren Bildschirmen.</p>
    <div class="auto-grid roots-grid">
      <div>Erste Spalte</div>
      <div>Zweite Spalte</div>
    </div>
    <p><a href="/examples/#responsive-grid">Beispiel für das responsive Grid ansehen</a></p>
  </section>
  <section id="type" aria-labelledby="type-heading">
    <h2 id="type-heading">Fließende Typografie</h2>
    <h3 class="roots-type">Platz zum Lesen auf jedem Bildschirm.</h3>
    <p>Text, Abstände und Bedienelemente wachsen gemeinsam mit dem Viewport. Bilder passen sich ihren Containern an und behalten ihre Proportionen. Fließtext nutzt die Systemschrift Ihres Geräts.</p>
  </section>
  <section id="forms" aria-labelledby="forms-heading">
    <h2 id="forms-heading">Formulare</h2>
    <p>So gestaltet Skeletonic <a href="/de/komponenten/#form-fields">Formularelemente und Validierungszustände</a>.</p>
    <div id="project-demo" hidden>
      <p>Geben Sie Ihrem Projekt einen Namen und wählen Sie, wie viele Spalten angezeigt werden.</p>
      <div class="roots-fields">
        <div>
          <label for="project">Projektname</label>
          <input id="project" type="text" maxlength="60" placeholder="Wochenendprojekt">
        </div>
        <div>
          <label for="layout">Layout</label>
          <select id="layout">
            <option value="1">Eine Spalte</option>
            <option value="2">Zwei Spalten</option>
            <option value="3">Drei Spalten</option>
          </select>
        </div>
      </div>
      <div class="project-preview" role="group" aria-label="Layout-Vorschau">
        <p id="project-preview-name">Wochenendprojekt</p>
        <div id="project-preview-grid" class="project-preview-grid" data-columns="1" aria-hidden="true">
          <span></span><span></span><span></span>
        </div>
      </div>
    </div>
    <script src="/js/project-demo.js" defer></script>
  </section>
</div>
