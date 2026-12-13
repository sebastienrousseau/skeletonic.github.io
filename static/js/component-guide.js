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
