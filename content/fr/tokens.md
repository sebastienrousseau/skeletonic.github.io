---
title: "Design tokens CSS et propriétés personnalisées | Skeletonic"
description: "Personnalisez couleurs, typographie, espacement et focus de Skeletonic CSS avec des propriétés personnalisées, pour la page ou une section."
layout: page
permalink: https://skeletonic.com/fr/tokens/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "propriétés CSS personnalisées, design tokens, thème, mode sombre, variables CSS, changement de thème"
language: "fr"
schema_type: "TechArticle"
translation_key: "/tokens/"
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
headline: "Design tokens CSS et propriétés personnalisées"
---

Modifiez votre thème à l'aide du CSS. Skeletonic expose ses design tokens sous forme de propriétés personnalisées. Appliquez-les à l'élément `:root` pour l'ensemble de la page ou à une section spécifique afin de personnaliser l'apparence de cette partie de votre site.

```css
.my-section {
  --cl-primary: oklch(0.55 0.20 280);   /* purple */
  --gr-h1: 3.6rem;
}
```

Chaque composant qui résout ces tokens via la cascade reprend automatiquement la surcharge.

> **OKLCH depuis la v2.0.** Chaque token de marque, d'état et de gris est
> défini en [oklch()](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch) :
> un contraste perceptuellement uniforme, la prise en charge native de la gamme étendue (P3) et
> un espace colorimétrique unique qui se comporte de la même façon sous
> `prefers-color-scheme: dark`.

<hr class="hr-text" data-content="Marque">

## Couleurs de marque et d'état

Cliquez sur n'importe quel échantillon pour copier le nom du token. Passez la souris dessus pour prévisualiser la valeur en temps réel, telle qu'elle s'applique à la palette et au schéma de couleurs actuels.

<style>
  .token-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(11rem, 1fr));
    gap: .75rem;
    margin: 1rem 0 1.5rem;
    padding: 0;
    list-style: none;
  }
  .prose .token-grid > li { margin: 0; }
  .token-grid .token-card {
    display: grid;
    grid-template-columns: 1fr;
    justify-content: stretch;
    align-content: start;
    align-items: start;
    gap: .375rem;
    inline-size: 100%;
    min-block-size: 0;
    padding: .875rem;
    border: 1px solid var(--line-soft);
    border-radius: .625rem;
    background: var(--surface);
    color: var(--ink);
    font: inherit;
    line-height: 1.3;
    text-align: start;
    cursor: pointer;
  }
  .token-grid .token-card:hover { border-color: color-mix(in oklch, var(--swatch) 65%, var(--line-soft)); }
  .token-swatch {
    block-size: 3rem;
    border: 1px solid color-mix(in oklch, var(--swatch) 40%, transparent);
    border-radius: .375rem;
    background: var(--swatch);
  }
  .token-name { font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; font-size: .8125rem; font-weight: 600; overflow-wrap: anywhere; }
  .token-use { color: var(--ink-muted); font-size: .75rem; line-height: 1.4; }
  .token-card[data-token="--cl-primary"] { --swatch: var(--cl-primary); }
  .token-card[data-token="--cl-secondary"] { --swatch: var(--cl-secondary); }
  .token-card[data-token="--cl-success"] { --swatch: var(--cl-success); }
  .token-card[data-token="--cl-info"] { --swatch: var(--cl-info); }
  .token-card[data-token="--cl-warning"] { --swatch: var(--cl-warning); }
  .token-card[data-token="--cl-danger"] { --swatch: var(--cl-danger); }
  .token-card[data-token="--cl-grey-300"] { --swatch: var(--cl-grey-300); }
  .token-card[data-token="--cl-grey-700"] { --swatch: var(--cl-grey-700); }
</style>
<ul class="token-grid" data-token-grid>
  <li><button type="button" class="token-card" data-token="--cl-primary" aria-label="Copier --cl-primary"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-primary</span><span class="token-use">Boutons principaux, badges, liens</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-secondary" aria-label="Copier --cl-secondary"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-secondary</span><span class="token-use">Boutons secondaires, mise en évidence de code</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-success" aria-label="Copier --cl-success"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-success</span><span class="token-use">Alerte de réussite, <code>code.success</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-info" aria-label="Copier --cl-info"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-info</span><span class="token-use">Alerte d'information, <code>.alert-info</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-warning" aria-label="Copier --cl-warning"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-warning</span><span class="token-use">Alerte d’avertissement, <code>code.warning</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-danger" aria-label="Copier --cl-danger"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-danger</span><span class="token-use">Alerte d'erreur, <code>.input-error</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-grey-300" aria-label="Copier --cl-grey-300"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-grey-300</span><span class="token-use">Bordures, séparateurs</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-grey-700" aria-label="Copier --cl-grey-700"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-grey-700</span><span class="token-use">Texte du corps sur fond clair</span></button></li>
</ul>

Chaque couleur est associée à un token d'arrière-plan (`--bg-primary`, `--bg-secondary`, …) pour les surfaces teintées.

## Surface et texte

| Token | Défaut clair | Défaut sombre |
|---|---|---|
| `--background-color` | `#ffffff` | `#0d0d10` |
| `--foreground-color` | `#000000` | `#f5f5f7` |
| `--focus-ring-color` | `var(--link-color, #007aff)` | `var(--link-color, #4ea1ff)` |

Les valeurs sombres sont appliquées automatiquement à l'intérieur de `@media (prefers-color-scheme: dark)`. `color-scheme: light dark` est déclaré sur `:root`, ce qui fait que les contrôles de formulaire natifs et les barres de défilement changent également de couleur.

## Échelle de gris (10 niveaux)

`--cl-grey-100`… `--cl-grey-1000` – échelle monochrome utilisée pour les bordures, les ombres et les arrière-plans neutres.

## Couleurs des liens

| Token | Par défaut | Quand |
|---|---|---|
| `--link-color` | bleu de marque | Couleur par défaut des liens |
| `--link-color-active` | rouge | État `:active` |
| `--link-color-focus` | rouge | Base de l'anneau `:focus-visible` |
| `--link-color-hover` | rouge | État `:hover` |
| `--link-color-visited` | violet | `:visited` |

<hr class="hr-text" data-content="Typographie">

## Échelle typographique

| Token | Par défaut | Remarques |
|---|---|---|
| `--gr-fsb` | `1.62rem` | Corps grand |
| `--gr-fsl` | `2.01rem` | Corps très grand |
| `--gr-fsm` | `1.62rem` | Corps moyen |
| `--gr-fss` | `1.23rem` | Corps petit |

## Échelle des titres (utilisée par `<h1>` – `<h6>`)

Ce sont ces tokens qui déterminent réellement la taille des titres dans la version 2.0.0 : définissez-les sur n'importe quel élément parent pour changer la typographie.

| Token | Par défaut |
|---|---|
| `--gr-h1` | `4.2rem` |
| `--gr-h2` | `3.3rem` |
| `--gr-h3` | `2.6rem` |
| `--gr-h4` | `2.0rem` |
| `--gr-h5` | `1.6rem` |
| `--gr-h6` | `1.3rem` |

L'échelle par défaut utilise un rapport de 1,27 (tierce mineure) – choisi pour créer un rythme visuel à toutes les tailles, et non pour respecter la pureté de Φⁿ.

## Hauteurs de ligne

Les tokens de hauteur de ligne du corps et des titres, associés aux tokens de taille ci-dessus :

`--gr-lh`, `--gr-lhl`, `--gr-lhm`, `--gr-lhs`, `--gr-lh-h1`, `--gr-lh-h2`, `--gr-lh-h3`, `--gr-lh-h4`, `--gr-lh-h5`, `--gr-lh-h6`.

<hr class="hr-text" data-content="Constantes">

## Constantes du nombre d'or

Utilisées par l'échelle d'espacement, les utilitaires d'arrondi et partout où une proportion « naturelle » est nécessaire.

| Token | Valeur | Rôle |
|---|---|---|
| `--gr` | `1.62` | Φ (le nombre d'or) |
| `--gr-large` | `0.62` | 1/Φ |
| `--gr-medium` | `0.50` | point médian entre `gr-small` et `gr-large` |
| `--gr-small` | `0.38` | 1 − 1/Φ |

[En savoir plus sur les composants →](/fr/composants/) · [Découvrez les classes utilitaires →](/fr/utilities/) · [Échelle d'espacement →](/fr/spacing/)
