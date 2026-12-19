---
title: "Journal des modifications de Skeletonic CSS"
description: "Les notes de version de Skeletonic CSS : nouveautés, correctifs et changements des feuilles de style. Vérifiez ce qui change avant de mettre à jour."
layout: page
permalink: https://skeletonic.com/fr/journal/
date: 2026-05-03
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "journal des modifications skeletonic, notes de version, v2.0.0, oklch, CSS Grid, requêtes de conteneur, transitions de vue, SemVer"
language: fr
schema_type: "TechArticle"
translation_key: "/changelog/"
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
headline: "Notes de version de Skeletonic CSS"
---

## skeletonic.com – Mise à jour du site en mai 2026

Mises à jour de la documentation du site fournies avec la version 2.0.0 de la bibliothèque. Celles-ci ne font pas partie du bundle de la bibliothèque ; elles décrivent les modifications apportées à ce site lui-même.

- **28 langues.** L'anglais et 27 traductions (ar, bn, cs, de, es, fil, fr, ha, he, hi, id, it, ja, ko, nl, pl, pt-br, ro, ru, sv, th, tr, uk, vi, yo, zh-hans, zh-hant). Sélecteur de langue dans le pied de page ; chaque page détermine la langue préférée de l'utilisateur à partir de `Accept-Language` si aucun choix n'a été enregistré.
- **Service worker.** Priorité au cache pour les ressources statiques, priorité au réseau avec un délai d'expiration de 3 secondes pour le HTML, et recours à la page localisée `/<locale>/offline/` lorsque le réseau est inaccessible.
- **Logo du hero.** Logo en amélioration progressive. Le texte `<h1>` reste dans le DOM (text-indent: -9999px) afin que les lecteurs d'écran, les moteurs de recherche, les clients en mode lecture et les visiteurs dont le CSS est désactivé puissent toujours accéder au titre de la page ; le CSS remplace l'élément visuel par un fichier SVG hébergé sur un CDN.
- **Recherche différée.** Le fichier `/js/search-data.json` (~51 ko non compressée / ~10 ko gzip) n'est récupérée que lors de la première ouverture avec ⌘K. Une promesse au niveau du module met la réponse en cache, de sorte que les ouvertures suivantes ne nécessitent aucun transfert réseau.
- **Contrôles CI.** `node scripts/verify-site.mjs` effectue localement les mêmes vérifications que la CI : présence de la documentation, codes d'état 200 pour les ressources, axe-core en mode clair et sombre, `<html lang>` par locale, enregistrement du service worker, absence d'erreurs dans la console, score Lighthouse mobile de 100×4 sur toutes les pages clés.
- **Contraste en mode sombre : test réussi.** Tous les composants situés sous `light-dark()` ont été analysés et validés par rapport à axe-core dans les deux schémas – aucune violation des normes WCAG 2.2 sur 10 pages × 2 schémas.

---

## v2.0.0 – mai 2026 (version actuelle)

La version majeure « 2026 baseline ». Toutes les fonctionnalités CSS modernes intégrées dans la fenêtre Baseline 2024-2026 font désormais partie intégrante de la bibliothèque. Les noms de classes déjà utilisés par les utilisateurs sont conservés ; en revanche, les tokens sous-jacents, les primitives de mise en page et les utilitaires d'animation sont entièrement nouveaux.

### Système de couleurs moderne – OKLCH

- Chaque token de couleur (marque, état, gris et mots-clés) passe de `hsl()` à `oklch()`. Des transitions visuellement homogènes de `$grey-100` à `$grey-1000`, une gamme de couleurs étendue native (P3) sur les écrans compatibles, et un contraste constant pour chaque nuance.
- Les tokens de surface (`--background-color`, `--foreground-color`) et les surcharges `prefers-color-scheme: dark` sont aussi en OKLCH ; ainsi, le mode sombre ne présente plus de variations de saturation entre les zones claires et sombres.

### Couches de cascade CSS natives

- `skeletonic.styl` indique désormais l'ordre des couches en tête de fichier :

  ```css
  @layer skeletonic.base, skeletonic.layout,
         skeletonic.elements, skeletonic.components;
  ```

  Chaque sous-arborescence s'importe dans sa `@layer` correspondante. Placez une surcharge hors couche n'importe où dans votre projet et elle l'emportera toujours : pas de conflit de spécificité, pas d'`!important`.

### Grille CSS native – `.grid`, `.grid-cols-N`, `.col-span-N`

- La grille Flexbox héritée `.flex-1`…`.flex-12` est remplacée par un système CSS Grid moderne :

  ```html
  <section class="grid grid-cols-3">
    <article class="card">…</article>
    <article class="card">…</article>
    <article class="card col-span-2">spans two cells</article>
  </section>
  ```

  `.grid` définit `display: grid; gap: var(--gr-fsb)` ; `.grid-cols-N` génère `grid-template-columns: repeat(N, minmax(0, 1fr))` ; `.col-span-N` correspond simplement à `grid-column: span N`. Moins de CSS, plus de puissance de mise en page, sans les bizarreries de fusion des marges.

### Requêtes de conteneur sur `.card`

- `components/card.styl` définit `container-type: inline-size`. La mise en page interne d'une carte s'adapte à la **largeur de la carte elle-même**, et non à celle de la fenêtre d'affichage ; ainsi, une carte étroite parce qu'elle se trouve dans une barre latérale s'adapte automatiquement, même sur une page large.
- Associé à `:has()` pour une mise en forme tenant compte de l'élément parent (par exemple, un `.alert` contenant un lien), cela permet à la bibliothèque d'atteindre la Baseline 2026.

### Utilitaires d'animation modernes

- `src/stylus/utilities/animations.styl` introduit :
  - Des utilitaires pour l'**API View Transitions** : `.view-transition-name-root`, `-header`, `-main`, `-footer`, `-article`, `-section`. Placez-en un de chaque côté d'une transition de page de type SPA et le navigateur effectuera nativement un fondu enchaîné ou une transformation de l'élément désigné.
  - Les primitives **d'animation basées sur le défilement** – `.scroll-timeline` et `.animate-on-scroll` – s'intègrent à l'API native `scroll-timeline-name` / `animation-timeline: view()`.
- Entièrement natif, accéléré par GPU, sans moteur d'exécution JavaScript.

### Bundle et contrôles de qualité

- Fichier compilé : **38,8&nbsp;Ko brut / 7,7&nbsp;Ko gzip / 6,7&nbsp;Ko brotli** – en dessous des plafonds CI de 48 / 10 / 8&nbsp;Ko.
- Contrôle axe-core au vert : aucune violation des WCAG 2.2 sur la page de démonstration.
- SBOM CycloneDX mise à jour ; le workflow de publication npm signe l'archive tar v2.0.0 et en atteste la provenance.

### Notes de migration (v1.1.7 → v2.0.0)

- **Tokens de couleur.** Les noms restent inchangés (`--cl-primary`, `--bg-success`, `$grey-500`, etc.), mais les valeurs associées sont désormais OKLCH. Le rendu visuel est proche de celui de la version 1.1.7, mais n'est pas identique au pixel près ; veuillez vérifier toutes les captures d'écran de votre design system.
- **Système de grille.** `.flex-1`…`.flex-12` a été supprimé. Remplacez-le par `<div class="grid grid-cols-{N}"><div class="col-span-{M}">…`. Consultez [/components/#grid](/fr/composants/#grid) pour connaître la nouvelle syntaxe.
- **Utilitaires d’espacement.** L’échelle en pourcentage à 12 niveaux (`.padding-0`…`.padding-11`, `.margin-0`…`.margin-11`) est remplacée par une échelle « t-shirt » en rem à cinq niveaux : `xs` / `sm` / `md` / `lg` / `xl`. Ainsi, `.padding-3` → `.padding-md` (1,62 rem), `.margin-bottom-5` → `.margin-bottom-lg` (≈ 2,62 rem). Ces cinq niveaux couvrent la même plage visuelle tout en offrant un modèle mental plus clair et permettent d’économiser environ 4 Ko de CSS compilé. Consultez [/spacing/](/fr/spacing/) pour découvrir l’échelle complète.
- **Couches de cascade.** Si vous utilisiez des surcharges `!important` pour l'emporter sur Skeletonic, vous pouvez très certainement les supprimer.

[Toutes les versions sur GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Historique">

## v1.1.7 – avril 2026

La phase de « préparation à la mise en production » : accessibilité (a11y), chaîne d'approvisionnement, hygiène du dépôt.

### Accessibilité (WCAG 2.2) et internationalisation
- **RTL via les propriétés logiques** : chaque déclaration de direction dans `margin-`, `padding-`, `border-`, `float`, `text-align` et le positionnement absolu est désormais logique (`margin-inline-*`, `inset-inline-*`, `text-align: start/end`, `float: inline-start/end`). Définissez `<html dir="rtl">` et l'axe inline s'inverse.
- **Les tokens de titres `--gr-h1`…`--gr-h6` sont désormais utilisés.** Auparavant, les règles `<h1>`-`<h6>` utilisaient une échelle distincte définie manuellement et les tokens exportés comportaient des valeurs Φⁿ inutilisables (h1 ≈ 29 rem).
- **`$primary` / `$secondary` assombris** pour un contraste AA sur le texte blanc des boutons, badges et liens.
- Des anneaux **focus-visible** ont été ajoutés à chaque élément interactif.
- Ajout d'un conteneur **`@media (prefers-reduced-motion)`** autour du module d'animations.
- Ajout de l'échange de tokens **`prefers-color-scheme: dark`**.

### Build et chaîne d'approvisionnement
- **SBOM CycloneDX** générée dans l'archive npm.
- **Budgets `size-limit`** appliqués en CI.
- **La vulnérabilité CVE-2023-44270** (retour à la ligne dans PostCSS) a été corrigée via `pnpm.overrides`.

## Anciennes versions

- **v1.1.6** – nettoyage interne, mises à jour des dépendances.
- **v1.1.5** – ajout de la palette Material.
- **v1.1.0** – palette Tachyons et refonte de la grille.
- **v1.0.5** – dernière version « héritée » avant la mise à niveau vers les WCAG 2.2.
- **v1.0.0** – première version publique (2018).

Pour l'historique commit par commit, voir la [page Releases de GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
