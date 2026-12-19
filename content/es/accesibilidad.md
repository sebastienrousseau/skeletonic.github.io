---
title: "Skeletonic CSS: accesibilidad y funciones de WCAG 2.2"
description: "Cómo gestiona Skeletonic el foco de teclado, el contraste, los enlaces de salto, el movimiento reducido y los temas claro y oscuro, y qué debes probar aún."
layout: page
permalink: https://skeletonic.com/es/accesibilidad/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "wcag 2.2, accesibilidad, foco visible, enlace de salto, prefers-reduced-motion, contraste"
language: es
schema_type: "TechArticle"
translation_key: "/accessibility/"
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
headline: "Accesibilidad en Skeletonic CSS"
---

Empieza con HTML semántico. Skeletonic aporta estilos de foco visibles, soporte de movimiento reducido y propiedades lógicas de CSS para diseños de derecha a izquierda. Usa las comprobaciones de abajo para verificar los colores, las etiquetas y el comportamiento con teclado de las páginas que construyas.

<hr class="hr-text" data-content="Listo para usar">

## Funciones de accesibilidad

| Criterio WCAG 2.2 | Qué aporta la biblioteca | Cómo verificarlo |
|---|---|---|
| **1.4.3 Contraste (mínimo) – AA** | `--cl-primary` y `--cl-secondary` oscurecidos hasta ≥ 4,5:1 sobre blanco | DevTools → comprobador de contraste |
| **1.4.11 Contraste no textual – AA** | Bordes de formularios, botones y badges, todos ≥ 3:1 | Igual |
| **2.4.7 Foco visible – AA** | Todo elemento enfocable tiene un anillo `:focus-visible` (amarillo sobre fondos oscuros, azul sobre claros) | `Tab` por cualquier página |
| **2.4.11 Foco no oculto – AA (nuevo en 2.2)** | Cabecera fija con altura reducida + scroll-margin para el foco | `Tab` más allá de la cabecera fija |
| **2.5.8 Tamaño del objetivo – AA (nuevo en 2.2)** | Botones / enlaces: área táctil ≥ 24×24 px CSS | Modelo de caja en DevTools |
| **1.4.12 Espaciado del texto – AA** | Todos los elementos respetan los ajustes de line-height / letter-spacing del usuario | Sobrescribir en DevTools |
| **2.3.3 Animación desde interacciones – AAA** | Todas las clases de animación están envueltas en `@media (prefers-reduced-motion: no-preference)` | Reducir movimiento en el sistema operativo |
| **1.4.10 Reajuste del contenido – AA** | El diseño funciona a 320 px sin desplazamiento horizontal | Viewport estrecho en DevTools |
| **Modo oscuro** | `prefers-color-scheme: dark` cambia los tokens automáticamente | Modo oscuro del sistema operativo |
| **RTL & propiedades lógicas (3.1.2 / 1.4.10)** | Todo el CSS direccional usa `margin-inline-*`, `padding-inline-*`, `border-inline-*`, `inset-inline-*`, `text-align: start/end`. Las barras laterales, los subrayados de enlaces y las franjas de acento de los bloques de código se invierten con `<html dir="rtl">` | `<html dir="rtl">` activado |
| **`forced-colors: active`** (modo de alto contraste de Windows) | Cada regla de foco tiene un contorno de respaldo `CanvasText`. No desaparece ningún contenido en el modo de alto contraste | Edge → Configuración → Alto contraste |

<hr class="hr-text" data-content="Mixins">

## Stylus mixins que puedes activar

Si compilas desde el código fuente, tienes estos mixins disponibles en `src/stylus/utilities/mixins.styl`:

| Mixin | Uso |
|---|---|
| `focus-ring()` | Anillo de foco de alto contraste que respeta `:focus-visible` |
| `visually-hidden()` | Texto solo para lectores de pantalla que sigue siendo enfocable |
| `skip-link()` | Ancla que se hace visible al recibir el foco |
| `reduced-motion()` | Envuelve cualquier bloque en `prefers-reduced-motion: no-preference` |
| `forced-colors()` | Ajustes para el modo de alto contraste de Windows |
| `target-size(24px)` | Amplía cualquier elemento clicable hasta un objetivo táctil mínimo |

Ejemplo:

```stylus
// Apply a strong focus ring on a custom button
.my-button
    focus-ring()
    target-size(28px)
```

<hr class="hr-text" data-content="Enlace de salto">

## El helper de enlace de salto

Ponlo **lo primero dentro de `<body>`**:

```html
<a href="#main-content" class="skip-link">Skip to main content</a>
```

La clase **no** está en la hoja de estilos del núcleo (así el peso de la página no cambia); es un fragmento de 4 líneas que compones tú o el mixin `skip-link()` incluido. Este sitio lo usa: pon el foco en la página y pulsa Tab para verlo aparecer arriba a la izquierda.

<hr class="hr-text" data-content="RTL">

## RTL listo para usar

Pon `dir="rtl"` en `<html>` (o en cualquier subárbol) y el eje en línea se invierte sin que añadas ni una línea de CSS:

```html
<html lang="ar" dir="rtl">
  …
  <body>
    <a href="#main" class="skip-link">تخطي إلى المحتوى</a>
    …
  </body>
</html>
```

Lo que se invierte solo: paddings, márgenes, bordes, alineación de formularios y tablas, la barra lateral fuera de pantalla del menú hamburguesa en `components/navbar.styl`, y los 12 subrayados animados `.link-1`…`.link-12` (estos conservan de forma explícita su semántica "desde el inicio" / "desde el final" en RTL mediante un bloque de sobrescritura `[dir="rtl"]` en `elements/link-effects.styl`). Lo que no se invierte: los bloques `<code>` y `<pre>`, que mantienen `direction: ltr` porque el código se escribe por convención de izquierda a derecha.

<hr class="hr-text" data-content="Encabezados personalizables">

## Encabezados personalizables mediante `--gr-h1`…`--gr-h6`

La v2.0.0 conecta las reglas `<h1>`–`<h6>` a propiedades personalizadas de CSS en tiempo de ejecución, para que puedas cambiar la tipografía sin recompilar Stylus. Los valores por defecto siguen una proporción de 1,27 (tercera menor):

```css
:root {
  --gr-h1: 4.2rem;
  --gr-h2: 3.3rem;
  --gr-h3: 2.6rem;
  --gr-h4: 2.0rem;
  --gr-h5: 1.6rem;
  --gr-h6: 1.3rem;
}
```

Sobrescríbelos en cualquier ancestro:

```css
.my-section {
  --gr-h1: 3.0rem;  /* tighter for an in-page hero */
  --gr-h2: 2.4rem;
}
```

Las alturas de línea siguen el mismo patrón: `--gr-lh-h1` … `--gr-lh-h6`.

<hr class="hr-text" data-content="Verificación">

## Verificar tus propias páginas

La biblioteca incluye un script `a11y-test.mjs` en `scripts/` que ejecuta [axe-core](https://github.com/dequelabs/axe-core) contra cada URL que le pases.

```bash
node scripts/a11y-test.mjs https://example.com
```

La CI ejecuta este script contra la página de muestra `dist/index.html` en cada push.

[Lee sobre la versión v2.0.0 →](/es/registro-de-cambios/) · [Ver la página de seguridad →](/es/seguridad/)
