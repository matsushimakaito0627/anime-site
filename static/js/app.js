console.log("anime list JS loaded");

document.addEventListener("DOMContentLoaded", () => {
  const searchBox = document.getElementById("searchBox");

  if (searchBox) {
    searchBox.addEventListener("input", function () {
      const keyword = this.value.toLowerCase();
      const cards = document.querySelectorAll(".anime-grid .anime-card");

      cards.forEach(card => {
        const title = card.dataset.title.toLowerCase();
        card.style.display =
          title.includes(keyword) ? "" : "none";
      });
    });
  }
  const sortBtn = document.getElementById("sortBtn");

  if (sortBtn) {
    sortBtn.onclick = () => {
      const container = document.querySelector(".anime-grid");
      const items = Array.from(container.children);

      items.sort((a, b) =>
        a.dataset.title.localeCompare(b.dataset.title, "ja")
      );

      items.forEach(el => container.appendChild(el));
    };
  }
  document.querySelectorAll(".anime-card").forEach(card => {
    card.addEventListener("click", () => {
      card.classList.toggle("selected");
    });
  });

});