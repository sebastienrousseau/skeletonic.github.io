---
title: "Escala de espaciado CSS | Skeletonic"
description: "Usa la escala de espaciado de Skeletonic CSS para márgenes, paddings y gaps coherentes, con ejemplos de layouts, formularios, componentes y clases de utilidad."
layout: page
permalink: https://skeletonic.com/es/spacing/
date: 2026-05-02
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "escala de espaciado css, proporción áurea, utilidad de padding, utilidad de margin, sistema de layout"
language: "es"
schema_type: "TechArticle"
translation_key: "/spacing/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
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
software_version: "0.0.17"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Primeros pasos"
nav_1_url: "/es/primeros-pasos/"
nav_2_label: "Componentes"
nav_2_url: "/es/componentes/"
nav_3_label: "Ejemplos"
nav_3_url: "/examples/"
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
headline: "Escala de espaciado CSS"
---

Da a tus diseños un ritmo coherente con una sola escala de espaciado. Skeletonic usa los mismos pasos para márgenes, paddings y gaps, así que los controles pequeños y las secciones grandes comparten el mismo conjunto de valores.

<hr class="hr-text" data-content="Escala">

## Los cinco pasos

| Clase | Valor | Token | Úsalo para |
|---|---:|---|---|
| `xs` | ~0,38&nbsp;rem | `var(--gr-small)rem` | Iconos en pastilla, margen interior de badges, grupos muy compactos |
| `sm` | ~0,62&nbsp;rem | `var(--gr-large)rem` | Huecos en formularios en línea, separadores de grupos de botones |
| `md` | 1,62&nbsp;rem | `var(--gr-fsb)rem` | Padding por defecto de cuerpo / tarjeta |
| `lg` | ~2,62&nbsp;rem | `calc(var(--gr-fsb) × Φ)` | Aire entre secciones |
| `xl` | ~4,24&nbsp;rem | `calc(var(--gr-fsb) × Φ²)` | Separación de hero / grandes bloques |

Los valores se generan en **unidades `rem`**, así que escalan con el tamaño de fuente raíz del usuario: perfecto para la accesibilidad y para encajar exactamente con la escala tipográfica.

<hr class="hr-text" data-content="Visual">

## Escala visual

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

<hr class="hr-text" data-content="Formularios">

## Formas de clase disponibles

Para cada paso (`xs` / `sm` / `md` / `lg` / `xl`) la biblioteca genera:

```text
.padding-{size}            .margin-{size}
.padding-top-{size}        .margin-top-{size}
.padding-bottom-{size}     .margin-bottom-{size}

.padding-start-{size}      .margin-start-{size}     ← logical, RTL-aware
.padding-end-{size}        .margin-end-{size}       ← logical, RTL-aware
                           .margin-auto             ← centring helper
```

Las formas lógicas (`-start` / `-end`) se compilan a `padding-inline-start` / `padding-inline-end` (o `margin-inline-*`), así que se invierten solas en `<html dir="rtl">`. Combínalas con la talla para obtener `padding-start-md`, `margin-end-lg`, etc.

> **Migración de v1.x a v2.0.** La escala numérica (de `.padding-0` a `.padding-11`, basada en porcentajes) se sustituyó por esta escala de cinco pasos basada en rem. El nuevo sistema es más corto, más predecible y más fácil de razonar. Consulta el [registro de cambios](/es/registro-de-cambios/) para la lista completa de migración.

[Ver clases de utilidad →](/es/utilities/) · [Design tokens →](/es/tokens/)
