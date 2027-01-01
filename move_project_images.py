import json
import shutil
from pathlib import Path

SRC_ROOT = Path("/Users/nmajidi/Downloads/nasehmajidi.github.io-master/projects images")
DEST_ROOT = Path("/Users/nmajidi/Github/Website/nasehmajidi.github.io/projects")

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
MOVE_FILES = False  # Set True only after verifying the copied results

# Map exact source subfolder names -> target project folder names (handles typos like "Qunatization")
FOLDER_MAP = {
    "Adaptive Huffman": "Adaptive Huffman",
    "Delta Modulation": "Delta Modulation",
    "EEG Noise Cancellation": "EEG Noise Cancellation",
    "FM Receiver": "FM Receiver",
    "IMAT": "IMAT",
    "Spectrum Estimation": "Spectrum Estimation",
    "Vector Qunatization": "Vector Qunatization",
}

def main():
    if not SRC_ROOT.exists():
        raise FileNotFoundError(f"Source folder not found: {SRC_ROOT}")

    for src_dir in sorted(SRC_ROOT.iterdir()):
        if not src_dir.is_dir():
            continue

        target_name = FOLDER_MAP.get(src_dir.name, src_dir.name)
        dest_project_dir = DEST_ROOT / target_name
        dest_figures_dir = dest_project_dir / "figures"

        if not dest_project_dir.exists():
            print(f"[SKIP] No destination project folder for '{src_dir.name}' -> {dest_project_dir}")
            continue

        dest_figures_dir.mkdir(parents=True, exist_ok=True)

        images = sorted(
            f for f in src_dir.rglob("*")
            if f.is_file() and f.suffix.lower() in IMAGE_EXTS
        )

        copied_names = []
        for img in images:
            dest_file = dest_figures_dir / img.name
            if MOVE_FILES:
                shutil.move(str(img), str(dest_file))
            else:
                shutil.copy2(str(img), str(dest_file))
            copied_names.append(img.name)

        # Update files.json if present (preserve existing "codes" list)
        files_json_path = dest_project_dir / "files.json"
        existing = {"figures": [], "codes": []}
        if files_json_path.exists():
            try:
                existing = json.loads(files_json_path.read_text(encoding="utf-8"))
            except Exception:
                pass

        existing_figs = existing.get("figures", [])
        merged_figs = list(dict.fromkeys(existing_figs + copied_names))
        existing["figures"] = merged_figs
        existing.setdefault("codes", [])

        files_json_path.write_text(json.dumps(existing, indent=2) + "\n", encoding="utf-8")
        print(f"[OK] {src_dir.name} -> {len(copied_names)} image(s) in {dest_figures_dir}")

if __name__ == "__main__":
    main()