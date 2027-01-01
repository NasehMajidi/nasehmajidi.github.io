(function () {
  "use strict";

  const currentPath = window.location.pathname;
  const segments = currentPath.split("/").filter(Boolean);
  const folderName =
    segments.length >= 2
      ? decodeURIComponent(segments[segments.length - 1] === "index.html" ? segments[segments.length - 2] : segments[segments.length - 1])
      : "Project";

  function escapeHtml(value) {
    return String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  async function loadProjectDetails() {
    try {
      const absRes = await fetch("abstract.txt", { cache: "no-store" });
      const abstractEl = document.getElementById("projectAbstract");
      if (absRes.ok && abstractEl) {
        const text = await absRes.text();
        abstractEl.innerHTML = text.trim()
          ? escapeHtml(text.trim()).replace(/\n/g, "<br>")
          : "No abstract added yet.";
      }
    } catch (err) {
      console.warn("Could not load abstract.txt:", err);
    }

    let projectMeta = {
      title: folderName,
      course: "Research Project",
      stage: "master",
      keywords: "",
      language: "",
      codeUrl: ""
    };

    try {
      const manifestRes = await fetch("../../projects/manifest.json", { cache: "no-store" });
      if (manifestRes.ok) {
        const manifest = await manifestRes.json();
        const projects = Array.isArray(manifest.projects) ? manifest.projects : [];
        const found = projects.find(
          (p) =>
            String(p.id).toLowerCase() === folderName.toLowerCase() ||
            String(p.title).toLowerCase() === folderName.toLowerCase() ||
            (p.folder && p.folder.toLowerCase().includes(folderName.toLowerCase()))
        );
        if (found) projectMeta = found;
      }
    } catch (err) {
      console.warn("Could not load manifest.json:", err);
    }

    document.title = `${projectMeta.title} | Naseh Majidi`;
    const titleEl = document.getElementById("projectTitle");
    const crumbTitleEl = document.getElementById("crumbTitle");
    const courseEl = document.getElementById("projectCourse");
    const keywordsEl = document.getElementById("projectKeywords");

    if (titleEl) titleEl.textContent = projectMeta.title;
    if (crumbTitleEl) crumbTitleEl.textContent = projectMeta.title;
    if (courseEl) {
      const stageLabel = projectMeta.stage ? projectMeta.stage.toUpperCase() : "";
      const parts = [stageLabel, projectMeta.course, projectMeta.language].filter(Boolean);
      courseEl.textContent = parts.join(" • ");
    }

    if (keywordsEl) {
      keywordsEl.innerHTML = "";
      String(projectMeta.keywords || "")
        .split(";")
        .map((k) => k.trim())
        .filter(Boolean)
        .forEach((kw) => {
          const li = document.createElement("li");
          li.textContent = kw;
          keywordsEl.appendChild(li);
        });
    }

    let fileManifest = { figures: [], codes: [] };
    try {
      const filesRes = await fetch("files.json", { cache: "no-store" });
      if (filesRes.ok) fileManifest = await filesRes.json();
    } catch (err) {
      console.warn("Could not load files.json:", err);
    }

    const figuresGrid = document.getElementById("figuresGrid");
    if (figuresGrid) {
      figuresGrid.innerHTML = "";
      const figs = Array.isArray(fileManifest.figures) ? fileManifest.figures : [];
      if (figs.length === 0) {
        figuresGrid.innerHTML = `<p class="muted">No figures listed yet.</p>`;
      } else {
        figs.forEach((figName, idx) => {
          const figureCard = document.createElement("figure");
          figureCard.className = "figure-card";

          const img = document.createElement("img");
          img.src = `figures/${encodeURIComponent(figName)}`;
          img.alt = `Figure ${idx + 1}: ${figName}`;
          img.loading = "lazy";

          const caption = document.createElement("figcaption");
          caption.innerHTML = `<strong>Figure ${idx + 1}:</strong> ${escapeHtml(figName)}`;

          figureCard.appendChild(img);
          figureCard.appendChild(caption);
          figuresGrid.appendChild(figureCard);
        });
      }
    }

    const codesList = document.getElementById("codesList");
    if (codesList) {
      codesList.innerHTML = "";
      let hasItems = false;

      if (projectMeta.codeUrl) {
        hasItems = true;
        const li = document.createElement("li");
        li.className = "code-item";
        li.innerHTML = `
          <div>
            <strong>GitHub Repository</strong>
            <div class="muted" style="font-size: 0.82rem;">Language: ${escapeHtml(projectMeta.language || "N/A")}</div>
          </div>
          <a href="${escapeHtml(projectMeta.codeUrl)}" class="btn btn-primary" target="_blank" rel="noopener noreferrer">View Code &rarr;</a>
        `;
        codesList.appendChild(li);
      }

      const scripts = Array.isArray(fileManifest.codes) ? fileManifest.codes : [];
      scripts.forEach((scriptName) => {
        hasItems = true;
        const li = document.createElement("li");
        li.className = "code-item";
        li.innerHTML = `
          <div>
            <strong>${escapeHtml(scriptName)}</strong>
            <div class="muted" style="font-size: 0.82rem;">Source code asset</div>
          </div>
          <a href="codes/${encodeURIComponent(scriptName)}" class="btn btn-secondary" download>Download Code</a>
        `;
        codesList.appendChild(li);
      });

      if (!hasItems) {
        codesList.innerHTML = `<li class="muted">No code links or scripts listed yet.</li>`;
      }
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
  }

  document.addEventListener("DOMContentLoaded", () => {
    initMobileNav();
    loadProjectDetails();
    const yearEl = document.getElementById("year");
    if (yearEl) yearEl.textContent = String(new Date().getFullYear());
  });
})();
