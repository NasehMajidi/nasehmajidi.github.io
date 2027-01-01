import json
import shutil
from pathlib import Path

REPO_DIR = Path("/Users/nmajidi/Github/Website/nasehmajidi.github.io")
PROJECTS_DIR = REPO_DIR / "projects"
TEMPLATE_DIR = PROJECTS_DIR / "project-template"

# Choose the exact 3 project IDs to show on the homepage
FEATURED_PROJECT_IDS = [
    "EEG Noise Cancellation",
    "Stock Market Predictor",
    "Adaptive Huffman",
]

# Stage mapping for projects.html: phd | master | bachelor | professional
STAGE_BY_ID = {
    "Adaptive Huffman": "master",
    "Delta Modulation": "master",
    "EEG Noise Cancellation": "master",
    "FM Receiver": "bachelor",
    "IMAT": "master",
    "Numerical Optimization Methods": "master",
    "Spectrum Estimation": "master",
    "Stock Market Predictor": "professional",
    "Vector Qunatization": "master",
}

# 1. Update projects/manifest.json to include `stage` and `featured`
manifest_path = PROJECTS_DIR / "manifest.json"
manifest_data = json.loads(manifest_path.read_text(encoding="utf-8"))
for p in manifest_data.get("projects", []):
    pid = p.get("id", "")
    p["stage"] = STAGE_BY_ID.get(pid, "master")
    p["featured"] = pid in FEATURED_PROJECT_IDS
manifest_path.write_text(json.dumps(manifest_data, indent=2) + "\n", encoding="utf-8")

# 2. Update projects/project-template/index.html (remove "Automatically loaded..." captions)
template_html = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Project | Naseh Majidi</title>
  <link rel="stylesheet" href="../../style.css">
</head>
<body>
  <header class="site-header" id="top">
    <div class="container nav-inner">
      <a href="../../index.html#about" class="brand">
        <span class="brand-name">NASEH MAJIDI</span>
        <span class="brand-sub">PhD Researcher &bull; University of Melbourne</span>
      </a>

      <button class="nav-toggle" id="navToggle" aria-label="Toggle navigation" aria-expanded="false" aria-controls="siteNav">
        <span></span>
      </button>

      <nav class="site-nav" id="siteNav" aria-label="Primary">
        <a href="../../index.html#about">About</a>
        <a href="../../index.html#experience">Experience</a>
        <a href="../../index.html#education">Education</a>
        <a href="../../index.html#publications">Publications</a>
        <a href="../../projects.html" class="active">Projects</a>
        <a href="../../index.html#skills">Skills</a>
        <a href="../../index.html#contact">Contact</a>
        <a href="../../assets/cv.pdf" class="nav-cv" download>
          <svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6Zm0 2 4 4h-4V4ZM8 13h8M8 17h5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
          CV
        </a>
      </nav>
    </div>
  </header>

  <main class="section">
    <div class="container">
      <div class="breadcrumb">
        <a href="../../index.html">Home</a>
        <span>/</span>
        <a href="../../projects.html">Projects</a>
        <span>/</span>
        <span id="crumbTitle">Project</span>
      </div>

      <div class="card" style="margin-bottom: 1.5rem;">
        <div class="card-top">
          <h1 id="projectTitle" style="font-size: 1.8rem; color: var(--navy);">Project</h1>
          <span class="badge" id="projectCourse">Course</span>
        </div>
        <ul class="tags" id="projectKeywords"></ul>
        <p id="projectAbstract" style="margin-top: 0.5rem; color: var(--muted);">Loading abstract...</p>
      </div>

      <div class="card" style="margin-bottom: 1.5rem;">
        <h2>Figures</h2>
        <div class="figures-grid" id="figuresGrid"></div>
      </div>

      <div class="card">
        <h2>Codes &amp; Scripts</h2>
        <ul class="code-list" id="codesList"></ul>
      </div>
    </div>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <span>&copy; <span id="year">2027</span> Naseh Majidi</span>
      <a href="#top">Back to top</a>
    </div>
  </footer>

  <script src="project.js"></script>
</body>
</html>
'''

# 3. Update project.js (clean code rendering, no helper captions)
project_js = '''(function () {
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
          ? escapeHtml(text.trim()).replace(/\\n/g, "<br>")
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
'''

TEMPLATE_DIR.mkdir(parents=True, exist_ok=True)
(TEMPLATE_DIR / "index.html").write_text(template_html, encoding="utf-8")
(TEMPLATE_DIR / "project.js").write_text(project_js, encoding="utf-8")

for p in manifest_data.get("projects", []):
    proj_dir = PROJECTS_DIR / p["id"]
    if proj_dir.exists():
        shutil.copy2(TEMPLATE_DIR / "index.html", proj_dir / "index.html")
        shutil.copy2(TEMPLATE_DIR / "project.js", proj_dir / "project.js")

# 4. Create dedicated projects.html (separated by PhD, Master, Bachelor, Professional)
projects_page_html = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Projects | Naseh Majidi</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <header class="site-header" id="top">
    <div class="container nav-inner">
      <a href="index.html#about" class="brand">
        <span class="brand-name">NASEH MAJIDI</span>
        <span class="brand-sub">PhD Researcher &bull; University of Melbourne</span>
      </a>

      <button class="nav-toggle" id="navToggle" aria-label="Toggle navigation" aria-expanded="false" aria-controls="siteNav">
        <span></span>
      </button>

      <nav class="site-nav" id="siteNav" aria-label="Primary">
        <a href="index.html#about">About</a>
        <a href="index.html#experience">Experience</a>
        <a href="index.html#education">Education</a>
        <a href="index.html#publications">Publications</a>
        <a href="projects.html" class="active">Projects</a>
        <a href="index.html#skills">Skills</a>
        <a href="index.html#contact">Contact</a>
        <a href="assets/cv.pdf" class="nav-cv" download>
          <svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6Zm0 2 4 4h-4V4ZM8 13h8M8 17h5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
          CV
        </a>
      </nav>
    </div>
  </header>

  <main class="section">
    <div class="container">
      <div class="breadcrumb">
        <a href="index.html">Home</a>
        <span>/</span>
        <span>Projects</span>
      </div>

      <h1 class="section-title">Project Archive</h1>

      <div class="filter-bar" id="stageFilterBar" role="group" aria-label="Filter by stage">
        <button class="filter-btn active" data-stage="all">All</button>
        <button class="filter-btn" data-stage="phd">PhD</button>
        <button class="filter-btn" data-stage="master">Master</button>
        <button class="filter-btn" data-stage="bachelor">Bachelor</button>
        <button class="filter-btn" data-stage="professional">Professional</button>
      </div>

      <div id="stageSections" class="stack" style="gap: 2.2rem;"></div>
    </div>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <span>&copy; <span id="year">2027</span> Naseh Majidi</span>
      <a href="#top">Back to top</a>
    </div>
  </footer>

  <script src="projects_page.js"></script>
</body>
</html>
'''
(REPO_DIR / "projects.html").write_text(projects_page_html, encoding="utf-8")

# 5. Create projects_page.js
projects_page_js = '''(function () {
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
'''
(REPO_DIR / "projects_page.js").write_text(projects_page_js, encoding="utf-8")

# 6. Patch index.html:
#    - Better CV icon
#    - Remove Source Code link
#    - Remove "Each project has its own folder..." sentence
#    - Link Projects section to projects.html
#    - Remove GitHub Repo from footer
index_path = REPO_DIR / "index.html"
html = index_path.read_text(encoding="utf-8")

old_cv_svg = '<path d="M12 3v12m0 0-4-4m4 4 4-4M5 19h14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
new_cv_svg = '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6Zm0 2 4 4h-4V4ZM8 13h8M8 17h5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
html = html.replace(old_cv_svg, new_cv_svg)

# Remove Source Code link block
import re
html = re.sub(
    r'\\s*<a href="https://github\\.com/NasehMajidi/nasehmajidi\\.github\\.io"[^>]*>.*?</a>',
    "",
    html,
    flags=re.S,
)

# Remove "Each project has its own folder..." sentence
html = re.sub(
    r'\\s*<p class="muted">Each project has its own folder.*?</p>',
    "",
    html,
    flags=re.S,
)

# Add "All Projects by Stage" link next to Projects section
html = html.replace(
    '</h2>\n        </div>',
    '</h2>\n          <a href="projects.html" class="btn btn-secondary">All Projects (PhD / M.S. / B.S.) &rarr;</a>\n        </div>',
)

# Remove GitHub Repo from footer
html = html.replace(
    '<a href="https://github.com/NasehMajidi/nasehmajidi.github.io" target="_blank" rel="noopener noreferrer">GitHub Repo</a>\n      ',
    "",
)

index_path.write_text(html, encoding="utf-8")

# 7. Patch script.js so homepage renders ONLY the 3 featured projects + code badge on cards
script_path = REPO_DIR / "script.js"
if script_path.exists():
    js = script_path.read_text(encoding="utf-8")
    featured_block = f'''
  const FEATURED_IDS = new Set({json.dumps(FEATURED_PROJECT_IDS)});
'''
    if "FEATURED_IDS" not in js:
        js = js.replace("function renderProjects", featured_block + "\nfunction renderProjects")
        js = js.replace(
            "const list = activeFilter === 'all' ? projects : projects.filter",
            "const baseList = projects.filter(p => p.featured === true || FEATURED_IDS.has(p.id));\n    const list = activeFilter === 'all' ? baseList : baseList.filter",
        )
        js = js.replace(
            '<span class="badge">${escapeHtml(p.course || "Project")}</span>',
            '<span class="badge">${escapeHtml(p.course || "Project")}</span>${p.codeUrl ? `<a href="${escapeHtml(p.codeUrl)}" target="_blank" rel="noopener noreferrer" class="badge code-badge">Code &nearr;</a>` : ""}',
        )
        script_path.write_text(js, encoding="utf-8")

print("Site updated: projects.html created, 3 featured projects configured, repo clutter removed.")