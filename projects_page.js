(function () {
  "use strict";

  const SECTIONS = [
    { key: "professional", title: "Professional Projects" },
    { key: "phd", title: "PhD Projects" },
    { key: "master", title: "Master Projects" },
    { key: "bachelor", title: "Bachelor Projects" }
  ];

  function escapeHtml(v) {
    return String(v ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function projectHref(folder) {
    const clean = String(folder || "").replace(/^\/+|\/+$/g, "");
    return clean ? `${clean}/index.html` : "projects.html";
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
        <a href="${escapeHtml(projectHref(p.folder))}" class="card-link">Open Project Page &rarr;</a>
      </article>
    `;
  }

  document.addEventListener("DOMContentLoaded", async () => {
    const container = document.getElementById("projectsByStage");
    if (!container) return;

    const res = await fetch("projects/manifest.json", { cache: "no-store" });
    const data = await res.json();
    const projects = Array.isArray(data.projects) ? data.projects : [];

    container.innerHTML = SECTIONS.map((sec) => {
      const items = projects.filter((p) => (p.stage || "master") === sec.key);
      return `
        <section>
          <h2 class="section-title" style="font-size: 1.35rem;">${escapeHtml(sec.title)}</h2>
          ${
            items.length
              ? `<div class="grid-3">${items.map(renderCard).join("")}</div>`
              : `<p class="muted">No projects listed in this section yet.</p>`
          }
        </section>
      `;
    }).join("");

    const yearEl = document.getElementById("year");
    if (yearEl) yearEl.textContent = String(new Date().getFullYear());
  });
})();