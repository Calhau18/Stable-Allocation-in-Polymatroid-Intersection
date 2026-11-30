"""Export the deck to PDF: one page per slide (its final frame), skipping
the blank fade-out frames at the end of each scene.

    bin/python make_pdf.py              # -> deck.pdf (clean, for presenting)
    bin/python make_pdf.py --labels     # -> deck_review.pdf, each page stamped
                                        #    "S15_Stability · 3/6" (scene · step)
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
labels = "--labels" in sys.argv
args = [a for a in sys.argv[1:] if a != "--labels"]
out = Path(args[0]) if args else ROOT / ("deck_review.pdf" if labels else "deck.pdf")


def font(size):
    path = subprocess.run(["fc-match", "-f", "%{file}", "Sans:bold"],
                          capture_output=True, text=True).stdout.strip()
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default(size)


def stamp(img, text):
    d = ImageDraw.Draw(img)
    f = font(max(18, img.height // 36))
    l, t, r, b = d.textbbox((0, 0), text, font=f)
    pad = f.size // 2
    x1, y1 = img.width - pad, img.height - pad
    x0, y0 = x1 - (r - l) - 2 * pad, y1 - (b - t) - 2 * pad
    d.rounded_rectangle((x0, y0, x1, y1), radius=pad, fill=(107, 70, 193))
    d.text((x0 + pad - l, y0 + pad - t), text, font=f, fill=(255, 255, 255))

scenes = (ROOT / "scenes.txt").read_text().split()
bg = np.array([0xFB, 0xFA, 0xF7])

pages = []
with tempfile.TemporaryDirectory() as tmp:
    for scene in scenes:
        cfg = json.loads((ROOT / "slides" / f"{scene}.json").read_text())
        kept = []
        for i, slide in enumerate(cfg["slides"]):
            png = Path(tmp) / f"{scene}_{i:03d}.png"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-sseof", "-0.05",
                            "-i", slide["file"], "-frames:v", "1", "-update", "1", str(png)],
                           check=True)
            img = Image.open(png).convert("RGB")
            # skip frames that are (almost) only background, i.e. after a fade-out
            diff = np.abs(np.asarray(img, dtype=int) - bg).max(axis=2)
            if (diff > 40).mean() < 0.001:
                continue
            kept.append(img)
        for i, img in enumerate(kept):
            if labels:
                stamp(img, f"{scene} · {i + 1}/{len(kept)}")
            pages.append(img)

pages[0].save(out, save_all=True, append_images=pages[1:], resolution=150)
print(f"wrote {out} ({len(pages)} pages)")
