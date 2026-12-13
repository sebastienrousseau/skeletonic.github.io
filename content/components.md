---
title: "CSS Components and Forms | Skeletonic"
description: "Try Skeletonic CSS buttons, forms, cards, alerts, dialogs and responsive grids. Browse live previews and HTML snippets for the optional UI bundle."
layout: page
permalink: https://skeletonic.com/components/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "skeletonic components, buttons, cards, forms, alerts, badges, header, navbar, css only hamburger"
language: en-GB
name: "Skeletonic"
logo: "/images/logo.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui.min.css"
extra_css_2: "/css/site.css"
tagline: "An open-source CSS framework for responsive layouts, fluid type and optional UI components."
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2021-2026"
licence_note: "All rights reserved."
software_name: "Skeletonic"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://github.com/sebastienrousseau/skeletonic-stylus"
software_version: "3.0.1"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Get started"
nav_1_url: "/getting-started/"
nav_2_label: "Components"
nav_2_url: "/components/"
nav_3_label: "Examples"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "About"
foot_a_1_label: "About us"
foot_a_1_url: "/about/index.html"
foot_a_2_label: "Made with SSG"
foot_a_2_url: "/made-with-ssg/index.html"
foot_b_title: "Legal"
foot_b_1_label: "Accessibility"
foot_b_1_url: "/accessibility/index.html"
foot_b_2_label: "Terms of use"
foot_b_2_url: "/terms/index.html"
foot_b_3_label: "Privacy Policy"
foot_b_3_url: "/privacy/index.html"
foot_c_title: "Support"
foot_c_1_label: "Contact Us"
foot_c_1_url: "/contact/index.html"
foot_d_title: "Follow Us"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "CSS Components and Forms"
---

Add styled controls and components with the
[core and UI stylesheets](/getting-started/). Try the examples below, then
copy the HTML into your page. Open the [full component reference](https://docs.skeletonic.com/components/) for the complete set.

<div class="component-guide">

<details class="component-index">
  <summary>On this page</summary>
  <nav aria-label="On this page">
    <ul>
      <li><a href="#inputs">Inputs</a></li>
      <li><a href="#feedback">Feedback</a></li>
      <li><a href="#surface">Surfaces</a></li>
      <li><a href="#forms">Forms</a></li>
      <li class="component-index-detail"><a href="#form-fields">Form fields</a></li>
      <li class="component-index-detail"><a href="#status-inputs">Validation states</a></li>
      <li class="component-index-detail"><a href="#fieldsets">Fieldsets</a></li>
      <li><a href="#typography">Typography</a></li>
      <li><a href="#layout">Layout</a></li>
      <li><a href="#accordions">Disclosure and dialogs</a></li>
    </ul>
  </nav>
</details>

<div class="component-content">

<hr class="hr-text" data-content="Inputs">

<h2 id="inputs">Inputs</h2>

Interactive elements the visitor clicks, taps, or focuses to drive the
page.

<h3 id="buttons">Buttons</h3>

A semantic, themable action trigger. Solid and outline variants ship
six brand colours each.

```html
<button type="button" class="button primary">Primary</button>
<button type="button" class="button secondary">Secondary</button>
<button type="button" class="button tertiary">Tertiary</button>
```

<section aria-labelledby="buttons">
<p>
  <button type="button" class="button primary">Primary</button>
  <button type="button" class="button secondary">Secondary</button>
  <button type="button" class="button tertiary">Tertiary</button>
</p>
</section>

Outline variants:

```html
<button type="button" class="button primary-outline">Primary outline</button>
<button type="button" class="button secondary-outline">Secondary outline</button>
```

<p class="button-variants">
  <button type="button" class="button primary-outline">Primary outline</button>
  <button type="button" class="button secondary-outline">Secondary outline</button>
</p>

> **Accessibility note.** Every `.button` variant ships with a
> `:focus-visible` ring and a **44 px minimum height**. Use `<button type="button">` for
> in-page actions and `<a href>` only for navigation.

<h3 id="button-shapes">Button shapes</h3>

The `.btn` family is a parallel shape system on top of the `.button`
colour family. Use it when you want a square, round, or oval icon
button instead of the default pill.

```html
<button type="button" class="btn">Square</button>
<button type="button" class="btn btn-round" aria-label="Round button">●</button>
<button type="button" class="btn btn-oval">Oval</button>
<button type="button" class="btn btn-outline">Outline</button>
```

<section aria-labelledby="button-shapes">
<p>
  <button type="button" class="btn">Square</button>
  <button type="button" class="btn btn-round" aria-label="Round button">●</button>
  <button type="button" class="btn btn-oval">Oval</button>
  <button type="button" class="btn btn-outline">Outline</button>
</p>
</section>

Give an icon-only round button an accessible name. Use an oval for a
short action such as Save. Pair the outline style with a filled button
to distinguish the secondary action.

<h3 id="button-groups">Button groups</h3>

Use `.button-group` to render a set of related buttons as a single
visual unit. `.block` makes a single button stretch full-width – handy
for forms on narrow viewports.

```html
<div class="button-group">
  <a href="#" class="button primary">Save</a>
  <a href="#" class="button secondary">Save as draft</a>
  <a href="#" class="button warning">Discard</a>
</div>

<a href="#" class="button primary block">Full-width call to action</a>
```

<section aria-labelledby="button-groups">
<div class="button-group">
  <a href="#" class="button primary">Save</a>
  <a href="#" class="button secondary">Save as draft</a>
  <a href="#" class="button warning">Discard</a>
</div>
<p class="demo-spaced">
  <a href="#" class="button primary block">Full-width call to action</a>
</p>
</section>

> **Accessibility note.** Wrap a button group in
> `role="group"` with an `aria-label` describing what the buttons do
> together (e.g. "Document actions"). Without that, assistive tech
> announces each button as if it were unrelated.

<h3 id="badges">Badges</h3>

A compact label for status, count, or category. Text size is fixed so
badges align with surrounding text.

```html
<span class="badge">Default</span>
<span class="badge primary">Primary</span>
<span class="badge success">Success</span>
<span class="badge warning">Warning</span>
<span class="badge danger">Danger</span>
```

<section aria-labelledby="badges">
<p>
  <span class="badge">Default</span>
  <span class="badge primary">Primary</span>
  <span class="badge success">Success</span>
  <span class="badge warning">Warning</span>
  <span class="badge danger">Danger</span>
</p>
</section>

> **Accessibility note.** Badges are decorative by default. When the
> badge carries the only signal (e.g. an unread count), wrap it in a
> visually-hidden helper: `<span class="visually-hidden">3 unread
> messages</span>`.

<hr class="hr-text" data-content="Feedback">

<h2 id="feedback">Feedback</h2>

Surfaces that tell the visitor something happened – or is about to
happen.

<h3 id="alerts">Alerts</h3>

Status messages with semantic intent. **In v2.0.0 every variant is
explicitly namespaced** under `.alert-{primary,secondary,info,success,warning,error}`
so the variant class cannot collide with state classes elsewhere on
the page.

```html
<div class="alert alert-primary" role="alert">
  <strong>Heads up.</strong> This is a primary alert.
</div>
<div class="alert alert-success" role="status">
  <strong>Saved.</strong> Your changes are persisted.
</div>
<div class="alert alert-warning" role="alert">
  <strong>Careful.</strong> This action affects shared state.
</div>
<div class="alert alert-error" role="alert">
  <strong>Error.</strong> Could not save the form.
</div>
```

<section aria-labelledby="alerts">
<div class="alert alert-primary" role="alert">
<strong>Heads up.</strong> This is a primary alert.
</div>

<div class="alert alert-success" role="status">
<strong>Saved.</strong> Your changes are persisted.
</div>

<div class="alert alert-warning" role="alert">
<strong>Careful.</strong> This action affects shared state.
</div>

<div class="alert alert-error" role="alert">
<strong>Error.</strong> Could not save the form.
</div>
</section>

> **Accessibility note.** Use `role="alert"` for messages that demand
> immediate attention (errors, warnings) and `role="status"` for
> non-urgent confirmations. Both expose the message to assistive tech
> the moment it appears.

<h3 id="code-blocks">Code blocks</h3>

`<code>`, `<kbd>`, `<pre>`, and `<samp>` get monospace styling and a
thick inline-start accent stripe (which flips automatically under
`<html dir="rtl">` thanks to logical properties). Status modifiers
match the alert palette so callouts and code samples can speak the
same colour language.

```html
<code class="primary">npm install @sebastienrousseau/skeletonic-stylus</code>
<code class="success">2026-04-30 – build passed</code>
<code class="warning">deprecated since v1.1.0 – removed in v2.0</code>
<code class="error">CVE-2023-44270 patched via overrides</code>
<code class="info">use `--gr-h1` to override the heading scale</code>
```

<section aria-labelledby="code-blocks">
<p><code class="primary">npm install @sebastienrousseau/skeletonic-stylus</code></p>
<p><code class="success">2026-04-30 – build passed</code></p>
<p><code class="warning">deprecated since v1.1.0 – removed in v2.0</code></p>
<p><code class="error">CVE-2023-44270 patched via overrides</code></p>
<p><code class="info">use --gr-h1 to override the heading scale</code></p>
</section>

To render a keyboard shortcut, use `<kbd>`:

```html
Press <kbd>Ctrl</kbd>+<kbd>K</kbd> to focus the search.
```

<section>
<p>Press <kbd>Ctrl</kbd>+<kbd>K</kbd> to focus the search.</p>
</section>

> **RTL note.** Code blocks intentionally retain `direction: ltr` even
> on `<html dir="rtl">` pages – code is conventionally left-to-right.
> What flips is the inline-start accent stripe, so the visual anchor
> stays on the *reading-start* edge of the block.

<hr class="hr-text" data-content="Surface">

<h2 id="surface">Surface</h2>

Containers that frame and group related content.

<h3 id="cards">Cards</h3>

A bordered, padded container for a single coherent unit. Pair with the
`flex-N` grid for responsive card walls.

```html
<section class="row">
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Lightweight</h3>
      <p>The core is under 2.4 kB gzipped.</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Accessible</h3>
      <p>Visible focus and reduced-motion support.</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Modular</h3>
      <p>Cascade-layered for easy overrides.</p>
    </div>
  </article>
</section>
```

<section class="row" aria-labelledby="cards">
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Lightweight</h3>
      <p>The core is under 2.4 kB gzipped.</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Accessible</h3>
      <p>Visible focus and reduced-motion support.</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Modular</h3>
      <p>Cascade-layered for easy overrides.</p>
    </div>
  </article>
</section>

> **Accessibility note.** Wrap each card in a semantic landmark
> (`<article>`, `<section>`) and start its content with a heading
> (`<h3>`). Screen-reader users can then traverse the card list as
> first-class navigable regions.

<h3 id="tables">Tables</h3>

Plain `<table>` elements get bordered cells and a contrast-flipped
`<thead>` automatically – no class soup needed.

```html
<table>
  <thead>
    <tr><th>Framework</th><th>Brotli</th><th>JS-free</th></tr>
  </thead>
  <tbody>
    <tr><td>Skeletonic</td><td>6.7 KB</td><td>Yes</td></tr>
    <tr><td>Pico CSS</td><td>10.1 KB</td><td>Yes</td></tr>
    <tr><td>Bootstrap</td><td>23.0 KB</td><td>No (Popper)</td></tr>
  </tbody>
</table>
```

<section aria-labelledby="tables">
<table>
  <thead>
    <tr><th>Framework</th><th>Brotli</th><th>JS-free</th></tr>
  </thead>
  <tbody>
    <tr><td>Skeletonic</td><td>6.7 KB</td><td>Yes</td></tr>
    <tr><td>Pico CSS</td><td>10.1 KB</td><td>Yes</td></tr>
    <tr><td>Bootstrap</td><td>23.0 KB</td><td>No (Popper)</td></tr>
  </tbody>
</table>
</section>

> **Accessibility note.** Always use `<thead>` and `<th>` for header
> cells (not `<td>` styled to look like a header) – assistive tech
> announces the column header before each cell so users can navigate
> the data grid.

<hr class="hr-text" data-content="Forms">

<h2 id="forms">Forms</h2>

Inputs, labels, and groupings for collecting user data.

<section class="form-guide" aria-labelledby="form-fields">
  <h3 id="form-fields">Form fields</h3>
  <p>Align fields on one edge and keep each label close to its control. Give the message field space to write.</p>
  <div class="form-example">
    <div class="form-preview">
      <h4>Contact form preview</h4>
      <div class="form-preview-fields">
        <div>
          <label for="demo-name">Name</label>
          <input id="demo-name" type="text" placeholder="Alex Morgan" autocomplete="name">
        </div>
        <div>
          <label for="demo-email">Email</label>
          <input id="demo-email" type="email" placeholder="alex@example.com" autocomplete="email">
        </div>
        <div>
          <label for="demo-msg">Message</label>
          <textarea id="demo-msg" rows="3" placeholder="How can we help?"></textarea>
        </div>
        <button type="button" class="form-preview-send" popovertarget="form-preview-note">Send preview</button>
      </div>
      <div id="form-preview-note" class="form-preview-note" popover>
        <p>This is a demo. Your message was not sent.</p>
        <button type="button" popovertarget="form-preview-note" popovertargetaction="hide">Close</button>
      </div>
    </div>
    <div class="form-source">
      <h4>Form markup</h4>
      <pre tabindex="0" role="region" aria-label="Contact form HTML"><code>&lt;form&gt;
  &lt;p&gt;* Required&lt;/p&gt;
  &lt;label&gt;Name *
    &lt;input name="name"
      required&gt;
  &lt;/label&gt;
  &lt;label&gt;Email *
    &lt;input type="email"
      name="email" required&gt;
  &lt;/label&gt;
  &lt;label&gt;Message
    &lt;textarea name="message"
      rows="3"&gt;&lt;/textarea&gt;
  &lt;/label&gt;
  &lt;button&gt;Send&lt;/button&gt;
&lt;/form&gt;</code></pre>
    </div>
  </div>
  <p class="form-guidance">Explain that an asterisk marks a required field. Use text to explain validation errors.</p>
</section>

<h3 id="status-inputs">Status inputs</h3>

Tint a single input to communicate validation state without rebuilding
the form. The status modifier classes pair with any `<input type="">`
that already has element styling.

```html
<input type="text"  class="input-primary"   placeholder="Primary">
<input type="text"  class="input-success"   placeholder="Saved">
<input type="text"  class="input-warning"   placeholder="Check this">
<input type="email" class="input-error"     value="not-an-email">
<input type="text"  class="input-info"      placeholder="FYI">
```

<section aria-labelledby="status-inputs">
<div class="status-examples" role="group" aria-label="Status inputs demo">
  <div><label for="status-primary">Primary</label><input id="status-primary" type="text" class="input-primary" placeholder="Order reference"></div>
  <div><label for="status-success">Saved</label><input id="status-success" type="text" class="input-success" value="Alex Morgan"></div>
  <div><label for="status-warning">Check this</label><input id="status-warning" type="text" class="input-warning" placeholder="Postal code"></div>
  <div><label for="status-error">Invalid email</label><input id="status-error" type="email" class="input-error" aria-invalid="true" value="not-an-email"></div>
  <div><label for="status-info">Optional</label><input id="status-info" type="text" class="input-info" placeholder="Company name"></div>
</div>
</section>

> **Accessibility note.** Colour alone never carries meaning. Pair
> `.input-error` with `aria-invalid="true"`, an inline message linked
> via `aria-describedby`, and a visible icon or text label.

<h3 id="fieldsets">Fieldsets</h3>

`<fieldset>` groups related controls; `<legend>` names the group. Both
inherit Skeletonic's spacing and border tokens automatically.

```html
<fieldset>
  <legend>Notification preferences</legend>
  <p>
    <input id="email-pref" type="checkbox" checked>
    <label for="email-pref">Email digest</label>
  </p>
  <p>
    <input id="sms-pref" type="checkbox">
    <label for="sms-pref">SMS alerts</label>
  </p>
</fieldset>
```

<section aria-labelledby="fieldsets">
<fieldset>
  <legend>Notification preferences</legend>
  <p>
    <input id="demo-email-pref" type="checkbox" checked>
    <label for="demo-email-pref">Email digest</label>
  </p>
  <p>
    <input id="demo-sms-pref" type="checkbox">
    <label for="demo-sms-pref">SMS alerts</label>
  </p>
</fieldset>
</section>

<hr class="hr-text" data-content="Typography">

<h2 id="typography">Typography</h2>

Plain HTML, lifted to typographic standard via the cascade.

<h3 id="lists">Lists</h3>

Three bullet styles ship as modifiers on `<ul>` – `square`, `circle`,
`disc`. Plus the default unstyled list-reset.

```html
<ul class="square">
  <li>Square bullets</li>
  <li>Square bullets</li>
</ul>

<ul class="circle">
  <li>Circle bullets</li>
  <li>Circle bullets</li>
</ul>

<ul class="disc">
  <li>Disc bullets</li>
  <li>Disc bullets</li>
</ul>
```

<section aria-labelledby="lists">
<ul class="square">
  <li>Square bullets</li>
  <li>Square bullets</li>
</ul>

<ul class="circle">
  <li>Circle bullets</li>
  <li>Circle bullets</li>
</ul>

<ul class="disc">
  <li>Disc bullets</li>
  <li>Disc bullets</li>
</ul>
</section>

<h3 id="dividers">Dividers</h3>

Use a divider to mark a change of topic or separate related items.
The gallery shows ten treatments. Use spacing alone for a purely visual gap.

<section aria-labelledby="dividers">
<div class="divider-gallery">
  <figure><figcaption><strong>Solid</strong><span>Mark a change of topic.</span></figcaption>
    <hr class="hr-solid"></figure>
  <figure><figcaption><strong>Dashed</strong><span>Separate related groups.</span></figcaption>
    <hr class="hr-dashed"></figure>
  <figure><figcaption><strong>Dotted</strong><span>Add a light break in a dense list.</span></figcaption>
    <hr class="hr-dotted"></figure>
  <figure><figcaption><strong>Double</strong><span>Mark a stronger boundary.</span></figcaption>
    <hr class="hr-doubled"></figure>
  <figure><figcaption><strong>Rounded</strong><span>Use a thicker rule with soft ends.</span></figcaption>
    <hr class="hr-rounded"></figure>
  <figure><figcaption><strong>Soft fade</strong><span>Separate low-priority content.</span></figcaption>
    <hr class="hr-blurred"></figure>
  <figure><figcaption><strong>Short</strong><span>Place a short break between centred blocks.</span></figcaption>
    <hr class="hr-small"></figure>
  <figure><figcaption><strong>Centred circle</strong><span>Use a decorative circle on the line.</span></figcaption>
    <hr class="hr-icon"></figure>
  <figure><figcaption><strong>Labelled</strong><span>Name the next section.</span></figcaption>
    <hr class="hr-text" aria-label="Details" data-content="Details"></figure>
  <figure><figcaption><strong>Vertical</strong><span>Divide items on the same row.</span></figcaption>
    <div class="divider-inline"><span>Label</span><hr class="hr-vertical" aria-orientation="vertical"><span>Value</span></div></figure>
</div>
</section>

```html
<hr class="hr-dashed">
<hr class="hr-text" aria-label="Details" data-content="Details">
<hr class="hr-vertical" aria-orientation="vertical">
```

Use a visible heading when readers need to navigate to a section. The
labelled rule provides a short caption, while a heading adds document
structure.

<h3 id="link-effects">Link hover effects</h3>

Twelve named hover-effect classes for inline links, ranging from
classic underline reveals to bracket animations. They're independent
of colour – pair with any text colour.

```html
<a href="#" class="link-1">Underline left → right</a>
<a href="#" class="link-2">Underline right → left</a>
<a href="#" class="link-3">Underline grow from centre</a>
<a href="#" class="link-4">Underline shrink to centre</a>
<a href="#" class="link-5">Top + bottom, left → right</a>
<a href="#" class="link-6">Top + bottom, right → left</a>
<a href="#" class="link-7">Top + bottom, grow from centre</a>
<a href="#" class="link-8">Top + bottom, opposite start</a>
<a href="#" class="link-9">Underline going up</a>
<a href="#" class="link-10">Underline going down</a>
<a href="#" class="link-11">Expanding brackets</a>
<a href="#" class="link-12">Shrinking brackets</a>
```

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

> **RTL note.** Effects 1, 2, 5, 6, 8, and 11 have explicit `[dir="rtl"]`
> overrides so "left → right" reveals semantically become "start → end"
> reveals on RTL pages – meaning the underline grows from the same
> side the reader is already starting from.

<hr class="hr-text" data-content="Layout">

<h2 id="layout">Layout</h2>

Structural primitives – grid, container, header – that frame the
whole page.

<h3 id="grid">Grid</h3>

Native CSS Grid since v2.0. `.grid` sets `display: grid` and a
gap; `.grid-cols-N` (1–12) generates the column tracks; `.col-span-N`
(1–12) lets a single child span multiple cells.

```html
<div class="grid grid-cols-2">
  <div>Half</div>
  <div>Half</div>
</div>

<div class="grid grid-cols-3">
  <div>Third</div>
  <div>Third</div>
  <div>Third</div>
</div>

<div class="grid grid-cols-3">
  <div class="col-span-2">Two thirds</div>
  <div>Third</div>
</div>
```

<section aria-labelledby="grid">
<div class="grid grid-cols-2 demo-grid">
  <div class="demo-cell">Half</div>
  <div class="demo-cell demo-cell-alt">Half</div>
</div>

<div class="grid grid-cols-3 demo-grid">
  <div class="demo-cell">Third</div>
  <div class="demo-cell demo-cell-alt">Third</div>
  <div class="demo-cell">Third</div>
</div>

<div class="grid grid-cols-3">
  <div class="col-span-2 demo-cell">
  Two thirds (col-span-2)
  </div>
  <div class="demo-cell demo-cell-alt">Third</div>
</div>
</section>

> **Accessibility note.** Visual order should match DOM order. Avoid
> reordering with `grid-auto-flow: dense` or explicit `grid-row` /
> `grid-column` shuffling – screen readers and keyboard users follow
> the source, not the paint.

> **Migrating from v1.x.** The `.flex-N` / `.row` flexbox grid is
> gone. Replace `<div class="row"><div class="flex-6">…` with
> `<div class="grid grid-cols-2"><div>…`. The new system is shorter,
> uses native CSS Grid, and avoids margin-collapse quirks.

<h3 id="header">Header &amp; hamburger nav</h3>

A complete CSS-only header with a responsive hamburger toggle. **Zero
JavaScript.** Copy the snippet below into a fresh HTML page that
already loads `skeletonic.min.css` and the menu collapses, expands,
and traps focus correctly on its own.

```html
&lt;style&gt;
  /* Demo uses light-dark() so it adapts to colour-scheme. */
  .sk-header{position:relative;display:flex;align-items:center;gap:1rem;padding:.75rem 1rem;border:1px solid var(--c-border);border-radius:.5rem;background:light-dark(#fff,#1a1a1a);color:light-dark(#1a1a1a,#f5f5f5);}
  .sk-header .sk-brand{font-weight:600;color:light-dark(#0a0a0a,#f5f5f5) !important;text-decoration:none;}
  .sk-header .sk-toggle{position:absolute;left:-9999px;}
  .sk-header .sk-burger{display:none;margin-left:auto;cursor:pointer;padding:.625rem .75rem;border:1px solid var(--c-border);border-radius:.375rem;font-size:1.125rem;line-height:1;min-width:2.75rem;min-height:2.75rem;color:inherit;background:transparent;}
  .sk-header .sk-burger:focus-within,.sk-header .sk-toggle:focus-visible+.sk-burger{outline:2px solid hsl(210,100%,42%);outline-offset:2px;}
  .sk-header .sk-menu{list-style:none;display:flex;gap:.25rem;margin:0 0 0 auto;padding:0;}
  .sk-header .sk-menu a{display:inline-flex;align-items:center;min-height:2.75rem;padding:.5rem .875rem;border-radius:.375rem;color:light-dark(#1a1a1a,#f5f5f5) !important;text-decoration:none;}
  .sk-header .sk-menu a:hover{background:light-dark(#f4f4f5,#262629);}
  @media (max-width:640px){
    .sk-header .sk-burger{display:inline-flex;align-items:center;justify-content:center;}
    .sk-header .sk-menu{display:none;flex-direction:column;gap:0;position:absolute;top:calc(100% + .25rem);left:0;right:0;background:light-dark(#fff,#1a1a1a);border:1px solid var(--c-border);border-radius:.5rem;padding:.375rem;box-shadow:0 4px 24px rgba(0,0,0,.18);z-index:10;}
    .sk-header .sk-menu a{padding:.75rem 1rem;border-bottom:1px solid var(--c-border);}
    .sk-header .sk-menu li:last-child a{border-bottom:0;}
    .sk-header .sk-toggle:checked ~ .sk-menu{display:flex;}
  }
&lt;/style&gt;
<header class="sk-header">
  <a class="sk-brand" href="#">Brand</a>
  <input class="sk-toggle" id="sk-nav-toggle" type="checkbox" aria-label="Toggle navigation">
  <label class="sk-burger" for="sk-nav-toggle" aria-hidden="true">☰</label>
  <ul class="sk-menu">
    <li><a href="#">Home</a></li>
    <li><a href="#">Docs</a></li>
    <li><a href="#">Components</a></li>
    <li><a href="#">About</a></li>
  </ul>
</header>
```

<section aria-labelledby="header">
<header class="sk-header">
  <a class="sk-brand" href="#">Brand</a>
  <input class="sk-toggle" id="sk-nav-toggle" type="checkbox" aria-label="Toggle navigation">
  <label class="sk-burger" for="sk-nav-toggle" aria-hidden="true">☰</label>
  <ul class="sk-menu">
    <li><a href="#">Home</a></li>
    <li><a href="#">Docs</a></li>
    <li><a href="#">Components</a></li>
    <li><a href="#">About</a></li>
  </ul>
</header>
</section>

> **Accessibility note.** The hidden checkbox stays in the tab order
> so keyboard users can open the menu with `Space` or `Enter`. The
> `<label>` carries `aria-hidden` because the checkbox itself is the
> accessible name source. Resize the window below 640&nbsp;px to see
> the burger toggle take over.

<hr class="hr-text" data-content="2026 Baseline Components">

<h2 id="accordions">Accordions</h2>

Zero-JavaScript collapsible disclosure containers leveraging the HTML5 `<details>` and `<summary>` elements with native `@interpolate-size` smooth height transitions.

```html
<div class="accordion">
  <details class="accordion-item">
    <summary class="accordion-trigger">What does the core include?</summary>
    <div class="accordion-content"><p>The core provides type, layout utilities and theme tokens.</p></div>
  </details>
</div>
```

<section aria-labelledby="accordions">
<div class="accordion">
  <details class="accordion-item">
    <summary class="accordion-trigger">What does the core include?</summary>
    <div class="accordion-content"><p>The core provides type, layout utilities and theme tokens.</p></div>
  </details>
</div>
</section>

> **Accessibility note.** Native `<details>` elements inherently communicate state (`aria-expanded`) to screen readers and offer full keyboard control (`Space` / `Enter` toggle) without needing custom JavaScript event handlers.

<h3 id="modals">Modals &amp; Dialogs</h3>

Use a modal when a decision needs attention before the reader continues. The browser manages focus and the backdrop.

```html
<dialog class="modal" id="demoModal" aria-labelledby="demoModalTitle">
  <div class="modal-header">
    <h3 id="demoModalTitle">Preview dialog</h3>
  </div>
  <p>Choose Confirm or Cancel to close this example.</p>
  <div class="modal-footer">
    <button type="button" class="button secondary" commandfor="demoModal" command="close">Cancel</button>
    <button type="button" class="button primary" commandfor="demoModal" command="close">Confirm</button>
  </div>
</dialog>

<button type="button" class="button primary" commandfor="demoModal" command="show-modal">Open Dialog</button>
```

<section aria-labelledby="modals">
<dialog class="modal" id="demoModal" aria-labelledby="demoModalTitle">
  <div class="modal-header">
    <h3 id="demoModalTitle">Preview dialog</h3>
  </div>
  <p>Choose Confirm or Cancel to close this example.</p>
  <div class="modal-footer">
    <button type="button" class="button secondary" commandfor="demoModal" command="close">Cancel</button>
    <button type="button" class="button primary" commandfor="demoModal" command="close">Confirm</button>
  </div>
</dialog>
<button type="button" class="button primary" commandfor="demoModal" command="show-modal">Open Dialog</button>
</section>

> **Accessibility note.** The native modal keeps keyboard focus within the dialog and closes with Escape.

<h3 id="dropdowns">Dropdowns</h3>

A dropdown keeps related links together. Open the menu to browse the guides,
or press Escape to close it.

<section aria-labelledby="dropdowns">
<button type="button" class="button primary" popovertarget="demoDropdown" id="demo-dropdown-trigger">
  Browse documentation
</button>
<div id="demoDropdown" popover class="dropdown">
  <ul>
    <li><a href="/getting-started/" class="dropdown-item">Get started</a></li>
    <li><a href="/examples/" class="dropdown-item">Examples</a></li>
    <li><a href="/tokens/" class="dropdown-item">Theme tokens</a></li>
  </ul>
</div>
</section>

```html
<button type="button" class="button primary" popovertarget="demoDropdown" id="demo-dropdown-trigger">
  Browse documentation
</button>
<div id="demoDropdown" popover class="dropdown">
  <ul>
    <li><a href="/getting-started/" class="dropdown-item">Get started</a></li>
    <li><a href="/examples/" class="dropdown-item">Examples</a></li>
    <li><a href="/tokens/" class="dropdown-item">Theme tokens</a></li>
  </ul>
</div>
```

<h3 id="tooltips">Tooltips</h3>

Use a short hint for help that fits beside a control. This example opens
when you tap or press the button, so it works on touch screens.

<section aria-labelledby="tooltips">
<button type="button" class="button secondary" popovertarget="demoTooltip" id="demo-tooltip-trigger">
  Show keyboard hint
</button>
<div id="demoTooltip" popover class="tooltip">Press Escape to dismiss.</div>
</section>

```html
<button type="button" class="button secondary" popovertarget="demoTooltip" id="demo-tooltip-trigger">
  Show keyboard hint
</button>
<div id="demoTooltip" popover class="tooltip">Press Escape to dismiss.</div>
```

<h3 id="loaders">Loaders &amp; Spinners</h3>

Show a loader while work is in progress. Give it a short label that explains what is loading.

```html
<span class="loader loader-sm" role="status" aria-label="Loading small"></span>
<span class="loader" role="status" aria-label="Loading default"></span>
<span class="loader loader-lg" role="status" aria-label="Loading large"></span>
```

<section aria-labelledby="loaders">
<p class="demo-controls-row">
  <span class="loader loader-sm" role="status" aria-label="Loading small"></span>
  <span class="loader" role="status" aria-label="Loading default"></span>
  <span class="loader loader-lg" role="status" aria-label="Loading large"></span>
</p>
</section>

<h3 id="toggles">Switches &amp; Toggles</h3>

Native, accessible switch toggles using HTML checkboxes with `role="switch"`.

```html
<label class="demo-toggle-label" for="updates-demo">
  <input id="updates-demo" type="checkbox" role="switch" class="toggle" checked>
  <span>Enable Automatic Updates</span>
</label>
```

<section aria-labelledby="toggles">
<p>
  <label class="demo-toggle-label" for="updates-demo">
    <input id="updates-demo" type="checkbox" role="switch" class="toggle" checked>
    <span>Enable Automatic Updates</span>
  </label>
</p>
</section>

<h3 id="avatars">Avatars &amp; Media</h3>

Use a proportional frame to reserve space before an image loads.
The golden-ratio frame keeps a 1.618:1 shape as it grows. The contain
option shows the whole image.

<section aria-labelledby="avatars">
<div class="aspect-ratio aspect-ratio-golden aspect-ratio-contain">
  <img src="/images/logo.svg" alt="Skeletonic logo" width="642" height="565" loading="lazy">
</div>
</section>

```html
<div class="aspect-ratio aspect-ratio-golden aspect-ratio-contain">
  <img src="/images/logo.svg" alt="Skeletonic logo" width="642" height="565" loading="lazy">
</div>
```

[See full a11y notes →](/accessibility/) · [Browse palettes →](/palettes/) · [Framework benchmarks →](/benchmarks/)

</div>

</div>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "name": "Skeletonic components",
  "description": "Live examples and HTML snippets for Skeletonic CSS controls, components and layout.",
  "itemListOrder": "https://schema.org/ItemListOrderAscending",
  "numberOfItems": 21,
  "itemListElement": [
    { "@type": "ListItem", "position": 1,  "name": "Buttons",                  "url": "https://skeletonic.com/components/#buttons" },
    { "@type": "ListItem", "position": 2,  "name": "Button shapes",            "url": "https://skeletonic.com/components/#button-shapes" },
    { "@type": "ListItem", "position": 3,  "name": "Button groups",            "url": "https://skeletonic.com/components/#button-groups" },
    { "@type": "ListItem", "position": 4,  "name": "Badges",                   "url": "https://skeletonic.com/components/#badges" },
    { "@type": "ListItem", "position": 5,  "name": "Switches & Toggles",       "url": "https://skeletonic.com/components/#toggles" },
    { "@type": "ListItem", "position": 6,  "name": "Alerts",                   "url": "https://skeletonic.com/components/#alerts" },
    { "@type": "ListItem", "position": 7,  "name": "Loaders & Spinners",       "url": "https://skeletonic.com/components/#loaders" },
    { "@type": "ListItem", "position": 8,  "name": "Tooltips",                 "url": "https://skeletonic.com/components/#tooltips" },
    { "@type": "ListItem", "position": 9,  "name": "Code blocks",              "url": "https://skeletonic.com/components/#code-blocks" },
    { "@type": "ListItem", "position": 10, "name": "Cards",                    "url": "https://skeletonic.com/components/#cards" },
    { "@type": "ListItem", "position": 11, "name": "Accordions",               "url": "https://skeletonic.com/components/#accordions" },
    { "@type": "ListItem", "position": 12, "name": "Modals & Dialogs",         "url": "https://skeletonic.com/components/#modals" },
    { "@type": "ListItem", "position": 13, "name": "Dropdowns",                "url": "https://skeletonic.com/components/#dropdowns" },
    { "@type": "ListItem", "position": 14, "name": "Tables",                   "url": "https://skeletonic.com/components/#tables" },
    { "@type": "ListItem", "position": 15, "name": "Form fields",              "url": "https://skeletonic.com/components/#form-fields" },
    { "@type": "ListItem", "position": 16, "name": "Status inputs",            "url": "https://skeletonic.com/components/#status-inputs" },
    { "@type": "ListItem", "position": 17, "name": "Fieldsets",                "url": "https://skeletonic.com/components/#fieldsets" },
    { "@type": "ListItem", "position": 18, "name": "Lists",                    "url": "https://skeletonic.com/components/#lists" },
    { "@type": "ListItem", "position": 19, "name": "Dividers",                 "url": "https://skeletonic.com/components/#dividers" },
    { "@type": "ListItem", "position": 20, "name": "Avatars & Images",         "url": "https://skeletonic.com/components/#avatars" },
    { "@type": "ListItem", "position": 21, "name": "Link hover effects",       "url": "https://skeletonic.com/components/#link-effects" }
  ]
}
</script>
