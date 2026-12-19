---
title: "Design tokens CSS y propiedades personalizadas | Skeletonic"
description: "Personaliza los colores, la tipografía, el espaciado y el foco de Skeletonic CSS con propiedades personalizadas de CSS, y limita los cambios a una sola sección."
layout: page
permalink: https://skeletonic.com/es/tokens/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "propiedades personalizadas css, design tokens, tema, modo oscuro, variables css, cambiar tema"
language: "es"
schema_type: "TechArticle"
translation_key: "/tokens/"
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
headline: "Design tokens CSS y propiedades personalizadas"
---

Cambia tu tema con CSS. Skeletonic expone sus design tokens como propiedades personalizadas. Defínelas en `:root` para toda la página o en una sola sección para dar estilo a esa parte de tu sitio.

```css
.my-section {
  --cl-primary: oklch(0.55 0.20 280);   /* purple */
  --gr-h1: 3.6rem;
}
```

Todo componente que resuelve estos tokens a través de la cascada recoge la sobrescritura automáticamente.

> **OKLCH desde la v2.0.** Todos los tokens de marca, estado y gris se definen en [oklch()](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch): contraste perceptualmente uniforme, soporte nativo de gama amplia (P3) y un único espacio de color que se comporta igual bajo `prefers-color-scheme: dark`.

<hr class="hr-text" data-content="Marca">

## Colores de marca y de estado

Haz clic en cualquier muestra para copiar el nombre del token. Pasa el cursor por encima para ver el valor real según la paleta y el esquema de color actuales.

<style>
  .token-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(11rem, 1fr));
    gap: .75rem;
    margin: 1rem 0 1.5rem;
    padding: 0;
    list-style: none;
  }
  .prose .token-grid > li { margin: 0; }
  .token-grid .token-card {
    display: grid;
    grid-template-columns: 1fr;
    justify-content: stretch;
    align-content: start;
    align-items: start;
    gap: .375rem;
    inline-size: 100%;
    min-block-size: 0;
    padding: .875rem;
    border: 1px solid var(--line-soft);
    border-radius: .625rem;
    background: var(--surface);
    color: var(--ink);
    font: inherit;
    line-height: 1.3;
    text-align: start;
    cursor: pointer;
  }
  .token-grid .token-card:hover { border-color: color-mix(in oklch, var(--swatch) 65%, var(--line-soft)); }
  .token-swatch {
    block-size: 3rem;
    border: 1px solid color-mix(in oklch, var(--swatch) 40%, transparent);
    border-radius: .375rem;
    background: var(--swatch);
  }
  .token-name { font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; font-size: .8125rem; font-weight: 600; overflow-wrap: anywhere; }
  .token-use { color: var(--ink-muted); font-size: .75rem; line-height: 1.4; }
  .token-card[data-token="--cl-primary"] { --swatch: var(--cl-primary); }
  .token-card[data-token="--cl-secondary"] { --swatch: var(--cl-secondary); }
  .token-card[data-token="--cl-success"] { --swatch: var(--cl-success); }
  .token-card[data-token="--cl-info"] { --swatch: var(--cl-info); }
  .token-card[data-token="--cl-warning"] { --swatch: var(--cl-warning); }
  .token-card[data-token="--cl-danger"] { --swatch: var(--cl-danger); }
  .token-card[data-token="--cl-grey-300"] { --swatch: var(--cl-grey-300); }
  .token-card[data-token="--cl-grey-700"] { --swatch: var(--cl-grey-700); }
</style>
<ul class="token-grid" data-token-grid>
  <li><button type="button" class="token-card" data-token="--cl-primary" aria-label="Copiar --cl-primary"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-primary</span><span class="token-use">Botones primarios, badges, enlaces</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-secondary" aria-label="Copiar --cl-secondary"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-secondary</span><span class="token-use">Botones secundarios, acento de código</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-success" aria-label="Copiar --cl-success"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-success</span><span class="token-use">Alerta de éxito, <code>code.success</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-info" aria-label="Copiar --cl-info"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-info</span><span class="token-use">Alerta informativa, <code>.alert-info</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-warning" aria-label="Copiar --cl-warning"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-warning</span><span class="token-use">Alerta de aviso, <code>code.warning</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-danger" aria-label="Copiar --cl-danger"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-danger</span><span class="token-use">Alerta de error, <code>.input-error</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-grey-300" aria-label="Copiar --cl-grey-300"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-grey-300</span><span class="token-use">Bordes, separadores</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-grey-700" aria-label="Copiar --cl-grey-700"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-grey-700</span><span class="token-use">Texto sobre superficie clara</span></button></li>
</ul>

Cada color tiene un token de fondo asociado (`--bg-primary`, `--bg-secondary`, …) para superficies tintadas.

## Superficie y texto

| Token | Claro por defecto | Oscuro por defecto |
|---|---|---|
| `--background-color` | `#ffffff` | `#0d0d10` |
| `--foreground-color` | `#000000` | `#f5f5f7` |
| `--focus-ring-color` | `var(--link-color, #007aff)` | `var(--link-color, #4ea1ff)` |

Los valores oscuros se aplican automáticamente dentro de `@media (prefers-color-scheme: dark)`. `color-scheme: light dark` se declara en `:root`, así que los controles de formulario nativos y las barras de desplazamiento también cambian.

## Escala de grises (10 pasos)

`--cl-grey-100` … `--cl-grey-1000`: escala de un solo tono para bordes, sombras y fondos neutros.

## Colores de enlace

| Token | Por defecto | Cuándo |
|---|---|---|
| `--link-color` | azul de marca | Color de enlace por defecto |
| `--link-color-active` | rojo | `:active` (estado) |
| `--link-color-focus` | rojo | `:focus-visible` (base del anillo) |
| `--link-color-hover` | rojo | `:hover` (estado) |
| `--link-color-visited` | morado | `:visited` |

<hr class="hr-text" data-content="Tipografía">

## Escala tipográfica

| Token | Por defecto | Notas |
|---|---|---|
| `--gr-fsb` | `1.62rem` | Cuerpo grande |
| `--gr-fsl` | `2.01rem` | Cuerpo extragrande |
| `--gr-fsm` | `1.62rem` | Cuerpo mediano |
| `--gr-fss` | `1.23rem` | Cuerpo pequeño |

## Escala de encabezados (usada por `<h1>`–`<h6>`)

Estos son los tokens que de verdad controlan el tamaño de los encabezados en la v2.0.0: defínelos en cualquier ancestro para cambiar la tipografía.

| Token | Por defecto |
|---|---|
| `--gr-h1` | `4.2rem` |
| `--gr-h2` | `3.3rem` |
| `--gr-h3` | `2.6rem` |
| `--gr-h4` | `2.0rem` |
| `--gr-h5` | `1.6rem` |
| `--gr-h6` | `1.3rem` |

La escala por defecto usa una proporción de 1,27 (tercera menor), elegida por el ritmo visual en todos los tamaños, no por la pureza de Φⁿ.

## Alturas de línea

Tokens de altura de línea para cuerpo y encabezados, emparejados con los tokens de tamaño de arriba:

`--gr-lh`, `--gr-lhl`, `--gr-lhm`, `--gr-lhs`, `--gr-lh-h1`, `--gr-lh-h2`, `--gr-lh-h3`, `--gr-lh-h4`, `--gr-lh-h5`, `--gr-lh-h6`.

<hr class="hr-text" data-content="Constantes">

## Constantes de la proporción áurea

Se usan en la escala de espaciado, las utilidades de radio y en cualquier sitio que necesite una proporción "natural".

| Token | Valor | Uso |
|---|---|---|
| `--gr` | `1.62` | Φ (la proporción áurea) |
| `--gr-large` | `0.62` | 1/Φ |
| `--gr-medium` | `0.50` | punto medio entre `gr-small` y `gr-large` |
| `--gr-small` | `0.38` | 1 − 1/Φ |

[Lee sobre los componentes →](/es/componentes/) · [Ver las clases de utilidad →](/es/utilities/) · [Escala de espaciado →](/es/spacing/)
