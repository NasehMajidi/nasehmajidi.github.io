(function () {
  "use strict";

  const MANIFEST_URL = "projects/manifest.json";
  const PUBLICATIONS_URL = "publications/publications.json";
  const LEARNING_URL = "learning/learning.json";

  const FALLBACK_PROJECTS = [
    {
      id: "IMAT",
      title: "Sparse Signal Recovery with IMAT, IMATI, and OMP Algorithms",
      category: "signal",
      course: "DSP II",
      keywords: "IMAT; IMATI; OMP; Iterative method; Sparse Signal",
      folder: "projects/IMAT/",
      description:
        "Investigation of sparse signal reconstruction from compressive samples using IMAT, IMATI, and Orthogonal Matching Pursuit."
    }
  ];

  const FALLBACK_PUBLICATIONS = [
    {
      year: "2023",
      badge: "Cited by 56",
      title: "Algorithmic trading using continuous action space deep reinforcement learning",
      authors: "N. Majidi, M. Shamsi, F. Marvasti",
      venue: "Expert Systems with Applications, 121245",
      url: "https://scholar.google.com/citations?user=237AOdkAAAAJ&hl=en"
    }
  ];

  const FALLBACK_LEARNING = [
    {
      topic: "High-Performance Computing (HPC)",
      status: "In Progress",
      period: "Sep 2025 - Present",
      notes: []
    }
  ];

  function escapeHtml(value) {
    return String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function normalizeFolderUrl(folder) {
    const clean = String(folder || "").replace(/\\/g, "/");
    const withSlash = clean.endsWith("/") ? clean : `${clean}/`;
    return encodeURI(withSlash);
  }

  function createProjectCard(project) {
    const article = document.createElement("article");
    article.className = "card project-card";
    article.dataset.category = project.category || "all";

    const folderUrl = normalizeFolderUrl(project.folder || `projects/${project.id}/`);
    const pageHref = `${folderUrl}index.html`;

    const keywordsList = String(project.keywords || "")
      .split(";")
      .map((k) => k.trim())
      .filter(Boolean);

    const tagsHtml = keywordsList
      .slice(0, 4)
      .map((kw) => `<li>${escapeHtml(kw)}</li>`)
      .join("");

    article.innerHTML = `
      <div>
        <div class="card-top">
          <span class="badge">${escapeHtml(project.course || "Project")}</span>
        </div>
        <h3>${escapeHtml(project.title || project.id)}</h3>
        <p class="muted">${escapeHtml(project.description || "")}</p>
        ${tagsHtml ? `<ul class="tags">${tagsHtml}</ul>` : ""}
      </div>
      <a class="card-link" href="${pageHref}">Open Project Page &rarr;</a>
    `;

    return article;
  }

  
  const FEATURED_IDS = new Set(["EEG Noise Cancellation", "Stock Market Predictor", "Adaptive Huffman"]);

function renderProjects(projects, activeFilter) {
    const grid = document.getElementById("projectsGrid");
    if (!grid) return;

    grid.innerHTML = "";
    const filtered = [];

    for (let i = 0; i < projects.length; i++) {
      const p = projects[i];
      if (activeFilter === "all" || p.category === activeFilter) {
        filtered.push(p);
      }
    }

    if (filtered.length === 0) {
      grid.innerHTML = `<p class="muted">No projects in this category yet.</p>`;
      return;
    }

    for (let i = 0; i < filtered.length; i++) {
      grid.appendChild(createProjectCard(filtered[i]));
    }
  }

  function renderPublications(items) {
    const container = document.getElementById("publicationsList");
    if (!container) return;

    container.innerHTML = "";
    for (let i = 0; i < items.length; i++) {
      const pub = items[i];
      const card = document.createElement("article");
      card.className = "card";

      const linkHtml = pub.url
        ? `<a class="card-link" href="${escapeHtml(pub.url)}" target="_blank" rel="noopener noreferrer">View Publication &rarr;</a>`
        : "";

      card.innerHTML = `
        <div class="card-top">
          <h3>${escapeHtml(pub.title)}</h3>
          <span class="badge">${escapeHtml(pub.badge || pub.year || "")}</span>
        </div>
        <p class="org">${escapeHtml(pub.authors || "")}</p>
        <p class="muted">${escapeHtml(pub.venue || "")}</p>
        ${linkHtml}
      `;
      container.appendChild(card);
    }
  }

  function renderLearning(items) {
    const container = document.getElementById("learningList");
    if (!container) return;

    container.innerHTML = "";
    for (let i = 0; i < items.length; i++) {
      const item = items[i];
      const card = document.createElement("article");
      card.className = "card";

      const notes = Array.isArray(item.notes) ? item.notes : [];
      let bodyHtml = "";

      if (notes.length > 0) {
        const lis = [];
        for (let j = 0; j < notes.length; j++) {
          lis.push(`<li>${escapeHtml(notes[j])}</li>`);
        }
        bodyHtml = `<ul class="tags">${lis.join("")}</ul>`;
      } else {
        bodyHtml = `<p class="muted">Notes coming soon &mdash; left empty for now.</p>`;
      }

      card.innerHTML = `
        <div class="card-top">
          <h3>${escapeHtml(item.topic || "Learning")}</h3>
          <span class="meta">${escapeHtml(item.period || "")}</span>
        </div>
        <p class="org">Status: ${escapeHtml(item.status || "In Progress")}</p>
        ${bodyHtml}
      `;
      container.appendChild(card);
    }
  }

  async function fetchJson(url, fallback) {
    try {
      const res = await fetch(url, { cache: "no-store" });
      if (!res.ok) return fallback;
      return await res.json();
    } catch (_err) {
      return fallback;
    }
  }

  function initFilters(projects) {
    const bar = document.getElementById("filterBar");
    if (!bar) return;

    const buttons = bar.querySelectorAll(".filter-btn");
    for (let i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener("click", () => {
        for (let j = 0; j < buttons.length; j++) {
          buttons[j].classList.remove("active");
        }
        buttons[i].classList.add("active");
        const filter = buttons[i].dataset.filter || "all";
        renderProjects(projects, filter);
      });
    }
  }

  function initMobileNav() {
    const toggle = document.getElementById("navToggle");
    const nav = document.getElementById("siteNav");
    if (!toggle || !nav) return;

    toggle.addEventListener("click", () => {
      const isOpen = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(isOpen));
    });

    const links = nav.querySelectorAll("a");
    for (let i = 0; i < links.length; i++) {
      links[i].addEventListener("click", () => {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      });
    }
  }

  async function init() {
    initMobileNav();

    const yearEl = document.getElementById("year");
    if (yearEl) {
      yearEl.textContent = String(new Date().getFullYear());
    }

    const manifestData = await fetchJson(MANIFEST_URL, { projects: FALLBACK_PROJECTS });
    const projects = Array.isArray(manifestData.projects)
      ? manifestData.projects
      : FALLBACK_PROJECTS;

    renderProjects(projects, "all");
    initFilters(projects);

    const pubs = await fetchJson(PUBLICATIONS_URL, FALLBACK_PUBLICATIONS);
    renderPublications(Array.isArray(pubs) ? pubs : FALLBACK_PUBLICATIONS);

    const learning = await fetchJson(LEARNING_URL, FALLBACK_LEARNING);
    renderLearning(Array.isArray(learning) ? learning : FALLBACK_LEARNING);
  }

  document.addEventListener("DOMContentLoaded", init);
})();