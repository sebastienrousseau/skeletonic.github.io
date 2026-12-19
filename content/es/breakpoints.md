---
title: "Breakpoints CSS adaptables | Skeletonic"
description: "Mira cómo se adapta el contenedor de Skeletonic CSS a los tamaños de viewport y qué breakpoints usar cuando tu contenido necesita otro diseño."
layout: page
permalink: https://skeletonic.com/es/breakpoints/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "breakpoints css, diseño adaptable, mobile first, container queries, breakpoints em"
language: "es"
schema_type: "TechArticle"
translation_key: "/breakpoints/"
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
headline: "Breakpoints CSS adaptables"
---

Empieza con un `.container` para un ancho de página legible. Skeletonic ajusta el contenedor a medida que crece el viewport, de los teléfonos a las pantallas grandes. Usa la referencia de abajo cuando un diseño necesite un breakpoint propio.

<hr class="hr-text" data-content="Por qué">

## ¿Por qué tantos?

Por dos motivos:

1. **No existe un único breakpoint "correcto"** para todos los proyectos. Las container queries modernas por fin lo resuelven a nivel de componente, pero el contenedor de la página sigue teniendo que elegir un ancho. Con 38 pasos pequeños, una mala elección es menos mala que con 4 grandes.
2. **Las consultas basadas en `em` se adaptan a las preferencias del usuario.** Cada consulta es relativa a `em`: quien haya puesto su tamaño de fuente raíz en 24 px obtiene umbrales mayores automáticamente, así que el diseño se recoloca cuando *su* texto necesita más espacio, no cuando tu diseñador creyó que lo necesitaría.

<hr class="hr-text" data-content="Uso">

## No tienes que pensar en ellos

Los 38 pasos son un valor por defecto que `.container` usa internamente. Si escribes el CSS de tus propios componentes, prefiere las **container queries** para la adaptabilidad a nivel de componente: ya son Baseline (Chrome 105+, Safari 16+, Firefox 110+):

```css
.card {
  container-type: inline-size;
}

@container (min-width: 30em) {
  .card { padding: 2rem; }
}
```

Para la adaptabilidad a nivel de página, los breakpoints estándar que usan la mayoría de los equipos son `48em` (≈ 768 px, tableta en vertical), `64em` (≈ 1024 px, portátil) y `80em` (≈ 1280 px, escritorio). La escala de 38 pasos de Skeletonic cubre todos ellos, y también los huecos entre ellos.

<hr class="hr-text" data-content="Rango">

## El rango completo

El umbral más bajo es `13.75em` (220 px: teléfonos básicos, vistas de detalle en relojes inteligentes). El más alto es `480em` (7680 px: proyección 8K o pantallas publicitarias). Entre ambos, todo tamaño razonable de viewport web tiene al menos un paso que le corresponde.

Si necesitas revisar la escala exacta, se genera con un único bucle `for` en [`src/stylus/layout/media-queries.styl`](https://github.com/sebastienrousseau/skeletonic-stylus/blob/main/src/stylus/layout/media-queries.styl).

[Introducción a las container queries (MDN) ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) · [Cascade layers →](/es/cascade-layers/) · [Explorar componentes →](/es/componentes/)
