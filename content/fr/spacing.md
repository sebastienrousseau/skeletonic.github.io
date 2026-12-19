---
title: "Échelle d'espacement CSS | Skeletonic"
description: "L'échelle d'espacement de Skeletonic CSS pour des marges, paddings et gouttières cohérents, avec des exemples de mises en page, de formulaires et de composants."
layout: page
permalink: https://skeletonic.com/fr/spacing/
date: 2026-05-02
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "échelle d'espacement CSS, nombre d'or, utilitaire de padding, utilitaire de marge, système de mise en page"
language: "fr"
schema_type: "TechArticle"
translation_key: "/spacing/"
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
headline: "Échelle d'espacement CSS"
---

Donnez à vos mises en page un rythme cohérent grâce à une échelle d'espacement unique. Skeletonic utilise les mêmes paliers pour les marges, les paddings et les gouttières, ce qui permet aux petits contrôles et aux grandes sections de partager le même ensemble de valeurs.

<hr class="hr-text" data-content="Échelle">

## Les cinq paliers

| Classe | Valeur | Token | Usage |
|---|---:|---|---|
| `xs` | ~0,38&nbsp;rem | `var(--gr-small)rem` | Icônes de pastille, marge interne des badges, groupes très serrés |
| `sm` | ~0,62&nbsp;rem | `var(--gr-large)rem` | Écarts des formulaires en ligne, séparateurs de groupes de boutons |
| `md` | 1,62&nbsp;rem | `var(--gr-fsb)rem` | Padding par défaut du corps / des cartes |
| `lg` | ~2,62&nbsp;rem | `calc(var(--gr-fsb) × Φ)` | Respiration entre sections |
| `xl` | ~4,24&nbsp;rem | `calc(var(--gr-fsb) × Φ²)` | Séparation du hero et des grandes zones |

Les valeurs sont exprimées en **unités `rem`** ; elles s'adaptent ainsi à la taille de police de base de l'utilisateur, ce qui est idéal pour l'accessibilité et permet de reproduire exactement l'échelle typographique.

<hr class="hr-text" data-content="Visuel">

## Échelle visuelle

<style>
  .spacing-row{
    display:flex;
    align-items:center;
    gap:1rem;
    margin:.25rem 0;
    font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
    font-size:.875rem;
  }
  .spacing-row code{
    flex: 0 0 7.5rem;
    text-align:right;
  }
  .spacing-bar{
    background: oklch(0.55 0.2 250);
    height: 1rem;
    border-radius: 2px;
  }
  .spacing-bar-1 { inline-size: 0.38rem; }
  .spacing-bar-2 { inline-size: 0.62rem; }
  .spacing-bar-3 { inline-size: 1.62rem; }
  .spacing-bar-4 { inline-size: 2.62rem; }
  .spacing-bar-5 { inline-size: 4.24rem; }
</style>

<div class="spacing-row"><code>.padding-xs</code><div class="spacing-bar spacing-bar-1"></div></div>
<div class="spacing-row"><code>.padding-sm</code><div class="spacing-bar spacing-bar-2"></div></div>
<div class="spacing-row"><code>.padding-md</code><div class="spacing-bar spacing-bar-3"></div></div>
<div class="spacing-row"><code>.padding-lg</code><div class="spacing-bar spacing-bar-4"></div></div>
<div class="spacing-row"><code>.padding-xl</code><div class="spacing-bar spacing-bar-5"></div></div>

<hr class="hr-text" data-content="Formulaires">

## Formes de classes disponibles

Pour chaque palier (`xs` / `sm` / `md` / `lg` / `xl`), la bibliothèque génère :

```text
.padding-{size}            .margin-{size}
.padding-top-{size}        .margin-top-{size}
.padding-bottom-{size}     .margin-bottom-{size}

.padding-start-{size}      .margin-start-{size}     ← logical, RTL-aware
.padding-end-{size}        .margin-end-{size}       ← logical, RTL-aware
                           .margin-auto             ← centring helper
```

Les formes logiques (`-start` / `-end`) se transforment en `padding-inline-start` / `padding-inline-end` (ou `margin-inline-*`) ; elles s'inversent donc automatiquement dans `<html dir="rtl">`. Associez-les à la taille façon t-shirt pour obtenir `padding-start-md`, `margin-end-lg`, etc.

> **Migration de la v1.x vers la v2.0.** L'échelle numérique (de `.padding-0`
> à `.padding-11`, en pourcentages) a été remplacée par cette échelle en rem
> à cinq paliers. Le nouveau système est plus court, plus prévisible et plus
> simple à raisonner. Consultez le [journal des modifications](/fr/journal/)
> pour la liste complète des migrations.

[Parcourir les classes utilitaires →](/fr/utilities/) · [Design tokens →](/fr/tokens/)
