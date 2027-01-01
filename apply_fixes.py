import json
import re
import shutil
from pathlib import Path

REPO = Path("/Users/nmajidi/Github/Website/nasehmajidi.github.io")
PROJECTS_DIR = REPO / "projects"

# 1) Pick the exact 3 project IDs to show on index.html
FEATURED_IDS = [
    "EEG Noise Cancellation",
    "Stock Market Predictor",
    "Adaptive Huffman",
]

# 2) Stage mapping for projects.html headings: professional | phd | master | bachelor
STAGE_BY_ID = {
    "Stock Market Predictor": "professional",
    "Adaptive Huffman": "master",
    "Delta Modulation": "master",
    "EEG Noise Cancellation": "master",
    "IMAT": "master",
    "Numerical Optimization Methods": "master",
    "Spectrum Estimation": "master",
    "Vector Qunatization": "master",
    "FM Receiver": "bachelor",
}


def patch_index_html():
    p = REPO / "index.html"
    html = p.read_text(encoding="utf-8")

    # Remove "Source Code" link in hero
    html = re.sub(r'<a[^>]*>\s*(?:<[^>]+>\s*)*Source Code\s*</a>', "", html, flags=re.I | re.S)

    # Remove "Each project has its own folder..." sentence
    html = re.sub(r'<p[^>]*>.*?Each project has its own folder.*?</p>', "", html, flags=re.I | re.S)

    # Remove "GitHub Repo" link in footer
    html = re.sub(r'<a[^>]*>\s*GitHub Repo\s*</a>', "", html, flags=re.I | re.S)

    # Fix Education logos to match exact filenames in assets/
    html = html.replace('assets/unimelb-logo.png', 'assets/Unimelb_logo.png')
    html = html.replace('assets/sharif-logo.png', 'assets/SUT_logo.png')
    html = html.replace('assets/iut-logo.png', 'assets/IUT_logo.png')

    # Ensure Projects section links to projects.html
    if 'href="projects.html"' not in html:
        html = re.sub(
            r'(<section[^>]*id="projects"[^>]*>.*?</h2>)',
            r'\1\n          <a href="projects.html" class="btn btn-secondary">All Projects &rarr;</a>',
            html,
            count=1,
            flags=re.S,
        )

    p.write_text(html, encoding="utf-8")


def write_script_js():
    js = f'''(function () {{
  "use strict";

  const FEATURED_IDS = {json.dumps(FEATURED_IDS)};

  function escapeHtml(value) {{
    return String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }}

  function renderCard(p) {{
    const keywords = String(p.keywords || "")
      .split(";")
      .map((k) => k.trim())
      .filter(Boolean)
      .slice(0, 4);

    const codeBadge = p.codeUrl
      ? `<a href="${{escapeHtml(p.codeUrl)}}" target="_blank" rel="noopener noreferrer" class="badge code-badge">Code Repo &nearr;</a>`
      : "";

    return `
      <article class="card project-card">
        <div>
          <div class="card-top">
            <span class="badge">${{escapeHtml(p.course || "Project")}}</span>
            ${{codeBadge}}
          </div>
          <h3>${{escapeHtml(p.title)}}</h3>
          <p class="muted">${{escapeHtml(p.description || "")}}</p>
          <ul class="tags">
            ${{keywords.map((k) => `<li>${{escapeHtml(k)}}</li>`).join("")}}
          </ul>
        </div>
        <a href="${{escapeHtml(p.folder)}}index.html" class="card-link">Open Project Page &rarr;</a>
      </article>
    `;
  }}

  async function initHomeProjects() {{
    const grid = document.getElementById("projectsGrid");
    const filterBar = document.getElementById("projectFilters");
    if (!grid) return;

    const res = await fetch("projects/manifest.json", {{ cache: "no-store" }});
    const data = await res.json();
    const allProjects = Array.isArray(data.projects) ? data.projects : [];

    const featured = FEATURED_IDS
      .map((id) => allProjects.find((p) => p.id === id))
      .filter(Boolean);

    let activeCategory = "all";

    function draw() {{
      const items =
        activeCategory === "all"
          ? featured
          : featured.filter((p) => (p.category || "") === activeCategory);
      grid.innerHTML = items.map(renderCard).join("");
    }}

    if (filterBar) {{
      filterBar.addEventListener("click", (e) => {{
        const btn = e.target.closest("[data-filter]");
        if (!btn) return;
        filterBar.querySelectorAll("[data-filter]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        activeCategory = btn.dataset.filter || "all";
        draw();
      }});
    }}

    draw();
  }}

  document.addEventListener("DOMContentLoaded", () => {{
    initHomeProjects();
    const toggle = document.getElementById("navToggle");
    const nav = document.getElementById("siteNav");
    if (toggle && nav) {{
      toggle.addEventListener("click", () => {{
        const open = nav.classList.toggle("open");
        toggle.setAttribute("aria-expanded", String(open));
      }});
    }}
    const yearEl = document.getElementById("year");
    if (yearEl) yearEl.textContent = String(new Date().getFullYear());
  }});
}})();
'''
    (REPO / "script.js").write_text(js, encoding="utf-8")


def write_projects_page():
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>All Projects | Naseh Majidi</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <header class="site-header" id="top">
    <div class="container nav-inner">
      <a href="index.html#about" class="brand">
        <img src="assets/Unimelb_logo.png" alt="The University of Melbourne" class="brand-logo" width="28" height="28">
        <div>
          <span class="brand-name">NASEH MAJIDI</span>
          <span class="brand-sub">PhD Researcher &bull; University of Melbourne</span>
        </div>
      </a>
      <nav class="site-nav" id="siteNav" aria-label="Primary">
        <a href="index.html#about">About</a>
        <a href="index.html#experience">Experience</a>
        <a href="index.html#education">Education</a>
        <a href="index.html#publications">Publications</a>
        <a href="projects.html" class="active">Projects</a>
        <a href="index.html#contact">Contact</a>
        <a href="assets/cv.pdf" class="nav-cv" download>CV</a>
      </nav>
    </div>
  </header>

  <main class="section">
    <div class="container">
      <h1 class="section-title">All Projects</h1>
      <div id="projectsByStage" class="stack" style="gap: 2.5rem;"></div>
    </div>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <span>&copy; <span id="year">2027</span> Naseh Majidi</span>
      <a href="index.html">Back to Home</a>
    </div>
  </footer>
  <script src="projects_page.js"></script>
</body>
</html>
'''
    (REPO / "projects.html").write_text(html, encoding="utf-8")

    js = '''(function () {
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
'''
    (REPO / "projects_page.js").write_text(js, encoding="utf-8")


def write_project_template_and_sync():
    tpl_dir = PROJECTS_DIR / "project-template"
    tpl_dir.mkdir(parents=True, exist_ok=True)

    proj_js = '''(function () {
  "use strict";

  const segments = window.location.pathname.split("/").filter(Boolean);
  const folderName = decodeURIComponent(
    segments[segments.length - 1] === "index.html"
      ? segments[segments.length - 2]
      : segments[segments.length - 1]
  );

  function openLightbox(src, alt) {
    let overlay = document.getElementById("imgLightbox");
    if (!overlay) {
      overlay = document.createElement("div");
      overlay.id = "imgLightbox";
      overlay.className = "lightbox";
      overlay.innerHTML = `<button class="lightbox-close" aria-label="Close">&times;</button><img alt="">`;
      overlay.addEventListener("click", (e) => {
        if (e.target === overlay || e.target.classList.contains("lightbox-close")) {
          overlay.classList.remove("open");
        }
      });
      document.body.appendChild(overlay);
    }
    const img = overlay.querySelector("img");
    img.src = src;
    img.alt = alt || "";
    overlay.classList.add("open");
  }

  document.addEventListener("DOMContentLoaded", async () => {
    const absRes = await fetch("abstract.txt", { cache: "no-store" }).catch(() => null);
    const absEl = document.getElementById("projectAbstract");
    if (absRes && absRes.ok && absEl) {
      absEl.textContent = (await absRes.text()).trim() || "No abstract added yet.";
    }

    const manRes = await fetch("../../projects/manifest.json", { cache: "no-store" }).catch(() => null);
    let meta = { title: folderName, course: "Project", codeUrl: "" };
    if (manRes && manRes.ok) {
      const man = await manRes.json();
      const found = (man.projects || []).find(
        (p) => String(p.id).toLowerCase() === folderName.toLowerCase()
      );
      if (found) meta = found;
    }

    document.title = `${meta.title} | Naseh Majidi`;
    const titleEl = document.getElementById("projectTitle");
    const crumbEl = document.getElementById("crumbTitle");
    const courseEl = document.getElementById("projectCourse");
    if (titleEl) titleEl.textContent = meta.title;
    if (crumbEl) crumbEl.textContent = meta.title;
    if (courseEl) courseEl.textContent = meta.course || "Project";

    const filesRes = await fetch("files.json", { cache: "no-store" }).catch(() => null);
    const grid = document.getElementById("figuresGrid");
    if (filesRes && filesRes.ok && grid) {
      const files = await filesRes.json();
      const figs = Array.isArray(files.figures) ? files.figures : [];
      grid.innerHTML = "";
      figs.forEach((name) => {
        const src = `figures/${encodeURIComponent(name)}`;
        const img = document.createElement("img");
        img.src = src;
        img.alt = meta.title;
        img.className = "figure-large";
        img.loading = "lazy";
        img.addEventListener("click", () => openLightbox(src, meta.title));
        grid.appendChild(img);
      });
    }

    const codesList = document.getElementById("codesList");
    if (codesList) {
      codesList.innerHTML = "";
      if (meta.codeUrl) {
        const li = document.createElement("li");
        li.className = "code-item";
        li.innerHTML = `<strong>Code Repository</strong><a href="${meta.codeUrl}" class="btn btn-primary" target="_blank" rel="noopener noreferrer">Open Repo &rarr;</a>`;
        codesList.appendChild(li);
      }
    }
  });
})();
'''
    (tpl_dir / "project.js").write_text(proj_js, encoding="utf-8")

    # Sync manifest stages & project.js copies
    man_path = PROJECTS_DIR / "manifest.json"
    if man_path.exists():
        man = json.loads(man_path.read_text(encoding="utf-8"))
        for p in man.get("projects", []):
            p["stage"] = STAGE_BY_ID.get(p["id"], "master")
            p["featured"] = p["id"] in FEATURED_IDS
            proj_dir = PROJECTS_DIR / p["id"]
            if proj_dir.exists():
                shutil.copy2(tpl_dir / "project.js", proj_dir / "project.js")
        man_path.write_text(json.dumps(man, indent=2) + "\n", encoding="utf-8")


def patch_css():
    css_path = REPO / "style.css"
    css = css_path.read_text(encoding="utf-8")
    addition = '''
/* Larger figures without captions + click zoom */
.figures-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
  gap: 1.25rem;
}
.figure-large {
  width: 100%;
  height: auto;
  border-radius: 12px;
  border: 1px solid var(--border, #dce4ee);
  cursor: zoom-in;
  background: #fff;
}
.code-badge {
  background: var(--navy, #0f2537);
  color: #fff;
  text-decoration: none;
}
.lightbox {
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(10, 18, 28, 0.9);
  z-index: 9999;
  align-items: center;
  justify-content: center;
  padding: 2rem;
}
.lightbox.open { display: flex; }
.lightbox img { max-width: 95vw; max-height: 90vh; border-radius: 8px; }
.lightbox-close {
  position: fixed;
  top: 1rem;
  right: 1.5rem;
  font-size: 2rem;
  color: #fff;
  background: transparent;
  border: 0;
  cursor: pointer;
}
'''
    if "figure-large" not in css:
        css_path.write_text(css + addition, encoding="utf-8")


def main():
    patch_index_html()
    write_script_js()
    write_projects_page()
    write_project_template_and_sync()
    patch_css()
    print("Done applying all fixes.")


if __name__ == "__main__":
    main()