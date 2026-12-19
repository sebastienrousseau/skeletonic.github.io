---
title: "Classes utilitaires CSS | Skeletonic"
description: "Classes utilitaires et sélecteurs d'attributs de Skeletonic CSS : mise en page, flex, espacement, alignement et visibilité, avec exemples HTML."
layout: page
permalink: https://skeletonic.com/fr/utilities/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "utilitaires CSS, sélecteur d'attribut, attributs de données HTML, utilitaires Flex, utilitaires de texte, classes CSS vs attributs"
language: "fr"
schema_type: "TechArticle"
translation_key: "/utilities/"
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
software_version: "0.0.16"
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
headline: "Classes utilitaires CSS"
---

Utilisez un utilitaire lorsqu'un élément nécessite un léger ajustement de mise en page. Skeletonic propose à la fois une syntaxe par classe et par attribut pour de nombreux utilitaires courants. La référence ci-dessous indique la forme prise en charge par chaque utilitaire.

```html
<div class="center flex justify-center">…</div>
<div center flex justify-center>…</div>
```

Ces deux sélecteurs proviennent de la même source Stylus et génèrent les mêmes règles CSS. Choisissez celui que votre équipe trouve le plus lisible. La forme avec attribut est particulièrement pratique pour le code HTML rédigé à la main et le balisage généré par IA, où les guillemets supplémentaires `class=" "` ajoutent du bruit visuel.

<hr class="hr-text" data-content="Mise en page">

## Mise en page

| Classe | Attribut | Effet |
|---|---|---|
| `.centered` | `[centered]` | Position fixe et centrée (50 %, 50 %) |
| `.center` | `[center]` | Colonne flexible, éléments et contenu centrés |
| `.left` | `[left]` | Colonne flexible, éléments + contenu en flex-start |
| `.right` | `[right]` | Colonne flexible, éléments + contenu en flex-end |

## Flexbox

| Classe | Attribut | Effet |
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

## Alignement du texte et casse

| Classe | Attribut | Effet |
|---|---|---|
| `.text-start`, `.text-left` | – | `text-align: start` (compatible RTL) |
| `.text-center` | – | `text-align: center` |
| `.text-end`, `.text-right` | – | `text-align: end` (compatible RTL) |
| `.text-uppercase`, `.uppercase` | `[uppercase]` | `text-transform: uppercase` |
| `.text-lowercase`, `.lowercase` | `[lowercase]` | `text-transform: lowercase` |
| `.capitalized` | `[capitalized]` | `text-transform: capitalize` |
| `.italic` | `[italic]` | `font-style: italic` |

## Tailles

| Classe | Attribut | Effet |
|---|---|---|
| `.size-full-width` | – | `width: 100%` |
| `.size-full-height` | – | `min-height: 100vh` |
| `.size-full` | – | les deux – plein écran |

## Remise à zéro des marges

| Classe | Attribut | Effet |
|---|---|---|
| `.nomargin` | `[nomargin]` | `margin: 0` |
| `.nopadding` | `[nopadding]` | `padding: 0` |

## Arrondi des bordures

Toutes les valeurs utilisent la constante du nombre d'or (`var(--gr) ≈ 1.62rem`).

| Classe | Attribut | Effet |
|---|---|---|
| `.radius` | `[radius]` | Les quatre coins sont arrondis |
| `.radius-top` | `[radius-top]` | Uniquement les deux coins supérieurs |
| `.radius-bottom` | `[radius-bottom]` | Uniquement les deux coins inférieurs |

## Visibilité

| Classe | Attribut | Effet |
|---|---|---|
| `.hidden` | `[hidden]` | `display: none` (correspond également à l'attribut HTML natif `hidden`) |

## Espacement – physique et logique

Les utilitaires d'espacement suivent une échelle à cinq paliers basée sur le nombre d'or (`xs`, `sm`, `md`, `lg`, `xl`). Consultez [l'échelle d'espacement](/fr/spacing/) pour connaître la valeur précise de chaque palier. Les formes logiques (`-start`, `-end`) s'inversent automatiquement dans `<html dir="rtl">`.

```text
.padding-{size}            .margin-{size}
.padding-top-{size}        .margin-top-{size}
.padding-bottom-{size}     .margin-bottom-{size}

.padding-start-{size}      .margin-start-{size}     ← logical (RTL-aware)
.padding-end-{size}        .margin-end-{size}       ← logical (RTL-aware)
                           .margin-auto             ← centring helper
```

Où `{size}` vaut `xs` / `sm` / `md` / `lg` / `xl`. Ainsi, `.padding-start-md` génère `padding-inline-start: 1.62rem` et s'inverse automatiquement pour devenir `padding-inline-end` lorsque le sens d'écriture du conteneur est de droite à gauche.

## Groupe / clearfix

| Classe | Effet |
|---|---|
| `.group` | Ajoute un pseudo-élément « clearfix » `::after` |

<hr class="hr-text" data-content="Pourquoi les deux ?">

## Pourquoi utiliser des sélecteurs de classe **et** d'attribut ?

Trois raisons :

1. **Clarté du code.** `<div center flex>` est plus court et plus facile à parcourir que `<div class="center flex">`. Pour les pages riches en utilitaires, la forme avec attribut permet de réserver `class` aux classes d'état sémantiques.
2. **Code HTML généré par l'IA.** Les grands modèles de langage (LLM) produisent des attributs de manière plus fiable que les longues listes `class=" "`. Les attributs sont moins sujets aux fautes de frappe.
3. **Aucun coût d'exécution.** Les deux formes se compilent en des sélecteurs identiques dans les mêmes règles CSS : pas de JavaScript, pas de commutateurs de préprocesseur. Choisissez l'une ou l'autre, ou les deux, et mélangez-les librement.

Les sélecteurs d'attributs sont du code HTML valide : il s'agit d'*attributs de données personnalisés* au sens du HTML5. Ils s'affichent correctement, survivent à un aller-retour par `outerHTML` et ne déclenchent aucun avertissement du validateur.

[Parcourir les design tokens →](/fr/tokens/) · [Échelle d'espacement →](/fr/spacing/) · [Couches de cascade →](/fr/cascade-layers/)
