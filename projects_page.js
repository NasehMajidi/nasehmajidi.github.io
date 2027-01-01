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

    const href = escapeHtml(projectHref(p.folder));
    const repoBadge = p.codeUrl
      ? `<a href="${escapeHtml(p.codeUrl)}" target="_blank" rel="noopener noreferrer" class="repo-chip" title="Open source repository">Code Repo &nearr;</a>`
      : "";

    return `
      <article class="card project-card card-clickable" data-href="${href}" tabindex="0" role="link" aria-label="${escapeHtml(p.title)}">
        <div class="card-top">
          <span class="badge">${escapeHtml(p.course || "Project")}</span>
          ${repoBadge}
        </div>
        <h3><a href="${href}" class="card-title-link">${escapeHtml(p.title)}</a></h3>
        <p class="muted">${escapeHtml(p.description || "")}</p>
        <ul class="tags">
          ${keywords.map((k) => `<li>${escapeHtml(k)}</li>`).join("")}
        </ul>
      </article>
    `;
  }

  document.addEventListener("DOMContentLoaded", async () => {
    const container = document.getElementById("projectsByStage");
    if (!container) return;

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