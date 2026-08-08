"""Extract portrait image from Lucy's CV PDF."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PDF_CANDIDATES = [
    ROOT / "Lucy-Wanjiku-Gachara-CV.pdf",
    Path.home() / "Downloads" / "LUCY WANJIKU GACHARA.pdf",
]
OUT = ROOT / "assets" / "lucy-portrait.png"
OUT.parent.mkdir(parents=True, exist_ok=True)


def main() -> int:
    pdf = next((p for p in PDF_CANDIDATES if p.exists()), None)
    if not pdf:
        print("PDF not found", file=sys.stderr)
        return 1

    try:
        import fitz  # PyMuPDF
    except ImportError:
        import subprocess

        subprocess.check_call([sys.executable, "-m", "pip", "install", "pymupdf", "pillow"])
        import fitz

    doc = fitz.open(pdf)
    images = []
    for page_index in range(len(doc)):
        page = doc[page_index]
        for img_index, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            try:
                pix = fitz.Pixmap(doc, xref)
            except Exception as e:
                print(f"skip xref={xref}: {e}")
                continue
            if pix.n - pix.alpha > 3:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            w, h = pix.width, pix.height
            size = w * h
            images.append((size, w, h, page_index, img_index, pix))

    if not images:
        print("No images found in PDF", file=sys.stderr)
        return 2

    images.sort(key=lambda t: t[0], reverse=True)
    for size, w, h, page_index, img_index, _ in images:
        print(f"found page={page_index} idx={img_index} {w}x{h} pixels={size}")

    # Prefer largest image that is at least somewhat portrait-ish or large enough
    best = images[0]
    for cand in images:
        size, w, h, page_index, img_index, pix = cand
        if w >= 80 and h >= 80:
            best = cand
            break

    size, w, h, page_index, img_index, pix = best
    pix.save(str(OUT))
    print(f"saved {OUT} ({w}x{h}) bytes={OUT.stat().st_size}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
