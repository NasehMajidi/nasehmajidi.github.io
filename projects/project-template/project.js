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
        if (found) {
          projectMeta = found;
        }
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
      courseEl.textContent = projectMeta.language
        ? `${projectMeta.course} • ${projectMeta.language}`
        : projectMeta.course;
    }

    if (keywordsEl) {
      keywordsEl.innerHTML = "";
      const keywordsList = String(projectMeta.keywords || "")
        .split(";")
        .map((k) => k.trim())
        .filter(Boolean);
      for (let i = 0; i < keywordsList.length; i++) {
        const li = document.createElement("li");
        li.textContent = keywordsList[i];
        keywordsEl.appendChild(li);
      }
    }

    let fileManifest = { figures: [], codes: [] };
    try {
      const filesRes = await fetch("files.json", { cache: "no-store" });
      if (filesRes.ok) {
        fileManifest = await filesRes.json();
      }
    } catch (err) {
      console.warn("Could not load files.json:", err);
    }

    const figuresGrid = document.getElementById("figuresGrid");
    if (figuresGrid) {
      figuresGrid.innerHTML = "";
      const figs = Array.isArray(fileManifest.figures) ? fileManifest.figures : [];
      if (figs.length === 0) {
        figuresGrid.innerHTML = `<p class="muted">No figures listed in <code>files.json</code> yet.</p>`;
      } else {
        for (let i = 0; i < figs.length; i++) {
          const figName = figs[i];
          const figureCard = document.createElement("figure");
          figureCard.className = "figure-card";

          const img = document.createElement("img");
          img.src = `figures/${encodeURIComponent(figName)}`;
          img.alt = `Figure ${i + 1}: ${figName}`;
          img.loading = "lazy";

          const caption = document.createElement("figcaption");
          caption.innerHTML = `<strong>Figure ${i + 1}:</strong> ${escapeHtml(figName)}`;

          figureCard.appendChild(img);
          figureCard.appendChild(caption);
          figuresGrid.appendChild(figureCard);
        }
      }
    }

    const codesList = document.getElementById("codesList");
    if (codesList) {
      codesList.innerHTML = "";

      if (projectMeta.codeUrl) {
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
      for (let i = 0; i < scripts.length; i++) {
        const scriptName = scripts[i];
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
      }

      if (!projectMeta.codeUrl && scripts.length === 0) {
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
    if (yearEl) {
      yearEl.textContent = String(new Date().getFullYear());
    }
  });
})();
