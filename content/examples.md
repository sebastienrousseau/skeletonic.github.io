---
title: "Responsive CSS Layout Examples and Downloads | Skeletonic"
description: "Try and download responsive CSS layouts for AI assistants, photo carousels, bento grids, dashboards, project forms and pricing pages."
layout: page
permalink: https://skeletonic.com/examples/
date: 2026-12-13
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "responsive CSS examples, dashboard layout, AI assistant UI, responsive photo carousel, bento grid, project intake form"
language: en-GB
name: "Skeletonic"
logo: "/images/logo.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui.min.css"
extra_css_2: "/css/site.css"
tagline: "An open-source CSS framework that starts under 1 kB gzipped, with responsive layouts, fluid type and optional UI components."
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
nav_1_label: "Get started"
nav_1_url: "/getting-started/"
nav_2_label: "Components"
nav_2_url: "/components/"
nav_3_label: "Examples"
nav_3_url: "/examples/"
nav_4_label: "Templates"
nav_4_url: "/templates/"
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
headline: "CSS Examples"
lead: "Try responsive layouts and make them your own."
---

<link rel="stylesheet" href="/css/examples.css">

<div class="component-guide example-guide">
<aside class="component-rail">
<nav aria-label="Example directory">
<div class="component-nav-group">
<a class="component-nav-category" href="#examples-start">Layouts</a>
<ul>
<li><a href="#release-dashboard">Release dashboard</a></li>
<li><a href="#project-intake">Project intake</a></li>
<li><a href="#pricing-page">Product pricing</a></li>
<li><a href="#service-status">Service status page</a></li>
<li><a href="#assistant-interface">AI assistant</a></li>
<li><a href="#photo-carousel">Photo carousel</a></li>
<li><a href="#frosted-bento">Frosted cards and bento grid</a></li>
<li><a href="#review-workbench">Human review workbench</a></li>
</ul>
</div>
</nav>
</aside>
<div class="component-toolbar" id="examples-start">
<details class="component-index">
<summary>Browse examples</summary>
<nav aria-label="Example directory">
<div class="component-nav-group">
<a class="component-nav-category" href="#examples-start">Layouts</a>
<ul>
<li><a href="#release-dashboard">Release dashboard</a></li>
<li><a href="#project-intake">Project intake</a></li>
<li><a href="#pricing-page">Product pricing</a></li>
<li><a href="#service-status">Service status page</a></li>
<li><a href="#assistant-interface">AI assistant</a></li>
<li><a href="#photo-carousel">Photo carousel</a></li>
<li><a href="#frosted-bento">Frosted cards and bento grid</a></li>
<li><a href="#review-workbench">Human review workbench</a></li>
</ul>
</div>
</nav>
</details>
<p>Use the <a href="/getting-started/">Core and UI stylesheets</a> with the <a href="/css/examples.css">example CSS</a> to reuse these layouts.</p>
</div>

<div class="component-content">

<article class="component-entry example-entry" aria-labelledby="release-dashboard">

<h2 id="release-dashboard">Release dashboard</h2>
<p class="component-description">Use a fluid metrics grid, a capacity meter and a recent activity table to give a team one place to check a release.</p>

<div class="component-preview">
<section class="recipe" aria-labelledby="release-preview">
  <header class="recipe-head">
    <div><p class="recipe-label">Northline / Operations</p><h3 id="release-preview">Release overview</h3></div>
    <span class="recipe-status">On schedule</span>
  </header>
  <div class="recipe-grid" id="responsive-grid">
    <div class="recipe-tile"><p>Checks passed</p><strong>18 of 18</strong></div>
    <div class="recipe-tile"><p>Median build</p><strong>42 s</strong></div>
    <div class="recipe-tile"><p>Active previews</p><strong>3</strong></div>
  </div>
  <div class="recipe-detail">
    <label for="release-capacity">Artifact storage: 42 of 100 GB</label>
    <meter class="meter" id="release-capacity" max="100" low="70" high="90" optimum="0" value="42">42 GB</meter>
  </div>
  <table>
    <caption>Recent deployments</caption>
    <thead><tr><th scope="col">Release</th><th scope="col">Environment</th><th scope="col">Status</th></tr></thead>
    <tbody><tr><th scope="row">0.8.4</th><td>Production</td><td>Live</td></tr>
    <tr><th scope="row">0.8.5</th><td>Preview</td><td>Ready</td></tr></tbody>
  </table>
</section>
</div>

<details class="component-code">
<summary>Show HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copy HTML</button><button type="button" class="example-download" hidden>Download page</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Example HTML"><code>&lt;section class="recipe" aria-labelledby="release-preview"&gt;&#10;  &lt;header class="recipe-head"&gt;&#10;    &lt;div&gt;&lt;p class="recipe-label"&gt;Northline / Operations&lt;/p&gt;&lt;h3 id="release-preview"&gt;Release overview&lt;/h3&gt;&lt;/div&gt;&#10;    &lt;span class="recipe-status"&gt;On schedule&lt;/span&gt;&#10;  &lt;/header&gt;&#10;  &lt;div class="recipe-grid" id="responsive-grid"&gt;&#10;    &lt;div class="recipe-tile"&gt;&lt;p&gt;Checks passed&lt;/p&gt;&lt;strong&gt;18 of 18&lt;/strong&gt;&lt;/div&gt;&#10;    &lt;div class="recipe-tile"&gt;&lt;p&gt;Median build&lt;/p&gt;&lt;strong&gt;42 s&lt;/strong&gt;&lt;/div&gt;&#10;    &lt;div class="recipe-tile"&gt;&lt;p&gt;Active previews&lt;/p&gt;&lt;strong&gt;3&lt;/strong&gt;&lt;/div&gt;&#10;  &lt;/div&gt;&#10;  &lt;div class="recipe-detail"&gt;&#10;    &lt;label for="release-capacity"&gt;Artifact storage: 42 of 100 GB&lt;/label&gt;&#10;    &lt;meter class="meter" id="release-capacity" max="100" low="70" high="90" optimum="0" value="42"&gt;42 GB&lt;/meter&gt;&#10;  &lt;/div&gt;&#10;  &lt;table&gt;&#10;    &lt;caption&gt;Recent deployments&lt;/caption&gt;&#10;    &lt;thead&gt;&lt;tr&gt;&lt;th scope="col"&gt;Release&lt;/th&gt;&lt;th scope="col"&gt;Environment&lt;/th&gt;&lt;th scope="col"&gt;Status&lt;/th&gt;&lt;/tr&gt;&lt;/thead&gt;&#10;    &lt;tbody&gt;&lt;tr&gt;&lt;th scope="row"&gt;0.8.4&lt;/th&gt;&lt;td&gt;Production&lt;/td&gt;&lt;td&gt;Live&lt;/td&gt;&lt;/tr&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;0.8.5&lt;/th&gt;&lt;td&gt;Preview&lt;/td&gt;&lt;td&gt;Ready&lt;/td&gt;&lt;/tr&gt;&lt;/tbody&gt;&#10;  &lt;/table&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

<article class="component-entry example-entry" aria-labelledby="project-intake">

<h2 id="project-intake">Project intake</h2>
<p class="component-description">Give a three-stage request a clear starting point, with native fields, file selection and a separate review summary.</p>

<div class="component-preview">
<section class="recipe" aria-labelledby="intake-preview">
  <header class="recipe-head"><div><p class="recipe-label">Northline / Requests</p><h3 id="intake-preview">Plan a new project</h3></div></header>
  <ol class="steps" role="list" aria-label="Request stages">
    <li aria-current="step">Details</li><li>Review</li><li>Send</li>
  </ol>
  <div class="recipe-columns" id="native-form-controls">
    <div class="recipe-fields" role="group" aria-label="Project details">
      <label for="request-name">Project name</label>
      <input id="request-name" name="project" placeholder="Summer field guide" required>
      <label for="request-email">Work email</label>
      <input id="request-email" name="email" type="email" autocomplete="email" required>
      <label for="request-brief">Project brief (optional)</label>
      <input id="request-brief" class="file-upload" type="file" accept=".pdf,application/pdf" aria-describedby="request-formats">
      <p id="request-formats">Choose a PDF file. This preview keeps it on your device.</p>
    </div>
    <aside class="recipe-tile" aria-label="Request information">
      <h4>Before you send</h4>
      <dl class="summary-list">
        <div><dt>Reviewer</dt><dd>Project team</dd></div>
        <div><dt>Response</dt><dd>Within two working days</dd></div>
      </dl>
    </aside>
  </div>
</section>
</div>

<details class="component-code">
<summary>Show HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copy HTML</button><button type="button" class="example-download" hidden>Download page</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Example HTML"><code>&lt;section class="recipe" aria-labelledby="intake-preview"&gt;&#10;  &lt;header class="recipe-head"&gt;&lt;div&gt;&lt;p class="recipe-label"&gt;Northline / Requests&lt;/p&gt;&lt;h3 id="intake-preview"&gt;Plan a new project&lt;/h3&gt;&lt;/div&gt;&lt;/header&gt;&#10;  &lt;ol class="steps" role="list" aria-label="Request stages"&gt;&#10;    &lt;li aria-current="step"&gt;Details&lt;/li&gt;&lt;li&gt;Review&lt;/li&gt;&lt;li&gt;Send&lt;/li&gt;&#10;  &lt;/ol&gt;&#10;  &lt;div class="recipe-columns" id="native-form-controls"&gt;&#10;    &lt;div class="recipe-fields" role="group" aria-label="Project details"&gt;&#10;      &lt;label for="request-name"&gt;Project name&lt;/label&gt;&#10;      &lt;input id="request-name" name="project" placeholder="Summer field guide" required&gt;&#10;      &lt;label for="request-email"&gt;Work email&lt;/label&gt;&#10;      &lt;input id="request-email" name="email" type="email" autocomplete="email" required&gt;&#10;      &lt;label for="request-brief"&gt;Project brief (optional)&lt;/label&gt;&#10;      &lt;input id="request-brief" class="file-upload" type="file" accept=".pdf,application/pdf" aria-describedby="request-formats"&gt;&#10;      &lt;p id="request-formats"&gt;Choose a PDF file. This preview keeps it on your device.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;    &lt;aside class="recipe-tile" aria-label="Request information"&gt;&#10;      &lt;h4&gt;Before you send&lt;/h4&gt;&#10;      &lt;dl class="summary-list"&gt;&#10;        &lt;div&gt;&lt;dt&gt;Reviewer&lt;/dt&gt;&lt;dd&gt;Project team&lt;/dd&gt;&lt;/div&gt;&#10;        &lt;div&gt;&lt;dt&gt;Response&lt;/dt&gt;&lt;dd&gt;Within two working days&lt;/dd&gt;&lt;/div&gt;&#10;      &lt;/dl&gt;&#10;    &lt;/aside&gt;&#10;  &lt;/div&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

<article class="component-entry example-entry" aria-labelledby="pricing-page">

<h2 id="pricing-page">Product pricing</h2>
<p class="component-description">Compare two plans on a small screen, highlight what is included and answer buying questions with native disclosure.</p>

<div class="component-preview">
<section class="recipe recipe-pricing" aria-labelledby="pricing-preview">
  <header class="recipe-head">
    <div><p class="recipe-label">Fieldnote</p><h3 id="pricing-preview">Make room for good work.</h3>
    <p>Keep research, decisions and handoffs together. Choose a workspace that fits.</p></div>
  </header>
  <div class="recipe-grid">
    <section class="recipe-tile" aria-labelledby="solo-plan">
      <h4 id="solo-plan">Solo</h4><p><strong>£0</strong> / month</p>
      <ul><li>One private workspace</li><li>Unlimited notes</li><li>Markdown export</li></ul>
      <a class="button secondary" href="#pricing-answers">Read the plan terms</a>
    </section>
    <section class="recipe-tile recipe-feature" aria-labelledby="studio-plan">
      <h4 id="studio-plan">Studio</h4><p><strong>£12</strong> / seat per month</p>
      <ul><li>Shared project spaces</li><li>Notes and comments</li><li>Team-wide search</li></ul>
      <a class="button primary" href="#pricing-answers">See what’s included</a>
    </section>
  </div>
  <div id="pricing-answers" class="recipe-detail">
    <h4>Good to know</h4>
    <details><summary>Can I change plans later?</summary><p>Yes. You can switch plans at the end of each billing month.</p></details>
    <details><summary>Can I take my notes with me?</summary><p>Yes. Both plans include export in Markdown.</p></details>
  </div>
</section>
</div>

<details class="component-code">
<summary>Show HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copy HTML</button><button type="button" class="example-download" hidden>Download page</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Example HTML"><code>&lt;section class="recipe recipe-pricing" aria-labelledby="pricing-preview"&gt;&#10;  &lt;header class="recipe-head"&gt;&#10;    &lt;div&gt;&lt;p class="recipe-label"&gt;Fieldnote&lt;/p&gt;&lt;h3 id="pricing-preview"&gt;Make room for good work.&lt;/h3&gt;&#10;    &lt;p&gt;Keep research, decisions and handoffs together. Choose a workspace that fits.&lt;/p&gt;&lt;/div&gt;&#10;  &lt;/header&gt;&#10;  &lt;div class="recipe-grid"&gt;&#10;    &lt;section class="recipe-tile" aria-labelledby="solo-plan"&gt;&#10;      &lt;h4 id="solo-plan"&gt;Solo&lt;/h4&gt;&lt;p&gt;&lt;strong&gt;£0&lt;/strong&gt; / month&lt;/p&gt;&#10;      &lt;ul&gt;&lt;li&gt;One private workspace&lt;/li&gt;&lt;li&gt;Unlimited notes&lt;/li&gt;&lt;li&gt;Markdown export&lt;/li&gt;&lt;/ul&gt;&#10;      &lt;a class="button secondary" href="#pricing-answers"&gt;Read the plan terms&lt;/a&gt;&#10;    &lt;/section&gt;&#10;    &lt;section class="recipe-tile recipe-feature" aria-labelledby="studio-plan"&gt;&#10;      &lt;h4 id="studio-plan"&gt;Studio&lt;/h4&gt;&lt;p&gt;&lt;strong&gt;£12&lt;/strong&gt; / seat per month&lt;/p&gt;&#10;      &lt;ul&gt;&lt;li&gt;Shared project spaces&lt;/li&gt;&lt;li&gt;Notes and comments&lt;/li&gt;&lt;li&gt;Team-wide search&lt;/li&gt;&lt;/ul&gt;&#10;      &lt;a class="button primary" href="#pricing-answers"&gt;See what’s included&lt;/a&gt;&#10;    &lt;/section&gt;&#10;  &lt;/div&gt;&#10;  &lt;div id="pricing-answers" class="recipe-detail"&gt;&#10;    &lt;h4&gt;Good to know&lt;/h4&gt;&#10;    &lt;details&gt;&lt;summary&gt;Can I change plans later?&lt;/summary&gt;&lt;p&gt;Yes. You can switch plans at the end of each billing month.&lt;/p&gt;&lt;/details&gt;&#10;    &lt;details&gt;&lt;summary&gt;Can I take my notes with me?&lt;/summary&gt;&lt;p&gt;Yes. Both plans include export in Markdown.&lt;/p&gt;&lt;/details&gt;&#10;  &lt;/div&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

<article class="component-entry example-entry" aria-labelledby="service-status">

<h2 id="service-status">Service status page</h2>
<p class="component-description">Communicate current health and past incidents with text labels, a clear update sequence and expandable details.</p>

<div class="component-preview">
<section class="recipe" aria-labelledby="status-preview">
  <header class="recipe-head">
    <div><p class="recipe-label">Fieldnote / Service health</p><h3 id="status-preview">System status</h3></div>
    <span class="recipe-status" id="status-message">All systems operational</span>
  </header>
  <dl class="summary-list" aria-label="Current service health">
    <div><dt>Web app</dt><dd>Operational</dd></div>
    <div><dt>Search</dt><dd>Operational</dd></div>
    <div><dt>Export</dt><dd>Operational</dd></div>
  </dl>
  <div class="recipe-detail">
    <h4>Recent incidents</h4>
    <details>
      <summary>8 December 2026: Delayed export processing</summary>
      <ol class="recipe-updates">
        <li><time datetime="2026-12-08T14:05:00Z">14:05 UTC</time> Export queues returned to normal.</li>
        <li><time datetime="2026-12-08T13:32:00Z">13:32 UTC</time> Workers started clearing delayed exports.</li>
      </ol>
    </details>
  </div>
</section>
</div>

<details class="component-code">
<summary>Show HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copy HTML</button><button type="button" class="example-download" hidden>Download page</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Example HTML"><code>&lt;section class="recipe" aria-labelledby="status-preview"&gt;&#10;  &lt;header class="recipe-head"&gt;&#10;    &lt;div&gt;&lt;p class="recipe-label"&gt;Fieldnote / Service health&lt;/p&gt;&lt;h3 id="status-preview"&gt;System status&lt;/h3&gt;&lt;/div&gt;&#10;    &lt;span class="recipe-status" id="status-message"&gt;All systems operational&lt;/span&gt;&#10;  &lt;/header&gt;&#10;  &lt;dl class="summary-list" aria-label="Current service health"&gt;&#10;    &lt;div&gt;&lt;dt&gt;Web app&lt;/dt&gt;&lt;dd&gt;Operational&lt;/dd&gt;&lt;/div&gt;&#10;    &lt;div&gt;&lt;dt&gt;Search&lt;/dt&gt;&lt;dd&gt;Operational&lt;/dd&gt;&lt;/div&gt;&#10;    &lt;div&gt;&lt;dt&gt;Export&lt;/dt&gt;&lt;dd&gt;Operational&lt;/dd&gt;&lt;/div&gt;&#10;  &lt;/dl&gt;&#10;  &lt;div class="recipe-detail"&gt;&#10;    &lt;h4&gt;Recent incidents&lt;/h4&gt;&#10;    &lt;details&gt;&#10;      &lt;summary&gt;8 December 2026: Delayed export processing&lt;/summary&gt;&#10;      &lt;ol class="recipe-updates"&gt;&#10;        &lt;li&gt;&lt;time datetime="2026-12-08T14:05:00Z"&gt;14:05 UTC&lt;/time&gt; Export queues returned to normal.&lt;/li&gt;&#10;        &lt;li&gt;&lt;time datetime="2026-12-08T13:32:00Z"&gt;13:32 UTC&lt;/time&gt; Workers started clearing delayed exports.&lt;/li&gt;&#10;      &lt;/ol&gt;&#10;    &lt;/details&gt;&#10;  &lt;/div&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

<article class="component-entry example-entry" aria-labelledby="assistant-interface">

<h2 id="assistant-interface">AI assistant</h2>
<p class="component-description">Build a conversation with a clear composer, suggested prompts and source links for each answer.</p>

<div class="component-preview">
<section class="recipe assistant-recipe" data-local-assistant aria-labelledby="assistant-preview">
  <header class="recipe-head">
    <div><p class="recipe-label">Fieldnote / Research</p><h3 id="assistant-preview">Fieldnote Assistant</h3></div>
    <span class="recipe-status">Interactive demo</span>
  </header>
  <div class="assistant-thread" role="log" aria-label="Conversation" aria-live="polite">
    <article class="assistant-message assistant-answer">
      <strong>Fieldnote Assistant</strong>
      <p>I can explain how this page is built. Try a prompt below or ask about layout, colours or the Starter bundle.</p>
    </article>
  </div>
  <form class="assistant-composer" aria-label="Assistant message">
    <div class="assistant-prompts" aria-label="Suggested prompts">
      <button type="button" disabled data-prompt="How does the grid reflow?">Responsive grid</button>
      <button type="button" disabled data-prompt="How does dark mode work?">Dark mode</button>
      <button type="button" disabled data-prompt="What is in Starter?">Starter bundle</button>
    </div>
    <label for="assistant-msg">Ask about Skeletonic</label>
    <textarea id="assistant-msg" name="message" rows="2" maxlength="400" required disabled></textarea>
    <div class="assistant-actions">
      <p>Sample answers run in your browser.</p>
      <button type="submit" class="button primary" disabled>Send message</button>
    </div>
  </form>
</section>
</div>

<details class="component-code">
<summary>Show HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copy HTML</button><button type="button" class="example-download" hidden>Download page</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Example HTML"><code>&lt;section class="recipe assistant-recipe" data-local-assistant aria-labelledby="assistant-preview"&gt;&#10;  &lt;header class="recipe-head"&gt;&#10;    &lt;div&gt;&lt;p class="recipe-label"&gt;Fieldnote / Research&lt;/p&gt;&lt;h3 id="assistant-preview"&gt;Fieldnote Assistant&lt;/h3&gt;&lt;/div&gt;&#10;    &lt;span class="recipe-status"&gt;Interactive demo&lt;/span&gt;&#10;  &lt;/header&gt;&#10;  &lt;div class="assistant-thread" role="log" aria-label="Conversation" aria-live="polite"&gt;&#10;    &lt;article class="assistant-message assistant-answer"&gt;&#10;      &lt;strong&gt;Fieldnote Assistant&lt;/strong&gt;&#10;      &lt;p&gt;I can explain how this page is built. Try a prompt below or ask about layout, colours or the Starter bundle.&lt;/p&gt;&#10;    &lt;/article&gt;&#10;  &lt;/div&gt;&#10;  &lt;form class="assistant-composer" aria-label="Assistant message"&gt;&#10;    &lt;div class="assistant-prompts" aria-label="Suggested prompts"&gt;&#10;      &lt;button type="button" disabled data-prompt="How does the grid reflow?"&gt;Responsive grid&lt;/button&gt;&#10;      &lt;button type="button" disabled data-prompt="How does dark mode work?"&gt;Dark mode&lt;/button&gt;&#10;      &lt;button type="button" disabled data-prompt="What is in Starter?"&gt;Starter bundle&lt;/button&gt;&#10;    &lt;/div&gt;&#10;    &lt;label for="assistant-msg"&gt;Ask about Skeletonic&lt;/label&gt;&#10;    &lt;textarea id="assistant-msg" name="message" rows="2" maxlength="400" required disabled&gt;&lt;/textarea&gt;&#10;    &lt;div class="assistant-actions"&gt;&#10;      &lt;p&gt;Sample answers run in your browser.&lt;/p&gt;&#10;      &lt;button type="submit" class="button primary" disabled&gt;Send message&lt;/button&gt;&#10;    &lt;/div&gt;&#10;  &lt;/form&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

<article class="component-entry example-entry" aria-labelledby="photo-carousel">

<h2 id="photo-carousel">Photo carousel</h2>
<p class="component-description">Let readers move through an image story by touch, keyboard or labelled controls.</p>

<div class="component-preview">
<section class="recipe photo-recipe" data-photo-carousel aria-labelledby="photo-preview">
  <header class="recipe-head"><div><p class="recipe-label">Fieldnotes / Travel</p><h3 id="photo-preview">A change of pace</h3></div></header>
  <div class="photo-track" tabindex="0" role="region" aria-label="Landscape photographs">
    <figure id="photo-annapurna" class="photo-slide">
      <img src="https://cloudcdn.pro/stocks/images/daniel-leone-v7daTKlZzaw-640.webp" srcset="https://cloudcdn.pro/stocks/images/daniel-leone-v7daTKlZzaw-320.webp 320w, https://cloudcdn.pro/stocks/images/daniel-leone-v7daTKlZzaw-640.webp 640w, https://cloudcdn.pro/stocks/images/daniel-leone-v7daTKlZzaw-1200.webp 1200w" sizes="(max-width: 50rem) 90vw, 49rem" width="640" height="396" alt="The Annapurna Range before sunrise beneath a deep blue sky" loading="lazy" decoding="async">
      <figcaption>The Annapurna Range before sunrise beneath a deep blue sky. <a href="https://unsplash.com/photos/annapurna-peaks-under-stars-in-nepal-v7daTKlZzaw">Daniel Leone on Unsplash</a>.</figcaption>
    </figure>
    <figure id="photo-kayak" class="photo-slide">
      <img src="https://cloudcdn.pro/stocks/images/benjamin-davies-mqN-EV9rNlY-640.webp" srcset="https://cloudcdn.pro/stocks/images/benjamin-davies-mqN-EV9rNlY-320.webp 320w, https://cloudcdn.pro/stocks/images/benjamin-davies-mqN-EV9rNlY-640.webp 640w, https://cloudcdn.pro/stocks/images/benjamin-davies-mqN-EV9rNlY-1200.webp 1200w" sizes="(max-width: 50rem) 90vw, 49rem" width="640" height="396" alt="An orange kayak on still water between steep green mountains" loading="lazy" decoding="async">
      <figcaption>An orange kayak on still water between steep green mountains. <a href="https://unsplash.com/photos/orange-canoe-on-lake-surrounding-with-mountain-at-daytime-mqN-EV9rNlY">Benjamin Davies on Unsplash</a>.</figcaption>
    </figure>
    <figure id="photo-london" class="photo-slide">
      <img src="https://cloudcdn.pro/stocks/images/benjamin-davies-Oja2ty_9ZLMb-640.webp" srcset="https://cloudcdn.pro/stocks/images/benjamin-davies-Oja2ty_9ZLMb-320.webp 320w, https://cloudcdn.pro/stocks/images/benjamin-davies-Oja2ty_9ZLMb-640.webp 640w, https://cloudcdn.pro/stocks/images/benjamin-davies-Oja2ty_9ZLMb-1200.webp 1200w" sizes="(max-width: 50rem) 90vw, 49rem" width="640" height="396" alt="Tower Bridge and the River Thames seen from above at sunrise" loading="lazy" decoding="async">
      <figcaption>Tower Bridge and the River Thames seen from above at sunrise. <a href="https://unsplash.com/photos/Oja2ty_9ZLM">Benjamin Davies on Unsplash</a>.</figcaption>
    </figure>
  </div>
  <nav class="photo-links" aria-label="Choose a photograph">
    <a href="#photo-annapurna">Annapurna</a>
    <a href="#photo-kayak">Fjord</a>
    <a href="#photo-london">London</a>
  </nav>
</section>
</div>

<details class="component-code">
<summary>Show HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copy HTML</button><button type="button" class="example-download" hidden>Download page</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Example HTML"><code>&lt;section class="recipe photo-recipe" data-photo-carousel aria-labelledby="photo-preview"&gt;&#10;  &lt;header class="recipe-head"&gt;&lt;div&gt;&lt;p class="recipe-label"&gt;Fieldnotes / Travel&lt;/p&gt;&lt;h3 id="photo-preview"&gt;A change of pace&lt;/h3&gt;&lt;/div&gt;&lt;/header&gt;&#10;  &lt;div class="photo-track" tabindex="0" role="region" aria-label="Landscape photographs"&gt;&#10;    &lt;figure id="photo-annapurna" class="photo-slide"&gt;&#10;      &lt;img src="https://cloudcdn.pro/stocks/images/daniel-leone-v7daTKlZzaw-640.webp" srcset="https://cloudcdn.pro/stocks/images/daniel-leone-v7daTKlZzaw-320.webp 320w, https://cloudcdn.pro/stocks/images/daniel-leone-v7daTKlZzaw-640.webp 640w, https://cloudcdn.pro/stocks/images/daniel-leone-v7daTKlZzaw-1200.webp 1200w" sizes="(max-width: 50rem) 90vw, 49rem" width="640" height="396" alt="The Annapurna Range before sunrise beneath a deep blue sky" loading="lazy" decoding="async"&gt;&#10;      &lt;figcaption&gt;The Annapurna Range before sunrise beneath a deep blue sky. &lt;a href="https://unsplash.com/photos/annapurna-peaks-under-stars-in-nepal-v7daTKlZzaw"&gt;Daniel Leone on Unsplash&lt;/a&gt;.&lt;/figcaption&gt;&#10;    &lt;/figure&gt;&#10;    &lt;figure id="photo-kayak" class="photo-slide"&gt;&#10;      &lt;img src="https://cloudcdn.pro/stocks/images/benjamin-davies-mqN-EV9rNlY-640.webp" srcset="https://cloudcdn.pro/stocks/images/benjamin-davies-mqN-EV9rNlY-320.webp 320w, https://cloudcdn.pro/stocks/images/benjamin-davies-mqN-EV9rNlY-640.webp 640w, https://cloudcdn.pro/stocks/images/benjamin-davies-mqN-EV9rNlY-1200.webp 1200w" sizes="(max-width: 50rem) 90vw, 49rem" width="640" height="396" alt="An orange kayak on still water between steep green mountains" loading="lazy" decoding="async"&gt;&#10;      &lt;figcaption&gt;An orange kayak on still water between steep green mountains. &lt;a href="https://unsplash.com/photos/orange-canoe-on-lake-surrounding-with-mountain-at-daytime-mqN-EV9rNlY"&gt;Benjamin Davies on Unsplash&lt;/a&gt;.&lt;/figcaption&gt;&#10;    &lt;/figure&gt;&#10;    &lt;figure id="photo-london" class="photo-slide"&gt;&#10;      &lt;img src="https://cloudcdn.pro/stocks/images/benjamin-davies-Oja2ty_9ZLMb-640.webp" srcset="https://cloudcdn.pro/stocks/images/benjamin-davies-Oja2ty_9ZLMb-320.webp 320w, https://cloudcdn.pro/stocks/images/benjamin-davies-Oja2ty_9ZLMb-640.webp 640w, https://cloudcdn.pro/stocks/images/benjamin-davies-Oja2ty_9ZLMb-1200.webp 1200w" sizes="(max-width: 50rem) 90vw, 49rem" width="640" height="396" alt="Tower Bridge and the River Thames seen from above at sunrise" loading="lazy" decoding="async"&gt;&#10;      &lt;figcaption&gt;Tower Bridge and the River Thames seen from above at sunrise. &lt;a href="https://unsplash.com/photos/Oja2ty_9ZLM"&gt;Benjamin Davies on Unsplash&lt;/a&gt;.&lt;/figcaption&gt;&#10;    &lt;/figure&gt;&#10;  &lt;/div&gt;&#10;  &lt;nav class="photo-links" aria-label="Choose a photograph"&gt;&#10;    &lt;a href="#photo-annapurna"&gt;Annapurna&lt;/a&gt;&#10;    &lt;a href="#photo-kayak"&gt;Fjord&lt;/a&gt;&#10;    &lt;a href="#photo-london"&gt;London&lt;/a&gt;&#10;  &lt;/nav&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

<article class="component-entry example-entry" aria-labelledby="frosted-bento">

<h2 id="frosted-bento">Frosted cards and bento grid</h2>
<p class="component-description">Give a lead tile more space, group related information and keep every label readable over translucent surfaces.</p>

<div class="component-preview">
<section class="recipe frosted-recipe" aria-labelledby="frosted-preview">
  <header class="recipe-head"><div><p class="recipe-label">Northline / Studio</p><h3 id="frosted-preview">The work at a glance</h3></div></header>
  <div class="frosted-grid">
    <section class="frosted-card frosted-lead" aria-labelledby="frosted-focus">
      <p class="recipe-label">This week</p><h4 id="frosted-focus">Make the work easier to find.</h4>
      <p>Organise shared briefs, mark the decisions that matter and give everyone one place to start.</p>
      <a class="button primary" href="#frosted-library">See the brief index</a>
    </section>
    <section class="frosted-card" id="frosted-library" aria-labelledby="frosted-index">
      <h4 id="frosted-index">Brief index</h4><strong>24 briefs</strong>
      <p>6 updated this week</p>
    </section>
    <section class="frosted-card" aria-labelledby="frosted-review">
      <h4 id="frosted-review">Review queue</h4><strong>3 decisions</strong>
      <p>Next review on Thursday</p>
    </section>
  </div>
</section>
</div>

<details class="component-code">
<summary>Show HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copy HTML</button><button type="button" class="example-download" hidden>Download page</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Example HTML"><code>&lt;section class="recipe frosted-recipe" aria-labelledby="frosted-preview"&gt;&#10;  &lt;header class="recipe-head"&gt;&lt;div&gt;&lt;p class="recipe-label"&gt;Northline / Studio&lt;/p&gt;&lt;h3 id="frosted-preview"&gt;The work at a glance&lt;/h3&gt;&lt;/div&gt;&lt;/header&gt;&#10;  &lt;div class="frosted-grid"&gt;&#10;    &lt;section class="frosted-card frosted-lead" aria-labelledby="frosted-focus"&gt;&#10;      &lt;p class="recipe-label"&gt;This week&lt;/p&gt;&lt;h4 id="frosted-focus"&gt;Make the work easier to find.&lt;/h4&gt;&#10;      &lt;p&gt;Organise shared briefs, mark the decisions that matter and give everyone one place to start.&lt;/p&gt;&#10;      &lt;a class="button primary" href="#frosted-library"&gt;See the brief index&lt;/a&gt;&#10;    &lt;/section&gt;&#10;    &lt;section class="frosted-card" id="frosted-library" aria-labelledby="frosted-index"&gt;&#10;      &lt;h4 id="frosted-index"&gt;Brief index&lt;/h4&gt;&lt;strong&gt;24 briefs&lt;/strong&gt;&#10;      &lt;p&gt;6 updated this week&lt;/p&gt;&#10;    &lt;/section&gt;&#10;    &lt;section class="frosted-card" aria-labelledby="frosted-review"&gt;&#10;      &lt;h4 id="frosted-review"&gt;Review queue&lt;/h4&gt;&lt;strong&gt;3 decisions&lt;/strong&gt;&#10;      &lt;p&gt;Next review on Thursday&lt;/p&gt;&#10;    &lt;/section&gt;&#10;  &lt;/div&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

<article class="component-entry example-entry" aria-labelledby="review-workbench">

<h2 id="review-workbench">Human review workbench</h2>
<p class="component-description">Make proposals scannable and show who is responsible for a decision before any external action.</p>

<div class="component-preview">
<section class="recipe review-recipe" aria-labelledby="review-preview">
  <header class="recipe-head">
    <div><p class="recipe-label">Northline / Change review</p><h3 id="review-preview">Check a proposed update</h3></div>
    <span class="recipe-status">Awaiting review</span>
  </header>
  <dl class="summary-list">
    <div><dt>Proposed change</dt><dd>Refresh the onboarding guide</dd></div>
    <div><dt>Owner</dt><dd>Documentation team</dd></div>
    <div><dt>Scope</dt><dd>Two public help pages</dd></div>
  </dl>
  <details>
    <summary>Inspect the proposal</summary>
    <p>Replace the old first-run steps with the current setup checklist. Keep existing links and examples available.</p>
  </details>
  <details>
    <summary>See what happens after review</summary>
    <p>A maintainer checks the edits. The publishing system records who approved the change and when.</p>
  </details>
</section>
</div>

<details class="component-code">
<summary>Show HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copy HTML</button><button type="button" class="example-download" hidden>Download page</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Example HTML"><code>&lt;section class="recipe review-recipe" aria-labelledby="review-preview"&gt;&#10;  &lt;header class="recipe-head"&gt;&#10;    &lt;div&gt;&lt;p class="recipe-label"&gt;Northline / Change review&lt;/p&gt;&lt;h3 id="review-preview"&gt;Check a proposed update&lt;/h3&gt;&lt;/div&gt;&#10;    &lt;span class="recipe-status"&gt;Awaiting review&lt;/span&gt;&#10;  &lt;/header&gt;&#10;  &lt;dl class="summary-list"&gt;&#10;    &lt;div&gt;&lt;dt&gt;Proposed change&lt;/dt&gt;&lt;dd&gt;Refresh the onboarding guide&lt;/dd&gt;&lt;/div&gt;&#10;    &lt;div&gt;&lt;dt&gt;Owner&lt;/dt&gt;&lt;dd&gt;Documentation team&lt;/dd&gt;&lt;/div&gt;&#10;    &lt;div&gt;&lt;dt&gt;Scope&lt;/dt&gt;&lt;dd&gt;Two public help pages&lt;/dd&gt;&lt;/div&gt;&#10;  &lt;/dl&gt;&#10;  &lt;details&gt;&#10;    &lt;summary&gt;Inspect the proposal&lt;/summary&gt;&#10;    &lt;p&gt;Replace the old first-run steps with the current setup checklist. Keep existing links and examples available.&lt;/p&gt;&#10;  &lt;/details&gt;&#10;  &lt;details&gt;&#10;    &lt;summary&gt;See what happens after review&lt;/summary&gt;&#10;    &lt;p&gt;A maintainer checks the edits. The publishing system records who approved the change and when.&lt;/p&gt;&#10;  &lt;/details&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

</div>
</div>

<script src="/js/component-guide.js" defer></script>
<script src="/js/examples.js" defer></script>
