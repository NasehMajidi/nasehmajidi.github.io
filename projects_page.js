(function () {
  "use strict";

  const STAGES = [
    { key: "phd", label: "PhD Projects" },
    { key: "master", label: "Master Projects" },
    { key: "bachelor", label: "Bachelor Projects" },
    { key: "professional", label: "Professional Projects" }
  ];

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
      ? `<a href="${escapeHtml(p.codeUrl)}" target="_blank" rel="noopener noreferrer" class="badge code-badge">Code &nearr;</a>`
      : "";

    return `
      <article class="card project-card">
        <div>
          <div class="card-top">
            <span class="badge">${escapeHtml(p.course || "Project")}</span>
            ${codeBadge}
          </div>
          <h3 style="margin-top: 0.45rem;">${escapeHtml(p.title)}</h3>
          <p class="muted">${escapeHtml(p.description || "")}</p>
          <ul class="tags">
            ${keywords.map((k) => `<li>${escapeHtml(k)}</li>`).join("")}
          </ul>
        </div>
        <a href="${escapeHtml(p.folder)}index.html" class="card-link">Open Project &rarr;</a>
      </article>
    `;
  }

  async function initProjectsPage() {
    const container = document.getElementById("stageSections");
    const filterBar = document.getElementById("stageFilterBar");
    if (!container) return;

    let projects = [];
    try {
      const res = await fetch("projects/manifest.json", { cache: "no-store" });
      if (res.ok) {
        const data = await res.json();
        projects = Array.isArray(data.projects) ? data.projects : [];
      }
    } catch (err) {
      console.warn("Failed to load manifest.json:", err);
    }

    function draw(activeStage) {
      container.innerHTML = "";
      const stagesToRender =
        activeStage === "all" ? STAGES : STAGES.filter((s) => s.key === activeStage);

      stagesToRender.forEach((stage) => {
        const items = projects.filter((p) => (p.stage || "master") === stage.key);
        const section = document.createElement("section");
        section.innerHTML = `
          <h2 class="section-title" style="font-size: 1.25rem;">${escapeHtml(stage.label)}</h2>
          ${
            items.length
              ? `<div class="grid-3">${items.map(renderCard).join("")}</div>`
              : `<p class="muted">No projects in this category yet.</p>`
          }
        `;
        container.appendChild(section);
      });
    }

    if (filterBar) {
      filterBar.addEventListener("click", (e) => {
        const btn = e.target.closest(".filter-btn");
        if (!btn) return;
        filterBar.querySelectorAll(".filter-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        draw(btn.dataset.stage || "all");
      });
    }

    draw("all");
  }

  document.addEventListener("DOMContentLoaded", () => {
    initProjectsPage();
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
