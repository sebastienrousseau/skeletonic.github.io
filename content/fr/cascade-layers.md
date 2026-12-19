---
title: "Couches de cascade CSS | Skeletonic"
description: "Chargez Skeletonic dans une couche de cascade CSS nommée et personnalisez-le avec vos styles : ordre de chargement et exemples concrets de surcharge."
layout: page
permalink: https://skeletonic.com/fr/cascade-layers/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "couches de cascade CSS, @layer, spécificité CSS, !important, remplacement de règles CSS, remplacement de règles dans un framework"
language: "fr"
schema_type: "TechArticle"
translation_key: "/cascade-layers/"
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
headline: "Couches de cascade CSS"
---

Chaque règle fournie par Skeletonic est intégrée dans une seule [couche de cascade](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer) CSS. Le fichier `skeletonic.min.css` compilé commence par cette déclaration :

```css
@layer skeletonic.reset, skeletonic.tokens, skeletonic.layout,
       skeletonic.elements, skeletonic.components, skeletonic.utilities;
@layer skeletonic { /* …everything else… */ }
```

Au sein de la couche, l'ordre de la cascade correspond à la pile conceptuelle : réinitialisation → tokens → mise en page → éléments → composants → utilitaires.

<hr class="hr-text" data-content="Pourquoi">

## Pourquoi est-ce important ?

**Tout ce que vous écrivez en dehors d’une couche l’emporte toujours.** Cela inclut le CSS de vos composants, vos ajustements pour le mode sombre, vos styles de page ponctuels : ils s’appliquent sans avoir recours à des astuces de spécificité, sans `!important`, et sans chercher à surpasser les sélecteurs du framework.

Essayez donc. Insérez ceci dans n'importe quelle page qui charge déjà Skeletonic :

```css
.button {
  background: hot pink;
  border-radius: 0;
}
```

La surcharge du bouton s'applique, même si le sélecteur `.button` de Skeletonic cible exactement le même élément. La règle hors couche l'emporte, car **le niveau de cascade hors couche passe toujours avant toute couche nommée**.

<hr class="hr-text" data-content="Sous-couches">

## Sous-couches

Les six sous-couches de Skeletonic permettent de cibler le framework avec une précision chirurgicale. Pour surcharger uniquement les tokens d'espacement sans toucher aux composants :

```css
@layer skeletonic.tokens {
  :root {
    --gr-h1: 5rem;
    --cl-primary: hsl(280, 80%, 45%);
  }
}
```

Ou bien pour fournir votre propre couche de composants qui s'intègre dans la cascade *au-dessus* des composants de Skeletonic, mais *en dessous* de ses utilitaires :

```css
@layer skeletonic, app-components, skeletonic.utilities;

@layer app-components {
  .my-card { /* … */ }
}
```

<hr class="hr-text" data-content="Prise en charge">

## Prise en charge des navigateurs

Les couches de cascade sont une fonctionnalité de 2022. Prise en charge de base : Chrome 99, Firefox 97, Safari 15.4. **Tous les navigateurs « evergreen » ainsi que les versions de Safari des deux dernières années prennent en charge les couches.** Le fichier `.browserslistrc` de Skeletonic cible `> 0.5%, last 2 versions, Firefox ESR, not dead`, et tous ces navigateurs prennent en charge `@layer`.

Dans le cas improbable où vous devriez prendre en charge un navigateur plus ancien, un navigateur non pris en charge verra les règles de Skeletonic avec leur spécificité naturelle : ces règles s'appliquent toujours, mais vous ne pouvez tout simplement pas les remplacer par du CSS hors couche. Il s'agit là d'une dégradation gracieuse, et non d'une rupture de fonctionnalité.

[Consultez la spécification @layer sur MDN ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer) · [Design tokens →](/fr/tokens/) · [Parcourez les composants →](/fr/composants/)
