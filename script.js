(function () {
  "use strict";

  const FEATURED_IDS = ["EEG Noise Cancellation", "Stock Market Predictor", "Adaptive Huffman"];

  function escapeHtml(value) {
    return String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function renderCard(p) {
    const keywords = String(p.keywords || "")
      .split(";")
      .map((k) => k.trim())
      .filter(Boolean)
      .slice(0, 4);

    const codeBadge = p.codeUrl
      ? `<a href="${escapeHtml(p.codeUrl)}" target="_blank" rel="noopener noreferrer" class="badge code-badge">Code Repo &nearr;</a>`
      : "";

    return `
      <article class="card project-card">
        <div>
          <div class="card-top">
            <span class="badge">${escapeHtml(p.course || "Project")}</span>
            ${codeBadge}
          </div>
          <h3>${escapeHtml(p.title)}</h3>
          <p class="muted">${escapeHtml(p.description || "")}</p>
          <ul class="tags">
            ${keywords.map((k) => `<li>${escapeHtml(k)}</li>`).join("")}
          </ul>
        </div>
        <a href="${escapeHtml(p.folder)}index.html" class="card-link">Open Project Page &rarr;</a>
      </article>
    `;
  }

  async function initHomeProjects() {
    const grid = document.getElementById("projectsGrid");
    const filterBar = document.getElementById("projectFilters");
    if (!grid) return;

    const res = await fetch("projects/manifest.json", { cache: "no-store" });
    const data = await res.json();
    const allProjects = Array.isArray(data.projects) ? data.projects : [];

    const featured = FEATURED_IDS
      .map((id) => allProjects.find((p) => p.id === id))
      .filter(Boolean);

    let activeCategory = "all";

    function draw() {
      const items =
        activeCategory === "all"
          ? featured
          : featured.filter((p) => (p.category || "") === activeCategory);
      grid.innerHTML = items.map(renderCard).join("");
    }

    if (filterBar) {
      filterBar.addEventListener("click", (e) => {
        const btn = e.target.closest("[data-filter]");
        if (!btn) return;
        filterBar.querySelectorAll("[data-filter]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        activeCategory = btn.dataset.filter || "all";
        draw();
      });
    }

    draw();
  }

  document.addEventListener("DOMContentLoaded", () => {
    initHomeProjects();
    const toggle = document.getElementById("navToggle");
    const nav = document.getElementById("siteNav");
    if (toggle && nav) {
      toggle.addEventListener("click", () => {
        const open = nav.classList.toggle("open");
        toggle.setAttribute("aria-expanded", String(open));
      });
    }
    const yearEl = document.getElementById("year");
    if (yearEl) yearEl.textContent = String(new Date().getFullYear());
  });
})();
