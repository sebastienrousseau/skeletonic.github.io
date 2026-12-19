---
title: "Changelog und Release Notes von Skeletonic CSS"
description: "Die Release Notes von Skeletonic CSS: neue Funktionen, Korrekturen und Änderungen an den Stylesheets. Prüfen Sie vor einem Upgrade, was sich geändert hat."
layout: page
permalink: https://skeletonic.com/de/aenderungsprotokoll/
date: 2026-05-03
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "skeletonic Changelog, Release Notes, v2.0.0, OKLCH, CSS Grid, Container Queries, View Transitions, SemVer"
language: de
schema_type: "TechArticle"
translation_key: "/changelog/"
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
headline: "Release Notes von Skeletonic CSS"
---

## skeletonic.com – Überarbeitung der Website, 2026-05

Änderungen an der Dokumentationswebsite, die zusammen mit der Bibliothek v2.0.0 erscheinen. Sie gehören nicht zum Bundle der Bibliothek – sie beschreiben, was sich an dieser Website selbst geändert hat.

- **28 Sprachen.** Englisch plus 27 Übersetzungen (ar, bn, cs, de, es, fil, fr, ha, he, hi, id, it, ja, ko, nl, pl, pt-br, ro, ru, sv, th, tr, uk, vi, yo, zh-hans, zh-hant). Sprachauswahl in der Fußzeile; jede Seite ermittelt die bevorzugte Sprache aus `Accept-Language`, wenn keine Auswahl gespeichert ist.
- **Service Worker.** Cache-first für statische Assets, network-first mit 3 s Timeout für HTML, mit Fallback auf die lokalisierte Seite `/<locale>/offline/`, wenn das Netzwerk nicht erreichbar ist.
- **Hero-Logo.** Markenzeichen mit Progressive Enhancement. Der Text in `<h1>` bleibt im DOM (text-indent: -9999px), damit Screenreader, Suchmaschinen, Lesemodi und Besucher ohne CSS weiterhin den Seitentitel erhalten; CSS ersetzt die Darstellung durch ein SVG vom CDN.
- **Verzögerte Suche.** `/js/search-data.json` (~51 kB roh / ~10 kB gzip) wird erst beim ersten Öffnen mit ⌘K geladen. Ein Promise auf Modulebene speichert die Antwort, sodass jedes weitere Öffnen ohne Netzwerk auskommt.
- **CI-Prüfungen.** `node scripts/verify-site.mjs` führt lokal dieselben Prüfungen aus wie die CI: Docs-Build vorhanden, Assets mit Status 200, axe-core in hell + dunkel, `<html lang>` pro Sprache, Registrierung des Service Workers, keine Konsolenfehler, mobiles Lighthouse 100×4 auf allen wichtigen Seiten.
- **Kontrastdurchgang im Dark Mode.** Jede Komponente unter `light-dark()` geprüft und mit axe-core in beiden Schemata validiert – null Verstöße gegen WCAG 2.2 auf 10 Seiten × 2 Schemata.

---

## v2.0.0 – 2026-05 (aktuell)

Das Major-Release „Baseline 2026“. Jede moderne CSS-Funktion, die im Baseline-Fenster 2024–2026 erschienen ist, gehört jetzt zum Fundament der Bibliothek. Klassennamen, die bereits genutzt wurden, bleiben erhalten; die zugrunde liegenden Tokens, Layout-Grundbausteine und Animations-Utilities sind grundlegend neu.

### Modernes Farbsystem – OKLCH

- Jeder Farb-Token (Marke, Status, Grau und Schlüsselwörter) wechselt von `hsl()` zu `oklch()`. Wahrnehmungsgleichmäßige Stufen von `$grey-100` bis `$grey-1000`, nativer erweiterter Farbraum (P3) auf geeigneten Displays und gleichbleibender Kontrast in jeder Abstufung.
- Die Flächen-Tokens (`--background-color`, `--foreground-color`) und die `prefers-color-scheme: dark`-Overrides sind ebenfalls OKLCH, daher schwankt die Sättigung im Dark Mode nicht mehr zwischen hell und dunkel.

### Native CSS Cascade Layers

- `skeletonic.styl` deklariert die Reihenfolge der Layer jetzt ganz oben:

  ```css
  @layer skeletonic.base, skeletonic.layout,
         skeletonic.elements, skeletonic.components;
  ```

  Jeder Teilbaum wird in seinem zugehörigen `@layer` importiert. Setzen Sie ein Override ohne Layer an eine beliebige Stelle in Ihrem Projekt, und es gewinnt immer – keine Spezifitätskämpfe, kein `!important`.

### Natives CSS Grid – `.grid`, `.grid-cols-N`, `.col-span-N`

- Das alte Flexbox-Grid `.flex-1`…`.flex-12` wird durch ein modernes CSS-Grid-System ersetzt:

  ```html
  <section class="grid grid-cols-3">
    <article class="card">…</article>
    <article class="card">…</article>
    <article class="card col-span-2">spans two cells</article>
  </section>
  ```

  `.grid` setzt `display: grid; gap: var(--gr-fsb)`; `.grid-cols-N` erzeugt `grid-template-columns: repeat(N, minmax(0, 1fr))`; `.col-span-N` ist einfach `grid-column: span N`. Weniger CSS, mehr Layout-Möglichkeiten, keine Eigenheiten durch Margin-Collapsing.

### Container Queries für `.card`

- `components/card.styl` setzt `container-type: inline-size`. Das innere Layout einer Karte reagiert auf die **Breite der Karte selbst**, nicht auf die des Viewports – eine Karte, die in einer Seitenleiste schmal ist, ordnet sich also auch auf einer breiten Seite neu an.
- Zusammen mit `:has()` für Styling abhängig vom Elternelement (z. B. ein `.alert`, das einen Link enthält) hebt das die Bibliothek auf die Baseline 2026.

### Moderne Animations-Utilities

- `src/stylus/utilities/animations.styl` führt ein:
  - Utilities für die **View Transitions API** – `.view-transition-name-root`, `-header`, `-main`, `-footer`, `-article`, `-section`. Setzen Sie je eines auf beide Seiten eines Seitenübergangs im SPA-Stil, und der Browser blendet das benannte Element nativ über oder morpht es.
  - Grundbausteine für **scrollgesteuerte Animationen** – `.scroll-timeline` und `.animate-on-scroll` docken an die native API `scroll-timeline-name` / `animation-timeline: view()` an.
- Alles nativ, GPU-beschleunigt, ohne JavaScript-Laufzeit.

### Bundle &amp; Qualitätsprüfungen

- Kompiliertes Bundle: **38,8&nbsp;KB roh / 7,7&nbsp;KB gzip / 6,7&nbsp;KB Brotli** – unter den CI-Grenzen von 48 / 10 / 8&nbsp;KB.
- axe-core-Prüfung grün: null Verstöße gegen WCAG&nbsp;2.2 auf der Demoseite.
- CycloneDX-SBOM aktualisiert; der npm-Publish-Workflow signiert den Tarball v2.0.0 und versieht ihn mit Provenance.

### Hinweise zur Migration (v1.1.7 → v2.0.0)

- **Farb-Tokens.** Die Namen bleiben gleich (`--cl-primary`, `--bg-success`, `$grey-500` usw.), aber die aufgelösten Werte wechseln zu OKLCH. Die Darstellung liegt nah an v1.1.7, ist aber nicht pixelgleich; prüfen Sie Screenshots in Ihrem Design System.
- **Grid-System.** `.flex-1`…`.flex-12` wurde entfernt. Ersetzen Sie es durch `<div class="grid grid-cols-{N}"><div class="col-span-{M}">…`. Die neue Syntax steht unter [/components/#grid](/de/komponenten/#grid).
- **Abstands-Utilities.** Die 12-stufige Prozentskala (`.padding-0`…`.padding-11`, `.margin-0`…`.margin-11`) wird durch eine fünfstufige, rem-basierte T-Shirt-Skala ersetzt: `xs` / `sm` / `md` / `lg` / `xl`. Aus `.padding-3` wird also `.padding-md` (1,62 rem), aus `.margin-bottom-5` wird `.margin-bottom-lg` (≈ 2,62 rem). Fünf Stufen decken denselben visuellen Bereich ab, sind leichter zu durchschauen und sparen etwa 4 KB kompiliertes CSS. Die vollständige Skala steht unter [/spacing/](/de/spacing/).
- **Cascade Layers.** Wenn Sie `!important`-Overrides hatten, um gegen Skeletonic zu gewinnen, können Sie sie mit ziemlicher Sicherheit löschen.

[Alle Releases auf GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Verlauf">

## v1.1.7 – 2026-04

Der Durchgang zur Release-Reife: Barrierefreiheit, Lieferkette, Repo-Hygiene.

### Barrierefreiheit (WCAG 2.2) &amp; Internationalisierung
- **RTL über logische Eigenschaften** – jede richtungsabhängige Deklaration in `margin-`, `padding-`, `border-`, `float`, `text-align` und bei absoluter Positionierung ist jetzt logisch (`margin-inline-*`, `inset-inline-*`, `text-align: start/end`, `float: inline-start/end`). Setzen Sie `<html dir="rtl">`, und die Inline-Achse kehrt sich um.
- **Die Überschriften-Tokens `--gr-h1`…`--gr-h6` werden jetzt verwendet.** Vorher nutzten die Regeln `<h1>`-`<h6>` eine eigene, von Hand gepflegte Skala, und die exportierten Tokens hatten unbrauchbare Φⁿ-Werte (h1 ≈ 29 rem).
- **`$primary` / `$secondary` abgedunkelt** für AA-Kontrast zu weißem Text in Buttons / Badges / Links.
- **focus-visible**-Ringe an jedem interaktiven Element ergänzt.
- **`@media (prefers-reduced-motion)`**-Wrapper um das Animationsmodul ergänzt.
- **`prefers-color-scheme: dark`**-Token-Wechsel ergänzt.

### Build &amp; Lieferkette
- **CycloneDX-SBOM** wird als Teil des npm-Tarballs erzeugt.
- **`size-limit`-Budgets** werden in der CI durchgesetzt.
- **CVE-2023-44270** (Zeilenumbruch in PostCSS) über `pnpm.overrides` behoben.

## Ältere Releases

- **v1.1.6** – interne Aufräumarbeiten, Updates von Abhängigkeiten.
- **v1.1.5** – Material-Palette ergänzt.
- **v1.1.0** – Tachyons-Palette + Refactoring des Grids.
- **v1.0.5** – letztes „Legacy“-Release vor dem WCAG-2.2-Durchgang.
- **v1.0.0** – erstes öffentliches Release (2018).

Den Verlauf Commit für Commit finden Sie auf der [Releases-Seite von GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
