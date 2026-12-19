---
title: "Installer Skeletonic CSS | CDN, npm et Stylus"
description: "Installez Skeletonic CSS depuis un CDN ou npm. Partez du Core léger, ajoutez les composants UI, puis importez ou personnalisez la source Stylus."
layout: page
permalink: https://skeletonic.com/fr/premiers-pas/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "installation de skeletonic, configuration de stylus, CDN CSS, guide de démarrage"
language: fr
schema_type: "TechArticle"
translation_key: "/getting-started/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "Un framework CSS open source qui démarre sous 1 ko gzippé, avec des mises en page adaptatives, une typographie fluide et des composants d'interface optionnels."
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
nav_1_label: "Premiers pas"
nav_1_url: "/fr/premiers-pas/"
nav_2_label: "Composants"
nav_2_url: "/fr/composants/"
nav_3_label: "Exemples"
nav_3_url: "/examples/"
nav_4_label: "Modèles"
nav_4_url: "/templates/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "À propos"
foot_a_1_label: "À propos"
foot_a_1_url: "/fr/a-propos/"
foot_a_2_label: "Réalisé avec SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Mentions légales"
foot_b_1_label: "Accessibilité"
foot_b_1_url: "/fr/accessibilite/"
foot_b_2_label: "Conditions d'utilisation"
foot_b_2_url: "/fr/conditions/"
foot_b_3_label: "Politique de confidentialité"
foot_b_3_url: "/fr/confidentialite/"
foot_c_title: "Assistance"
foot_c_1_label: "Nous contacter"
foot_c_1_url: "/fr/contact/"
foot_d_title: "Suivez-nous"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "Installer Skeletonic CSS"
---

Pour disposer d'une base CSS minimaliste, [téléchargez Skeletonic Starter](/css/skeletonic-starter.min.css). La feuille de style pèse moins de 1 ko (compressée au format gzip) et comprend une typographie fluide, des mises en page adaptatives et des contrôles de base. Les instructions ci-dessous vous permettent d'installer le bundle Core complet ou le bundle UI.

## Choisir un bundle

Commencez par le Core pour une remise à zéro, une typographie fluide et une mise en page adaptative. Ajoutez ensuite la feuille de style UI pour des contrôles et des composants stylés. Utilisez un lien CDN avec du code HTML brut, ou effectuez l'installation à partir de npm lorsque vous souhaitez disposer de feuilles de style locales et accéder à la source Stylus.

## 0. Créer un projet de départ avec la CLI

Générez une page HTML fonctionnelle et un point d'entrée Stylus à l'aide d'une seule commande :

```bash
npx @sebastienrousseau/skeletonic-stylus@0.0.17 init
```

Crée `styles/index.styl` et un `index.html` fonctionnel dans le répertoire courant, tous deux pointant vers le bundle CDN. Ouvrez `index.html` et c'est parti.

```bash
# Add a single component's source to your project tree:
npx @sebastienrousseau/skeletonic-stylus@0.0.17 add card

# List everything available:
npx @sebastienrousseau/skeletonic-stylus@0.0.17 list
```

## 1. Télécharger et installer

Vous pouvez installer Skeletonic via **pnpm**, **npm** ou **yarn**, ou le charger directement depuis un CDN. Vous pouvez également héberger vous-même les fichiers de distribution localement si vous le préférez.

### À partir d'un gestionnaire de paquets (recommandé)

```bash
# pnpm
pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17

# npm
npm install @sebastienrousseau/skeletonic-stylus@0.0.17

# yarn
yarn add @sebastienrousseau/skeletonic-stylus@0.0.17
```

### À partir d'un CDN

Si vous n'avez besoin que du CSS compilé, insérez l'un de ces éléments dans votre balise `<head>` :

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

La valeur « integrity » s'applique à la feuille de style principale 0.0.17 épinglée sur les deux CDN. Mettez-la à jour quand vous changez de version du paquet.

### Autres emplacements de CDN

| CDN | URL | HTTPS | Combo |
|---|---|---|---|
| **jsDelivr** | `https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css` | Oui | Oui |
| **unpkg** | `https://unpkg.com/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css` | Oui | Non |

### Télécharger la release GitHub

Téléchargez l'archive npm jointe à [la release GitHub v0.0.17][release]. Elle contient les fichiers CSS compilés et les sources Stylus correspondant à la version du paquet utilisée tout au long de ce guide.

[release]: https://github.com/sebastienrousseau/skeletonic-stylus/releases/tag/v0.0.17

### Cloner le dépôt GitHub

Clonez le dépôt principal pour obtenir tous les fichiers source, y compris les scripts de compilation :

```bash
git clone https://github.com/sebastienrousseau/skeletonic-stylus.git
cd skeletonic-stylus
pnpm install
pnpm run build
```

> **Conseil :** signez vos commits, le projet impose des commits signés en CI.
> Utilisez `git commit -S -m "..."` (ou définissez `commit.gpgsign = true` dans
> votre configuration Git globale).

## 2. Utiliser le CSS compilé

Le paquet npm fournit des bundles précompilés sous `css/`.

| Fichier | Rôle | Brut / gzip / Brotli |
| --- | --- | --- |
| `core/skeletonic.min.css` | Réinitialisation, tokens et primitives de mise en page | 7,36 KiB / 2,44 KiB / 2,06 KiB |
| `core/skeletonic-ui.min.css` | Contrôles stylés, composants et utilitaires | 97,54 KiB / 16,47 KiB / 14,28 KiB |
| `animations/skeletonic-animations.min.css` | Keyframes compatibles avec la réduction des animations | 225,47 KiB / 7,86 KiB / 4,09 KiB |

Des bundles de polices et de palettes sont également disponibles sous `css/`.

## 3. L'utiliser depuis Stylus

Installez la bibliothèque et Stylus, puis importez les points d'entrée Stylus du paquet dans la feuille de style de votre projet.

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

## 4. Changer la couleur de marque

Skeletonic expose ses design tokens sous forme de **propriétés CSS personnalisées**, ce qui vous permet de personnaliser son thème sans avoir à recompiler Stylus :

```css
:root {
  --cl-primary:   oklch(0.55 0.2 250);
  --cl-secondary: oklch(0.45 0.15 200);
  --cl-tertiary:  #757c8a;
}
```

Et voilà : tous les composants qui utilisent la couleur primaire suivront.

## 5. Vérifier l'installation

Une vérification minimale pour savoir si cela a fonctionné :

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

Ouvrez le code HTML dans votre navigateur. Le titre s'adapte à la taille de la fenêtre d'affichage, et la feuille de style UI met en forme le bouton.

## 6. Ce qui est inclus

Le paquet contient le code source Stylus, les feuilles de style compilées, l'interface en ligne de commande (CLI) et la SBOM CycloneDX.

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

## Foire aux questions

**Comment installer Skeletonic ?** Exécutez `pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17`. Vous pouvez aussi charger le fichier CSS compilé directement depuis un CDN : aucune étape de compilation n'est nécessaire.

**Cela nécessite-t-il JavaScript ?** Non. La feuille de style principale est entièrement en CSS, sans aucun coût d'exécution. Les composants fonctionnent sans aucune ligne de code JavaScript.

**Est-il conforme aux WCAG 2.2 ?** Skeletonic intègre des styles de focus visibles, la prise en charge des animations réduites ainsi que des palettes de couleurs claires et sombres.

**Quelle est la taille après compression gzip ?** Skeletonic Starter pèse moins de 1 ko gzippé. Le Core 0.0.17 pèse 2,44 KiB gzippé, et la feuille de style UI ajoute 16,47 KiB quand elle est chargée avec lui.

**Sous quelle licence est-il distribué ?** Il bénéficie d'une double licence MIT et Apache 2.0 : choisissez celle qui convient le mieux à votre projet. Il est gratuit pour un usage commercial et personnel.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Comment installer Skeletonic ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Exécutez pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17. Vous pouvez aussi charger le CSS compilé directement depuis un CDN : aucune étape de compilation n'est nécessaire."
      }
    },
    {
      "@type": "Question",
      "name": "Skeletonic nécessite-t-il JavaScript ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Non. La feuille de style principale est entièrement en CSS, sans aucun coût d'exécution. Les composants fonctionnent sans une seule ligne de JavaScript."
      }
    },
    {
      "@type": "Question",
      "name": "Skeletonic est-il conforme aux WCAG 2.2 ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Skeletonic intègre des styles de focus visibles, la prise en charge des animations réduites ainsi que des palettes claires et sombres."
      }
    },
    {
      "@type": "Question",
      "name": "Quelle est la taille de Skeletonic après compression gzip ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Skeletonic Starter pèse moins de 1 ko gzippé. Le Core 0.0.17 pèse 2,44 KiB gzippé, et la feuille de style UI ajoute 16,47 KiB quand elle est chargée avec lui."
      }
    },
    {
      "@type": "Question",
      "name": "Sous quelle licence Skeletonic est-il distribué ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Double licence MIT et Apache 2.0 : choisissez celle qui convient à votre projet. Gratuit pour un usage commercial et personnel."
      }
    }
  ]
}
</script>

[Parcourez les composants →](/fr/composants/)
