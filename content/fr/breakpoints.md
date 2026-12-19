---
title: "Points de rupture CSS adaptatifs | Skeletonic"
description: "Comment le conteneur de Skeletonic CSS s'adapte à chaque taille d'écran, et quels points de rupture utiliser quand votre contenu change de mise en page."
layout: page
permalink: https://skeletonic.com/fr/breakpoints/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "points de rupture CSS, conception adaptative, « mobile first », requêtes de conteneur, points de rupture en em"
language: "fr"
schema_type: "TechArticle"
translation_key: "/breakpoints/"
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
headline: "Points de rupture CSS adaptatifs"
---

Commencez par un `.container` pour obtenir une largeur de page lisible. Skeletonic adapte le conteneur à mesure que la fenêtre d'affichage s'agrandit, des téléphones aux grands écrans. Utilisez la référence ci-dessous lorsqu'une mise en page nécessite son propre point de rupture.

<hr class="hr-text" data-content="Pourquoi">

## Pourquoi y en a-t-il autant ?

Deux raisons :

1. **Il n'existe pas de « bon » point de rupture unique** valable pour tous les projets. Les requêtes de conteneur modernes résolvent enfin ce problème au niveau des composants, mais le conteneur au niveau de la page doit tout de même choisir une largeur de lecture. Opter pour 38 petites étapes rend un mauvais choix moins grave que d'en choisir 4 grandes.
2. **Les requêtes basées sur `em` s'adaptent aux préférences de l'utilisateur.** Chaque requête est relative à `em` : un utilisateur ayant défini sa taille de police de base à 24 px bénéficie automatiquement de seuils plus élevés, de sorte que la mise en page se réajuste lorsque *son* texte nécessite davantage d'espace, et non lorsque votre graphiste l'avait prévu.

<hr class="hr-text" data-content="Utilisation">

## Vous n'avez pas besoin d'y penser

Les 38 étapes constituent une valeur par défaut utilisée en interne par `.container`. Si vous rédigez le CSS de votre propre composant, privilégiez **les requêtes de conteneur** pour assurer l'adaptabilité au niveau du composant : elles font désormais partie de Baseline (Chrome 105 et versions ultérieures, Safari 16 et versions ultérieures, Firefox 110 et versions ultérieures) :

```css
.card {
  container-type: inline-size;
}

@container (min-width: 30em) {
  .card { padding: 2rem; }
}
```

Pour l'adaptabilité au niveau de la page, les points de rupture standard auxquels la plupart des équipes ont recours sont `48em` (≈ 768 px, tablette en mode portrait), `64em` (≈ 1 024 px, ordinateur portable) et `80em` (≈ 1 280 px, ordinateur de bureau). L'échelle à 38 niveaux de Skeletonic couvre toutes ces valeurs, ainsi que les écarts entre elles.

<hr class="hr-text" data-content="Plage">

## La gamme complète

Le seuil le plus bas est `13.75em` (220 px – téléphones mobiles classiques, vues détaillées sur montres connectées). Le plus élevé est `480em` (7 680 px – projection 8K ou affichages sur panneaux publicitaires). Entre ces deux valeurs, chaque taille de fenêtre d'affichage Web raisonnable correspond à au moins un niveau.

Si vous souhaitez examiner l'échelle exacte, sachez qu'elle est générée à partir d'une seule boucle `for` contenue dans [`src/stylus/layout/media-queries.styl`](https://github.com/sebastienrousseau/skeletonic-stylus/blob/main/src/stylus/layout/media-queries.styl).

[Introduction aux requêtes de conteneur (MDN) ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) · [Couches de cascade →](/fr/cascade-layers/) · [Parcourir les composants →](/fr/composants/)
