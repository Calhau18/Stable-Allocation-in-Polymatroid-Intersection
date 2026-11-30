"""Shared style, helpers and the running-example market for the slides."""

from manim import *
from manim_slides import Slide, ThreeDSlide

# ---------------------------------------------------------------- palette ---
BG = "#FBFAF7"
INK = "#1F2430"
MUTED = "#8A8F98"
LIGHT = "#D5D8DD"
WCOL = "#2B6CB0"   # workers / side 1
FCOL = "#C05621"   # firms / side 2
GOOD = "#2F855A"
BAD = "#C53030"
HL = "#6B46C1"     # highlight / accent
GOLD = "#B7791F"
WFILL = "#BFD7EE"
FFILL = "#F5CDB0"

config.background_color = BG

for _cls in (Text, MathTex, Tex, Line, DashedLine, Arrow, CurvedArrow, Dot,
             Circle, Rectangle, RoundedRectangle, Polygon, Brace, Cross,
             Ellipse, ArcBetweenPoints, DoubleArrow):
    _cls.set_default(color=INK)

FONT = "Sans"


def T(s, size=30, color=INK, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)


def M(s, size=36, color=INK, **kw):
    return MathTex(s, font_size=size, color=color, **kw)


def check(size=0.35, color=GOOD):
    return VMobject(color=color, stroke_width=7).set_points_as_corners(
        [LEFT * 0.5 + UP * 0.05, DOWN * 0.45 + LEFT * 0.1, UP * 0.55 + RIGHT * 0.6]
    ).scale(size)


def cross(size=0.3, color=BAD):
    return VGroup(
        Line(UL, DR, color=color, stroke_width=7),
        Line(UR, DL, color=color, stroke_width=7),
    ).scale(size)


# ---------------------------------------------------------- base classes ---
class Static:
    """No animations: every play() jumps to its end state in a single frame,
    and waits are one frame. Each slide is then a still image, so the live
    deck matches the PDF exactly and renders are fast."""

    wait_time_between_slides = 0.0

    def play(self, *args, **kwargs):
        kwargs["run_time"] = 1 / config.frame_rate
        super().play(*args, **kwargs)
        super().play(Wait(run_time=1 / config.frame_rate))  # one frame of the end state

    def wait(self, *args, **kwargs):
        kwargs.pop("duration", None)
        super().wait(1 / config.frame_rate, **kwargs)


class Base(Static, Slide):
    section = ""

    def header(self, text):
        t = T(text, 40, weight=BOLD)
        if t.width > 8.6:
            t.scale_to_fit_width(8.6)
        t.to_corner(UL, buff=0.45)
        bar = Line(ORIGIN, RIGHT * 1.1, color=HL, stroke_width=6)
        bar.next_to(t, DOWN, aligned_edge=LEFT, buff=0.12)
        g = VGroup(t, bar)
        if self.section:
            g.add(T(self.section, 20, MUTED).to_corner(UR, buff=0.5))
        return g

    def show_header(self, text):
        h = self.header(text)
        self.play(FadeIn(h, shift=0.2 * DOWN), run_time=0.7)
        return h

    def end(self, *keep, run_time=0.6):
        """End of scene: nothing to do (no fade-out slide; next scene starts fresh)."""


class Base3D(Static, ThreeDSlide):
    section = ""


# ------------------------------------------------------------ the market ---
WORKERS = ("a", "b", "c")
FIRMS = ("X", "Y", "Z")


class Market(VGroup):
    """Bipartite market: workers left, firms right, all pairs as edges.

    dynamic=True: each edge has a ValueTracker amount; edge thickness,
    tank fill and amount labels follow the trackers automatically.
    """

    def __init__(self, workers=WORKERS, firms=FIRMS, width=4.4, height=3.6,
                 r=0.33, caps=None, tanks=False, dynamic=False, labels=False,
                 prefs=None, edges=None, **kw):
        super().__init__(**kw)
        self.workers, self.firms = list(workers), list(firms)
        self.r = r
        self.caps = caps or {}
        self.node = {}

        def col(names, x):
            n = len(names)
            ys = [0] if n == 1 else np.linspace(height / 2, -height / 2, n)
            return {nm: np.array([x, y, 0]) for nm, y in zip(names, ys)}

        pos = {**col(self.workers, -width / 2), **col(self.firms, width / 2)}
        for nm, p in pos.items():
            c = WCOL if nm in self.workers else FCOL
            circ = Circle(radius=r, color=c, stroke_width=4).set_fill(BG, 1)
            lab = T(nm, int(r * 85), c, weight=BOLD)
            self.node[nm] = VGroup(circ, lab.move_to(circ)).move_to(p)

        self.pairs = edges or [(w, f) for w in self.workers for f in self.firms]
        self.x = {e: ValueTracker(0) for e in self.pairs}
        self.edge = {}
        for e in self.pairs:
            if dynamic:
                self.edge[e] = always_redraw(lambda e=e: self._edge_line(e))
            else:
                self.edge[e] = self._edge_line(e)
        self.edges = VGroup(*self.edge.values())
        self.nodes = VGroup(*self.node.values())
        self.add(self.edges)

        self.tank = {}
        if tanks:
            for nm in self.caps:
                self.tank[nm] = self._make_tank(nm)
                self.add(self.tank[nm])
        if labels:
            self.amount_labels = always_redraw(self._labels)
            self.add(self.amount_labels)
        self.add(self.nodes)

        self.pref = {}
        if prefs:
            for nm, order in prefs.items():
                parts = []
                for i, o in enumerate(order):
                    parts += ([r"\succ"] if i else []) + [o]
                m = MathTex(*parts, font_size=28,
                            color=WCOL if nm in self.workers else FCOL)
                m.items = {o: m[2 * i] for i, o in enumerate(order)}
                anchor = self.tank[nm] if nm in self.tank else self.node[nm]
                side = LEFT if nm in self.workers else RIGHT
                m.next_to(anchor, side, buff=0.25)
                self.pref[nm] = m
                self.add(m)

    # -- geometry helpers
    def ends(self, e):
        w, f = e
        a, b = self.node[w][0].get_center(), self.node[f][0].get_center()
        rr = self.node[w][0].width / 2
        d = (b - a) / np.linalg.norm(b - a)
        return a + d * rr, b - d * rr

    def _edge_line(self, e):
        a, b = self.ends(e)
        v = self.x[e].get_value()
        if v <= 1e-6:
            return Line(a, b, color=LIGHT, stroke_width=2.5)
        return Line(a, b, color=INK, stroke_width=2.5 + 3.5 * v)

    def point_on(self, e, t):
        a, b = self.ends(e)
        return a + t * (b - a)

    def _labels(self):
        g = VGroup()
        for e in self.pairs:
            v = self.x[e].get_value()
            if v > 1e-3:
                a, b = self.ends(e)
                p = a + 0.22 * (b - a)
                n = np.array([-(b - a)[1], (b - a)[0], 0])
                n = n / np.linalg.norm(n)
                lab = DecimalNumber(v, num_decimal_places=0 if abs(v - round(v)) < 1e-3 else 1,
                                    font_size=24, color=INK)
                lab.move_to(p + 0.22 * n)
                bg = BackgroundRectangle(lab, color=BG, fill_opacity=0.9, buff=0.04)
                g.add(VGroup(bg, lab))
        return g

    def load(self, nm):
        return sum(self.x[e].get_value() for e in self.pairs if nm in e)

    def _make_tank(self, nm):
        c = WCOL if nm in self.workers else FCOL
        fillc = WFILL if nm in self.workers else FFILL
        side = LEFT if nm in self.workers else RIGHT
        h, w = 0.85, 0.24
        outline = Rectangle(height=h, width=w, color=c, stroke_width=2.5)
        outline.next_to(self.node[nm], side, buff=0.18)
        cap = self.caps[nm]
        cap_lab = T(f"{cap:g}", 20, c).next_to(outline, DOWN, buff=0.06)

        def fill():
            ld = min(self.load(nm), cap)
            frac = ld / cap if cap else 0
            full = frac > 1 - 1e-6
            rect = Rectangle(height=max(outline.height * frac, 1e-3), width=outline.width,
                             stroke_width=0).set_fill(c if full else fillc, 0.85 if full else 1)
            rect.align_to(outline, DOWN).set_x(outline.get_x())
            if frac <= 1e-6:
                rect.set_opacity(0)
            return rect

        return VGroup(always_redraw(fill), outline, cap_lab)

    # -- animations
    def set_now(self, values):
        """Set amounts instantly (no animation) and refresh drawn parts."""
        for e, v in values.items():
            self.x[e].set_value(v)
        self.update()
        return self

    def set_x(self, values, **kw):
        return [self.x[e].animate(**kw).set_value(v) for e, v in values.items()]

    def mark(self, edges, color=HL, width=9, opacity=1.0):
        g = VGroup()
        for e in edges:
            a, b = self.ends(e)
            g.add(Line(a, b, color=color, stroke_width=width, stroke_opacity=opacity))
        return g

    def under_nodes(self, *mobs):
        """Add mobjects to the market group, drawn below the nodes."""
        self.remove(self.nodes)
        self.add(*mobs, self.nodes)
        return self

    def dashed(self, e, color=HL, width=5):
        a, b = self.ends(e)
        return DashedLine(a, b, color=color, stroke_width=width, dash_length=0.12)
