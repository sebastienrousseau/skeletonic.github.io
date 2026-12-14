// SPDX-License-Identifier: Apache-2.0 OR MIT
const filters = document.querySelector(".template-filters");
if (filters) {
  const groups = [...document.querySelectorAll("[data-template-group]")].map(group => ({
    group,
    cards: [...group.querySelectorAll("[data-template]")].map(card => ({
      card,
      searchText: `${card.querySelector("h3").textContent} ${card.querySelector(".template-purpose").textContent}`.toLowerCase(),
      category: card.dataset.category,
    })),
  }));
  const query = filters.elements.namedItem("query");
  const category = filters.elements.namedItem("category");
  const status = filters.querySelector("[role=status]");
  function updateTemplates() {
    const term = query.value.trim().toLowerCase();
    let total = 0;
    for (const { group, cards } of groups) {
      let visible = 0;
      for (const { card, searchText, category: cardCategory } of cards) {
        const matches = searchText.includes(term) && (!category.value || category.value === cardCategory);
        card.hidden = !matches;
        visible += Number(matches);
      }
      group.hidden = visible === 0;
      total += visible;
    }
    status.textContent = total === 1 ? "1 template" : `${total} templates`;
  }
  filters.hidden = false;
  filters.addEventListener("input", updateTemplates);
  filters.addEventListener("submit", event => event.preventDefault());
  updateTemplates();
}
