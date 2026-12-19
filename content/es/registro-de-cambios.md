---
title: "Skeletonic CSS: registro de cambios y notas de versión"
description: "Lee las notas de versión de Skeletonic CSS: nuevas funciones, correcciones y cambios en las hojas de estilos. Comprueba qué ha cambiado antes de actualizar."
layout: page
permalink: https://skeletonic.com/es/registro-de-cambios/
date: 2026-05-03
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "skeletonic registro de cambios, notas de versión, v2.0.0, oklch, css grid, container queries, view transitions, semver"
language: es
schema_type: "TechArticle"
translation_key: "/changelog/"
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
software_version: "0.0.16"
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
headline: "Skeletonic CSS: notas de versión"
---

## skeletonic.com – renovación del sitio, 2026-05

Cambios en el sitio de documentación que se publican junto con la v2.0.0 de la biblioteca. No forman parte del bundle de la biblioteca: describen lo que ha cambiado en este mismo sitio.

- **28 idiomas.** Inglés más 27 traducciones (ar, bn, cs, de, es, fil, fr, ha, he, hi, id, it, ja, ko, nl, pl, pt-br, ro, ru, sv, th, tr, uk, vi, yo, zh-hans, zh-hant). Selector de idioma en el pie de página; cada página deduce el idioma preferido del usuario a partir de `Accept-Language` si no hay ninguna elección guardada.
- **Service worker.** Cache-first para los recursos estáticos, network-first con un tiempo límite de 3 s para el HTML, con la página `/<locale>/offline/` traducida como respaldo cuando no hay red.
- **Logo del hero.** Marca con mejora progresiva. El texto de `<h1>` permanece en el DOM (text-indent: -9999px) para que lectores de pantalla, buscadores, modos de lectura y visitantes sin CSS sigan recibiendo el título de la página; el CSS cambia la parte visual por un SVG servido desde el CDN.
- **Búsqueda diferida.** `/js/search-data.json` (~51 kB sin comprimir / ~10 kB gzip) solo se descarga la primera vez que se abre con ⌘K. Una promesa a nivel de módulo guarda la respuesta en caché, así que las siguientes aperturas no usan la red.
- **Controles de CI.** `node scripts/verify-site.mjs` ejecuta en local las mismas comprobaciones que la CI: build de la documentación presente, recursos con 200, axe-core en claro + oscuro, `<html lang>` por idioma, registro del service worker, consola sin errores y Lighthouse móvil 100×4 en todas las páginas clave.
- **Revisión de contraste en modo oscuro.** Cada componente revisado con `light-dark()` y validado con axe-core en ambos esquemas: cero infracciones de WCAG 2.2 en 10 páginas × 2 esquemas.

---

## v2.0.0 – 2026-05 (actual)

La versión mayor "Baseline 2026". Todas las funciones modernas de CSS que llegaron en la ventana Baseline 2024–2026 forman ya parte de la base de la biblioteca. Se conservan los nombres de clase que ya se usaban; los tokens, las primitivas de layout y las utilidades de animación subyacentes son completamente nuevos.

### Sistema de color moderno – OKLCH

- Todos los tokens de color (marca, estado, grises y palabras clave) pasan de `hsl()` a `oklch()`. Pasos perceptualmente uniformes de `$grey-100` a `$grey-1000`, gama amplia nativa (P3) en pantallas compatibles y contraste coherente en cada tono.
- Los tokens de superficie (`--background-color`, `--foreground-color`) y las sobrescrituras de `prefers-color-scheme: dark` también son OKLCH, así que el modo oscuro ya no varía de saturación entre claro y oscuro.

### Cascade layers de CSS nativas

- `skeletonic.styl` declara ahora el orden de las capas al principio:

  ```css
  @layer skeletonic.base, skeletonic.layout,
         skeletonic.elements, skeletonic.components;
  ```

  Cada subárbol se importa dentro de su `@layer` correspondiente. Pon una sobrescritura sin capa en cualquier parte de tu proyecto y siempre ganará: sin guerras de especificidad, sin `!important`.

### CSS Grid nativo – `.grid`, `.grid-cols-N`, `.col-span-N`

- El antiguo grid flexbox `.flex-1`…`.flex-12` se sustituye por un sistema moderno de CSS Grid:

  ```html
  <section class="grid grid-cols-3">
    <article class="card">…</article>
    <article class="card">…</article>
    <article class="card col-span-2">spans two cells</article>
  </section>
  ```

  `.grid` establece `display: grid; gap: var(--gr-fsb)`; `.grid-cols-N` genera `grid-template-columns: repeat(N, minmax(0, 1fr))`; `.col-span-N` es simplemente `grid-column: span N`. Menos CSS, más potencia de layout, sin rarezas de colapso de márgenes.

### Container queries en `.card`

- `components/card.styl` establece `container-type: inline-size`. El diseño interno de una tarjeta responde al **ancho de la propia tarjeta**, no al del viewport: una tarjeta estrecha porque está en una barra lateral se reorganiza incluso en una página ancha.
- Junto con `:has()` para estilos según el elemento padre (p. ej., un `.alert` que contiene un enlace), esto lleva la biblioteca a la Baseline 2026.

### Utilidades de animación modernas

- `src/stylus/utilities/animations.styl` introduce:
  - Utilidades para la **View Transitions API**: `.view-transition-name-root`, `-header`, `-main`, `-footer`, `-article`, `-section`. Pon una a cada lado de una transición de página de estilo SPA y el navegador funde o transforma de forma nativa el elemento con nombre.
  - Primitivas de **animación vinculada al scroll**: `.scroll-timeline` y `.animate-on-scroll` se conectan a la API nativa `scroll-timeline-name` / `animation-timeline: view()`.
- Todo nativo, acelerado por GPU, sin runtime de JavaScript.

### Bundle &amp; controles de calidad

- Bundle compilado: **38,8&nbsp;KB sin comprimir / 7,7&nbsp;KB gzip / 6,7&nbsp;KB brotli**, por debajo de los límites de CI de 48 / 10 / 8&nbsp;KB.
- Control de axe-core en verde: cero infracciones de WCAG&nbsp;2.2 en la página de demostración.
- SBOM de CycloneDX actualizado; el flujo de publicación de npm firma el tarball v2.0.0 y le añade provenance.

### Notas de migración (v1.1.7 → v2.0.0)

- **Tokens de color.** Los nombres no cambian (`--cl-primary`, `--bg-success`, `$grey-500`, etc.), pero los valores resueltos pasan a OKLCH. El resultado visual se parece mucho a la v1.1.7, aunque no es idéntico píxel a píxel; revisa las capturas de tu sistema de diseño.
- **Sistema de grid.** Se elimina `.flex-1`…`.flex-12`. Sustitúyelo por `<div class="grid grid-cols-{N}"><div class="col-span-{M}">…`. Consulta la nueva sintaxis en [/components/#grid](/es/componentes/#grid).
- **Utilidades de espaciado.** La escala porcentual de 12 pasos (`.padding-0`…`.padding-11`, `.margin-0`…`.margin-11`) se sustituye por una escala de tallas de cinco pasos basada en rem: `xs` / `sm` / `md` / `lg` / `xl`. Así, `.padding-3` → `.padding-md` (1,62 rem), `.margin-bottom-5` → `.margin-bottom-lg` (≈ 2,62 rem). Cinco pasos cubren el mismo rango visual con un modelo mental más claro y ahorran unos 4 KB de CSS compilado. Consulta la escala completa en [/spacing/](/es/spacing/).
- **Cascade layers.** Si tenías sobrescrituras `!important` para ganar a Skeletonic, casi seguro que puedes borrarlas.

[Todas las versiones en GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Historial">

## v1.1.7 – 2026-04

La revisión de "preparación para el lanzamiento": accesibilidad, cadena de suministro, higiene del repositorio.

### Accesibilidad (WCAG 2.2) &amp; internacionalización
- **RTL con propiedades lógicas**: todas las declaraciones direccionales de `margin-`, `padding-`, `border-`, `float`, `text-align` y del posicionamiento absoluto son ahora lógicas (`margin-inline-*`, `inset-inline-*`, `text-align: start/end`, `float: inline-start/end`). Pon `<html dir="rtl">` y el eje en línea se invierte.
- **Ahora se usan los tokens de encabezado `--gr-h1`…`--gr-h6`.** Antes, las reglas `<h1>`-`<h6>` usaban una escala aparte hecha a mano y los tokens exportados tenían valores Φⁿ inservibles (h1 ≈ 29 rem).
- **`$primary` / `$secondary` oscurecidos** para un contraste AA con texto blanco en botones / badges / enlaces.
- Anillos **focus-visible** añadidos en todos los elementos interactivos.
- Contenedor **`@media (prefers-reduced-motion)`** añadido alrededor del módulo de animaciones.
- Cambio de tokens **`prefers-color-scheme: dark`** añadido.

### Build &amp; cadena de suministro
- **SBOM de CycloneDX** generado como parte del tarball de npm.
- **Presupuestos de `size-limit`** aplicados en la CI.
- **CVE-2023-44270** (salto de línea en postcss) corregido mediante `pnpm.overrides`.

## Versiones anteriores

- **v1.1.6** – limpieza interna, actualización de dependencias.
- **v1.1.5** – paleta Material añadida.
- **v1.1.0** – paleta Tachyons + refactor del grid.
- **v1.0.5** – última versión "legacy" antes de la revisión WCAG 2.2.
- **v1.0.0** – primera versión pública (2018).

Para el historial commit a commit, consulta la [página de Releases de GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
