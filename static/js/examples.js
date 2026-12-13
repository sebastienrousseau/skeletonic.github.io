// SPDX-License-Identifier: Apache-2.0 OR MIT
const exampleOrigin = new URL(document.currentScript.src).origin;
const assistantTopics = [
  {
    pattern: /grid|column|responsive|layout/i,
    answer: "The grid uses flexible tracks with a minimum width. When there is room it adds columns, and on narrow screens the same items stack in reading order.",
    path: "/components/#grid",
    title: "Responsive grids",
  },
  {
    pattern: /dark|colour|color|theme/i,
    answer: "Skeletonic exposes colour tokens that follow the active colour scheme. Layout and type stay in place when the colours change.",
    path: "/tokens/",
    title: "Theme tokens",
  },
  {
    pattern: /starter|bundle|install|size/i,
    answer: "Starter provides fluid type, responsive primitives and basic controls. Add the optional UI stylesheet when you need its components.",
    path: "/getting-started/",
    title: "Getting started",
  },
];
const defaultTopic = {
  answer: "This demo has prepared answers about responsive grids, dark mode and Starter. Try one of the suggested prompts.",
  path: "/components/",
  title: "Component guide",
};

function message(text, label, style, topic) {
  const article = document.createElement("article");
  article.classList.add("assistant-message", style);
  const name = document.createElement("strong");
  name.textContent = label;
  const content = document.createElement("p");
  content.textContent = text;
  article.append(name, content);
  if (topic) {
    const source = document.createElement("a");
    source.href = new URL(topic.path, exampleOrigin).href;
    source.textContent = topic.title;
    article.append(source);
  }
  return article;
}

for (const demo of document.querySelectorAll("[data-local-assistant]")) {
  const form = demo.querySelector("form");
  const input = form.elements.namedItem("message");
  const thread = demo.querySelector(".assistant-thread");
  input.disabled = false;
  form.querySelector("[type=submit]").disabled = false;
  for (const button of form.querySelectorAll("[data-prompt]")) {
    button.disabled = false;
    button.addEventListener("click", () => {
      input.value = button.dataset.prompt;
      input.focus();
    });
  }
  form.addEventListener("submit", event => {
    event.preventDefault();
    const prompt = input.value.trim();
    if (!prompt) return;
    const topic = assistantTopics.find(entry => entry.pattern.test(prompt)) ?? defaultTopic;
    thread.append(message(prompt, "You", "assistant-question"));
    thread.append(message(topic.answer, "Fieldnote Assistant", "assistant-answer", topic));
    form.reset();
    input.focus({ preventScroll: true });
    thread.scrollTop = thread.scrollHeight;
  });
}

for (const demo of document.querySelectorAll("[data-photo-carousel]")) {
  const track = demo.querySelector(".photo-track");
  const links = [...demo.querySelectorAll(".photo-links a")];
  function showCurrent(id) {
    for (const link of links) {
      if (link.hash === "#" + id) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    }
  }
  showCurrent(track.firstElementChild.id);
  const observer = new IntersectionObserver(entries => {
    const visible = entries.find(entry => entry.intersectionRatio >= .7);
    if (visible) showCurrent(visible.target.id);
  }, { root: track, threshold: .7 });
  for (const slide of track.children) observer.observe(slide);
  for (const link of links) {
    link.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      const slide = document.getElementById(link.hash.slice(1));
      const edge = getComputedStyle(track).direction === "rtl" ? "right" : "left";
      const offset = slide.getBoundingClientRect()[edge] - track.getBoundingClientRect()[edge];
      track.scrollBy({
        left: offset,
        behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth",
      });
      showCurrent(slide.id);
    });
  }
}
