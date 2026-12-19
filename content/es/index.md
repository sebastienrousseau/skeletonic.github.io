---
title: "Skeletonic CSS | Framework CSS ligero y adaptable"
description: "Crea sitios adaptables con Skeletonic Starter, menos de 1 kB con gzip. Tipografía fluida y diseños flexibles, con formularios y componentes aparte."
layout: index
permalink: https://skeletonic.com/es/
date: 2026-05-01
author: Sebastien Rousseau
theme_color: "#315777"
# The manifest uses these keys for the short name and toolbar colour.
short_name: "Skeletonic"
theme-color: "#315777"
keywords: "css, stylus, framework css, oklch, css grid, container queries, view transitions, css cascade layers, css accesible, wcag 2.2, rtl, sin javascript, htmx"
language: es
translation_key: "/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
banner: "https://cloudcdn.pro/skeletonic/v1/banner/skeletonic.webp"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css_2: "/css/site.css"
tagline: "Un framework CSS de código abierto que empieza por debajo de 1 kB comprimido con gzip, con diseños adaptables, tipografía fluida y componentes de interfaz opcionales."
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
headline: "CSS adaptable. Hecho para seguir siendo ligero."
lead: "Construye con HTML sencillo y una sola hoja de estilos. Ten un grid adaptable y tipografía fluida, y añade componentes cuando tu proyecto los necesite."
nav_1_label: "Documentación"
nav_1_url: "/es/primeros-pasos/"
nav_4_label: "Plantillas"
nav_4_url: "/templates/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "Acerca de"
foot_a_1_label: "Acerca de"
foot_a_1_url: "/es/acerca-de/"
foot_a_2_label: "Hecho con SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Legal"
foot_b_1_label: "Accesibilidad"
foot_b_1_url: "/es/accesibilidad/"
foot_b_2_label: "Condiciones de uso"
foot_b_2_url: "/es/terminos/"
foot_b_3_label: "Política de privacidad"
foot_b_3_url: "/es/privacidad/"
foot_c_title: "Soporte"
foot_c_1_label: "Contacto"
foot_c_1_url: "/es/contacto/"
foot_d_title: "Síguenos"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
---

<div class="roots-guide">
  <img class="roots-logo" src="https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg" alt="Skeletonic" width="642" height="565" fetchpriority="high">
  <div class="roots-start">
    <a class="roots-button" href="#start">Añadir Skeletonic</a>
    <a class="roots-secondary" href="/es/componentes/">Explorar componentes</a>
  </div>
  <section class="roots-benefits" aria-label="Qué obtienes">
    <div>
      <h2>Menos de 1 kB con gzip</h2>
      <p>Skeletonic Starter te da tipografía fluida, diseños adaptables y controles básicos con una sola hoja de estilos.</p>
    </div>
    <div>
      <h2>Componentes de interfaz opcionales</h2>
      <p>Añade botones, formularios y diálogos con la hoja de estilos UI. La biblioteca funciona con CSS.</p>
    </div>
    <div>
      <h2>Personalízalo con CSS</h2>
      <p>Cambia colores y espaciado con <a href="/es/tokens/">propiedades personalizadas de CSS</a>. Usa el código fuente de Stylus cuando quieras más control.</p>
    </div>
  </section>
  <nav class="roots-nav" aria-label="En esta página">
    <a href="#start">Instalar</a>
    <a href="#grid">Grid</a>
    <a href="#type">Tipografía</a>
    <a href="#forms">Formularios</a>
    <a href="/examples/">Ejemplos</a>
  </nav>
  <section id="start" aria-labelledby="install-heading">
    <h2 id="install-heading">Instalar Skeletonic CSS</h2>
    <p><a href="/css/skeletonic-starter.min.css" download>Descarga Skeletonic Starter</a> y guárdalo junto a tu archivo HTML. Añade este enlace dentro del <code>&lt;head&gt;</code> de tu página.</p>
    <pre tabindex="0" role="region" aria-label="Enlace a la hoja de estilos"><code>&lt;link rel="stylesheet"
  href="skeletonic-starter.min.css"&gt;</code></pre>
    <p>Para el Core completo, el bundle UI opcional o el código fuente de Stylus, consulta la <a href="/es/primeros-pasos/">guía de instalación</a>.</p>
  </section>
  <section id="grid" aria-labelledby="grid-heading">
    <h2 id="grid-heading">Grid adaptable</h2>
    <p>Añade <code>.auto-grid</code> a un contenedor. Sus columnas se reparten el espacio disponible y se apilan en pantallas más pequeñas.</p>
    <div class="auto-grid roots-grid">
      <div>Primera columna</div>
      <div>Segunda columna</div>
    </div>
    <p><a href="/examples/#responsive-grid">Ver el ejemplo de grid adaptable</a></p>
  </section>
  <section id="type" aria-labelledby="type-heading">
    <h2 id="type-heading">Tipografía fluida</h2>
    <h3 class="roots-type">Espacio para leer en cualquier pantalla.</h3>
    <p>El texto, el espaciado y los controles crecen juntos cuando cambia el viewport. Las imágenes se ajustan a su contenedor y conservan sus proporciones. El texto usa la fuente del sistema de tu dispositivo.</p>
  </section>
  <section id="forms" aria-labelledby="forms-heading">
    <h2 id="forms-heading">Formularios</h2>
    <p>Mira cómo Skeletonic da estilo a los <a href="/es/componentes/#form-fields">controles de formulario y estados de validación</a>.</p>
    <div id="project-demo" hidden>
      <p>Ponle nombre a tu proyecto y elige cuántas columnas mostrar.</p>
      <div class="roots-fields">
        <div>
          <label for="project">Nombre del proyecto</label>
          <input id="project" type="text" maxlength="60" placeholder="Proyecto de fin de semana">
        </div>
        <div>
          <label for="layout">Layout</label>
          <select id="layout">
            <option value="1">Una columna</option>
            <option value="2">Dos columnas</option>
            <option value="3">Tres columnas</option>
          </select>
        </div>
      </div>
      <div class="project-preview" role="group" aria-label="Vista previa del diseño">
        <p id="project-preview-name">Proyecto de fin de semana</p>
        <div id="project-preview-grid" class="project-preview-grid" data-columns="1" aria-hidden="true">
          <span></span><span></span><span></span>
        </div>
      </div>
    </div>
    <script src="/js/project-demo.js" defer></script>
  </section>
</div>
