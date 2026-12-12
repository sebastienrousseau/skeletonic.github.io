---
title: "Registro de cambios"
description: "Notas de version de Skeletonic Stylus, con v2.0.0 en detalle."
layout: page
permalink: https://skeletonic.com/es/registro-de-cambios/
author: Sebastien Rousseau
language: es
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic changelog, notas de version, v2.0.0, semver"
name: "Skeletonic Stylus"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.svg"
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
software_version: "3.0.0"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "About"
nav_1_url: "/about/index.html"
nav_cta_label: "Get in touch"
nav_cta_url: "/contact/index.html"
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
---

> **Translation note (2026-04-30).** v2.0.0 adds RTL support and a refreshed
> 2026 framework comparison. The English source is the canonical reference
> while these translations catch up. See <https://skeletonic.com/about/> ·
> <https://skeletonic.com/components/> · <https://skeletonic.com/benchmarks/>.

## v2.0.0 — 2026-04 (actual)

El pase de "preparacion para release": a11y, cadena de suministro, higiene del repositorio.

### Accesibilidad (WCAG 2.2)
- **`$primary` oscurecido** a `hsl(210, 100%, 42%)` para contraste AA
  contra texto blanco en botones / insignias / enlaces.
- **`$secondary` oscurecido** a `hsl(195, 100%, 33%)`.
- Se anadieron **anillos focus-visible** en cada elemento interactivo.
- Se anadio envoltorio **`@media (prefers-reduced-motion)`** alrededor del
  modulo de animaciones.
- Se anadio intercambio de tokens con **`prefers-color-scheme: dark`**.
- Se anadio mixin **target-size(24px)** para satisfacer WCAG 2.2 SC 2.5.8.
- Se anadieron helpers **focus-not-obscured** de scroll-margin para encabezados fijos.

### Build y cadena de suministro
- **Capas de cascada** — cada bloque ahora vive en
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **SBOM CycloneDX** generado como parte del tarball npm.
- **Presupuestos `size-limit`** aplicados en CI: limite de 8 KB gzipped en la
  hoja de estilos principal.
- **CVE-2023-44270** (retorno de linea en postcss) parcheado via `pnpm.overrides`.
- Procedencia + firma en el workflow de publicacion npm
  (`--provenance --access public`).
- Se elimino el plugin archivado `stylelint-a11y` de la configuracion de lint.

### Higiene del repositorio y paquete para consumidores
- Se elimino el directorio legacy `package/`; `dist/` es ahora la unica
  fuente de verdad para los consumidores.
- README reescrito para reflejar las rutas de instalacion de v2.0.0.
- `dist/` se commitea; `debug/` se genera y se incluye en gitignore.
- Nuevo `.github/workflows/npm-publish.yml` dirigido por tags.

### Correcciones de errores (P0)
- **Regresion del selector padre `row $:after`** — se reemplazo el `$`
  erroneo por `&` en `src/stylus/components/_grid.styl`.
- **`.alternate`** aplicaba por error `animation-direction: reverse`
  en lugar de `alternate`.
- **Namespacing de `.alert-*`** — `.alert.success` → `.alert.alert-success`
  para evitar colisiones con clases de estado.

[Notas completas de la version v2.0.0 en GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Historial">

## Versiones anteriores

- **v1.1.6** — limpieza interna, actualizaciones de dependencias.
- **v1.1.5** — se anadio la paleta Material.
- **v1.1.0** — paleta Tachyons + refactorizacion de la cuadricula.
- **v1.0.5** — ultima release "legacy" antes del barrido WCAG 2.2.
- **v1.0.0** — release publica inicial (2018).

Para un historial commit-a-commit, consulta la
[pagina de Releases en GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
