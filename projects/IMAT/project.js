(function () {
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
