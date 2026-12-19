---
title: "Clases de utilidad CSS | Skeletonic"
description: "Clases de utilidad y selectores de atributo de Skeletonic CSS para layout, flex, espaciado, alineación y visibilidad, con ejemplos HTML prácticos."
layout: page
permalink: https://skeletonic.com/es/utilities/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "utilidades css, selector de atributo, atributos data html, utilidades flex, utilidades de texto, clases css o atributos"
language: "es"
schema_type: "TechArticle"
translation_key: "/utilities/"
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
headline: "Clases de utilidad CSS"
---

Recurre a una utilidad cuando un elemento necesita un pequeño ajuste de layout. Skeletonic ofrece sintaxis de clase y de atributo para muchas utilidades comunes. La referencia de abajo muestra qué forma admite cada utilidad.

```html
<div class="center flex justify-center">…</div>
<div center flex justify-center>…</div>
```

Ambos selectores salen del mismo código fuente de Stylus y producen las mismas reglas CSS. Elige el que tu equipo lea mejor. La forma de atributo es especialmente cómoda en HTML escrito a mano y en marcado generado por IA, donde las comillas extra de `class=" "` añaden ruido visual.

<hr class="hr-text" data-content="Layout">

## Layout

| Clase | Atributo | Efecto |
|---|---|---|
| `.centered` | `[centered]` | Posición fija centrada (50 %, 50 %) |
| `.center` | `[center]` | Columna flex, elementos + contenido centrados |
| `.left` | `[left]` | Columna flex, elementos + contenido en flex-start |
| `.right` | `[right]` | Columna flex, elementos + contenido en flex-end |

## Flexbox

| Clase | Atributo | Efecto |
|---|---|---|
| `.flex` | `[flex]` | `display: flex` |
| `.justify-start` | `[justify-start]` | `justify-content: flex-start` |
| `.justify-center` | `[justify-center]` | `justify-content: center` |
| `.justify-end` | `[justify-end]` | `justify-content: flex-end` |
| `.align-start` | `[align-start]` | `align-items: flex-start` |
| `.align-center` | `[align-center]` | `align-items: center` |
| `.align-end` | `[align-end]` | `align-items: flex-end` |
| `.direction-vertical` | `[direction-vertical]` | `flex-direction: column` |
| `.direction-horizontal` | `[direction-horizontal]` | `flex-direction: row` |

## Alineación de texto & mayúsculas

| Clase | Atributo | Efecto |
|---|---|---|
| `.text-start`, `.text-left` | – | `text-align: start` (compatible con RTL) |
| `.text-center` | – | `text-align: center` |
| `.text-end`, `.text-right` | – | `text-align: end` (compatible con RTL) |
| `.text-uppercase`, `.uppercase` | `[uppercase]` | `text-transform: uppercase` |
| `.text-lowercase`, `.lowercase` | `[lowercase]` | `text-transform: lowercase` |
| `.capitalized` | `[capitalized]` | `text-transform: capitalize` |
| `.italic` | `[italic]` | `font-style: italic` |

## Tamaño

| Clase | Atributo | Efecto |
|---|---|---|
| `.size-full-width` | – | `width: 100%` |
| `.size-full-height` | – | `min-height: 100vh` |
| `.size-full` | – | ambos: viewport completo |

## Reset de caja

| Clase | Atributo | Efecto |
|---|---|---|
| `.nomargin` | `[nomargin]` | `margin: 0` |
| `.nopadding` | `[nopadding]` | `padding: 0` |

## Radio de borde

Todos los valores usan la constante de la proporción áurea (`var(--gr) ≈ 1.62rem`).

| Clase | Atributo | Efecto |
|---|---|---|
| `.radius` | `[radius]` | Las cuatro esquinas redondeadas |
| `.radius-top` | `[radius-top]` | Solo las dos esquinas superiores |
| `.radius-bottom` | `[radius-bottom]` | Solo las dos esquinas inferiores |

## Visibilidad

| Clase | Atributo | Efecto |
|---|---|---|
| `.hidden` | `[hidden]` | `display: none` (también coincide con el atributo nativo de HTML `hidden`) |

## Espaciado: físico y lógico

Las utilidades de espaciado siguen una escala áurea de cinco pasos (`xs`, `sm`, `md`, `lg`, `xl`). Consulta [la escala de espaciado](/es/spacing/) para el valor de cada paso. Las formas lógicas (`-start`, `-end`) se invierten solas en `<html dir="rtl">`.

```text
.padding-{size}            .margin-{size}
.padding-top-{size}        .margin-top-{size}
.padding-bottom-{size}     .margin-bottom-{size}

.padding-start-{size}      .margin-start-{size}     ← logical (RTL-aware)
.padding-end-{size}        .margin-end-{size}       ← logical (RTL-aware)
                           .margin-auto             ← centring helper
```

Donde `{size}` es `xs` / `sm` / `md` / `lg` / `xl`. Así, `.padding-start-md` produce `padding-inline-start: 1.62rem` y se invierte solo a `padding-inline-end` cuando la dirección de escritura del contenedor es RTL.

## Grupo / clearfix

| Clase | Efecto |
|---|---|
| `.group` | Añade un pseudoelemento clearfix `::after` |

<hr class="hr-text" data-content="¿Por qué ambos?">

## ¿Por qué selectores de clase **y** de atributo?

Tres motivos:

1. **Legibilidad al escribir.** `<div center flex>` es más corto y se lee más rápido que `<div class="center flex">`. En páginas con muchos elementos basados en utilidades, la forma de atributo deja `class` libre para clases de estado semánticas.
2. **HTML generado por IA.** Los LLM producen atributos con más fiabilidad que largas listas de `class=" "`. En los atributos es más difícil cometer erratas.
3. **Sin coste en tiempo de ejecución.** Ambas formas se compilan a los mismos selectores en las mismas reglas CSS: sin JavaScript, sin opciones de preprocesador. Elige una, o las dos, y mézclalas libremente.

Los selectores de atributo son HTML válido: son *atributos data personalizados* en el sentido de HTML5. Se muestran bien, sobreviven a `outerHTML` y no generan avisos del validador.

[Ver design tokens →](/es/tokens/) · [Escala de espaciado →](/es/spacing/) · [Cascade layers →](/es/cascade-layers/)
