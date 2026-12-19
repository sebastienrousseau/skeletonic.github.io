---
title: "Cascade layers de CSS | Skeletonic"
description: "Carga Skeletonic en una cascade layer de CSS con nombre y personalízalo con tus estilos. Con el orden de carga y ejemplos prácticos de sobrescritura."
layout: page
permalink: https://skeletonic.com/es/cascade-layers/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "cascade layers css, @layer, especificidad css, !important, sobrescribir css, sobrescribir framework"
language: "es"
schema_type: "TechArticle"
translation_key: "/cascade-layers/"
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
headline: "Cascade layers de CSS"
---

Cada regla que incluye Skeletonic está envuelta en una única [cascade layer](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer) de CSS. El `skeletonic.min.css` compilado empieza con esta declaración:

```css
@layer skeletonic.reset, skeletonic.tokens, skeletonic.layout,
       skeletonic.elements, skeletonic.components, skeletonic.utilities;
@layer skeletonic { /* …everything else… */ }
```

Dentro de la capa, el orden de la cascada sigue la pila conceptual: reset → tokens → layout → elementos → componentes → utilidades.

<hr class="hr-text" data-content="Por qué">

## Por qué importa

**Todo lo que escribas fuera de una capa gana siempre.** Eso incluye el CSS de tus componentes, tus ajustes de modo oscuro y tus estilos puntuales de página: se aplican sin trucos de especificidad, sin `!important` y sin intentar superar la especificidad de los selectores del framework.

Pruébalo. Pega esto en cualquier página que ya cargue Skeletonic:

```css
.button {
  background: hot pink;
  border-radius: 0;
}
```

La sobrescritura del botón se aplica, aunque el propio selector `.button` de Skeletonic apunte exactamente al mismo elemento. La regla sin capa gana porque **el nivel de cascada sin capa siempre está por encima de cualquier capa con nombre**.

<hr class="hr-text" data-content="Subcapas">

## Subcapas

SkeletonicLas seis subcapas de  te permiten apuntar al framework con precisión quirúrgica. Para sobrescribir solo los tokens de espaciado y dejar los componentes intactos:

```css
@layer skeletonic.tokens {
  :root {
    --gr-h1: 5rem;
    --cl-primary: hsl(280, 80%, 45%);
  }
}
```

O para publicar tu propia capa de componentes que participe en la cascada *por encima* de los componentes de Skeletonic pero *por debajo* de sus utilidades:

```css
@layer skeletonic, app-components, skeletonic.utilities;

@layer app-components {
  .my-card { /* … */ }
}
```

<hr class="hr-text" data-content="Compatibilidad con navegadores">

## Compatibilidad con navegadores

Las cascade layers son una función de 2022. Soporte Baseline: Chrome 99, Firefox 97, Safari 15.4. **Todos los navegadores evergreen y las versiones de Safari de los dos últimos años admiten capas.** El `.browserslistrc` de Skeletonic apunta a `> 0.5%, last 2 versions, Firefox ESR, not dead`, y todos ellos admiten `@layer`.

En el caso improbable de que necesites dar soporte a un navegador antiguo, un navegador sin soporte verá las reglas de Skeletonic con su especificidad natural: las reglas se siguen aplicando, solo que no puedes sobrescribirlas con CSS sin capa. Es una degradación elegante, no una rotura.

[Lee la especificación de @layer en MDN ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer) · [Design tokens →](/es/tokens/) · [Explora los componentes →](/es/componentes/)
