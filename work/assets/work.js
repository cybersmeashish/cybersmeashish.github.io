"use strict";
(() => {
  const search = document.querySelector("#career-search");
  const cards = [...document.querySelectorAll(".career-project")];
  const filters = [...document.querySelectorAll(".career-filters button")];
  const count = document.querySelector("#career-count");
  const empty = document.querySelector("#career-empty");
  if (!search || !count || !empty || !cards.length) return;
  let category = "all";
  const update = () => {
    const query = search.value.trim().toLocaleLowerCase();
    let visible = 0;
    cards.forEach(card => {
      const categoryMatch = category === "all" || card.dataset.tags.split(" ").includes(category);
      const textMatch = !query || card.textContent.toLocaleLowerCase().includes(query);
      card.hidden = !(categoryMatch && textMatch);
      if (!card.hidden) visible++;
    });
    count.textContent = `${visible} ${visible === 1 ? "work item" : "work items"}`;
    empty.hidden = visible !== 0;
  };
  search.addEventListener("input", update);
  filters.forEach(button => button.addEventListener("click", () => {
    category = button.dataset.filter;
    filters.forEach(other => other.setAttribute("aria-pressed", String(other === button)));
    update();
  }));
})();
