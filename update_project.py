import json
import shutil
from pathlib import Path

REPO_DIR = Path("/Users/nmajidi/Github/Website/nasehmajidi.github.io")
PROJECTS_DIR = REPO_DIR / "projects"
TEMPLATE_DIR = PROJECTS_DIR / "project-template"

PROJECTS = [
    {
        "id": "Adaptive Huffman",
        "title": "Adaptive Huffman Coding",
        "category": "compression",
        "course": "Data Compression",
        "keywords": "Information Theory; Huffman Coding; Lossless Compression",
        "language": "Python",
        "codeUrl": "https://github.com/NasehMajidi/Adaptive-Huffman/tree/42fe267a176b02ad93444ef5df0f8b894e98c803",
        "folder": "projects/Adaptive Huffman/",
        "description": "One-pass adaptive Huffman coding for dynamic symbol distributions without prior source probabilities.",
        "abstract": (
            "Huffman coding necessitates an understanding of the original sequence's probabilities. "
            "If this information isn't accessible, Huffman coding becomes a two-pass method, with the first pass "
            "collecting statistics and the second one encoding the source. Adaptive Huffman coding (also known as "
            "Dynamic Huffman coding) is a Huffman-based adaptive coding technique. It allows for one-pass encoding "
            "and adaptability to changing conditions in data as the symbols are being conveyed, with no prior knowledge "
            "of the source distribution. The advantage of a one-pass technique is that the source can be encoded in "
            "real-time, though it becomes more susceptible to transmission faults, as even a single loss might corrupt "
            "the entire code."
        ),
        "figures": ["1.PNG", "2.PNG", "3.PNG", "4.PNG", "5.PNG"],
        "codes": [],
    },
    {
        "id": "Delta Modulation",
        "title": "Improving the Performance of Delta and Sigma-Delta Modulation Based on Iterative Algorithms",
        "category": "signal",
        "course": "DSP II",
        "keywords": "Iterative algorithms; Delta modulation; Sigma-delta modulation; Analog to digital converter",
        "language": "Mathcad",
        "codeUrl": "",
        "folder": "projects/Delta Modulation/",
        "description": "Explores delta and sigma-delta modulation with iterative algorithms and Chebyshev acceleration.",
        "abstract": (
            "In code division multiple access (CDMA) communication systems, interference is a significant challenge "
            "that must be addressed. Many algorithms have been developed to mitigate this interference, such as iterative "
            "techniques and parallel interference cancellation (PIC). Iterative methods have been shown to achieve better "
            "results than PIC. To accelerate convergence, Chebyshev acceleration (CA) can be combined with an iterative method.\n\n"
            "To prepare a signal for transmission in CDMA, it is multiplied by a signal code. Gold code and optical orthogonal "
            "code (OOC) are standard codes for wireless and optical applications, respectively. In our simulations, we also use "
            "random code to demonstrate that standard codes result in superior performance (lower bit error rate)."
        ),
        "figures": ["1.PNG", "2.PNG", "3.PNG", "4.PNG", "5.PNG", "6.PNG", "7.PNG"],
        "codes": [],
    },
    {
        "id": "EEG Noise Cancellation",
        "title": "EEG Noise Cancellation",
        "category": "signal",
        "course": "Adaptive Filters",
        "keywords": "Signal Processing; Denoising; Adaptive Filters; LMS Algorithms",
        "language": "MATLAB",
        "codeUrl": "https://github.com/NasehMajidi/EEG-Noise-Cancellation",
        "folder": "projects/EEG Noise Cancellation/",
        "description": "Removes electrical, ECG, and EOG noise from EEG recordings using adaptive filtering and simulations.",
        "abstract": (
            "Noise cancellation is one of the most critical challenges in communication systems, as signals are corrupted "
            "by noise during recording or transmission. For example, when recording an EEG signal, electrical currents, ECG, "
            "and EOG can all introduce noise into the signal. There are a variety of techniques for removing noise from EEG "
            "signals, each with its own advantages and disadvantages. This project first describes linear phase filters, ICA "
            "and PCA techniques, the CCA approach, and ARMAX. Next, it explores in detail a method based on adaptive filters, "
            "supported by simulations. This method uses the noise source and a filter to generate a signal that is highly "
            "similar to the noise in the main signal, and the noise is then removed."
        ),
        "figures": [f"{i}.PNG" for i in range(1, 11)],
        "codes": [],
    },
    {
        "id": "FM Receiver",
        "title": "Designing an FM Receiver (FM Radio) Using RTL-SDR",
        "category": "comms",
        "course": "Principles of Communication Systems",
        "keywords": "FM Receiver; SDR; Low-Pass Filter; Communication",
        "language": "MATLAB",
        "codeUrl": "https://github.com/NasehMajidi/FM-Receiver/tree/main",
        "folder": "projects/FM Receiver/",
        "description": "Design and implementation of an FM receiver using RTL-SDR and low-pass/band-pass filters in MATLAB.",
        "abstract": (
            "First, accurate data is received from the RTL-SDR. Next, we developed an FM demodulator using MATLAB code. "
            "Additionally, we created low-pass and band-pass filters in MATLAB using Fdatool, as these are also required "
            "for this application. It is important to note that the design of precise filters is crucial to this application's success."
        ),
        "figures": ["1.PNG"],
        "codes": [],
    },
    {
        "id": "IMAT",
        "title": "Sparse Signal Recovery with IMAT, IMATI, and OMP Algorithms",
        "category": "signal",
        "course": "DSP II",
        "keywords": "IMAT; IMATI; OMP; Iterative method; Sparse Signal",
        "language": "Mathcad",
        "codeUrl": "",
        "folder": "projects/IMAT/",
        "description": "Investigation of sparse signal reconstruction from incomplete or noisy data using IMAT, IMATI, and OMP.",
        "abstract": (
            "In this project, I have explored various techniques for reconstructing sparse signals from incomplete or noisy data. "
            "A traditional approach, which has been used for decades, is to use an anti-aliased low-pass filter at the Nyquist rate. "
            "However, this approach is not effective for high-quality speech, image, and video signals. I have demonstrated that the "
            "Iterative Method with an Adaptive Thresholding (IMAT) can accurately reconstruct a 2D signal with salt and pepper noise. "
            "The IMATI algorithm allows me to interpolate the signal using the moving average filter (used in this project), sample and "
            "hold, and linear interpolation before each iteration to obtain a better result. Orthogonal matching pursuit (OMP) is another "
            "algorithm for sparse signal recovery, but it is more complex than IMAT and other iterative methods."
        ),
        "figures": ["1.PNG", "2.PNG", "3.PNG", "4.PNG", "5.PNG"],
        "codes": [],
    },
    {
        "id": "Numerical Optimization Methods",
        "title": "Numerical Optimization Methods",
        "category": "ml-opt",
        "course": "Numerical Optimization Methods",
        "keywords": "Steepest Descent; Newton Method; BFGS; Quasi-Newton",
        "language": "MATLAB",
        "codeUrl": "https://github.com/NasehMajidi/Numerical-Optimization-Methods",
        "folder": "projects/Numerical Optimization Methods/",
        "description": "Evaluation of steepest descent, Newton's method with line search, and BFGS for boundary optimization.",
        "abstract": (
            "In this project, we are faced with a boundary optimization problem that must be solved using MATLAB. "
            "We have evaluated the performance of several approaches, including steepest descent with line search, "
            "Newton's method with line search, and BFGS, which is one of the most advanced algorithms for solving "
            "optimization problems."
        ),
        "figures": [],
        "codes": [],
    },
    {
        "id": "Spectrum Estimation",
        "title": "Spectrum Estimation",
        "category": "signal",
        "course": "Spectrum Estimation",
        "keywords": "FFT; Spectrum Estimation; Signal Processing; ARMA",
        "language": "MATLAB",
        "codeUrl": "https://github.com/NasehMajidi/Spectrum-Estimation",
        "folder": "projects/Spectrum Estimation/",
        "description": "Spectrum estimation from a subset of signal samples using the ARMA approach in MATLAB, compared against the FFT.",
        "abstract": (
            "One challenge in spectrum estimation is that we may not have access to all of the signal samples. "
            "In this project, we first generated a random signal and then used only a subset of its samples to "
            "estimate its spectrum using the ARMA approach in MATLAB. Finally, we compared the estimated spectrum "
            "to the true spectrum, which was obtained by squaring the absolute value of the signal's FFT."
        ),
        "figures": [f"{i}.PNG" for i in range(1, 11)],
        "codes": [],
    },
    {
        "id": "Stock Market Predictor",
        "title": "Stock Market Predictor Using Conv-GRU",
        "category": "ml-opt",
        "course": "Deep Learning",
        "keywords": "Algorithmic Trading; Stock Data; Cryptocurrency; LSTM; GRU; CNN; Deep Learning",
        "language": "Python",
        "codeUrl": "https://github.com/NasehMajidi/Conv_GRU",
        "folder": "projects/Stock Market Predictor/",
        "description": "Combination of CNN and GRU architectures implemented in Python to predict stock market prices.",
        "abstract": (
            "In this project, a combination of CNN and GRU was implemented in order to predict stock market prices."
        ),
        "figures": [],
        "codes": [],
    },
    {
        "id": "Vector Qunatization",
        "title": "Vector Quantization",
        "category": "compression",
        "course": "Data Compression",
        "keywords": "Vector Quantization; Scalar Quantization; Lossy Compression; Linde-Buzo-Gray",
        "language": "MATLAB / Python",
        "codeUrl": "https://github.com/NasehMajidi/VectorQuantization",
        "folder": "projects/Vector Qunatization/",
        "description": "Lossy compression comparison using vector quantization implemented via K-means clustering.",
        "abstract": (
            "Vector quantization stands as an algorithmic approach in contrast to scalar quantization. "
            "In scalar quantization, the input is a single numerical value, and each quantizer codeword represents "
            "a solitary sample of the source output. Within the lossy compression framework, encoding a sequence of "
            "samples enhances the efficiency of the encoding process. This concept is also employed in quantization "
            "(as a lossy compression technique). Consequently, in vector quantization, a sequence of samples is quantized "
            "using a codeword of length L, rather than using individual samples. In this project, we have employed "
            "K-means clustering to implement vector quantization."
        ),
        "figures": ["1.PNG", "2.PNG", "3.PNG", "4.PNG", "5.PNG"],
        "codes": [],
    },
]

# 1. Update projects/project-template/project.js so GitHub codeUrl is always rendered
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
'''

TEMPLATE_DIR.mkdir(parents=True, exist_ok=True)
(TEMPLATE_DIR / "project.js").write_text(project_js, encoding="utf-8")

# 2. Write manifest.json and populate all 9 project folders
manifest_entries = []
template_html = TEMPLATE_DIR / "index.html"

for p in PROJECTS:
    proj_dir = PROJECTS_DIR / p["id"]
    (proj_dir / "figures").mkdir(parents=True, exist_ok=True)
    (proj_dir / "codes").mkdir(parents=True, exist_ok=True)

    (proj_dir / "abstract.txt").write_text(p["abstract"] + "\n", encoding="utf-8")
    (proj_dir / "files.json").write_text(
        json.dumps({"figures": p["figures"], "codes": p["codes"]}, indent=2) + "\n",
        encoding="utf-8",
    )
    (proj_dir / "project.js").write_text(project_js, encoding="utf-8")
    if template_html.exists():
        shutil.copy2(template_html, proj_dir / "index.html")

    manifest_entries.append({
        "id": p["id"],
        "title": p["title"],
        "category": p["category"],
        "course": p["course"],
        "keywords": p["keywords"],
        "language": p["language"],
        "codeUrl": p["codeUrl"],
        "folder": p["folder"],
        "description": p["description"],
    })

(PROJECTS_DIR / "manifest.json").write_text(
    json.dumps({"projects": manifest_entries}, indent=2) + "\n",
    encoding="utf-8",
)

print(f"Updated {len(manifest_entries)} projects and manifest.json.")


