# Iwata & Yokoi — Stable Allocation in Polymatroid Intersection (manim-slides deck)

- `common.py` — palette (light theme), header helper, and the `Market` running example
  (workers a,b,c / firms X,Y,Z, capacity "tanks", amounts as edge thickness).
- `slides.py` — one Scene per slide group; `self.next_slide()` marks a key press.
  Animations are disabled (`Static` in `common.py`): every step is a still frame, so the
  live deck matches the PDF exactly. Remove `Static` from the base classes to get animations back.
- `scenes.txt` — presentation order.

## Render & present
    ./render.sh          # all scenes, 720p (parallel; logs in logs/); --quality=h for 1080p
    ./render.sh -ql      # fast low-quality preview
    ./render.sh -ql S19_Run   # just one scene
    ./present.sh         # → next, ← previous, space pause, r replay, f fullscreen, q quit
    bin/manim-slides convert $(cat scenes.txt) deck.html   # standalone HTML

Note: manim was pinned to 0.20.1 because manim-slides 5.7.0 is not compatible with manim 0.22.

## Timing (~35 min)
| Section | Scenes | ≈ min |
|---|---|---|
| Big picture | S00–S02 | 3 |
| Matroids & polymatroids | S03–S11 | 9 |
| Saturation, dependence, stability | S12–S15 | 8 |
| Stable matching & classics as special cases | S16–S17 | 5 |
| Algorithm | S18–S21 | 10 |

## PDF version
    bin/python make_pdf.py            # -> deck.pdf, one page per slide (final frame), fade-outs skipped
    bin/python make_pdf.py --labels   # -> deck_review.pdf, pages stamped "scene · step" for feedback
Re-run after re-rendering. Animations become static pages.

## Setup on a new machine
    python -m venv .            # the venv lives in this folder (ignored by git)
    bin/pip install -r requirements.txt
Also needs LaTeX (latex, dvisvgm) and ffmpeg on the system.
