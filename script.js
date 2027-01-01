(function () {
  "use strict";

  function escapeHtml(value) {
    return String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function projectHref(folder) {
    const clean = String(folder || "").replace(/^\/+|\/+$/g, "");
    return clean ? `${clean}/index.html` : "projects.html";
  }

  function renderProjectCard(p) {
    const keywords = String(p.keywords || "")
      .split(";")
      .map((k) => k.trim())
      .filter(Boolean)
      .slice(0, 4);

    const href = escapeHtml(projectHref(p.folder));
    const codeBadge = p.codeUrl
      ? `<a href="${escapeHtml(p.codeUrl)}" target="_blank" rel="noopener noreferrer" class="repo-chip" title="Open source repository">&lt;/&gt; Repo &nearr;</a>`
      : "";

    return `
      <article class="card project-card card-clickable" data-href="${href}" tabindex="0" role="link" aria-label="${escapeHtml(p.title)}">
        <div class="card-top">
          <span class="badge">${escapeHtml(p.course || "Project")}</span>
          ${codeBadge}
        </div>
        <h3><a href="${href}" class="card-title-link">${escapeHtml(p.title)}</a></h3>
        <p class="muted">${escapeHtml(p.description || "")}</p>
        <ul class="tags">
          ${keywords.map((k) => `<li>${escapeHtml(k)}</li>`).join("")}
        </ul>
      </article>
    `;
  }

  function bindCardNavigation(container) {
    if (!container || container.dataset.navBound) return;
    container.dataset.navBound = "1";

    container.addEventListener("click", (e) => {
      if (e.target.closest("a")) return;
      const card = e.target.closest(".card-clickable[data-href]");
      if (card) window.location.href = card.dataset.href;
    });

    container.addEventListener("keydown", (e) => {
      if (e.key !== "Enter" && e.key !== " ") return;
      if (e.target.closest("a")) return;
      const card = e.target.closest(".card-clickable[data-href]");
      if (card) {
        e.preventDefault();
        window.location.href = card.dataset.href;
      }
    });
  }

  async function initProjects() {
    const grid = document.getElementById("projectsGrid");
    const filterBar = document.getElementById("filterBar");
    if (!grid) return;

    bindCardNavigation(grid);

    let featuredIds = [];
    try {
      const featRes = await fetch("projects/featured.json", { cache: "no-store" });
      if (featRes.ok) {
        const featData = await featRes.json();
        featuredIds = Array.isArray(featData.featured) ? featData.featured : [];
      }
    } catch (err) {
      console.warn("Could not load projects/featured.json:", err);
    }

    let allProjects = [];
    try {
      const manRes = await fetch("projects/manifest.json", { cache: "no-store" });
      if (manRes.ok) {
        const manData = await manRes.json();
        allProjects = Array.isArray(manData.projects) ? manData.projects : [];
      }
    } catch (err) {
      console.warn("Could not load projects/manifest.json:", err);
    }

    const norm = (s) => String(s || "").trim().toLowerCase();
    const featuredProjects = featuredIds.length
      ? featuredIds
          .map((id) =>
            allProjects.find((p) => norm(p.id) === norm(id) || norm(p.title) === norm(id))
          )
          .filter(Boolean)
      : allProjects.slice(0, 3);

    let activeFilter = "all";

    function render() {
      const visible =
        activeFilter === "all"
          ? featuredProjects
          : featuredProjects.filter((p) => norm(p.category) === norm(activeFilter));

      grid.innerHTML = visible.length
        ? visible.map(renderProjectCard).join("")
        : `<p class="muted">No featured projects in this category.</p>`;
    }

    if (filterBar) {
      filterBar.addEventListener("click", (e) => {
        const btn = e.target.closest(".filter-btn");
        if (!btn) return;
        filterBar.querySelectorAll(".filter-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        activeFilter = btn.dataset.filter || "all";
        render();
      });
    }

    render();
  }

  function initNav() {
    const toggle = document.getElementById("navToggle");
    const nav = document.getElementById("siteNav");
    if (!toggle || !nav) return;
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    initNav();
    initProjects();
    const yearEl = document.getElementById("year");
    if (yearEl) yearEl.textContent = String(new Date().getFullYear());
  });
})();