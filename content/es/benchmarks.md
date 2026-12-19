---
title: "Benchmarks de tamaño de bundles CSS | Skeletonic"
description: "Compara los tamaños minificado, gzip y Brotli de los bundles en los benchmarks fechados de frameworks CSS y reproduce las mediciones con los archivos del CDN."
layout: page
permalink: https://skeletonic.com/es/benchmarks/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "tamaño framework css, benchmark brotli, tamaño tailwind v4, tamaño pico css, tamaño bulma, tamaño bootstrap, tamaño skeletonic stylus"
language: "es"
schema_type: "TechArticle"
translation_key: "/benchmarks/"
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
headline: "Benchmarks de tamaño de bundles CSS"
---

<style>
  .calc-row { display: flex; flex-wrap: wrap; align-items: center; gap: 1.5rem; }
  .calc-field { flex: 1; min-inline-size: 200px; }
  .calc-label { display: block; margin-block-end: .5rem; font-weight: 600; }
  .calc-input { inline-size: 100%; padding: .5rem; border: 1px solid var(--line-soft); border-radius: .375rem; background: var(--surface); color: var(--ink); }
</style>

El tamaño del bundle depende de lo que cargues. Este benchmark registra los tamaños minificado, gzip y Brotli de los bundles del CDN seleccionados el 30 de abril de 2026. Los comandos de abajo te permiten repetir las mediciones con las versiones que vayas a publicar. Para los tamaños actuales del núcleo y la interfaz de Skeletonic, consulta la [guía de instalación](/es/primeros-pasos/).

<hr class="hr-text" data-content="Calculadora">

## Medir Skeletonic Starter

[Descarga exactamente la hoja de estilos Starter](/css/skeletonic-starter.min.css). Ejecuta este comando desde la carpeta donde la guardaste. Cuenta los bytes tras comprimir con gzip en el nivel 9 y omite el nombre del archivo y la marca de tiempo de la cabecera gzip.

```sh
gzip -n -9 -c skeletonic-starter.min.css | wc -c
```

El resultado mide la hoja de estilos Starter. La tabla de abajo recoge los bundles más antiguos del benchmark con sus versiones originales.

## Calculadora en vivo de ancho de banda &amp; ahorro

Elige un framework de la competencia y estima el ancho de banda que Skeletonic ahorra a tus usuarios en todo tu sitio.

<div class="calc-card" id="frameworkCalc">
  <div class="calc-row">
    <div class="calc-field">
      <label for="calcFramework" class="calc-label">Comparar con:</label>
      <select id="calcFramework" class="calc-input">
        <option value="bootstrap" selected>Bootstrap 5.3 (30,9 KB gzip)</option>
        <option value="tailwind">Tailwind Play CDN (123,1 KB gzip)</option>
        <option value="bulma">Bulma 1.0 (64,9 KB gzip)</option>
        <option value="pico">Pico CSS 2.1 (11,6 KB gzip)</option>
      </select>
    </div>
    <div class="calc-field">
      <label for="calcPages" class="calc-label">Páginas vistas al mes (miles):</label>
      <input type="number" id="calcPages" value="50" min="1" max="100000" class="calc-input">
    </div>
  </div>
  <div class="calc-grid">
    <div class="calc-stat">
      <div class="calc-stat-val" id="calcSavedBytes">1,1 GB</div>
      <div class="calc-stat-lbl">Ancho de banda ahorrado al mes</div>
    </div>
    <div class="calc-stat">
      <div class="calc-stat-val" id="calcSavedPercent">75 % más ligero</div>
      <div class="calc-stat-lbl">Reducción de carga</div>
    </div>
  </div>
</div>

<hr class="hr-text" data-content="Resultados">

## Tamaños de los bundles: bytes devueltos por `wc -c`

| Framework | Versión | Sin comprimir | gzip −9 | brotli −q 11 |
|---|---|---:|---:|---:|
| **Skeletonic** | 2.0.0 | **40,567** | **7,981** | **6,916** |
| Pico CSS | 2.1.1 | 83,319 | 11,651 | 10,098 |
| Bootstrap | 5.3.8 | 232,111 | 30,887 | 22,970 |
| Bulma | 1.0.4 | 677,931 | 64,854 | 36,338 |
| Beer CSS | 4.0.21 | 90,191 | 16,985 | 14,748 |
| Tailwind Play CDN (JS) | última | 407,279 | 123,126 | 104,668 |
| Open Props *(solo tokens)* | 1.7.23 | 29,566 | 7,682 | 6,250 |
| Shoelace `themes/light.css` *(solo tokens)* | 2.20.1 | 19,536 | 4,179 | 3,180 |

Todas las cifras están en bytes. **Brotli** es lo que sirven los CDN de producción por HTTPS en 2026: esa es la fila que importa para la transferencia real.

<hr class="hr-text" data-content="Qué se midió">

## Qué se midió

| Leyenda | URL |
|---|---|
| Skeletonic | `https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/core/skeletonic.min.css` |
| Pico CSS | `https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css` |
| Bootstrap | `https://cdn.jsdelivr.net/npm/bootstrap@5.3/dist/css/bootstrap.min.css` |
| Bulma | `https://cdn.jsdelivr.net/npm/bulma@1/css/bulma.min.css` |
| Beer CSS | `https://cdn.jsdelivr.net/npm/beercss@latest/dist/cdn/beer.min.css` |
| Tailwind Play CDN | `https://cdn.tailwindcss.com` |
| Open Props | `https://cdn.jsdelivr.net/npm/open-props@latest/open-props.min.css` |
| Shoelace | `https://cdn.jsdelivr.net/npm/@shoelace-style/shoelace@latest/dist/themes/light.css` |

<hr class="hr-text" data-content="Salvedades">

## Leer las cifras con honestidad

- **Open Props** y **Shoelace `themes/light.css`** son bibliotecas de tokens, no frameworks de componentes. Te dan design tokens al estilo de `--cl-*`; cada componente lo sigues escribiendo tú. Presentarlas como "más pequeñas" sin ese contexto es engañoso: no resuelven el mismo problema que Skeletonic, Bootstrap, Bulma o Pico.

- **Tailwind Play CDN** (`cdn.tailwindcss.com`) es un shim de JavaScript que compila clases de utilidad en tiempo de ejecución. Los 407 KB sin comprimir / 123 KB gzip / 105 KB brotli son el bundle **JS**, no CSS. Un build de producción de Tailwind v4 se purga y suele quedar muy por debajo de 10 KB gzip, pero solo si has añadido el pipeline de build Oxide que Skeletonic se diseñó para evitar. **Si quieres CSS sin JS y sin toolchain, Tailwind Play CDN es la única opción de Tailwind, y es la carga más pesada de esta tabla por un orden de magnitud.**

- Las cifras de **Bootstrap** de arriba son solo CSS. El `bootstrap.bundle.min.js` completo (Popper + Bootstrap JS, necesario para modales / desplegables / tooltips) añade **≈ 81 KB gzip** más. Skeletonic incluye **cero** JS.

- **Bulma** lo incluye todo por defecto. Un build modular de Bulma es mucho más pequeño, pero de nuevo te exige un pipeline de Sass.

- **Pico CSS** es el competidor sin paso de build más cercano en la misma categoría de peso. Pico es *classless*: solo HTML semántico, sin sistema de grid, sin clases de utilidad y con poco margen de personalización. Skeletonic se basa en clases; otro equilibrio ergonómico, con un peso similar.

- **Skeletonic 2.0.0** incorpora el refactor RTL de la v2.0.0 (95 declaraciones de propiedades lógicas, 19 sobrescrituras `[dir="rtl"]`). El bundle anterior a RTL pesaba ≈ 7,5 KB gzip: es la cifra histórica que quizá veas en documentación antigua.

<hr class="hr-text" data-content="Reproducir">

## Reprodúcelo en 30 segundos

```bash
mkdir -p /tmp/skel-bench && cd /tmp/skel-bench

curl -sL "https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/core/skeletonic.min.css" -o skeletonic.css
curl -sL "https://cdn.jsdelivr.net/npm/bootstrap@5.3/dist/css/bootstrap.min.css"                                   -o bootstrap.css
curl -sL "https://cdn.jsdelivr.net/npm/bulma@1/css/bulma.min.css"                                                  -o bulma.css
curl -sL "https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css"                                           -o pico.css
curl -sL "https://cdn.jsdelivr.net/npm/open-props@latest/open-props.min.css"                                       -o open-props.css
curl -sL "https://cdn.jsdelivr.net/npm/beercss@latest/dist/cdn/beer.min.css"                                       -o beer.css
curl -sL "https://cdn.tailwindcss.com"                                                                              -o tailwind.css
curl -sL "https://cdn.jsdelivr.net/npm/@shoelace-style/shoelace@latest/dist/themes/light.css"                      -o shoelace.css

printf '%-14s %10s %10s %10s\n' FILE RAW GZIP BROTLI
for f in *.css; do
  printf '%-14s %10d %10d %10d\n' "$f" \
    "$(wc -c < "$f")" \
    "$(gzip -9c "$f" | wc -c)" \
    "$(brotli -q 11 -c "$f" | wc -c)"
done
```

Si no tienes `brotli` en tu sistema, instálalo: `brew install brotli` en macOS, `apt-get install brotli` en Debian/Ubuntu. Las cifras de la tabla de arriba son exactamente lo que devuelven esos comandos.

[Más sobre el posicionamiento en 2026 →](/es/acerca-de/) · [Cómo instalar Skeletonic →](/es/primeros-pasos/)
