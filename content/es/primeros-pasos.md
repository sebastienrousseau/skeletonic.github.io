---
title: "Instalar Skeletonic CSS | CDN, npm y Stylus"
description: "Instala Skeletonic CSS desde un CDN o npm. Empieza con el núcleo ligero, añade componentes de interfaz o importa y personaliza el código fuente de Stylus."
layout: page
permalink: https://skeletonic.com/es/primeros-pasos/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "instalar skeletonic, configuración de stylus, cdn css, primeros pasos"
language: es
schema_type: "TechArticle"
translation_key: "/getting-started/"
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
headline: "Instalar Skeletonic CSS"
---

Para una base CSS pequeña, [descarga Skeletonic Starter](/css/skeletonic-starter.min.css). La hoja de estilos pesa menos de 1 kB comprimida con gzip e incluye tipografía fluida, diseños adaptables y controles básicos. Las instrucciones de abajo instalan el bundle completo Core o UI.

## Elige un bundle

Empieza con el núcleo para tener un reset, tipografía fluida y diseño adaptable. Añade después la hoja de estilos UI para tener controles y componentes con estilo. Usa un enlace al CDN con HTML sencillo, o instala desde npm si quieres hojas de estilos locales y acceso al código fuente de Stylus.

## 0. Crea un proyecto inicial con la CLI

Genera una página HTML funcional y una entrada Stylus con un solo comando:

```bash
npx @sebastienrousseau/skeletonic-stylus@0.0.17 init
```

Crea `styles/index.styl` + un `index.html` funcional en el directorio actual, ambos apuntando al bundle del CDN. Abre `index.html` y ya lo tienes en marcha.

```bash
# Add a single component's source to your project tree:
npx @sebastienrousseau/skeletonic-stylus@0.0.17 add card

# List everything available:
npx @sebastienrousseau/skeletonic-stylus@0.0.17 list
```

## 1. Descargar e instalar

Puedes instalar Skeletonic con **pnpm**, **npm** o **yarn**, o cargarlo directamente desde un CDN. Si lo prefieres, también puedes alojar tú mismo los archivos de distribución.

### Desde un gestor de paquetes (recomendado)

```bash
# pnpm
pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17

# npm
npm install @sebastienrousseau/skeletonic-stylus@0.0.17

# yarn
yarn add @sebastienrousseau/skeletonic-stylus@0.0.17
```

### Desde un CDN

Si solo necesitas el CSS compilado, pon uno de estos en tu `<head>`:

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

El valor de integrity corresponde a la hoja de estilos del núcleo fijada en la versión 0.0.17 en ambos CDN. Actualízalo cuando cambies la versión del paquete.

### Otros CDN

| CDN | URL | HTTPS | Combo |
|---|---|---|---|
| **jsDelivr** | `https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css` | Sí | Sí |
| **unpkg** | `https://unpkg.com/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css` | Sí | No |

### Descarga la versión de GitHub

Descarga el tarball de npm adjunto a la [versión v0.0.17 de GitHub][release]. Contiene el CSS compilado y las fuentes de Stylus en la versión del paquete que usa esta guía.

[release]: https://github.com/sebastienrousseau/skeletonic-stylus/releases/tag/v0.0.17

### Clona el repositorio de GitHub

Clona el repositorio principal para tener todos los archivos fuente, incluidos los scripts de build:

```bash
git clone https://github.com/sebastienrousseau/skeletonic-stylus.git
cd skeletonic-stylus
pnpm install
pnpm run build
```

> **Consejo:** firma tus commits; el proyecto exige commits firmados en la CI. Usa `git commit -S -m "..."` (o configura `commit.gpgsign = true` en tu configuración global de git).

## 2. Usa el CSS compilado

El paquete npm incluye bundles precompilados en `css/`.

| Archivo | Uso | Sin comprimir / gzip / Brotli |
| --- | --- | --- |
| `core/skeletonic.min.css` | Reset, tokens y primitivas de layout | 7,36 KiB / 2,44 KiB / 2,06 KiB |
| `core/skeletonic-ui.min.css` | Controles, componentes y utilidades con estilo | 97,54 KiB / 16,47 KiB / 14,28 KiB |
| `animations/skeletonic-animations.min.css` | Keyframes con soporte de movimiento reducido | 225,47 KiB / 7,86 KiB / 4,09 KiB |

También hay bundles de fuentes y paletas en `css/`.

## 3. Úsalo desde Stylus

Instala la biblioteca y Stylus, y luego importa los puntos de entrada Stylus del paquete en la hoja de estilos de tu proyecto.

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

## 4. Cambia el color de marca

Skeletonic expone sus design tokens como **propiedades personalizadas de CSS**, así que puedes cambiar el tema sin recompilar Stylus:

```css
:root {
  --cl-primary:   oklch(0.55 0.2 250);
  --cl-secondary: oklch(0.45 0.15 200);
  --cl-tertiary:  #757c8a;
}
```

Y ya está: todos los componentes que usan el color primario lo seguirán.

## 5. Verifica la instalación

Una comprobación mínima de "¿ha funcionado?":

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

Abre el HTML en tu navegador. El encabezado escala con el viewport y la hoja de estilos UI da estilo al botón.

## 6. Qué incluye

El paquete contiene el código fuente de Stylus, las hojas de estilos compiladas, la CLI y el SBOM de CycloneDX.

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

## Preguntas frecuentes

**¿Cómo instalo Skeletonic?** Ejecuta `pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17`. O carga el CSS compilado directamente desde un CDN, sin paso de build.

**¿Necesita JavaScript?** No. La hoja de estilos del núcleo es CSS puro, sin coste en tiempo de ejecución. Los componentes funcionan sin una sola línea de JS.

**¿Está preparado para WCAG 2.2?** Skeletonic incluye estilos de foco visibles, soporte de movimiento reducido y paletas claras y oscuras.

**¿Cuánto pesa con gzip?** Skeletonic Starter pesa menos de 1 kB comprimido con gzip. El núcleo 0.0.17 pesa 2,44 KiB con gzip, y la hoja de estilos UI añade 16,47 KiB si se carga junto a él.

**¿Qué licencia usa?** Doble licencia MIT y Apache 2.0: elige la que necesite tu proyecto. Gratis para uso comercial y personal.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "¿Cómo instalo Skeletonic?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Ejecuta pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17. O carga el CSS compilado directamente desde un CDN, sin paso de build."
      }
    },
    {
      "@type": "Question",
      "name": "¿Skeletonic necesita JavaScript?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No. La hoja de estilos del núcleo es CSS puro, sin coste en tiempo de ejecución. Los componentes funcionan sin una sola línea de JavaScript."
      }
    },
    {
      "@type": "Question",
      "name": "¿Está Skeletonic preparado para WCAG 2.2?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Skeletonic incluye estilos de foco visibles, soporte de movimiento reducido y paletas claras y oscuras."
      }
    },
    {
      "@type": "Question",
      "name": "¿Cuánto pesa Skeletonic con gzip?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Skeletonic Starter pesa menos de 1 kB comprimido con gzip. El núcleo 0.0.17 pesa 2,44 KiB con gzip, y la hoja de estilos UI añade 16,47 KiB si se carga junto a él."
      }
    },
    {
      "@type": "Question",
      "name": "¿Qué licencia usa Skeletonic?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Doble licencia MIT y Apache 2.0: elige la que necesite tu proyecto. Gratis para uso comercial y personal."
      }
    }
  ]
}
</script>

[Explora los componentes →](/es/componentes/)
