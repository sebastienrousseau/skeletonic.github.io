// SPDX-License-Identifier: Apache-2.0 OR MIT
const guide = document.querySelector(".component-guide");
if (guide) {
  for (const button of guide.querySelectorAll(".component-copy")) {
    button.hidden = false;
    button.addEventListener("click", async () => {
      const example = button.closest(".component-code");
      const code = example.querySelector("code");
      const status = example.querySelector('[role="status"]');
      try {
        await navigator.clipboard.writeText(code.textContent);
        status.textContent = "HTML copied.";
      } catch {
        const selection = window.getSelection();
        const range = document.createRange();
        range.selectNodeContents(code);
        selection.removeAllRanges();
        selection.addRange(range);
        status.textContent = "HTML selected. Use your device’s copy command.";
      }
    });
  }

  for (const button of guide.querySelectorAll(".example-download")) {
    button.hidden = false;
    button.addEventListener("click", () => {
      const article = button.closest("article");
      const heading = article.querySelector("h2");
      const page = document.implementation.createHTMLDocument(heading.textContent);
      page.documentElement.lang = "en";
      const viewport = page.createElement("meta");
      viewport.name = "viewport";
      viewport.content = "width=device-width, initial-scale=1";
      page.head.prepend(viewport);
      // The UI base, then the components stylesheet this page links
      // (scripts/link-components.py), which covers every recipe on it.
      const components = [...document.querySelectorAll('link[rel="stylesheet"][href^="/css/ui/"]')].map(
        (link) => link.getAttribute("href"),
      );
      for (const stylesheet of ["/css/skeletonic.min.css", "/css/skeletonic-ui-base.min.css", ...components, "/css/examples.css"]) {
        const link = page.createElement("link");
        link.rel = "stylesheet";
        link.href = new URL(stylesheet, location.origin).href;
        page.head.append(link);
      }
      const layout = page.createElement("main");
      layout.className = "recipe-document";
      layout.append(article.querySelector(".recipe").cloneNode(true));
      page.body.append(layout);
      if (layout.querySelector("[data-local-assistant], [data-photo-carousel]")) {
        const script = page.createElement("script");
        script.src = new URL("/js/examples.js", location.origin).href;
        script.defer = true;
        page.head.append(script);
      }

      const file = new Blob(["<!doctype html>\n", page.documentElement.outerHTML], { type: "text/html" });
      const url = URL.createObjectURL(file);
      const download = document.createElement("a");
      download.href = url;
      download.download = `${heading.id}.html`;
      download.click();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
    });
  }

  const links = [...guide.querySelectorAll(".component-nav-group a")];
  function markLocation() {
    for (const link of links) {
      if (location.hash && link.hash === location.hash) {
        link.setAttribute("aria-current", "location");
      } else {
        link.removeAttribute("aria-current");
      }
    }
  }
  markLocation();
  window.addEventListener("hashchange", markLocation);
  const directory = guide.querySelector(".component-index");
  directory.addEventListener("click", event => {
    if (event.target.closest("a[href^='#']")) directory.open = false;
  });
}
