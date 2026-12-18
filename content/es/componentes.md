---
title: "Componentes CSS con ejemplos HTML en vivo | Skeletonic"
description: "Prueba botones, formularios, tarjetas, alertas, diálogos y grids de Skeletonic CSS, con vista previa en vivo y HTML para copiar del bundle UI opcional."
layout: page
permalink: https://skeletonic.com/es/componentes/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "skeletonic componentes, botones, tarjetas, formularios, alertas, badges, cabecera, barra de navegación, menú hamburguesa solo con css"
language: es
translation_key: "/components/"
name: "Skeletonic"
logo: "/images/logo.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui.min.css"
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
nav_4_label: "Plantillas"
nav_4_url: "/templates/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "Acerca de"
foot_a_1_label: "Acerca de"
foot_a_1_url: "/es/acerca-de/"
foot_a_2_label: "Hecho con SSG"
foot_a_2_url: "/made-with-ssg/index.html"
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
headline: "Componentes CSS"
lead: "Prueba cada componente y copia su HTML."
---

<div class="component-guide">

<div class="component-rail"><nav aria-label="Ejemplos de componentes">
<div class="component-nav-group">
<a class="component-nav-category" href="#inputs">Botones y badges</a>
<ul>
<li><a href="#buttons">Botones</a></li>
<li><a href="#button-shapes">Formas de botón</a></li>
<li><a href="#button-groups">Grupos de botones</a></li>
<li><a href="#badges">Badges</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#forms">Formularios</a>
<ul>
<li><a href="#form-fields">Campos de formulario</a></li>
<li><a href="#status-inputs">Estados de validación</a></li>
<li><a href="#fieldsets">Fieldsets</a></li>
<li><a href="#toggles">Interruptores</a></li>
<li><a href="#checkboxes">Casillas de verificación</a></li>
<li><a href="#radios">Botones de opción</a></li>
<li><a href="#range">Control deslizante</a></li>
<li><a href="#file-upload">Selector de archivos</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#feedback">Feedback</a>
<ul>
<li><a href="#alerts">Alertas</a></li>
<li><a href="#loaders">Indicadores de carga</a></li>
<li><a href="#progress">Progreso</a></li>
<li><a href="#meter">Medidor</a></li>
<li><a href="#skeleton">Marcadores de carga</a></li>
<li><a href="#empty">Estados vacíos</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#surface">Tarjetas y tablas</a>
<ul>
<li><a href="#cards">Tarjetas</a></li>
<li><a href="#tables">Tablas</a></li>
<li><a href="#summary-list">Listas de resumen</a></li>
<li><a href="#avatar">Avatares</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#typography">Contenido</a>
<ul>
<li><a href="#code-blocks">Código y atajos de teclado</a></li>
<li><a href="#lists">Listas</a></li>
<li><a href="#dividers">Separadores</a></li>
<li><a href="#link-effects">Efectos de enlace</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#layout">Layout y medios</a>
<ul>
<li><a href="#grid">Grid</a></li>
<li><a href="#header">Cabecera adaptable</a></li>
<li><a href="#avatars">Marcos multimedia</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#navigation">Navegación</a>
<ul>
<li><a href="#breadcrumb">Migas de pan</a></li>
<li><a href="#steps">Pasos</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#overlays">Superposiciones y desplegables</a>
<ul>
<li><a href="#accordions">Acordeones</a></li>
<li><a href="#dropdowns">Desplegables</a></li>
<li><a href="#modals">Diálogos</a></li>
<li><a href="#tooltips">Tooltips</a></li>
</ul>
</div>
</nav></div>

<div class="component-toolbar">
<details class="component-index">
<summary>Explorar componentes</summary>
<nav aria-label="Ejemplos de componentes">
<div class="component-nav-group">
<a class="component-nav-category" href="#inputs">Botones y badges</a>
<ul>
<li><a href="#buttons">Botones</a></li>
<li><a href="#button-shapes">Formas de botón</a></li>
<li><a href="#button-groups">Grupos de botones</a></li>
<li><a href="#badges">Badges</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#forms">Formularios</a>
<ul>
<li><a href="#form-fields">Campos de formulario</a></li>
<li><a href="#status-inputs">Estados de validación</a></li>
<li><a href="#fieldsets">Fieldsets</a></li>
<li><a href="#toggles">Interruptores</a></li>
<li><a href="#checkboxes">Casillas de verificación</a></li>
<li><a href="#radios">Botones de opción</a></li>
<li><a href="#range">Control deslizante</a></li>
<li><a href="#file-upload">Selector de archivos</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#feedback">Feedback</a>
<ul>
<li><a href="#alerts">Alertas</a></li>
<li><a href="#loaders">Indicadores de carga</a></li>
<li><a href="#progress">Progreso</a></li>
<li><a href="#meter">Medidor</a></li>
<li><a href="#skeleton">Marcadores de carga</a></li>
<li><a href="#empty">Estados vacíos</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#surface">Tarjetas y tablas</a>
<ul>
<li><a href="#cards">Tarjetas</a></li>
<li><a href="#tables">Tablas</a></li>
<li><a href="#summary-list">Listas de resumen</a></li>
<li><a href="#avatar">Avatares</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#typography">Contenido</a>
<ul>
<li><a href="#code-blocks">Código y atajos de teclado</a></li>
<li><a href="#lists">Listas</a></li>
<li><a href="#dividers">Separadores</a></li>
<li><a href="#link-effects">Efectos de enlace</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#layout">Layout y medios</a>
<ul>
<li><a href="#grid">Grid</a></li>
<li><a href="#header">Cabecera adaptable</a></li>
<li><a href="#avatars">Marcos multimedia</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#navigation">Navegación</a>
<ul>
<li><a href="#breadcrumb">Migas de pan</a></li>
<li><a href="#steps">Pasos</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#overlays">Superposiciones y desplegables</a>
<ul>
<li><a href="#accordions">Acordeones</a></li>
<li><a href="#dropdowns">Desplegables</a></li>
<li><a href="#modals">Diálogos</a></li>
<li><a href="#tooltips">Tooltips</a></li>
</ul>
</div>
</nav>
</details>
<a href="https://docs.skeletonic.com/components/">Referencia completa</a>
</div>

<div class="component-content">

<section class="component-category" aria-labelledby="inputs">

<header class="component-category-header">
<h2 id="inputs">Botones y badges</h2>
<p>Acciones y etiquetas de estado.</p>
</header>

<article class="component-entry" aria-labelledby="buttons">

<h3 id="buttons">Botones</h3>
<p class="component-description">Da a la acción principal un botón relleno. Usa un contorno para una acción más discreta.</p>

<div class="component-preview">
<section aria-labelledby="buttons">
<p>
  <button type="button" class="button primary">Primario</button>
  <button type="button" class="button secondary">Secundario</button>
  <button type="button" class="button tertiary">Terciario</button>
</p>
</section>
<p class="button-variants">
  <button type="button" class="button primary-outline">Primario con contorno</button>
  <button type="button" class="button secondary-outline">Secundario con contorno</button>
</p>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;button type="button" class="button primary"&gt;Primary&lt;/button&gt;&#10;&lt;button type="button" class="button secondary"&gt;Secondary&lt;/button&gt;&#10;&lt;button type="button" class="button tertiary"&gt;Tertiary&lt;/button&gt;&#10;&#10;&lt;button type="button" class="button primary-outline"&gt;Primary outline&lt;/button&gt;&#10;&lt;button type="button" class="button secondary-outline"&gt;Secondary outline&lt;/button&gt;</code></pre>
</details>

<p class="component-note">Usa <code>&lt;button&gt;</code> para acciones y <code>&lt;a href&gt;</code> para destinos.</p>

</article>

<article class="component-entry" aria-labelledby="button-shapes">

<h3 id="button-shapes">Formas de botón</h3>
<p class="component-description">Elige una forma que encaje con la etiqueta o el icono. Da un nombre accesible a los botones que solo tienen icono.</p>

<div class="component-preview">
<section aria-labelledby="button-shapes">
<p>
  <button type="button" class="btn">Cuadrado</button>
  <button type="button" class="btn btn-round" aria-label="Botón redondo">●</button>
  <button type="button" class="btn btn-oval">Óvalo</button>
  <button type="button" class="btn btn-outline">Contorno</button>
</p>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;button type="button" class="btn"&gt;Square&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-round" aria-label="Round button"&gt;●&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-oval"&gt;Oval&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-outline"&gt;Outline&lt;/button&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="button-groups">

<h3 id="button-groups">Grupos de botones</h3>
<p class="component-description">Mantén juntas las acciones relacionadas. Añade la clase block cuando una acción deba ocupar toda su fila.</p>

<div class="component-preview">
<section aria-labelledby="button-groups">
<div class="button-group">
  <a href="#button-groups" class="button primary">Guardar</a>
  <a href="#button-groups" class="button secondary">Guardar como borrador</a>
  <a href="#button-groups" class="button warning">Descartar</a>
</div>
<p class="demo-spaced">
  <a href="#button-groups" class="button primary block">Llamada a la acción a todo el ancho</a>
</p>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;div class="button-group"&gt;&#10;  &lt;a href="#button-groups" class="button primary"&gt;Save&lt;/a&gt;&#10;  &lt;a href="#button-groups" class="button secondary"&gt;Save as draft&lt;/a&gt;&#10;  &lt;a href="#button-groups" class="button warning"&gt;Discard&lt;/a&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;a href="#button-groups" class="button primary block"&gt;Full-width call to action&lt;/a&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="badges">

<h3 id="badges">Badges</h3>
<p class="component-description">Nombra un estado o una categoría con una etiqueta corta.</p>

<div class="component-preview">
<section aria-labelledby="badges">
<p>
  <span class="badge">Por defecto</span>
  <span class="badge primary">Primario</span>
  <span class="badge success">Éxito</span>
  <span class="badge warning">Aviso</span>
  <span class="badge danger">Peligro</span>
</p>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;span class="badge"&gt;Default&lt;/span&gt;&#10;&lt;span class="badge primary"&gt;Primary&lt;/span&gt;&#10;&lt;span class="badge success"&gt;Success&lt;/span&gt;&#10;&lt;span class="badge warning"&gt;Warning&lt;/span&gt;&#10;&lt;span class="badge danger"&gt;Danger&lt;/span&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="forms">

<header class="component-category-header">
<h2 id="forms">Formularios</h2>
<p>Campos, etiquetas y estados de entrada.</p>
</header>

<article class="component-entry" aria-labelledby="form-fields">

<h3 id="form-fields">Campos de formulario</h3>
<p class="component-description">Pon una etiqueta visible encima de cada campo. Mantén los controles alineados en el mismo borde.</p>

<div class="component-preview">
<div class="form-preview">
  <div class="form-preview-fields">
    <div>
      <label for="demo-name">Nombre</label>
      <input id="demo-name" type="text" placeholder="Alex Morgan" autocomplete="name">
    </div>
    <div>
      <label for="demo-email">Correo electrónico</label>
      <input id="demo-email" type="email" placeholder="alex@example.com" autocomplete="email">
    </div>
    <div>
      <label for="demo-msg">Mensaje</label>
      <textarea id="demo-msg" rows="3" placeholder="¿Cómo podemos ayudarte?"></textarea>
    </div>
    <button type="button" class="form-preview-send" popovertarget="form-preview-note">Enviar vista previa</button>
  </div>
  <div id="form-preview-note" class="form-preview-note" popover>
    <p>Esto es una demo. Tu mensaje no se ha enviado.</p>
    <button type="button" popovertarget="form-preview-note" popovertargetaction="hide">Cerrar</button>
  </div>
</div>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;form&gt;&#10;  &lt;p&gt;* Required&lt;/p&gt;&#10;  &lt;label&gt;Name *&#10;    &lt;input name="name"&#10;      required&gt;&#10;  &lt;/label&gt;&#10;  &lt;label&gt;Email *&#10;    &lt;input type="email"&#10;      name="email" required&gt;&#10;  &lt;/label&gt;&#10;  &lt;label&gt;Message&#10;    &lt;textarea name="message"&#10;      rows="3"&gt;&lt;/textarea&gt;&#10;  &lt;/label&gt;&#10;  &lt;button&gt;Send&lt;/button&gt;&#10;&lt;/form&gt;</code></pre>
</details>

<p class="component-note">Explica cualquier marca de campo obligatorio y usa texto para describir los errores de validación.</p>

</article>

<article class="component-entry" aria-labelledby="status-inputs">

<h3 id="status-inputs">Estados de validación</h3>
<p class="component-description">Acompaña el color de un campo con un mensaje que explique su estado.</p>

<div class="component-preview">
<section aria-labelledby="status-inputs">
<div class="status-examples" role="group" aria-label="Demo de campos de estado">
  <div><label for="status-primary">Primario</label><input id="status-primary" type="text" class="input-primary" placeholder="Referencia del pedido"></div>
  <div><label for="status-success">Guardado</label><input id="status-success" type="text" class="input-success" value="Alex Morgan"></div>
  <div><label for="status-warning">Revisa esto</label><input id="status-warning" type="text" class="input-warning" placeholder="Código postal"></div>
  <div><label for="status-error">Correo no válido</label><input id="status-error" type="email" class="input-error" aria-invalid="true" value="not-an-email"></div>
  <div><label for="status-info">Opcional</label><input id="status-info" type="text" class="input-info" placeholder="Nombre de la empresa"></div>
</div>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;input type="text"  class="input-primary"   placeholder="Primary"&gt;&#10;&lt;input type="text"  class="input-success"   placeholder="Saved"&gt;&#10;&lt;input type="text"  class="input-warning"   placeholder="Check this"&gt;&#10;&lt;input type="email" class="input-error"     value="not-an-email"&gt;&#10;&lt;input type="text"  class="input-info"      placeholder="FYI"&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="fieldsets">

<h3 id="fieldsets">Fieldsets</h3>
<p class="component-description">Agrupa los controles relacionados en un fieldset y da al grupo una leyenda.</p>

<div class="component-preview">
<section aria-labelledby="fieldsets">
<fieldset>
  <legend>Preferencias de notificación</legend>
  <p>
    <input id="demo-email-pref" type="checkbox" checked>
    <label for="demo-email-pref">Resumen por correo</label>
  </p>
  <p>
    <input id="demo-sms-pref" type="checkbox">
    <label for="demo-sms-pref">Alertas por SMS</label>
  </p>
</fieldset>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Notification preferences&lt;/legend&gt;&#10;  &lt;p&gt;&#10;    &lt;input id="email-pref" type="checkbox" checked&gt;&#10;    &lt;label for="email-pref"&gt;Email digest&lt;/label&gt;&#10;  &lt;/p&gt;&#10;  &lt;p&gt;&#10;    &lt;input id="sms-pref" type="checkbox"&gt;&#10;    &lt;label for="sms-pref"&gt;SMS alerts&lt;/label&gt;&#10;  &lt;/p&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="toggles">

<h3 id="toggles">Interruptores</h3>
<p class="component-description">Usa un interruptor cuando un ajuste pueda estar activado o desactivado.</p>

<div class="component-preview">
<section aria-labelledby="toggles">
<p>
  <label class="demo-toggle-label" for="updates-demo">
    <input id="updates-demo" type="checkbox" role="switch" class="toggle" checked>
    <span>Activar actualizaciones automáticas</span>
  </label>
</p>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;label class="demo-toggle-label" for="updates-demo"&gt;&#10;  &lt;input id="updates-demo" type="checkbox" role="switch" class="toggle" checked&gt;&#10;  &lt;span&gt;Enable Automatic Updates&lt;/span&gt;&#10;&lt;/label&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="checkboxes">

<h3 id="checkboxes">Casillas de verificación</h3>
<p class="component-description">Deja que la gente elija tantas opciones como necesite. Agrupa las opciones relacionadas bajo una misma leyenda.</p>

<div class="component-preview">
<fieldset>
  <legend>Novedades de versiones</legend>
  <label><input type="checkbox" name="updates" value="features" checked> Nuevas funciones</label>
  <label><input type="checkbox" name="updates" value="maintenance"> Avisos de mantenimiento</label>
</fieldset>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Release updates&lt;/legend&gt;&#10;  &lt;label&gt;&lt;input type="checkbox" name="updates" value="features" checked&gt; New features&lt;/label&gt;&#10;  &lt;label&gt;&lt;input type="checkbox" name="updates" value="maintenance"&gt; Maintenance notices&lt;/label&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="radios">

<h3 id="radios">Botones de opción</h3>
<p class="component-description">Usa botones de opción para elegir una sola opción de una lista corta.</p>

<div class="component-preview">
<fieldset>
  <legend>Método de entrega</legend>
  <label><input type="radio" name="delivery" value="email" checked> Correo electrónico</label>
  <label><input type="radio" name="delivery" value="workspace"> Bandeja del espacio de trabajo</label>
</fieldset>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Delivery method&lt;/legend&gt;&#10;  &lt;label&gt;&lt;input type="radio" name="delivery" value="email" checked&gt; Email&lt;/label&gt;&#10;  &lt;label&gt;&lt;input type="radio" name="delivery" value="workspace"&gt; Workspace inbox&lt;/label&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="range">

<h3 id="range">Control deslizante</h3>
<p class="component-description">Deja que la gente elija un valor aproximado entre límites visibles.</p>

<div class="component-preview">
<label for="preview-range">Zoom de la vista previa</label>
<input class="slider" id="preview-range" type="range" min="50" max="150" step="10" value="100">
<p>Del 50 % al 150 %</p>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;label for="preview-range"&gt;Preview zoom&lt;/label&gt;&#10;&lt;input class="slider" id="preview-range" type="range" min="50" max="150" step="10" value="100"&gt;&#10;&lt;p&gt;50% to 150%&lt;/p&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="file-upload">

<h3 id="file-upload">Selector de archivos</h3>
<p class="component-description">Muestra los formatos aceptados junto al selector de archivos nativo.</p>

<div class="component-preview">
<label for="document-file">Briefing del proyecto</label>
<p id="document-formats">Solo archivos PDF.</p>
<input class="file-upload" type="file" id="document-file"
  name="brief" accept=".pdf,application/pdf" aria-describedby="document-formats">
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;label for="document-file"&gt;Project brief&lt;/label&gt;&#10;&lt;p id="document-formats"&gt;PDF files only.&lt;/p&gt;&#10;&lt;input class="file-upload" type="file" id="document-file"&#10;  name="brief" accept=".pdf,application/pdf" aria-describedby="document-formats"&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="feedback">

<header class="component-category-header">
<h2 id="feedback">Feedback</h2>
<p>Mensajes y estados de carga.</p>
</header>

<article class="component-entry" aria-labelledby="alerts">

<h3 id="alerts">Alertas</h3>
<p class="component-description">Confirma un resultado, señala un problema o explica qué requiere atención.</p>

<div class="component-preview">
<section aria-labelledby="alerts">
<div class="alert alert-primary" role="alert">
<strong>Atención.</strong> Esta es una alerta principal.
</div>

<div class="alert alert-success" role="status">
<strong>Guardado.</strong> Tus cambios se han guardado.
</div>

<div class="alert alert-warning" role="alert">
<strong>Cuidado.</strong> Esta acción afecta a un estado compartido.
</div>

<div class="alert alert-error" role="alert">
<strong>Error.</strong> No se pudo guardar el formulario.
</div>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;div class="alert alert-primary" role="alert"&gt;&#10;  &lt;strong&gt;Heads up.&lt;/strong&gt; This is a primary alert.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-success" role="status"&gt;&#10;  &lt;strong&gt;Saved.&lt;/strong&gt; Your changes are persisted.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-warning" role="alert"&gt;&#10;  &lt;strong&gt;Careful.&lt;/strong&gt; This action affects shared state.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-error" role="alert"&gt;&#10;  &lt;strong&gt;Error.&lt;/strong&gt; Could not save the form.&#10;&lt;/div&gt;</code></pre>
</details>

<p class="component-note">Usa <code>role=status</code> para avisos rutinarios. Reserva <code>role=alert</code> para problemas que requieren atención inmediata.</p>

</article>

<article class="component-entry" aria-labelledby="loaders">

<h3 id="loaders">Indicadores de carga</h3>
<p class="component-description">Muestra un indicador de carga mientras hay trabajo en curso. Etiquétalo para que las tecnologías de apoyo puedan identificarlo.</p>

<div class="component-preview">
<section aria-labelledby="loaders">
<p class="demo-controls-row">
  <span class="loader loader-sm" role="status" aria-label="Cargando, pequeño"></span>
  <span class="loader" role="status" aria-label="Cargando, por defecto"></span>
  <span class="loader loader-lg" role="status" aria-label="Cargando, grande"></span>
</p>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;span class="loader loader-sm" role="status" aria-label="Loading small"&gt;&lt;/span&gt;&#10;&lt;span class="loader" role="status" aria-label="Loading default"&gt;&lt;/span&gt;&#10;&lt;span class="loader loader-lg" role="status" aria-label="Loading large"&gt;&lt;/span&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="progress">

<h3 id="progress">Progreso</h3>
<p class="component-description">Muestra cuánto trabajo se ha completado e indica el valor en texto.</p>

<div class="component-preview">
<label for="import-progress">Importando contactos: 7 de 10</label>
<progress class="progress" id="import-progress" value="7" max="10">70 %</progress>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;label for="import-progress"&gt;Importing contacts: 7 of 10&lt;/label&gt;&#10;&lt;progress class="progress" id="import-progress" value="7" max="10"&gt;70%&lt;/progress&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="meter">

<h3 id="meter">Medidor</h3>
<p class="component-description">Muestra cuánto se usa de una capacidad conocida.</p>

<div class="component-preview">
<label for="storage-meter">Almacenamiento usado: 42 de 100 GB</label>
<meter class="meter" id="storage-meter" min="0" max="100"
  low="70" high="90" optimum="0" value="42">42 GB</meter>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;label for="storage-meter"&gt;Storage used: 42 of 100 GB&lt;/label&gt;&#10;&lt;meter class="meter" id="storage-meter" min="0" max="100"&#10;  low="70" high="90" optimum="0" value="42"&gt;42 GB&lt;/meter&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="skeleton">

<h3 id="skeleton">Marcadores de carga</h3>
<p class="component-description">Reserva el espacio que ocupará un resultado para que la página no se mueva mientras carga.</p>

<div class="component-preview">
<div role="status">
  <p>Cargando los detalles del proyecto</p>
  <div class="skeleton skeleton-title" aria-hidden="true"></div>
  <div class="skeleton skeleton-text" aria-hidden="true"></div>
</div>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;div role="status"&gt;&#10;  &lt;p&gt;Loading project details&lt;/p&gt;&#10;  &lt;div class="skeleton skeleton-title" aria-hidden="true"&gt;&lt;/div&gt;&#10;  &lt;div class="skeleton skeleton-text" aria-hidden="true"&gt;&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="empty">

<h3 id="empty">Estados vacíos</h3>
<p class="component-description">Explica un resultado vacío y ofrece un siguiente paso claro.</p>

<div class="component-preview">
<div class="empty empty-state">
  <p class="empty-title">No hay proyectos guardados</p>
  <p class="empty-description">Guarda un proyecto para encontrarlo aquí más tarde.</p>
  <div class="empty-actions"><a class="button secondary" href="/examples/">Ver ejemplos</a></div>
</div>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;div class="empty empty-state"&gt;&#10;  &lt;p class="empty-title"&gt;No saved projects&lt;/p&gt;&#10;  &lt;p class="empty-description"&gt;Save a project to find it here later.&lt;/p&gt;&#10;  &lt;div class="empty-actions"&gt;&lt;a class="button secondary" href="/examples/"&gt;Browse examples&lt;/a&gt;&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="surface">

<header class="component-category-header">
<h2 id="surface">Tarjetas y tablas</h2>
<p>Agrupa contenido y compara valores.</p>
</header>

<article class="component-entry" aria-labelledby="cards">

<h3 id="cards">Tarjetas</h3>
<p class="component-description">Usa una tarjeta para agrupar un título, su texto de apoyo y una acción relacionada.</p>

<div class="component-preview">
<section class="row" aria-labelledby="cards">
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Ligero</h3>
      <p>Skeletonic Starter pesa menos de 1 kB comprimido con gzip.</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Accesible</h3>
      <p>Foco visible y soporte de movimiento reducido.</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Modular</h3>
      <p>Organizado en cascade layers para sobrescribirlo fácilmente.</p>
    </div>
  </article>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;section class="row"&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Lightweight&lt;/h3&gt;&#10;      &lt;p&gt;Skeletonic Starter is under 1 kB gzipped.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Accessible&lt;/h3&gt;&#10;      &lt;p&gt;Visible focus and reduced-motion support.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Modular&lt;/h3&gt;&#10;      &lt;p&gt;Cascade-layered for easy overrides.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="tables">

<h3 id="tables">Tablas</h3>
<p class="component-description">Usa encabezados de columna para que se pueda comparar el mismo valor entre filas.</p>

<div class="component-preview">
<section aria-labelledby="tables">
<table>
  <caption>Estado de los proyectos por responsable</caption>
  <thead><tr><th scope="col">Proyecto</th><th scope="col">Estado</th><th scope="col">Responsable</th></tr></thead>
  <tbody>
    <tr><th scope="row">Guía práctica</th><td>Listo</td><td>Marin</td></tr>
    <tr><th scope="row">Notas de versión</th><td>En revisión</td><td>Sam</td></tr>
    <tr><th scope="row">Referencia de la API</th><td>Borrador</td><td>Ari</td></tr>
  </tbody>
</table>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;table&gt;&#10;  &lt;caption&gt;Project status by owner&lt;/caption&gt;&#10;  &lt;thead&gt;&lt;tr&gt;&lt;th scope="col"&gt;Project&lt;/th&gt;&lt;th scope="col"&gt;Status&lt;/th&gt;&lt;th scope="col"&gt;Owner&lt;/th&gt;&lt;/tr&gt;&lt;/thead&gt;&#10;  &lt;tbody&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;Field guide&lt;/th&gt;&lt;td&gt;Ready&lt;/td&gt;&lt;td&gt;Marin&lt;/td&gt;&lt;/tr&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;Release notes&lt;/th&gt;&lt;td&gt;In review&lt;/td&gt;&lt;td&gt;Sam&lt;/td&gt;&lt;/tr&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;API reference&lt;/th&gt;&lt;td&gt;Draft&lt;/td&gt;&lt;td&gt;Ari&lt;/td&gt;&lt;/tr&gt;&#10;  &lt;/tbody&gt;&#10;&lt;/table&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="summary-list">

<h3 id="summary-list">Listas de resumen</h3>
<p class="component-description">Empareja etiquetas y valores en una pantalla de revisión, un recibo o un panel de ajustes.</p>

<div class="component-preview">
<dl class="summary-list">
  <div><dt>Destinatario</dt><dd>Sam Taylor</dd></div>
  <div><dt>Entrega</dt><dd>Jueves, de 10:00 a 12:00</dd></div>
  <div><dt>Instrucciones</dt><dd>Dejar en recepción</dd></div>
</dl>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;dl class="summary-list"&gt;&#10;  &lt;div&gt;&lt;dt&gt;Recipient&lt;/dt&gt;&lt;dd&gt;Sam Taylor&lt;/dd&gt;&lt;/div&gt;&#10;  &lt;div&gt;&lt;dt&gt;Delivery&lt;/dt&gt;&lt;dd&gt;Thursday, 10 am to noon&lt;/dd&gt;&lt;/div&gt;&#10;  &lt;div&gt;&lt;dt&gt;Instructions&lt;/dt&gt;&lt;dd&gt;Leave at reception&lt;/dd&gt;&lt;/div&gt;&#10;&lt;/dl&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="avatar">

<h3 id="avatar">Avatares</h3>
<p class="component-description">Muestra las iniciales cuando un perfil no tiene foto. Deja el nombre de la persona visible cerca.</p>

<div class="component-preview">
<div class="flex flex-middle gap-md">
  <span class="avatar rounded" aria-hidden="true"><span class="avatar-fallback">MT</span></span>
  <span><strong>Marin Taylor</strong><br>Responsable de diseño</span>
</div>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;div class="flex flex-middle gap-md"&gt;&#10;  &lt;span class="avatar rounded" aria-hidden="true"&gt;&lt;span class="avatar-fallback"&gt;MT&lt;/span&gt;&lt;/span&gt;&#10;  &lt;span&gt;&lt;strong&gt;Marin Taylor&lt;/strong&gt;&lt;br&gt;Design lead&lt;/span&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="typography">

<header class="component-category-header">
<h2 id="typography">Contenido</h2>
<p>Código, listas, enlaces y separadores.</p>
</header>

<article class="component-entry" aria-labelledby="code-blocks">

<h3 id="code-blocks">Código y atajos de teclado</h3>
<p class="component-description">Da estilo a la salida técnica con code y a los atajos de teclado con kbd.</p>

<div class="component-preview">
<section aria-labelledby="code-blocks">
<p><code class="primary">npm install @sebastienrousseau/skeletonic-stylus</code></p>
<p><code class="success">Build complete</code></p>
<p><code class="warning">This option will be removed in the next release</code></p>
<p><code class="error">Could not save the changes</code></p>
<p><code class="info">use --gr-h1 to override the heading scale</code></p>
</section>
<section>
<p>Pulsa <kbd>Ctrl</kbd>+<kbd>K</kbd> para ir a la búsqueda.</p>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;code class="primary"&gt;npm install @sebastienrousseau/skeletonic-stylus&lt;/code&gt;&#10;&lt;code class="success"&gt;Build complete&lt;/code&gt;&#10;&lt;code class="warning"&gt;This option will be removed in the next release&lt;/code&gt;&#10;&lt;code class="error"&gt;Could not save the changes&lt;/code&gt;&#10;&lt;code class="info"&gt;use `--gr-h1` to override the heading scale&lt;/code&gt;&#10;&#10;Press &lt;kbd&gt;Ctrl&lt;/kbd&gt;+&lt;kbd&gt;K&lt;/kbd&gt; to focus the search.</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="lists">

<h3 id="lists">Listas</h3>
<p class="component-description">Elige una viñeta para los elementos relacionados. Usa listas numeradas cuando el orden importa.</p>

<div class="component-preview">
<section aria-labelledby="lists">
<ul class="square">
  <li>Viñetas cuadradas</li>
  <li>Viñetas cuadradas</li>
</ul>

<ul class="circle">
  <li>Viñetas circulares</li>
  <li>Viñetas circulares</li>
</ul>

<ul class="disc">
  <li>Viñetas de disco</li>
  <li>Viñetas de disco</li>
</ul>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;ul class="square"&gt;&#10;  &lt;li&gt;Square bullets&lt;/li&gt;&#10;  &lt;li&gt;Square bullets&lt;/li&gt;&#10;&lt;/ul&gt;&#10;&#10;&lt;ul class="circle"&gt;&#10;  &lt;li&gt;Circle bullets&lt;/li&gt;&#10;  &lt;li&gt;Circle bullets&lt;/li&gt;&#10;&lt;/ul&gt;&#10;&#10;&lt;ul class="disc"&gt;&#10;  &lt;li&gt;Disc bullets&lt;/li&gt;&#10;  &lt;li&gt;Disc bullets&lt;/li&gt;&#10;&lt;/ul&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="dividers">

<h3 id="dividers">Separadores</h3>
<p class="component-description">Marca un cambio de tema o separa elementos relacionados. Elige una línea que encaje con la frontera.</p>

<div class="component-preview">
<section aria-labelledby="dividers">
<div class="divider-gallery">
  <figure><figcaption><strong>Continuo</strong><span>Marca un cambio de tema.</span></figcaption>
    <hr class="hr-solid"></figure>
  <figure><figcaption><strong>Discontinuo</strong><span>Separa grupos relacionados.</span></figcaption>
    <hr class="hr-dashed"></figure>
  <figure><figcaption><strong>Punteado</strong><span>Añade una pausa ligera en una lista densa.</span></figcaption>
    <hr class="hr-dotted"></figure>
  <figure><figcaption><strong>Doble</strong><span>Marca una frontera más fuerte.</span></figcaption>
    <hr class="hr-doubled"></figure>
  <figure><figcaption><strong>Redondeado</strong><span>Usa una línea más gruesa con extremos suaves.</span></figcaption>
    <hr class="hr-rounded"></figure>
  <figure><figcaption><strong>Difuminado</strong><span>Separa contenido de baja prioridad.</span></figcaption>
    <hr class="hr-blurred"></figure>
  <figure><figcaption><strong>Corto</strong><span>Pon una pausa corta entre bloques centrados.</span></figcaption>
    <hr class="hr-small"></figure>
  <figure><figcaption><strong>Círculo central</strong><span>Usa un círculo decorativo sobre la línea.</span></figcaption>
    <hr class="hr-icon"></figure>
  <figure><figcaption><strong>Con etiqueta</strong><span>Nombra la siguiente sección.</span></figcaption>
    <hr class="hr-text" aria-label="Detalles" data-content="Detalles"></figure>
  <figure><figcaption><strong>Vertical</strong><span>Separa elementos en la misma fila.</span></figcaption>
    <div class="divider-inline"><span>Etiqueta</span><hr class="hr-vertical" aria-orientation="vertical"><span>Valor</span></div></figure>
</div>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;hr class="hr-dashed"&gt;&#10;&lt;hr class="hr-text" aria-label="Details" data-content="Details"&gt;&#10;&lt;hr class="hr-vertical" aria-orientation="vertical"&gt;</code></pre>
</details>

<p class="component-note">Usa un encabezado cuando haya que navegar hasta una sección. Una línea con etiqueta añade un rótulo breve.</p>

</article>

<article class="component-entry" aria-labelledby="link-effects">

<h3 id="link-effects">Efectos de enlace</h3>
<p class="component-description">Elige un subrayado o unos corchetes que hagan el enlace fácil de encontrar.</p>

<div class="component-preview">
<section aria-labelledby="link-effects">
<p class="demo-tags">
  <a href="#link-effects" class="link-1">link-1</a> ·
  <a href="#link-effects" class="link-2">link-2</a> ·
  <a href="#link-effects" class="link-3">link-3</a> ·
  <a href="#link-effects" class="link-4">link-4</a> ·
  <a href="#link-effects" class="link-5">link-5</a> ·
  <a href="#link-effects" class="link-6">link-6</a> ·
  <a href="#link-effects" class="link-7">link-7</a> ·
  <a href="#link-effects" class="link-8">link-8</a> ·
  <a href="#link-effects" class="link-9">link-9</a> ·
  <a href="#link-effects" class="link-10">link-10</a> ·
  <a href="#link-effects" class="link-11">link-11</a> ·
  <a href="#link-effects" class="link-12">link-12</a>
</p>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;a href="#" class="link-1"&gt;Underline left → right&lt;/a&gt;&#10;&lt;a href="#" class="link-2"&gt;Underline right → left&lt;/a&gt;&#10;&lt;a href="#" class="link-3"&gt;Underline grow from centre&lt;/a&gt;&#10;&lt;a href="#" class="link-4"&gt;Underline shrink to centre&lt;/a&gt;&#10;&lt;a href="#" class="link-5"&gt;Top + bottom, left → right&lt;/a&gt;&#10;&lt;a href="#" class="link-6"&gt;Top + bottom, right → left&lt;/a&gt;&#10;&lt;a href="#" class="link-7"&gt;Top + bottom, grow from centre&lt;/a&gt;&#10;&lt;a href="#" class="link-8"&gt;Top + bottom, opposite start&lt;/a&gt;&#10;&lt;a href="#" class="link-9"&gt;Underline going up&lt;/a&gt;&#10;&lt;a href="#" class="link-10"&gt;Underline going down&lt;/a&gt;&#10;&lt;a href="#" class="link-11"&gt;Expanding brackets&lt;/a&gt;&#10;&lt;a href="#" class="link-12"&gt;Shrinking brackets&lt;/a&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="layout">

<header class="component-category-header">
<h2 id="layout">Layout y medios</h2>
<p>Grids, navegación e imágenes adaptables.</p>
</header>

<article class="component-entry" aria-labelledby="grid">

<h3 id="grid">Grid</h3>
<p class="component-description">Coloca los elementos relacionados en columnas y deja que se recoloquen en pantallas más estrechas.</p>

<div class="component-preview">
<section aria-labelledby="grid">
<div class="grid grid-cols-2 demo-grid">
  <div class="demo-cell">Mitad</div>
  <div class="demo-cell demo-cell-alt">Mitad</div>
</div>

<div class="grid grid-cols-3 demo-grid">
  <div class="demo-cell">Tercio</div>
  <div class="demo-cell demo-cell-alt">Tercio</div>
  <div class="demo-cell">Tercio</div>
</div>

<div class="grid grid-cols-3">
  <div class="col-span-2 demo-cell">
  Dos tercios (col-span-2)
  </div>
  <div class="demo-cell demo-cell-alt">Tercio</div>
</div>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;div class="grid grid-cols-2"&gt;&#10;  &lt;div&gt;Half&lt;/div&gt;&#10;  &lt;div&gt;Half&lt;/div&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;div class="grid grid-cols-3"&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;div class="grid grid-cols-3"&gt;&#10;  &lt;div class="col-span-2"&gt;Two thirds&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="header">

<h3 id="header">Cabecera adaptable</h3>
<p class="component-description">Mantén juntos los enlaces principales y da al menú un diseño compacto en pantallas pequeñas.</p>

<div class="component-preview">
<section aria-labelledby="header">
<header class="sk-header">
  <a class="sk-brand" href="#">Marca</a>
  <input class="sk-toggle" id="sk-nav-toggle" type="checkbox" aria-label="Mostrar u ocultar la navegación">
  <label class="sk-burger" for="sk-nav-toggle" aria-hidden="true">☰</label>
  <ul class="sk-menu">
    <li><a href="#">Inicio</a></li>
    <li><a href="#">Docs</a></li>
    <li><a href="#">Componentes</a></li>
    <li><a href="#">Acerca de</a></li>
  </ul>
</header>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&amp;lt;style&amp;gt;&#10;  /* Demo uses light-dark() so it adapts to colour-scheme. */&#10;  .sk-header{position:relative;display:flex;align-items:center;gap:1rem;padding:.75rem 1rem;border:1px solid var(--c-border);border-radius:.5rem;background:light-dark(#fff,#1a1a1a);color:light-dark(#1a1a1a,#f5f5f5);}&#10;  .sk-header .sk-brand{font-weight:600;color:light-dark(#0a0a0a,#f5f5f5) !important;text-decoration:none;}&#10;  .sk-header .sk-toggle{position:absolute;left:-9999px;}&#10;  .sk-header .sk-burger{display:none;margin-left:auto;cursor:pointer;padding:.625rem .75rem;border:1px solid var(--c-border);border-radius:.375rem;font-size:1.125rem;line-height:1;min-width:2.75rem;min-height:2.75rem;color:inherit;background:transparent;}&#10;  .sk-header .sk-burger:focus-within,.sk-header .sk-toggle:focus-visible+.sk-burger{outline:2px solid hsl(210,100%,42%);outline-offset:2px;}&#10;  .sk-header .sk-menu{list-style:none;display:flex;gap:.25rem;margin:0 0 0 auto;padding:0;}&#10;  .sk-header .sk-menu a{display:inline-flex;align-items:center;min-height:2.75rem;padding:.5rem .875rem;border-radius:.375rem;color:light-dark(#1a1a1a,#f5f5f5) !important;text-decoration:none;}&#10;  .sk-header .sk-menu a:hover{background:light-dark(#f4f4f5,#262629);}&#10;  @media (max-width:640px){&#10;    .sk-header .sk-burger{display:inline-flex;align-items:center;justify-content:center;}&#10;    .sk-header .sk-menu{display:none;flex-direction:column;gap:0;position:absolute;top:calc(100% + .25rem);left:0;right:0;background:light-dark(#fff,#1a1a1a);border:1px solid var(--c-border);border-radius:.5rem;padding:.375rem;box-shadow:0 4px 24px rgba(0,0,0,.18);z-index:10;}&#10;    .sk-header .sk-menu a{padding:.75rem 1rem;border-bottom:1px solid var(--c-border);}&#10;    .sk-header .sk-menu li:last-child a{border-bottom:0;}&#10;    .sk-header .sk-toggle:checked ~ .sk-menu{display:flex;}&#10;  }&#10;&amp;lt;/style&amp;gt;&#10;&lt;header class="sk-header"&gt;&#10;  &lt;a class="sk-brand" href="#"&gt;Brand&lt;/a&gt;&#10;  &lt;input class="sk-toggle" id="sk-nav-toggle" type="checkbox" aria-label="Toggle navigation"&gt;&#10;  &lt;label class="sk-burger" for="sk-nav-toggle" aria-hidden="true"&gt;☰&lt;/label&gt;&#10;  &lt;ul class="sk-menu"&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Home&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Docs&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Components&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;About&lt;/a&gt;&lt;/li&gt;&#10;  &lt;/ul&gt;&#10;&lt;/header&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="avatars">

<h3 id="avatars">Marcos multimedia</h3>
<p class="component-description">Reserva el espacio antes de que cargue una imagen. El marco en proporción áurea conserva sus proporciones y centra la imagen completa.</p>

<div class="component-preview">
<section aria-labelledby="avatars">
<div class="aspect-ratio aspect-ratio-golden aspect-ratio-contain logo-frame">
  <img src="/images/logo.svg" alt="Logotipo de Skeletonic" width="642" height="565" loading="lazy">
</div>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;div class="aspect-ratio aspect-ratio-golden aspect-ratio-contain"&gt;&#10;  &lt;img src="/images/logo.svg" alt="Skeletonic logo" width="642" height="565" loading="lazy"&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="navigation">

<header class="component-category-header">
<h2 id="navigation">Navegación</h2>
<p>Ayuda a la gente a orientarse y a ver qué viene después.</p>
</header>

<article class="component-entry" aria-labelledby="breadcrumb">

<h3 id="breadcrumb">Migas de pan</h3>
<p class="component-description">Muestra el camino de vuelta a una página superior y marca la ubicación actual.</p>

<div class="component-preview">
<nav class="breadcrumb" aria-label="Migas de pan de ejemplo">
  <ol class="breadcrumb-list">
    <li class="breadcrumb-item"><a class="breadcrumb-link" href="/">Inicio</a></li>
    <li class="breadcrumb-separator" aria-hidden="true"></li>
    <li class="breadcrumb-item"><span class="breadcrumb-page" aria-current="page">Componentes</span></li>
  </ol>
</nav>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;nav class="breadcrumb" aria-label="Sample breadcrumb"&gt;&#10;  &lt;ol class="breadcrumb-list"&gt;&#10;    &lt;li class="breadcrumb-item"&gt;&lt;a class="breadcrumb-link" href="/"&gt;Home&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li class="breadcrumb-separator" aria-hidden="true"&gt;&lt;/li&gt;&#10;    &lt;li class="breadcrumb-item"&gt;&lt;span class="breadcrumb-page" aria-current="page"&gt;Components&lt;/span&gt;&lt;/li&gt;&#10;  &lt;/ol&gt;&#10;&lt;/nav&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="steps">

<h3 id="steps">Pasos</h3>
<p class="component-description">Marca la etapa actual de un proceso que ocupa varias pantallas.</p>

<div class="component-preview">
<ol class="steps" role="list" aria-label="Pasos de publicación">
  <li>Borrador</li>
  <li aria-current="step">Revisión</li>
  <li>Publicación</li>
</ol>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;ol class="steps" role="list" aria-label="Publishing steps"&gt;&#10;  &lt;li&gt;Draft&lt;/li&gt;&#10;  &lt;li aria-current="step"&gt;Review&lt;/li&gt;&#10;  &lt;li&gt;Publish&lt;/li&gt;&#10;&lt;/ol&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="overlays">

<header class="component-category-header">
<h2 id="overlays">Superposiciones y desplegables</h2>
<p>Muestra detalles o mantenlos cerca de un control.</p>
</header>

<article class="component-entry" aria-labelledby="accordions">

<h3 id="accordions">Acordeones</h3>
<p class="component-description">Deja que se abra una sección para ver más detalles sin salir de la página.</p>

<div class="component-preview">
<details class="accordion-disclosure">
  <summary>¿Qué incluye el núcleo?</summary>
  <div class="content"><p>El núcleo aporta tipografía, utilidades de layout y tokens de tema.</p></div>
</details>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;details class="accordion-disclosure"&gt;&#10;  &lt;summary&gt;What does the core include?&lt;/summary&gt;&#10;  &lt;div class="content"&gt;&lt;p&gt;The core provides type, layout utilities and theme tokens.&lt;/p&gt;&lt;/div&gt;&#10;&lt;/details&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="dropdowns">

<h3 id="dropdowns">Desplegables</h3>
<p class="component-description">Ofrece destinos relacionados desde un solo botón. Pulsa Escape para cerrar el menú.</p>

<div class="component-preview">
<section aria-labelledby="dropdowns">
<button type="button" class="button primary" popovertarget="demoDropdown" id="demo-dropdown-trigger">
  Ver la documentación
</button>
<div id="demoDropdown" popover class="dropdown">
  <ul>
    <li><a href="/es/primeros-pasos/" class="dropdown-item">Primeros pasos</a></li>
    <li><a href="/examples/" class="dropdown-item">Ejemplos</a></li>
    <li><a href="/es/tokens/" class="dropdown-item">Tokens de tema</a></li>
  </ul>
</div>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;button type="button" class="button primary" popovertarget="demoDropdown" id="demo-dropdown-trigger"&gt;&#10;  Browse documentation&#10;&lt;/button&gt;&#10;&lt;div id="demoDropdown" popover class="dropdown"&gt;&#10;  &lt;ul&gt;&#10;    &lt;li&gt;&lt;a href="/getting-started/" class="dropdown-item"&gt;Get started&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="/examples/" class="dropdown-item"&gt;Examples&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="/tokens/" class="dropdown-item"&gt;Theme tokens&lt;/a&gt;&lt;/li&gt;&#10;  &lt;/ul&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="modals">

<h3 id="modals">Diálogos</h3>
<p class="component-description">Pide una decisión antes de que el lector continúe. El navegador mantiene el foco dentro del modal.</p>

<div class="component-preview">
<section aria-labelledby="modals">
<dialog class="modal" id="demoModal" aria-labelledby="demoModalTitle">
  <div class="modal-header">
    <h3 id="demoModalTitle">Diálogo de ejemplo</h3>
  </div>
  <p>Elige Confirmar o Cancelar para cerrar este ejemplo.</p>
  <div class="modal-footer">
    <button type="button" class="button secondary" commandfor="demoModal" command="close">Cancelar</button>
    <button type="button" class="button primary" commandfor="demoModal" command="close">Confirmar</button>
  </div>
</dialog>
<button type="button" class="button primary" commandfor="demoModal" command="show-modal">Abrir diálogo</button>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;dialog class="modal" id="demoModal" aria-labelledby="demoModalTitle"&gt;&#10;  &lt;div class="modal-header"&gt;&#10;    &lt;h3 id="demoModalTitle"&gt;Preview dialog&lt;/h3&gt;&#10;  &lt;/div&gt;&#10;  &lt;p&gt;Choose Confirm or Cancel to close this example.&lt;/p&gt;&#10;  &lt;div class="modal-footer"&gt;&#10;    &lt;button type="button" class="button secondary" commandfor="demoModal" command="close"&gt;Cancel&lt;/button&gt;&#10;    &lt;button type="button" class="button primary" commandfor="demoModal" command="close"&gt;Confirm&lt;/button&gt;&#10;  &lt;/div&gt;&#10;&lt;/dialog&gt;&#10;&#10;&lt;button type="button" class="button primary" commandfor="demoModal" command="show-modal"&gt;Open Dialog&lt;/button&gt;</code></pre>
</details>

<p class="component-note">El diálogo nativo se cierra con Escape y devuelve el foco al elemento que lo abrió.</p>

</article>

<article class="component-entry" aria-labelledby="tooltips">

<h3 id="tooltips">Tooltips</h3>
<p class="component-description">Deja una pista breve junto a un control. Este ejemplo se abre al tocarlo o con el teclado.</p>

<div class="component-preview">
<section aria-labelledby="tooltips">
<button type="button" class="button secondary" popovertarget="demoTooltip" id="demo-tooltip-trigger">
  Mostrar pista de teclado
</button>
<div id="demoTooltip" popover class="tooltip">Pulsa Escape para cerrarla.</div>
</section>
</div>

<details class="component-code">
<summary>Mostrar HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copiar HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML de ejemplo"><code>&lt;button type="button" class="button secondary" popovertarget="demoTooltip" id="demo-tooltip-trigger"&gt;&#10;  Show keyboard hint&#10;&lt;/button&gt;&#10;&lt;div id="demoTooltip" popover class="tooltip"&gt;Press Escape to dismiss.&lt;/div&gt;</code></pre>
</details>

</article>

</section>

</div>

</div>

<script src="/js/component-guide.js" defer></script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "name": "Componentes de Skeletonic CSS",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Botones",
      "url": "https://skeletonic.com/es/componentes/#buttons"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Formas de botón",
      "url": "https://skeletonic.com/es/componentes/#button-shapes"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Grupos de botones",
      "url": "https://skeletonic.com/es/componentes/#button-groups"
    },
    {
      "@type": "ListItem",
      "position": 4,
      "name": "Badges",
      "url": "https://skeletonic.com/es/componentes/#badges"
    },
    {
      "@type": "ListItem",
      "position": 5,
      "name": "Campos de formulario",
      "url": "https://skeletonic.com/es/componentes/#form-fields"
    },
    {
      "@type": "ListItem",
      "position": 6,
      "name": "Estados de validación",
      "url": "https://skeletonic.com/es/componentes/#status-inputs"
    },
    {
      "@type": "ListItem",
      "position": 7,
      "name": "Fieldsets",
      "url": "https://skeletonic.com/es/componentes/#fieldsets"
    },
    {
      "@type": "ListItem",
      "position": 8,
      "name": "Interruptores",
      "url": "https://skeletonic.com/es/componentes/#toggles"
    },
    {
      "@type": "ListItem",
      "position": 9,
      "name": "Casillas de verificación",
      "url": "https://skeletonic.com/es/componentes/#checkboxes"
    },
    {
      "@type": "ListItem",
      "position": 10,
      "name": "Botones de opción",
      "url": "https://skeletonic.com/es/componentes/#radios"
    },
    {
      "@type": "ListItem",
      "position": 11,
      "name": "Control deslizante",
      "url": "https://skeletonic.com/es/componentes/#range"
    },
    {
      "@type": "ListItem",
      "position": 12,
      "name": "Selector de archivos",
      "url": "https://skeletonic.com/es/componentes/#file-upload"
    },
    {
      "@type": "ListItem",
      "position": 13,
      "name": "Alertas",
      "url": "https://skeletonic.com/es/componentes/#alerts"
    },
    {
      "@type": "ListItem",
      "position": 14,
      "name": "Indicadores de carga",
      "url": "https://skeletonic.com/es/componentes/#loaders"
    },
    {
      "@type": "ListItem",
      "position": 15,
      "name": "Progreso",
      "url": "https://skeletonic.com/es/componentes/#progress"
    },
    {
      "@type": "ListItem",
      "position": 16,
      "name": "Medidor",
      "url": "https://skeletonic.com/es/componentes/#meter"
    },
    {
      "@type": "ListItem",
      "position": 17,
      "name": "Marcadores de carga",
      "url": "https://skeletonic.com/es/componentes/#skeleton"
    },
    {
      "@type": "ListItem",
      "position": 18,
      "name": "Estados vacíos",
      "url": "https://skeletonic.com/es/componentes/#empty"
    },
    {
      "@type": "ListItem",
      "position": 19,
      "name": "Tarjetas",
      "url": "https://skeletonic.com/es/componentes/#cards"
    },
    {
      "@type": "ListItem",
      "position": 20,
      "name": "Tablas",
      "url": "https://skeletonic.com/es/componentes/#tables"
    },
    {
      "@type": "ListItem",
      "position": 21,
      "name": "Listas de resumen",
      "url": "https://skeletonic.com/es/componentes/#summary-list"
    },
    {
      "@type": "ListItem",
      "position": 22,
      "name": "Avatares",
      "url": "https://skeletonic.com/es/componentes/#avatar"
    },
    {
      "@type": "ListItem",
      "position": 23,
      "name": "Código y atajos de teclado",
      "url": "https://skeletonic.com/es/componentes/#code-blocks"
    },
    {
      "@type": "ListItem",
      "position": 24,
      "name": "Listas",
      "url": "https://skeletonic.com/es/componentes/#lists"
    },
    {
      "@type": "ListItem",
      "position": 25,
      "name": "Separadores",
      "url": "https://skeletonic.com/es/componentes/#dividers"
    },
    {
      "@type": "ListItem",
      "position": 26,
      "name": "Efectos de enlace",
      "url": "https://skeletonic.com/es/componentes/#link-effects"
    },
    {
      "@type": "ListItem",
      "position": 27,
      "name": "Grid",
      "url": "https://skeletonic.com/es/componentes/#grid"
    },
    {
      "@type": "ListItem",
      "position": 28,
      "name": "Cabecera adaptable",
      "url": "https://skeletonic.com/es/componentes/#header"
    },
    {
      "@type": "ListItem",
      "position": 29,
      "name": "Marcos multimedia",
      "url": "https://skeletonic.com/es/componentes/#avatars"
    },
    {
      "@type": "ListItem",
      "position": 30,
      "name": "Migas de pan",
      "url": "https://skeletonic.com/es/componentes/#breadcrumb"
    },
    {
      "@type": "ListItem",
      "position": 31,
      "name": "Pasos",
      "url": "https://skeletonic.com/es/componentes/#steps"
    },
    {
      "@type": "ListItem",
      "position": 32,
      "name": "Acordeones",
      "url": "https://skeletonic.com/es/componentes/#accordions"
    },
    {
      "@type": "ListItem",
      "position": 33,
      "name": "Desplegables",
      "url": "https://skeletonic.com/es/componentes/#dropdowns"
    },
    {
      "@type": "ListItem",
      "position": 34,
      "name": "Diálogos",
      "url": "https://skeletonic.com/es/componentes/#modals"
    },
    {
      "@type": "ListItem",
      "position": 35,
      "name": "Tooltips",
      "url": "https://skeletonic.com/es/componentes/#tooltips"
    }
  ]
}
</script>
