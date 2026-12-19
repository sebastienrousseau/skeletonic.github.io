---
title: "Skeletonic CSS: seguridad y cadena de suministro de software"
description: "Cómo protege el proyecto Skeletonic su proceso de build y de publicación, publica el inventario de su software y gestiona los informes de seguridad."
layout: page
permalink: https://skeletonic.com/es/seguridad/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "seguridad css, sbom, cyclonedx, provenance de npm, openssf scorecard, cadena de suministro"
language: es
schema_type: "TechArticle"
translation_key: "/security/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "Un framework CSS de código abierto que empieza por debajo de 1 kB comprimido con gzip, con diseños adaptables, tipografía fluida y componentes de interfaz opcionales."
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
nav_1_label: "Primeros pasos"
nav_1_url: "/es/primeros-pasos/"
nav_2_label: "Componentes"
nav_2_url: "/es/componentes/"
nav_3_label: "Ejemplos"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "Acerca de"
foot_a_1_label: "Acerca de"
foot_a_1_url: "/es/acerca-de/"
foot_a_2_label: "Hecho con SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Legal"
foot_b_1_label: "Accesibilidad"
foot_b_1_url: "/es/accesibilidad/"
foot_b_2_label: "Condiciones de uso"
foot_b_2_url: "/es/terminos/"
foot_b_3_label: "Política de privacidad"
foot_b_3_url: "/es/privacidad/"
foot_c_title: "Soporte"
foot_c_1_label: "Contacto"
foot_c_1_url: "/es/contacto/"
foot_d_title: "Síguenos"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "Skeletonic: prácticas de seguridad y de publicación"
---

Skeletonic publica versiones con enlaces al código fuente, checksums de los archivos y provenance del paquete, para que puedas rastrear el CSS que instalas hasta un build.

## Verificar una versión

El [archivo de versiones de GitHub](https://github.com/sebastienrousseau/skeletonic-stylus/releases) lista los checksums SHA-256 de los paquetes subidos. El tarball de npm también contiene una lista de materiales de software (SBOM) de CycloneDX en `sbom.json`.

Para ver la versión del paquete registrada en su SBOM, instala el paquete y ejecuta este comando desde tu proyecto:

```sh
jq -r '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/sbom.json
```

## Comprobar la provenance de npm

El paquete npm enlaza con su código fuente y su build mediante la [provenance de npm](https://docs.npmjs.com/generating-provenance-statements).

## Informar de una vulnerabilidad

[Informa de una vulnerabilidad de forma privada en GitHub](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new). Incluye la versión afectada del paquete y los detalles que ayuden al mantenedor a reproducir y evaluar el problema. La [política de seguridad de la biblioteca](https://github.com/sebastienrousseau/skeletonic-stylus/security/policy) cubre cómo informar, las versiones con soporte y los tiempos de respuesta.
