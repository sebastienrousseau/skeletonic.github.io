---
title: "Skeletonic CSS installieren | CDN, npm und Stylus"
description: "Installieren Sie Skeletonic CSS per CDN oder npm. Starten Sie mit dem schlanken Core, ergänzen Sie UI-Komponenten oder passen Sie den Stylus-Quellcode an."
layout: page
permalink: https://skeletonic.com/de/erste-schritte/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "skeletonic installieren, stylus einrichten, CSS-CDN, erste Schritte"
language: de
schema_type: "TechArticle"
translation_key: "/getting-started/"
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
software_version: "0.0.17"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Erste Schritte"
nav_1_url: "/de/erste-schritte/"
nav_2_label: "Komponenten"
nav_2_url: "/de/komponenten/"
nav_3_label: "Beispiele"
nav_3_url: "/examples/"
nav_4_label: "Vorlagen"
nav_4_url: "/templates/"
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
headline: "Skeletonic CSS installieren"
---

Für ein kleines CSS-Fundament [laden Sie Skeletonic Starter herunter](/css/skeletonic-starter.min.css). Das Stylesheet ist gzippt kleiner als 1 kB und enthält fließende Typografie, responsive Layouts und grundlegende Bedienelemente. Die Anleitung unten installiert den vollständigen Core oder das UI-Bundle.

## Ein Bundle wählen

Beginnen Sie mit dem Core für Reset, fließende Typografie und responsives Layout. Binden Sie danach das UI-Stylesheet für gestaltete Bedienelemente und Komponenten ein. Nutzen Sie einen CDN-Link mit einfachem HTML, oder installieren Sie über npm, wenn Sie lokale Stylesheets und Zugriff auf den Stylus-Quellcode möchten.

## 0. Ein Starter-Projekt mit der CLI anlegen

Erzeugen Sie mit einem Befehl eine funktionierende HTML-Seite und einen Stylus-Einstiegspunkt:

```bash
npx @sebastienrousseau/skeletonic-stylus@0.0.17 init
```

Legt `styles/index.styl` und ein funktionierendes `index.html` im aktuellen Verzeichnis an, beide mit Verweis auf das CDN-Bundle. Öffnen Sie `index.html`, und alles läuft.

```bash
# Add a single component's source to your project tree:
npx @sebastienrousseau/skeletonic-stylus@0.0.17 add card

# List everything available:
npx @sebastienrousseau/skeletonic-stylus@0.0.17 list
```

## 1. Herunterladen und installieren

Sie können Skeletonic über **pnpm**, **npm** oder **yarn** installieren oder direkt von einem CDN laden. Wenn Sie möchten, hosten Sie die Distributionsdateien auch selbst.

### Über einen Paketmanager (empfohlen)

```bash
# pnpm
pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17

# npm
npm install @sebastienrousseau/skeletonic-stylus@0.0.17

# yarn
yarn add @sebastienrousseau/skeletonic-stylus@0.0.17
```

### Über ein CDN

Wenn Sie nur das kompilierte CSS brauchen, fügen Sie eine dieser Zeilen in Ihren `<head>` ein:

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

Der Integrity-Wert gilt auf beiden CDNs für das festgelegte Core-Stylesheet 0.0.17. Passen Sie ihn an, wenn Sie die Paketversion ändern.

### Alternative CDN-Adressen

| CDN | URL | HTTPS | Kombination |
|---|---|---|---|
| **jsDelivr** | `https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css` | Ja | Ja |
| **unpkg** | `https://unpkg.com/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css` | Ja | Nein |

### Das GitHub-Release herunterladen

Laden Sie den npm-Tarball herunter, der an das [GitHub-Release v0.0.17][release] angehängt ist. Er enthält das kompilierte CSS und die Stylus-Quellen in der Paketversion, die diese Anleitung durchgehend verwendet.

[release]: https://github.com/sebastienrousseau/skeletonic-stylus/releases/tag/v0.0.17

### Das GitHub-Repository klonen

Klonen Sie das Haupt-Repository, um alle Quelldateien einschließlich der Build-Skripte zu erhalten:

```bash
git clone https://github.com/sebastienrousseau/skeletonic-stylus.git
cd skeletonic-stylus
pnpm install
pnpm run build
```

> **Tipp:** Signieren Sie Ihre Commits – das Projekt verlangt in der CI signierte Commits. Nutzen Sie `git commit -S -m "..."` (oder setzen Sie `commit.gpgsign = true` in Ihrer globalen Git-Konfiguration).

## 2. Das kompilierte CSS verwenden

Das npm-Paket liefert fertige Bundles unter `css/`.

| Datei | Zweck | Roh / gzip / Brotli |
| --- | --- | --- |
| `core/skeletonic.min.css` | Reset, Tokens und Layout-Grundbausteine | 7,36 KiB / 2,44 KiB / 2,06 KiB |
| `core/skeletonic-ui.min.css` | Gestaltete Bedienelemente, Komponenten und Utilities | 97,54 KiB / 16,47 KiB / 14,28 KiB |
| `animations/skeletonic-animations.min.css` | Keyframes mit Unterstützung für reduzierte Bewegung | 225,47 KiB / 7,86 KiB / 4,09 KiB |

Schrift- und Paletten-Bundles finden Sie ebenfalls unter `css/`.

## 3. Mit Stylus verwenden

Installieren Sie die Bibliothek und Stylus, und importieren Sie dann die Stylus-Einstiegspunkte des Pakets in das Stylesheet Ihres Projekts.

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

## 4. Die Markenfarbe überschreiben

Skeletonic stellt seine Design-Tokens als **CSS Custom Properties** bereit, sodass Sie es ohne Neukompilieren von Stylus anpassen können:

```css
:root {
  --cl-primary:   oklch(0.55 0.2 250);
  --cl-secondary: oklch(0.45 0.15 200);
  --cl-tertiary:  #757c8a;
}
```

Das war’s – jede Komponente, die die Primärfarbe nutzt, zieht mit.

## 5. Die Installation prüfen

Ein minimaler Test, ob alles funktioniert:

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

Öffnen Sie die HTML-Datei im Browser. Die Überschrift skaliert mit dem Viewport, und das UI-Stylesheet gestaltet den Button.

## 6. Was enthalten ist

Das Paket enthält den Stylus-Quellcode, kompilierte Stylesheets, die CLI und eine CycloneDX-SBOM.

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

## Häufige Fragen

**Wie installiere ich Skeletonic?** Führen Sie `pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17` aus. Oder laden Sie das kompilierte CSS direkt von einem CDN – ohne Build-Schritt.

**Braucht es JavaScript?** Nein. Das Core-Stylesheet ist reines CSS, ohne Laufzeitkosten. Die Komponenten funktionieren ohne eine einzige Zeile JavaScript.

**Ist es bereit für WCAG 2.2?** Skeletonic bietet sichtbare Fokus-Styles, Unterstützung für reduzierte Bewegung sowie helle und dunkle Paletten.

**Wie groß ist es gzippt?** Skeletonic Starter ist gzippt kleiner als 1 kB. Der Core 0.0.17 hat gzippt 2,44 KiB, und das UI-Stylesheet bringt zusätzlich 16,47 KiB, wenn Sie es dazu laden.

**Unter welcher Lizenz steht es?** Doppellizenz MIT und Apache 2.0 – wählen Sie, was Ihr Projekt braucht. Kostenlos für kommerzielle und private Nutzung.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Wie installiere ich Skeletonic?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Führen Sie pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17 aus. Oder laden Sie das kompilierte CSS direkt von einem CDN, ganz ohne Build-Schritt."
      }
    },
    {
      "@type": "Question",
      "name": "Benötigt Skeletonic JavaScript?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Nein. Das Core-Stylesheet ist reines CSS, ohne Laufzeitkosten. Die Komponenten funktionieren ohne eine einzige Zeile JavaScript."
      }
    },
    {
      "@type": "Question",
      "name": "Ist Skeletonic bereit für WCAG 2.2?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Skeletonic bringt sichtbare Fokus-Styles, Unterstützung für reduzierte Bewegung sowie helle und dunkle Paletten mit."
      }
    },
    {
      "@type": "Question",
      "name": "Wie groß ist Skeletonic gzippt?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Skeletonic Starter ist gzippt kleiner als 1 kB. Der Core 0.0.17 hat gzippt 2,44 KiB, und das UI-Stylesheet fügt 16,47 KiB hinzu, wenn es zusätzlich geladen wird."
      }
    },
    {
      "@type": "Question",
      "name": "Unter welcher Lizenz steht Skeletonic?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Doppelt lizenziert unter MIT und Apache 2.0: Wählen Sie, was Ihr Projekt braucht. Kostenlos für kommerzielle und private Nutzung."
      }
    }
  ]
}
</script>

[Komponenten ansehen →](/de/komponenten/)
