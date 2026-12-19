---
title: "Accessibilité de Skeletonic CSS et fonctions WCAG 2.2"
description: "Focus clavier, contraste, liens d'évitement, animations réduites, thèmes clair et sombre : ce que gère Skeletonic et ce qu'il vous reste à tester."
layout: page
permalink: https://skeletonic.com/fr/accessibilite/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "WCAG 2.2, accessibilité, focus visible, lien d'évitement, prefers-reduced-motion, contraste"
language: fr
schema_type: "TechArticle"
translation_key: "/accessibility/"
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
headline: "L'accessibilité dans Skeletonic CSS"
---

Commencez par du HTML sémantique. Skeletonic fournit des styles de focus visibles, la prise en charge des animations réduites et des propriétés logiques CSS pour les mises en page de droite à gauche. Utilisez les vérifications ci-dessous pour contrôler les couleurs, les libellés et le comportement au clavier des pages que vous créez.

<hr class="hr-text" data-content="Prêt à l'emploi">

## Fonctionnalités d'accessibilité

| WCAG 2.2 SC | Ce que propose la bibliothèque | Comment vérifier |
|---|---|---|
| **1.4.3 Contraste (minimum) – AA** | `--cl-primary` et `--cl-secondary`, assombris jusqu'à un rapport d'au moins 4,5:1 sur blanc | DevTools → Vérificateur de contraste |
| **1.4.11 Contraste des éléments non textuels – AA** | Bordures de formulaire, boutons et badges, tous ≥ 3:1 | Idem |
| **2.4.7 Focus visible – AA** | Chaque élément pouvant recevoir le focus est entouré d'un anneau `:focus-visible` (jaune sur fond sombre, bleu sur fond clair) | `Tab` sur n'importe quelle page |
| **2.4.11 Focus non masqué – AA (nouveau en 2.2)** | L'en-tête fixe présente une hauteur réduite et un scroll-margin au focus | `Tab` au-delà de l'en-tête fixe |
| **2.5.8 Taille de la cible – AA (nouveau en 2.2)** | Boutons / liens : zone de clic ≥ 24 × 24 px CSS | Modèle de boîte dans DevTools |
| **1.4.12 Espacement du texte – AA** | Tous les éléments respectent les modifications apportées par l'utilisateur aux paramètres « line-height » et « letter-spacing » | Surcharge dans DevTools |
| **2.3.3 Animations liées aux interactions – AAA** | Toutes les classes d'animation sont encapsulées dans `@media (prefers-reduced-motion: no-preference)` | Réduction des animations dans le système d'exploitation |
| **1.4.10 Reflow – AA** | La mise en page s'affiche correctement à 320 px sans défilement horizontal | Fenêtre d'affichage réduite de DevTools |
| **Mode sombre** | `prefers-color-scheme: dark` échange automatiquement les tokens | Bouton de basculement vers le mode sombre du système d'exploitation |
| **RTL et propriétés logiques (3.1.2 / 1.4.10)** | Tout le CSS directionnel utilise `margin-inline-*`, `padding-inline-*`, `border-inline-*`, `inset-inline-*` et `text-align: start/end`. Les barres latérales, les effets d'apparition des liens et les bandes d'accent des blocs de code s'inversent avec `<html dir="rtl">`. | Basculer `<html dir="rtl">` |
| **`forced-colors: active`** (Windows HCM) | Chaque règle de focus dispose d'une solution de secours sous forme de contour `CanvasText`. Aucun contenu ne disparaît dans HCM | Edge → Paramètres → Contraste élevé |

<hr class="hr-text" data-content="Mixins">

## Stylus : les mixins que vous pouvez activer

Si vous compilez à partir du code source, les mixins suivants sont disponibles dans `src/stylus/utilities/mixins.styl` :

| Mixin | Utilisation |
|---|---|
| `focus-ring()` | Anneau de focus à fort contraste qui respecte `:focus-visible` |
| `visually-hidden()` | Texte destiné exclusivement aux lecteurs d'écran, sur lequel le focus peut être placé |
| `skip-link()` | Ancre qui devient visible au focus |
| `reduced-motion()` | Enveloppe n'importe quel bloc dans `prefers-reduced-motion: no-preference` |
| `forced-colors()` | Ajustements pour le mode Contraste élevé de Windows |
| `target-size(24px)` | Agrandit toute zone cliquable jusqu'à la cible minimale |

Exemple :

```stylus
// Apply a strong focus ring on a custom button
.my-button
    focus-ring()
    target-size(28px)
```

<hr class="hr-text" data-content="Lien d'évitement">

## Le lien d'évitement

Placez ceci **en tout premier dans `<body>`** :

```html
<a href="#main-content" class="skip-link">Skip to main content</a>
```

Cette classe **ne** figure **pas** dans la feuille de style principale (le poids de la page reste donc inchangé) ; il s'agit d'un extrait de code de 4 lignes que vous pouvez rédiger vous-même ou utiliser le mixin `skip-link()` fourni. Ce site l'utilise : donnez le focus à la page et appuyez sur Tab pour le voir apparaître en haut à gauche.

<hr class="hr-text" data-content="RTL">

## RTL prêt à l'emploi

Définissez `dir="rtl"` sur `<html>` (ou n'importe quelle sous-arborescence) et l'axe en ligne s'inverse sans que vous ayez à ajouter la moindre ligne de CSS :

```html
<html lang="ar" dir="rtl">
  …
  <body>
    <a href="#main" class="skip-link">تخطي إلى المحتوى</a>
    …
  </body>
</html>
```

Ce qui s'inverse automatiquement : les paddings, les marges, les bordures, l'alignement des formulaires et des tableaux, la barre latérale « hamburger » hors canevas dans `components/navbar.styl`, ainsi que les 12 `.link-1`…`.link-12` effets de soulignement (ceux-ci conservent explicitement leur sémantique « depuis le début » / « depuis la fin » en mode RTL grâce à un bloc de surcharge `[dir="rtl"]` dans `elements/link-effects.styl`). Ce qui ne s'inverse pas : les blocs `<code>` et `<pre>`, qui conservent `direction: ltr` car le code s'écrit traditionnellement de gauche à droite.

<hr class="hr-text" data-content="Titres personnalisables">

## Titres personnalisables via `--gr-h1`…`--gr-h6`

La version 2.0.0 associe les règles `<h1>` – `<h6>` à des propriétés personnalisées CSS évaluées à l'exécution, ce qui vous permet de modifier la typographie sans avoir à recompiler Stylus. Les valeurs par défaut respectent un rapport de 1,27 (tierce mineure) :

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

Surchargez-les sur n'importe quel ancêtre :

```css
.my-section {
  --gr-h1: 3.0rem;  /* tighter for an in-page hero */
  --gr-h2: 2.4rem;
}
```

Les hauteurs de ligne suivent le même schéma : `--gr-lh-h1` … `--gr-lh-h6`.

<hr class="hr-text" data-content="Vérification">

## Vérification de vos propres pages

La bibliothèque intègre un script `a11y-test.mjs`, situé sous `scripts/`, qui exécute [axe-core](https://github.com/dequelabs/axe-core) sur chaque URL que vous lui fournissez.

```bash
node scripts/a11y-test.mjs https://example.com
```

La CI exécute ce script sur la page vitrine `dist/index.html` à chaque push.

[En savoir plus sur la version 2.0.0 →](/fr/journal/) · [Consulter la page consacrée à la sécurité →](/fr/securite/)
