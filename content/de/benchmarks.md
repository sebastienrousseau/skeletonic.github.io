---
title: "Benchmarks zur Größe von CSS-Bundles | Skeletonic"
description: "Vergleichen Sie minifizierte, gzip- und Brotli-Größen von CSS-Frameworks in Benchmarks mit Stichtag, und messen Sie selbst nach anhand der CDN-Dateien."
layout: page
permalink: https://skeletonic.com/de/benchmarks/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "Größe von CSS-Frameworks, Brotli-Benchmark, Größe von Tailwind v4, Größe von Pico CSS, Größe von Bulma, Größe von Bootstrap, Größe von skeletonic stylus"
language: "de"
schema_type: "TechArticle"
translation_key: "/benchmarks/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "Ein Open-Source-CSS-Framework, das gzippt unter 1 kB beginnt, mit responsiven Layouts, fließender Typografie und optionalen UI-Komponenten."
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
nav_1_label: "Erste Schritte"
nav_1_url: "/de/erste-schritte/"
nav_2_label: "Komponenten"
nav_2_url: "/de/komponenten/"
nav_3_label: "Beispiele"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "Über uns"
foot_a_1_label: "Über uns"
foot_a_1_url: "/de/ueber-uns/"
foot_a_2_label: "Erstellt mit SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Rechtliches"
foot_b_1_label: "Barrierefreiheit"
foot_b_1_url: "/de/barrierefreiheit/"
foot_b_2_label: "Nutzungsbedingungen"
foot_b_2_url: "/de/nutzungsbedingungen/"
foot_b_3_label: "Datenschutzerklärung"
foot_b_3_url: "/de/datenschutz/"
foot_c_title: "Support"
foot_c_1_label: "Kontakt"
foot_c_1_url: "/de/kontakt/"
foot_d_title: "Folgen Sie uns"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "Benchmarks zur Größe von CSS-Bundles"
---

<style>
  .calc-row { display: flex; flex-wrap: wrap; align-items: center; gap: 1.5rem; }
  .calc-field { flex: 1; min-inline-size: 200px; }
  .calc-label { display: block; margin-block-end: .5rem; font-weight: 600; }
  .calc-input { inline-size: 100%; padding: .5rem; border: 1px solid var(--line-soft); border-radius: .375rem; background: var(--surface); color: var(--ink); }
</style>

Die Bundle-Größe hängt davon ab, was Sie laden. Dieser Benchmark hält die minifizierten, gzip- und Brotli-Größen ausgewählter CDN-Bundles am 30. April 2026 fest. Mit den Befehlen unten wiederholen Sie die Messungen für die Versionen, die Sie ausliefern möchten. Die aktuellen Größen von Core und UI von Skeletonic stehen in der [Installationsanleitung](/de/erste-schritte/).

<hr class="hr-text" data-content="Rechner">

## Skeletonic Starter messen

[Laden Sie genau dieses Starter-Stylesheet herunter](/css/skeletonic-starter.min.css). Führen Sie den Befehl in dem Ordner aus, in dem Sie es gespeichert haben. Er zählt die Bytes nach gzip-Komprimierung auf Stufe 9 und lässt Dateinamen und Zeitstempel im gzip-Header weg.

```sh
gzip -n -9 -c skeletonic-starter.min.css | wc -c
```

Das Ergebnis misst das Starter-Stylesheet. Die Tabelle unten erfasst die älteren Benchmark-Bundles in ihren ursprünglichen Versionen.

## Live-Rechner für Bandbreite &amp; Einsparungen

Wählen Sie ein konkurrierendes Framework und schätzen Sie, wie viel Bandbreite Skeletonic Ihren Nutzern auf Ihrer gesamten Website spart.

<div class="calc-card" id="frameworkCalc">
  <div class="calc-row">
    <div class="calc-field">
      <label for="calcFramework" class="calc-label">Vergleichen mit:</label>
      <select id="calcFramework" class="calc-input">
        <option value="bootstrap" selected>Bootstrap 5.3 (30,9 KB gzip)</option>
        <option value="tailwind">Tailwind Play CDN (123,1 KB gzip)</option>
        <option value="bulma">Bulma 1.0 (64,9 KB gzip)</option>
        <option value="pico">Pico CSS 2.1 (11,6 KB gzip)</option>
      </select>
    </div>
    <div class="calc-field">
      <label for="calcPages" class="calc-label">Seitenaufrufe pro Monat (in Tausend):</label>
      <input type="number" id="calcPages" value="50" min="1" max="100000" class="calc-input">
    </div>
  </div>
  <div class="calc-grid">
    <div class="calc-stat">
      <div class="calc-stat-val" id="calcSavedBytes">1,1 GB</div>
      <div class="calc-stat-lbl">Monatlich eingesparte Bandbreite</div>
    </div>
    <div class="calc-stat">
      <div class="calc-stat-val" id="calcSavedPercent">75 % leichter</div>
      <div class="calc-stat-lbl">Weniger Datenvolumen</div>
    </div>
  </div>
</div>

<hr class="hr-text" data-content="Ergebnisse">

## Bundle-Größen – Bytes laut `wc -c`

| Framework | Version | Roh | gzip −9 | brotli −q 11 |
|---|---|---:|---:|---:|
| **Skeletonic** | 2.0.0 | **40,567** | **7,981** | **6,916** |
| Pico CSS | 2.1.1 | 83,319 | 11,651 | 10,098 |
| Bootstrap | 5.3.8 | 232,111 | 30,887 | 22,970 |
| Bulma | 1.0.4 | 677,931 | 64,854 | 36,338 |
| Beer CSS | 4.0.21 | 90,191 | 16,985 | 14,748 |
| Tailwind Play CDN (JS) | neueste | 407,279 | 123,126 | 104,668 |
| Open Props *(nur Tokens)* | 1.7.23 | 29,566 | 7,682 | 6,250 |
| Shoelace `themes/light.css` *(nur Tokens)* | 2.20.1 | 19,536 | 4,179 | 3,180 |

Alle Zahlen in Byte. **Brotli** ist das, was Produktions-CDNs 2026 über HTTPS ausliefern – diese Zeile zählt für die Übertragung in der Praxis.

<hr class="hr-text" data-content="Was gemessen wurde">

## Was gemessen wurde

| Kürzel | URL |
|---|---|
| Skeletonic | `https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/core/skeletonic.min.css` |
| Pico CSS | `https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css` |
| Bootstrap | `https://cdn.jsdelivr.net/npm/bootstrap@5.3/dist/css/bootstrap.min.css` |
| Bulma | `https://cdn.jsdelivr.net/npm/bulma@1/css/bulma.min.css` |
| Beer CSS | `https://cdn.jsdelivr.net/npm/beercss@latest/dist/cdn/beer.min.css` |
| Tailwind Play CDN | `https://cdn.tailwindcss.com` |
| Open Props | `https://cdn.jsdelivr.net/npm/open-props@latest/open-props.min.css` |
| Shoelace | `https://cdn.jsdelivr.net/npm/@shoelace-style/shoelace@latest/dist/themes/light.css` |

<hr class="hr-text" data-content="Einschränkungen">

## Die Zahlen ehrlich lesen

- **Open Props** und **Shoelace `themes/light.css`** sind Token-Bibliotheken, keine Komponenten-Frameworks. Sie liefern Design-Tokens im Stil von `--cl-*`; jede Komponente schreiben Sie weiterhin selbst. Sie ohne diesen Kontext als „kleiner“ aufzuführen, wäre irreführend – sie lösen nicht dasselbe Problem wie Skeletonic, Bootstrap, Bulma oder Pico.

- **Tailwind Play CDN** (`cdn.tailwindcss.com`) ist ein JavaScript-Shim, der Utility-Klassen zur Laufzeit kompiliert. Die 407 KB roh / 123 KB gzip / 105 KB Brotli sind das **JS**-Bundle, nicht CSS. Ein Tailwind-v4-Build für die Produktion wird bereinigt und liegt meist deutlich unter 10 KB gzip – aber nur, wenn Sie die Oxide-Build-Pipeline einrichten, die Skeletonic gerade vermeiden soll. **Wer CSS ohne JavaScript und ohne Toolchain möchte, hat bei Tailwind nur das Play CDN, und das ist mit Abstand die größte Datenmenge in dieser Tabelle, um eine Größenordnung.**

- Die Zahlen zu **Bootstrap** oben betreffen nur CSS. Das vollständige `bootstrap.bundle.min.js` (Popper + Bootstrap JS, nötig für Modals / Dropdowns / Tooltips) bringt zusätzlich **≈ 81 KB gzip**. Skeletonic liefert **kein** JavaScript.

- **Bulma** liefert standardmäßig alles aus. Ein modularer Bulma-Build ist viel kleiner, kostet Sie aber wiederum eine Sass-Pipeline.

- **Pico CSS** ist der nächste Konkurrent ohne Build-Schritt in derselben Gewichtsklasse. Pico ist *klassenlos* – nur semantisches HTML, kein Grid-System, keine Utility-Klassen, wenig Anpassungsmöglichkeiten. Skeletonic ist klassenbasiert; ein anderer ergonomischer Kompromiss bei ähnlichem Gewicht.

- **Skeletonic 2.0.0** enthält den RTL-Umbau aus v2.0.0 (95 Deklarationen logischer Eigenschaften, 19 `[dir="rtl"]`-Overrides). Das Bundle vor RTL hatte ≈ 7,5 KB gzip – diesen historischen Wert finden Sie eventuell in älterer Dokumentation.

<hr class="hr-text" data-content="Nachvollziehen">

## In 30 Sekunden nachmessen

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

Falls `brotli` auf Ihrem System fehlt, installieren Sie es: `brew install brotli` unter macOS, `apt-get install brotli` unter Debian/Ubuntu. Die Zahlen in der Tabelle oben sind genau das, was diese Befehle ausgeben.

[Mehr zur Positionierung 2026 →](/de/ueber-uns/) · [Skeletonic installieren →](/de/erste-schritte/)
