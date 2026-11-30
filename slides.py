"""Finding a Stable Allocation in Polymatroid Intersection (Iwata & Yokoi).

Render:   ./render.sh          (or see README.md)
Present:  ./present.sh
"""

from common import *

PENT = [(0, 0), (1.5, 0), (1.5, 0.5), (0.5, 1.5), (0, 1.5)]


def card(title, sub=None, color=INK, w=3.8, h=1.25, size=26, stroke=3):
    box = RoundedRectangle(corner_radius=0.18, width=w, height=h, color=color,
                           stroke_width=stroke).set_fill(BG, 1)
    parts = [T(title, size, color, weight=BOLD)]
    if sub:
        parts.append(T(sub, 20, MUTED))
    g = VGroup(*parts).arrange(DOWN, buff=0.12).move_to(box)
    return VGroup(box, g)


def pent_icon(s=1.0, color=HL):
    return Polygon(*[np.array([x, y, 0]) for x, y in PENT], color=color,
                   stroke_width=3).set_fill(color, 0.25).scale(s)


def lens_icon(n=7, spacing=0.4, color1=WCOL, color2=FCOL):
    dots = VGroup(*[Dot(radius=0.06, color=INK) for _ in range(n)]).arrange(RIGHT, buff=spacing - 0.12)
    w = dots.width + 0.6
    e1 = Ellipse(width=w, height=0.9, color=color1, stroke_width=3).move_to(dots).shift(UP * 0.18)
    e2 = Ellipse(width=w, height=0.9, color=color2, stroke_width=3).move_to(dots).shift(DOWN * 0.18)
    return VGroup(e1, e2, dots)


def ring(mob, color=BAD, pad=0.08):
    return Circle(radius=mob.width / 2 + pad, color=color, stroke_width=5).move_to(mob)


# =========================================================== INTRODUCTION ===
class S00_Title(Base):
    def construct(self):
        t1 = T("Finding a Stable Allocation", 54, weight=BOLD)
        t2 = T("in Polymatroid Intersection", 54, weight=BOLD)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.2).shift(UP * 1.6)
        bar = Line(LEFT * 1.4, RIGHT * 1.4, color=HL, stroke_width=6).next_to(title, DOWN, buff=0.35)
        auth = T("Satoru Iwata  ·  Yu Yokoi", 32).next_to(bar, DOWN, buff=0.4)
        venue = T("SODA 2016  ·  Mathematics of Operations Research", 22, MUTED).next_to(auth, DOWN, buff=0.2)
        VGroup(title, bar, auth, venue).move_to(ORIGIN)

        self.play(Write(title), run_time=1.5)
        self.play(GrowFromCenter(bar), FadeIn(auth, shift=UP * 0.2), FadeIn(venue, shift=UP * 0.2))
        self.end()


def panel(title, color, w, content, stroke=3, top=None, x=0):
    """Rounded panel sized to its content, with a bold title in the top-left corner."""
    ttl = T(title, 26, color, weight=BOLD)
    h = ttl.height + content.height + 0.75
    box = RoundedRectangle(corner_radius=0.2, width=w, height=h, color=color,
                           stroke_width=stroke).set_fill(BG, 1)
    ttl.move_to(box.get_corner(UL) + DR * 0.25, aligned_edge=UL)
    content.next_to(ttl, DOWN, buff=0.2).set_x(box.get_x())
    g = VGroup(box, ttl, content)
    if top is not None:
        g.shift(np.array([x, top, 0]) - np.array([box.get_x(), box.get_top()[1], 0]))
    return g


def to_top(g, top):
    return g.animate.shift(UP * (top - g[0].get_top()[1]))


class S01_Contribution(Base):
    section = "The big picture"

    def construct(self):
        h = self.show_header("How to generalize stable matching?")
        TOP = 2.5

        # 1 · matchings -> matroid intersection (Fleiner)
        m1 = Market(r=0.3).scale(0.34)
        m1.under_nodes(m1.mark([("a", "Y"), ("b", "X"), ("c", "Z")], GOOD, 5))
        icons1 = VGroup(m1, Arrow(LEFT * 0.45, RIGHT * 0.45, color=MUTED, stroke_width=4),
                        lens_icon(5, 0.3).scale(0.75)).arrange(RIGHT, buff=0.3)
        c1 = VGroup(icons1,
                    T("matchings  →  common independent sets", 20, MUTED),
                    VGroup(T("Fleiner 2001:", 22, WCOL, weight=BOLD),
                           T("matroid kernels", 22)).arrange(RIGHT, buff=0.15),
                    ).arrange(DOWN, buff=0.18)
        p1 = panel("Matroid intersection", WCOL, 6.7, c1, top=TOP, x=-3.5)

        # 2 · fractional allocations (Baïou–Balinski)
        m2 = Market(r=0.3, caps={"a": 2, "b": 2, "c": 1, "X": 2, "Y": 2, "Z": 2},
                    tanks=True, dynamic=True)
        m2.set_now({("a", "X"): 1.5, ("a", "Y"): 0.5, ("b", "Y"): 1, ("c", "Z"): 1})
        m2.scale(0.34)
        c2 = VGroup(m2,
                    T("0/1 choices  →  amounts on pairs", 20, MUTED),
                    VGroup(T("Baïou–Balinski 2002:", 22, FCOL, weight=BOLD),
                           T("stable allocations", 22)).arrange(RIGHT, buff=0.15),
                    ).arrange(DOWN, buff=0.18)
        p2 = panel("Fractional allocations", FCOL, 6.7, c2, top=TOP, x=3.5)
        p1[0].stretch_to_fit_height(max(p1[0].height, p2[0].height), about_edge=UP)
        p2[0].stretch_to_fit_height(p1[0].height, about_edge=UP)

        # 3 · polymatroids (Iwata–Yokoi)
        tri = Polygon(ORIGIN, RIGHT, UP, color=WCOL, stroke_width=3).set_fill(WCOL, 0.25).scale(0.9)
        icons3 = VGroup(tri, Arrow(LEFT * 0.45, RIGHT * 0.45, color=MUTED, stroke_width=4),
                        pent_icon(0.6)).arrange(RIGHT, buff=0.3)
        txt3 = VGroup(T("Polymatroids: matroids for fractional amounts", 24),
                      VGroup(T("Iwata–Yokoi:", 22, HL, weight=BOLD),
                             T("stable allocations in polymatroid intersection,", 22)).arrange(RIGHT, buff=0.15),
                      T("generalizing both", 22),
                      ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        c3 = VGroup(icons3, txt3).arrange(RIGHT, buff=0.7)
        p3 = panel("Polymatroid intersection", HL, 13.7, c3, stroke=5, top=p1[0].get_bottom()[1] - 0.45)
        a1 = Arrow(p1.get_bottom(), p3.get_top() + LEFT * 3.5, buff=0.05, color=HL, stroke_width=5)
        a2 = Arrow(p2.get_bottom(), p3.get_top() + RIGHT * 3.5, buff=0.05, color=HL, stroke_width=5)

        self.play(FadeIn(p1, shift=RIGHT * 0.3))
        self.next_slide()
        self.play(FadeIn(p2, shift=LEFT * 0.3))
        self.next_slide()
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(p3, shift=UP * 0.3))
        self.next_slide()

        # 4 · main result
        big = M(r"O(n^3\gamma)", 54, HL)
        txt4 = VGroup(T("First strongly polynomial algorithm", 28, weight=BOLD),
                      T("deferred acceptance  +  augmenting paths", 22),
                      T("Existence was already known (Eguchi–Fujishige–Tamura 2003),\n"
                        "but only via a pseudo-polynomial algorithm", 19, MUTED, line_spacing=1.1),
                      ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        c4 = VGroup(big, txt4).arrange(RIGHT, buff=0.9)
        p4 = panel("Main result", INK, 13.7, c4, stroke=4, top=TOP - p3[0].height - 0.35)

        self.play(p1.animate.shift(LEFT * 8), p2.animate.shift(RIGHT * 8),
                  FadeOut(a1), FadeOut(a2), to_top(p3, TOP),
                  run_time=1.2)
        self.remove(p1, p2)
        self.play(FadeIn(p4, shift=UP * 0.3))
        self.end()


class S02_Roadmap(Base):
    section = "The big picture"

    def construct(self):
        h = self.show_header("Roadmap")
        items = ["Matroids &\npolymatroids", "Saturation &\ndependence",
                 "Stable matching\nas a special case", "The algorithm"]
        icons = [pent_icon(0.6), None, None, None]
        cards = VGroup()
        for i, s in enumerate(items):
            box = RoundedRectangle(corner_radius=0.2, width=2.8, height=2.4, color=INK, stroke_width=3)
            num = VGroup(Circle(radius=0.3, color=HL, stroke_width=0).set_fill(HL, 1),
                         T(str(i + 1), 26, BG, weight=BOLD))
            num[1].move_to(num[0])
            num.move_to(box.get_top())
            lab = T(s, 24, line_spacing=1.1).move_to(box).shift(DOWN * 0.15)
            cards.add(VGroup(box, num, lab))
        cards.arrange(RIGHT, buff=0.55).shift(DOWN * 0.2)
        arrows = VGroup(*[Arrow(cards[i].get_right(), cards[i + 1].get_left(), buff=0.05,
                                color=MUTED, stroke_width=4) for i in range(3)])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards], lag_ratio=0.25),
                  LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.25), run_time=2)
        self.next_slide()
        self.play(cards[0][0].animate.set_stroke(HL, 6))
        self.end()


# ================================================ MATROIDS & POLYMATROIDS ===
class S03_MatroidDef(Base):
    section = "1 · Matroids & polymatroids"

    def construct(self):
        h = self.show_header("Matroids")
        intro = VGroup(T("A matroid is a pair", 26), M(r"M=(E,\mathcal I)", 34),
                       T("with E finite and", 26), M(r"\mathcal I\subseteq 2^E", 34),
                       T("such that", 26)).arrange(RIGHT, buff=0.18)
        ax = VGroup(
            VGroup(T("(I1)", 24, HL, weight=BOLD), M(r"\emptyset\in\mathcal I", 34)),
            VGroup(T("(I2)", 24, HL, weight=BOLD), M(r"I\subseteq J\in\mathcal I\ \Rightarrow\ I\in\mathcal I", 34)),
            VGroup(T("(I3)", 24, HL, weight=BOLD),
                   M(r"I,J\in\mathcal I,\ |I|<|J|\ \Rightarrow\ \exists\, e\in J\setminus I:\ I+e\in\mathcal I", 34)),
        )
        for r in ax:
            r.arrange(RIGHT, buff=0.35)
        ax.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        defn = VGroup(intro, ax).arrange(DOWN, buff=0.4, aligned_edge=LEFT).to_corner(UL, buff=0.6).shift(DOWN * 1.0)
        self.play(FadeIn(defn))
        self.next_slide()

        # exchange picture
        pts = {k: np.array(p) for k, p in
               {"p1": (-0.9, -0.25, 0), "p2": (0.0, -0.25, 0), "p3": (0.75, 0.55, 0), "p4": (1.0, -0.25, 0)}.items()}
        dots = VGroup(*[Dot(p, radius=0.1, color=INK) for p in pts.values()])
        Jb = RoundedRectangle(corner_radius=0.35, width=1.75, height=1.55, color=HL, stroke_width=4).move_to([0.5, 0.12, 0])
        Ib = RoundedRectangle(corner_radius=0.3, width=1.55, height=0.65, color=WCOL, stroke_width=4).move_to([-0.45, -0.25, 0])
        Ib2 = RoundedRectangle(corner_radius=0.3, width=2.55, height=0.65, color=WCOL, stroke_width=4).move_to([0.05, -0.25, 0])
        lI = M("I", 34, WCOL).next_to(Ib, LEFT, buff=0.15)
        lJ = M("J", 34, HL).next_to(Jb, RIGHT, buff=0.15)
        pic = VGroup(Jb, Ib, dots, lI, lJ)
        shift = np.array([3.4, -1.6, 0]) - pic.get_center()
        for m in (pic, Ib2):
            m.shift(shift)
        el = M("e", 32, GOOD).next_to(Jb, DOWN, buff=0.12).set_x(dots[3].get_x())
        self.play(Create(Jb), Create(Ib), FadeIn(dots), FadeIn(lI), FadeIn(lJ))
        self.play(dots[3].animate.set_color(GOOD).scale(1.4), FadeIn(el))
        self.play(Transform(Ib, Ib2), lI.animate.next_to(Ib2, LEFT, buff=0.15))
        self.next_slide()

        terms = VGroup(
            VGroup(T("bases:", 24, MUTED), T("maximal independent sets", 24)),
            VGroup(T("circuits:", 24, MUTED), T("minimal dependent sets", 24)),
            VGroup(T("rank:", 24, MUTED), M(r"r(A)=\max\{|I| : I\subseteq A,\ I\in\mathcal I\}", 32)),
        )
        for r in terms:
            r.arrange(RIGHT, buff=0.2)
        terms.arrange(DOWN, buff=0.25, aligned_edge=LEFT).to_corner(DL, buff=0.6)
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.2) for t in terms], lag_ratio=0.3))
        self.end()


class S04_WhyMatroids(Base):
    section = "1 · Matroids & polymatroids"

    def construct(self):
        h = self.show_header("Why matroids?")

        def row(title, color, items):
            lab = T(title, 26, color, weight=BOLD)
            body = VGroup(*items).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            if body.width > 9.3:
                body.scale_to_fit_width(9.3)
            lab.move_to([-6.6, 0, 0], aligned_edge=LEFT)
            body.move_to([-2.85, 0, 0], aligned_edge=LEFT)
            lab.align_to(body, UP)
            return VGroup(lab, body)

        r1 = row("They generalize", WCOL, [
            T("linear independence  ·  forests  ·  bipartite matchings  ·  capacity constraints", 22)])
        r2 = row("Rich structure", FCOL, [
            T("all bases have the same size;  duality and minors;  I + e has at most one circuit", 22),
            VGroup(T("rank is submodular:", 24),
                   M(r"r(A)+r(B)\ \ge\ r(A\cup B)+r(A\cap B)", 32)).arrange(RIGHT, buff=0.2)])
        r3 = row("Characterizations", HL, [
            VGroup(T("Greedy (Rado, Edmonds):", 24, MUTED),
                   T("greedy is optimal for every weight  ⟺  matroid", 24)).arrange(RIGHT, buff=0.2),
            VGroup(T("Polytope (Edmonds):", 24, MUTED),
                   M(r"\mathrm{conv}\{\chi_I : I\in\mathcal I\}=\{x\ge 0 : x(A)\le r(A)\ \ \forall A\subseteq E\}", 32)
                   ).arrange(RIGHT, buff=0.2),
            VGroup(T("Intersection (Edmonds):", 24, MUTED),
                   M(r"\max_{I\in\mathcal I_1\cap\mathcal I_2}|I|=\min_{A\subseteq E}\ r_1(A)+r_2(E\setminus A)", 32)
                   ).arrange(RIGHT, buff=0.2),
        ])
        rows = VGroup(r1, r2, r3).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(DOWN * 0.35)
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.2))
            self.next_slide()
        self.play(Circumscribe(r3[1][1], color=HL), Circumscribe(r3[1][2], color=HL))
        self.end()


class S05_Matching(Base):
    section = "1 · Matroids & polymatroids"

    def construct(self):
        h = self.show_header("Bipartite matching as matroid intersection")
        mk = Market().move_to(LEFT * 3.6 + DOWN * 0.45)
        tw = Rectangle(width=1.5, height=4.6, stroke_width=0).set_fill(WFILL, 0.45).move_to(mk.node["b"])
        tf = Rectangle(width=1.5, height=4.6, stroke_width=0).set_fill(FFILL, 0.45).move_to(mk.node["Y"])
        self.add(tw, tf)
        tw.set_opacity(0), tf.set_opacity(0)
        e_lab = VGroup(M(r"E = W\times F", 34), T("(edges of the complete bipartite graph)", 20, MUTED)
                       ).arrange(DOWN, buff=0.1).next_to(mk, DOWN, buff=0.3)
        self.play(FadeIn(mk), FadeIn(e_lab))
        self.next_slide()

        x0 = 0.6
        pm = VGroup(T("Partition matroid", 28, HL, weight=BOLD),
                    M(r"E=E_1\sqcup\cdots\sqcup E_m,\quad k_1,\dots,k_m\in\mathbb Z_{\ge 0}", 30),
                    M(r"\mathcal I=\{\,I\subseteq E : |I\cap E_i|\le k_i\ \ \forall i\,\}", 34),
                    ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([x0, 1.6, 0], aligned_edge=LEFT)
        self.play(FadeIn(pm))
        self.next_slide()

        mw = M(r"\mathcal M_W:\ \text{blocks } \delta(w),\ w\in W,\quad k\equiv 1", 32, WCOL)
        mf = M(r"\mathcal M_F:\ \text{blocks } \delta(f),\ f\in F,\quad k\equiv 1", 32, FCOL)
        VGroup(mw, mf).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([x0, -0.05, 0], aligned_edge=LEFT)
        self.play(tw.animate.set_fill(WFILL, 0.45), FadeIn(mw))
        self.play(tf.animate.set_fill(FFILL, 0.45), FadeIn(mf))
        self.next_slide()

        m = mk.mark([("a", "Y"), ("b", "X"), ("c", "Z")], GOOD, 8)
        self.add_foreground_mobjects(mk.nodes)
        res = M(r"\text{matchings}\;=\;\mathcal I(\mathcal M_W)\cap\mathcal I(\mathcal M_F)", 40, GOOD)
        res.move_to([x0, -1.6, 0], aligned_edge=LEFT)
        self.play(Create(m), Write(res))
        note = T("stable matching: a problem on this intersection", 20, MUTED).move_to([x0, -2.45, 0], aligned_edge=LEFT)
        self.play(FadeIn(note))
        self.end()


class S06_Examples(Base):
    section = "1 · Matroids & polymatroids"

    def construct(self):
        h = self.show_header("Matroids are everywhere")
        xs = [-5.1, -1.7, 1.7, 5.1]
        y = 0.4

        # graphic matroid
        pts = [np.array([np.cos(t), np.sin(t), 0]) * 1.0 for t in np.linspace(PI / 2, PI / 2 + TAU, 6)[:-1]]
        E = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2), (1, 3)]
        tree = {(0, 1), (1, 2), (2, 3), (3, 4)}
        g = VGroup(*[Line(pts[i], pts[j], color=GOOD if (i, j) in tree else LIGHT,
                          stroke_width=7 if (i, j) in tree else 3) for i, j in E])
        g.add(*[Dot(p, radius=0.09, color=INK) for p in pts])
        g.move_to([xs[0], y, 0])

        # linear matroid
        o = ORIGIN
        v1, v2 = np.array([1.3, 0.25, 0]), np.array([0.35, 1.2, 0])
        vec = VGroup(Arrow(o, v1, buff=0, color=GOOD, stroke_width=6),
                     Arrow(o, v2, buff=0, color=GOOD, stroke_width=6),
                     DashedVMobject(Arrow(o, v1 + v2, buff=0, color=MUTED, stroke_width=4), num_dashes=10))
        vec.move_to([xs[1], y, 0])

        # partition matroid
        mk = Market(r=0.3).scale(0.45).move_to([xs[2], y, 0])
        mk.under_nodes(mk.mark([("a", "X"), ("b", "X"), ("c", "Z")], GOOD, 6))

        # uniform matroid
        dots = VGroup(*[Dot(radius=0.12, color=INK) for _ in range(6)]).arrange_in_grid(2, 3, buff=0.45)
        sel = VGroup(*[Circle(radius=0.24, color=GOOD, stroke_width=5).move_to(dots[i]) for i in (0, 2, 4)])
        uni = VGroup(dots, sel).move_to([xs[3], y, 0])

        pics = [g, vec, mk, uni]
        caps = ["edge sets\nwithout cycles", "linearly independent\nvectors",
                "partition:\n≤ kᵢ per block", "any ≤ k\nelements"]
        capt = [T(c, 24, line_spacing=1.1).move_to([x, -1.5, 0]) for c, x in zip(caps, xs)]
        for p, c in zip(pics, capt):
            self.play(FadeIn(p, scale=0.9), FadeIn(c), run_time=0.8)
            self.next_slide()
        self.end()


class S07_Fleiner(Base):
    section = "1 · Matroids & polymatroids"

    def construct(self):
        h = self.show_header("Fleiner: matroid kernels")
        dots = VGroup(*[Dot(radius=0.11, color=INK) for _ in range(9)]).arrange(RIGHT, buff=0.6).move_to(UP * 0.9)
        e1 = Ellipse(width=dots.width + 1.4, height=1.7, color=WCOL, stroke_width=4).move_to(dots).shift(UP * 0.3)
        e2 = Ellipse(width=dots.width + 1.4, height=1.7, color=FCOL, stroke_width=4).move_to(dots).shift(DOWN * 0.3)
        l1 = VGroup(M(r"\mathcal M_1", 36, WCOL), M(r"\succ_1", 36, WCOL)).arrange(RIGHT, buff=0.3).next_to(e1, UP, buff=0.15)
        l2 = VGroup(M(r"\mathcal M_2", 36, FCOL), M(r"\succ_2", 36, FCOL)).arrange(RIGHT, buff=0.3).next_to(e2, DOWN, buff=0.15)
        gl = M("E", 40).next_to(e1, LEFT, buff=0.3).shift(DOWN * 0.3)
        self.play(FadeIn(dots), Create(e1), Create(e2), FadeIn(l1), FadeIn(l2), FadeIn(gl))
        self.next_slide()
        d = VGroup(
            VGroup(M(r"I\in\mathcal I_1\cap\mathcal I_2", 34), T("is an", 24), T("M₁M₂-kernel", 24, HL, weight=BOLD),
                   T("if every", 24), M(r"e\notin I", 34), T("is dominated by some side k:", 24)).arrange(RIGHT, buff=0.15),
            M(r"I+e\notin\mathcal I_k\quad\text{and}\quad f\succeq_k e\ \ \text{for all } f\in C_k(I,e)", 36, HL),
            VGroup(M(r"C_k(I,e)", 28, MUTED), T(": the unique circuit of", 20, MUTED), M(r"\mathcal M_k", 28, MUTED),
                   T("in", 20, MUTED), M("I+e", 28, MUTED)).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(d[0]))
        self.play(Write(d[1]), FadeIn(d[2]))
        self.next_slide()
        th = T("Fleiner (2001): kernels always exist, and a matroid version of deferred acceptance finds one",
               22, INK).next_to(d, UP, buff=0.35)
        self.play(FadeIn(th))
        self.end()


class S08_Rank(Base):
    section = "1 · Matroids & polymatroids"

    def construct(self):
        h = self.show_header("The rank function")
        mk = Market().shift(LEFT * 3 + DOWN * 0.3)
        A = [("a", "X"), ("a", "Y"), ("b", "X"), ("b", "Y")]
        mA = mk.mark(A, HL, 10, opacity=0.35)
        self.play(FadeIn(mk))
        self.add_foreground_mobjects(mk.nodes)
        dfn = VGroup(M(r"r(A)", 44), T("= size of the largest\n   independent subset of A", 26, line_spacing=1.1)
                     ).arrange(RIGHT, buff=0.25).move_to(RIGHT * 3.4 + UP * 1.2)
        self.play(FadeIn(dfn))
        self.next_slide()
        self.play(Create(mA))
        best = mk.mark([("a", "X"), ("b", "Y")], GOOD, 7)
        self.play(Create(best))
        val = M(r"r_W(A) = 2", 44, GOOD).move_to(RIGHT * 3.4 + DOWN * 0.6)
        self.play(Write(val))

        self.next_slide()
        self.remove_foreground_mobjects(mk.nodes)
        self.play(*[FadeOut(m) for m in (mk, mA, best, val, dfn)])
        sub = T("Diminishing returns", 32, HL, weight=BOLD).shift(UP * 1.9)
        mA2 = Market(r=0.3).scale(0.6).move_to(LEFT * 3.2 + DOWN * 0.1)
        mB2 = Market(r=0.3).scale(0.6).move_to(RIGHT * 3.2 + DOWN * 0.1)
        bB = mB2.mark([("a", "X")], WCOL, 7)
        la = VGroup(M(r"A=\emptyset", 32)).next_to(mA2, UP, buff=0.3)
        lb = VGroup(M(r"B=\{aX\}", 32)).next_to(mB2, UP, buff=0.3)
        sup = M(r"A\subseteq B", 36).move_to(DOWN * 0.1)
        self.play(FadeIn(sub), FadeIn(mA2), FadeIn(mB2), Create(bB), FadeIn(la), FadeIn(lb), FadeIn(sup))
        self.next_slide()
        addA = mA2.dashed(("a", "Z"), GOOD, 6)
        addB = mB2.dashed(("a", "Z"), GOOD, 6)
        gA = M("+1", 48, GOOD).next_to(mA2, DOWN, buff=0.3)
        gB = M("+0", 48, BAD).next_to(mB2, DOWN, buff=0.3)
        self.play(Create(addA), FadeIn(gA, scale=1.4))
        self.play(Create(addB), FadeIn(gB, scale=1.4))
        self.next_slide()
        f = VGroup(T("submodular:", 26, HL),
                   M(r"r(A+e)-r(A)\ \ge\ r(B+e)-r(B)\qquad (A\subseteq B)", 34)).arrange(RIGHT, buff=0.3)
        f.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(f, shift=UP * 0.2))

        self.next_slide()
        self.play(*[FadeOut(m) for m in (sub, mA2, mB2, bB, la, lb, sup, addA, addB, gA, gB, f)])
        rows = VGroup(
            VGroup(M(r"\rho(\emptyset)=0", 36), T("normalized", 24, MUTED)),
            VGroup(M(r"A\subseteq B\ \Rightarrow\ \rho(A)\le\rho(B)", 36), T("monotone", 24, MUTED)),
            VGroup(M(r"\rho(A)+\rho(B)\ \ge\ \rho(A\cup B)+\rho(A\cap B)", 36), T("submodular", 24, MUTED)),
        )
        for r in rows:
            r.arrange(RIGHT, buff=0.5)
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).shift(UP * 0.4)
        ttl = VGroup(T("Polymatroid", 34, HL, weight=BOLD), M(r"(E,\rho)", 40, HL)).arrange(RIGHT, buff=0.25)
        ttl.next_to(rows, UP, buff=0.6)
        self.play(FadeIn(ttl))
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.4))
        self.next_slide()
        note = T("matroid rank: integer values, ρ({e}) ≤ 1     polymatroid: any real values",
                 26, INK).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(note))
        self.end()


class S09_Amounts(Base):
    section = "1 · Matroids & polymatroids"

    def construct(self):
        h = self.show_header("From choosing pairs to assigning amounts")
        caps = {"a": 2, "b": 2, "c": 1, "X": 2, "Y": 2, "Z": 2}
        mk = Market(caps=caps, tanks=True, dynamic=True, labels=True).shift(LEFT * 1.6 + DOWN * 0.3)
        self.play(FadeIn(mk))
        tl = T("capacities", 24, MUTED).next_to(mk.tank["a"], UP, buff=0.35)
        self.play(FadeIn(tl), *[Indicate(t[1], color=HL) for t in mk.tank.values()])
        self.next_slide()
        self.play(*mk.set_x({("a", "X"): 1.5, ("a", "Y"): 0.5, ("b", "Y"): 1, ("c", "Z"): 1}), run_time=2)
        xl = VGroup(M(r"x\in\mathbb R^E_{\ge 0}", 36), T("an amount on every pair", 24)).arrange(DOWN, buff=0.15)
        xl.move_to(RIGHT * 4.4 + UP * 1.4)
        self.play(FadeIn(xl))

        self.next_slide()
        rl = VGroup(M(r"\rho_W(A)", 36, WCOL), T("= the most the workers\n   can put on A", 24, line_spacing=1.1)).arrange(RIGHT, buff=0.15)
        rl.move_to(RIGHT * 4.4 + UP * 0.1)
        self.play(FadeIn(rl))
        A1 = mk.mark([("a", "X"), ("a", "Y"), ("a", "Z")], HL, 12, opacity=0.35)
        v1 = M(r"\rho_W(\{aX,aY,aZ\}) = 2", 30, HL).move_to(RIGHT * 4.4 + DOWN * 1.1)
        self.play(FadeIn(A1), FadeIn(v1))
        self.next_slide()
        A2 = mk.mark([("a", "X"), ("b", "X")], HL, 12, opacity=0.35)
        v2 = M(r"\rho_W(\{aX,bX\}) = 4", 30, HL).move_to(v1)
        self.play(ReplacementTransform(A1, A2), ReplacementTransform(v1, v2))
        self.next_slide()
        self.play(FadeOut(A2))
        P = M(r"P(\rho) = \{\,x\ge 0 \;:\; x(A)\le \rho(A)\ \ \forall A\subseteq E\,\}", 38, HL)
        P.to_edge(DOWN, buff=0.35)
        self.play(Write(P))
        self.end()


class PolyMixin:
    """Axes for (x_aX, x_aY) on the left, worker a with two pairs on the right."""

    def build_poly(self):
        ax = Axes(x_range=[0, 2.25, 0.5], y_range=[0, 2.25, 0.5], x_length=4.6, y_length=4.6,
                  axis_config={"color": INK, "stroke_width": 2.5, "include_ticks": False,
                               "tip_width": 0.18, "tip_height": 0.18})
        ax.move_to(LEFT * 3.4 + DOWN * 0.45)
        xl = M("x_{aX}", 32).next_to(ax.x_axis.get_end(), DOWN, buff=0.15)
        yl = M("x_{aY}", 32).next_to(ax.y_axis.get_end(), LEFT, buff=0.15)
        ticks = VGroup()
        for v in (1, 1.5, 2):
            ticks.add(T(f"{v:g}", 18, MUTED).next_to(ax.c2p(v, 0), DOWN, buff=0.12))
            ticks.add(T(f"{v:g}", 18, MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.12))
        mk = Market(workers=("a",), firms=("X", "Y"), width=2.8, height=2.4, caps={"a": 2},
                    tanks=True, dynamic=True, labels=True)
        mk.move_to(RIGHT * 3.6 + DOWN * 0.1)
        self.ax, self.mk = ax, mk
        self.tx, self.ty = mk.x[("a", "X")], mk.x[("a", "Y")]
        self.axes_group = VGroup(ax, xl, yl, ticks)
        return self.axes_group

    def pent(self, color=HL, op=0.15):
        return Polygon(*[self.ax.c2p(*p) for p in PENT], color=color, stroke_width=3).set_fill(color, op)

    def point(self):
        return always_redraw(lambda: Dot(self.ax.c2p(self.tx.get_value(), self.ty.get_value()),
                                         radius=0.1, color=HL))

    def goto(self, x1, x2):
        return [self.tx.animate.set_value(x1), self.ty.animate.set_value(x2)]

    @staticmethod
    def room(x1, x2, i):
        return min(1.5 - (x1, x2)[i], 2 - x1 - x2)

    def cap_note(self):
        return T("pairs: ≤ 1.5 each", 22, MUTED).next_to(self.mk, DOWN, buff=0.35)


class S10_Polytope2D(PolyMixin, Base):
    section = "1 · Matroids & polymatroids"

    def construct(self):
        h = self.show_header("A picture of a polymatroid")
        axg = self.build_poly()
        self.play(Create(self.ax), FadeIn(axg[1:]), FadeIn(self.mk))

        # matroid case
        ax = self.ax
        pts = VGroup(*[Dot(ax.c2p(*p), radius=0.1, color=WCOL) for p in [(0, 0), (1, 0), (0, 1)]])
        bad = cross(0.15).move_to(ax.c2p(1, 1))
        lab = T("unit case: independent sets\n= 0/1 points", 24, WCOL, line_spacing=1.1).move_to(RIGHT * 3.6 + UP * 2.0)
        self.play(FadeIn(pts, scale=1.5), FadeIn(bad), FadeIn(lab))
        tri = Polygon(ax.c2p(0, 0), ax.c2p(1, 0), ax.c2p(0, 1), color=WCOL, stroke_width=3).set_fill(WCOL, 0.2)
        tl = T("matroid polytope", 22, WCOL).next_to(ax.c2p(0.5, 0.5), UR, buff=0.05)
        self.play(DrawBorderThenFill(tri), FadeIn(tl))

        self.next_slide()
        pe = self.pent()
        lab2 = T("capacities: worker a ≤ 2,\neach pair ≤ 1.5", 24, HL, line_spacing=1.1).move_to(lab)
        self.play(FadeOut(pts), FadeOut(bad), FadeOut(tl), ReplacementTransform(tri, pe),
                  ReplacementTransform(lab, lab2), run_time=1.5)
        c1 = DashedLine(ax.c2p(1.5, 0), ax.c2p(1.5, 2.1), color=MUTED, stroke_width=2)
        c2 = DashedLine(ax.c2p(0, 1.5), ax.c2p(2.1, 1.5), color=MUTED, stroke_width=2)
        c3 = DashedLine(ax.c2p(0, 2), ax.c2p(2, 0), color=MUTED, stroke_width=2)
        l1 = M(r"\rho(\{aX\})=1.5", 24, MUTED).next_to(ax.c2p(1.5, 2.1), RIGHT, buff=0.1)
        l2 = M(r"\rho(\{aY\})=1.5", 24, MUTED).next_to(ax.c2p(2.1, 1.5), UP, buff=0.1)
        l3 = M(r"\rho(\{aX,aY\})=2", 24, MUTED).next_to(ax.c2p(1.75, 0.25), RIGHT, buff=0.1)
        self.play(Create(c1), Create(c2), Create(c3), FadeIn(l1), FadeIn(l2), FadeIn(l3))
        pl = M(r"P(\rho)", 36, HL).move_to(ax.c2p(0.4, 0.3))
        self.play(FadeIn(pl))

        self.next_slide()
        d = self.point()
        self.play(FadeIn(d))
        self.play(*self.goto(1.0, 0.4), run_time=1.5)
        self.play(*self.goto(1.5, 0.5), run_time=1.5)
        self.play(*self.goto(0.5, 1.5), run_time=1.5)
        self.play(*self.goto(1.0, 0.8), run_time=1.5)
        self.end()


class S11_Polytope3D(Base3D):
    section = "1 · Matroids & polymatroids"

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=35 * DEGREES, zoom=0.85)
        h = Base.header(self, "Three pairs: a 3D polytope")
        self.add_fixed_in_frame_mobjects(h)
        self.play(FadeIn(h))
        ax = ThreeDAxes(x_range=[0, 2.3, 1], y_range=[0, 2.3, 1], z_range=[0, 2.3, 1],
                        x_length=4.2, y_length=4.2, z_length=4.2,
                        axis_config={"color": INK, "include_ticks": False, "stroke_width": 2})
        ax.shift(-ax.c2p(0.9, 0.9, 0.9))
        labs = VGroup(M("x_{aX}", 34).move_to(ax.c2p(2.6, 0, 0)),
                      M("x_{aY}", 34).move_to(ax.c2p(0, 2.6, 0)),
                      M("x_{aZ}", 34).move_to(ax.c2p(0, 0, 2.6)))
        c, s = 1.5, 2.5

        def P(*p):
            return ax.c2p(*p)

        coord = [
            [(0, 0, 0), (0, c, 0), (0, c, s - c), (0, s - c, c), (0, 0, c)],
            [(0, 0, 0), (c, 0, 0), (c, 0, s - c), (s - c, 0, c), (0, 0, c)],
            [(0, 0, 0), (c, 0, 0), (c, s - c, 0), (s - c, c, 0), (0, c, 0)],
        ]
        caps_f = [
            [(c, 0, 0), (c, s - c, 0), (c, 0, s - c)],
            [(0, c, 0), (s - c, c, 0), (0, c, s - c)],
            [(0, 0, c), (s - c, 0, c), (0, s - c, c)],
        ]
        top = [(c, s - c, 0), (s - c, c, 0), (0, c, s - c), (0, s - c, c), (s - c, 0, c), (c, 0, s - c)]

        def face(pts, col, op):
            return Polygon(*[P(*p) for p in pts], color=INK, stroke_width=2).set_fill(col, op)

        F0 = VGroup(*[face(f, LIGHT, 0.25) for f in coord])
        F1 = VGroup(*[face(f, GOLD, 0.55) for f in caps_f])
        F2 = face(top, WCOL, 0.55)
        self.play(Create(ax))
        self.add_fixed_orientation_mobjects(*labs)
        self.play(FadeIn(labs))
        self.play(Create(F0), Create(F1), Create(F2), run_time=2)

        self.next_slide()
        t1 = VGroup(Square(0.3, color=WCOL, stroke_width=0).set_fill(WCOL, 0.7),
                    T("worker a full (total = 2.5)", 24)).arrange(RIGHT, buff=0.2)
        t2 = VGroup(Square(0.3, color=GOLD, stroke_width=0).set_fill(GOLD, 0.7),
                    T("one pair at its own cap 1.5", 24)).arrange(RIGHT, buff=0.2)
        leg = VGroup(t1, t2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).to_corner(DL, buff=0.5)
        self.add_fixed_in_frame_mobjects(leg)
        self.play(FadeIn(t1), F2.animate.set_fill(WCOL, 0.85))
        self.next_slide()
        self.play(FadeIn(t2), F1.animate.set_fill(GOLD, 0.85))
        self.next_slide()
        msg = T("Faces = tight sets.  Next: which faces is x on?", 26, HL).to_corner(DR, buff=0.5)
        self.add_fixed_in_frame_mobjects(msg)
        self.play(FadeIn(msg))


# ====================================================== SATURATION & DEP ===
class S12_Saturation(PolyMixin, Base):
    section = "2 · Saturation & dependence"

    def construct(self):
        h = self.show_header("Saturation: who can still grow?")
        axg = self.build_poly()
        pe = self.pent()
        self.mk.set_now({("a", "X"): 0.6, ("a", "Y"): 0.5})
        d = self.point()
        ax = self.ax

        def arrows():
            x1, x2 = self.tx.get_value(), self.ty.get_value()
            p = ax.c2p(x1, x2)
            g = VGroup()
            for i, dv in enumerate([RIGHT, UP]):
                if self.room(x1, x2, i) > 0.02:
                    g.add(Arrow(p, p + dv * 0.95, buff=0.12, color=GOOD, stroke_width=6,
                                max_tip_length_to_length_ratio=0.3))
                else:
                    g.add(Arrow(p, p + dv * 0.6, buff=0.12, color=BAD, stroke_width=5,
                                max_tip_length_to_length_ratio=0.35))
                    g.add(cross(0.11).move_to(p + dv * 0.78))
            return g

        def sat_label():
            x1, x2 = self.tx.get_value(), self.ty.get_value()
            S = [n for i, n in enumerate(("aX", "aY")) if self.room(x1, x2, i) <= 0.02]
            body = r"\emptyset" if not S else r"\{" + ",".join(S) + r"\}"
            return M(r"\mathrm{sat}(x) = " + body, 40, HL).move_to(RIGHT * 3.6 + UP * 1.9)

        self.play(FadeIn(axg), FadeIn(pe), FadeIn(self.mk), FadeIn(d))
        arr = always_redraw(arrows)
        sl = always_redraw(sat_label)
        self.play(FadeIn(arr), FadeIn(sl))
        q = T("e is saturated if x(e) cannot be\nincreased without leaving P(ρ)", 24, line_spacing=1.1)
        q.to_edge(DOWN, buff=0.35).shift(RIGHT * 3.4)
        self.play(FadeIn(q))
        self.next_slide()
        self.play(*self.goto(1.5, 0.3), run_time=2)
        n1 = T("pair aX is at its own cap", 22, MUTED).next_to(self.mk, DOWN, buff=0.3)
        self.play(FadeIn(n1))
        self.next_slide()
        n2 = T("worker a is full: both pairs saturated", 22, MUTED).move_to(n1)
        self.play(*self.goto(1.2, 0.8), ReplacementTransform(n1, n2), run_time=2)
        self.end()


class S13_Dependence(PolyMixin, Base):
    section = "2 · Saturation & dependence"

    def construct(self):
        h = self.show_header("Dependence: who has to make room?")
        axg = self.build_poly()
        pe = self.pent()
        self.mk.set_now({("a", "X"): 1.2, ("a", "Y"): 0.8})
        d = self.point()
        ax = self.ax
        self.play(FadeIn(axg), FadeIn(pe), FadeIn(self.mk), FadeIn(d))
        q = T("aX is saturated. Which elements can we\nlower to make room for more aX?", 24, line_spacing=1.1)
        q.move_to(RIGHT * 3.6 + UP * 2.0)
        self.play(FadeIn(q))
        self.next_slide()
        p0 = ax.c2p(1.2, 0.8)
        sl = Arrow(p0, p0 + (RIGHT + DOWN) * 0.75, buff=0.12, color=GOOD, stroke_width=6)
        lab = M(r"+aX,\ -aY", 30, GOOD).next_to(sl.get_end(), DR, buff=0.05)
        self.play(GrowArrow(sl), FadeIn(lab))
        self.play(FadeOut(sl), FadeOut(lab), *self.goto(1.5, 0.5), run_time=2)
        br = BraceBetweenPoints(ax.c2p(1.2, 0.8), ax.c2p(1.5, 0.5), direction=UR, color=HL)
        bl = M(r"\hat c(x,aX,aY) = 0.3", 30, HL).move_to(ax.c2p(2.05, 1.05), aligned_edge=LEFT)
        dep = M(r"\mathrm{dep}(x,aX) = \{aX,\ aY\}", 36, HL).to_edge(DOWN, buff=0.6).shift(RIGHT * 3.4)
        self.play(FadeIn(br), FadeIn(bl), Write(dep))
        n = T("exchange capacity:\nhow far we can slide", 20, MUTED, line_spacing=1.0).next_to(bl, UP, buff=0.12, aligned_edge=LEFT)
        self.play(FadeIn(n))
        self.next_slide()
        self.play(FadeOut(br), FadeOut(bl), FadeOut(n))
        p1 = ax.c2p(1.5, 0.5)
        stuck = VGroup(Arrow(p1, p1 + (RIGHT + DOWN) * 0.5, buff=0.12, color=BAD, stroke_width=5),
                       cross(0.11).move_to(p1 + (RIGHT + DOWN) * 0.62))
        dep2 = M(r"\mathrm{dep}(x,aX) = \{aX\}", 36, HL).move_to(dep)
        why = T("now aX is blocked by its own cap:\nlowering aY does not help", 22, MUTED, line_spacing=1.1)
        why.next_to(dep2, UP, buff=0.3)
        self.play(FadeIn(stuck), ReplacementTransform(dep, dep2), FadeIn(why))
        self.next_slide()
        self.play(FadeOut(stuck), FadeOut(why), FadeOut(q), FadeOut(dep2))
        f1 = M(r"\mathrm{sat}(x)=\{e : x+\varepsilon\chi_e\notin P\ \ \forall\varepsilon>0\}", 30)
        f2 = M(r"\mathrm{dep}(x,e)=\{e' : x+\varepsilon(\chi_e-\chi_{e'})\in P\ \text{ for some }\varepsilon>0\}", 30)
        f3 = T("= the smallest tight set containing e", 22, MUTED)
        fg = VGroup(f1, f2, f3).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(self.mk), FadeOut(axg), FadeOut(pe), FadeOut(d))
        big = VGroup(T("For any polymatroid:", 28, HL, weight=BOLD), f1, f2, f3).arrange(DOWN, buff=0.4)
        self.play(FadeIn(big, shift=UP * 0.2))
        self.end()


class S14_SatDepMarket(Base):
    section = "2 · Saturation & dependence"

    def construct(self):
        h = self.show_header("Saturation & dependence in the market")
        caps = {"a": 2, "b": 2, "c": 1, "X": 2, "Y": 2, "Z": 2}
        mk = Market(caps=caps, tanks=True, dynamic=True, labels=True, height=3.4).shift(DOWN * 0.15)
        mk.set_now({("a", "X"): 1, ("a", "Y"): 1, ("b", "Y"): 1, ("c", "Z"): 1})
        self.play(FadeIn(mk))
        self.next_slide()

        cap1 = VGroup(M(r"\text{workers' side: }\ \mathrm{dep}_W(x, aZ) = \{aZ,\ aX,\ aY\}", 32, WCOL),
                      T("a is full: room for aZ only by lowering aX or aY", 22, MUTED)).arrange(DOWN, buff=0.12)
        cap1.to_edge(DOWN, buff=0.3)
        e1 = mk.dashed(("a", "Z"), HL, 6)
        r1 = ring(mk.node["a"], WCOL)
        d1 = mk.mark([("a", "X"), ("a", "Y")], WCOL, 14, opacity=0.35)
        self.play(Create(e1), Create(r1))
        self.play(FadeIn(d1), FadeIn(cap1))
        self.next_slide()

        cap2 = VGroup(M(r"\text{firms' side: }\ \mathrm{dep}_F(x, bY) = \{bY,\ aY\}", 32, FCOL),
                      T("Y is full: room for bY only by lowering aY", 22, MUTED)).arrange(DOWN, buff=0.12)
        cap2.to_edge(DOWN, buff=0.3)
        e2 = mk.dashed(("b", "Y"), HL, 6)
        r2 = ring(mk.node["Y"], FCOL)
        d2 = mk.mark([("a", "Y")], FCOL, 14, opacity=0.35)
        self.play(FadeOut(e1), FadeOut(r1), FadeOut(d1), FadeOut(cap1))
        self.play(Create(e2), Create(r2), FadeIn(d2), FadeIn(cap2))
        self.next_slide()

        cap3 = VGroup(M(r"bZ\ \notin\ \mathrm{sat}_W(x)\cup\mathrm{sat}_F(x)", 32, GOOD),
                      T("b and Z both have room: bZ can simply grow", 22, MUTED)).arrange(DOWN, buff=0.12)
        cap3.to_edge(DOWN, buff=0.3)
        e3 = mk.dashed(("b", "Z"), GOOD, 6)
        self.play(FadeOut(e2), FadeOut(r2), FadeOut(d2), FadeOut(cap2))
        self.play(Create(e3), FadeIn(cap3))
        self.end()


class S15_Stability(Base):
    section = "2 · Saturation & dependence"

    def construct(self):
        h = self.show_header("Stable allocations")
        d1 = T("x ∈ P(ρ₁) ∩ P(ρ₂) is stable if every element e is blocked by some side k:", 26)
        d2 = M(r"e\in\mathrm{sat}_k(x)\quad\text{and}\quad e'\succeq_k e\ \ \text{for all } e'\in\mathrm{dep}_k(x,e)", 34, HL)
        dfn = VGroup(d1, d2).arrange(DOWN, buff=0.2).move_to(UP * 2.15)
        self.play(FadeIn(dfn))
        d3 = T("“side k is full, and everything it would have to give up is at least as good as e”", 22, MUTED)
        d3.next_to(dfn, DOWN, buff=0.15)
        self.play(FadeIn(d3))
        self.next_slide()

        caps = {"a": 2, "b": 1, "c": 1, "X": 2, "Y": 2, "Z": 2}
        prefs = {"a": ["X", "Z", "Y"], "Z": ["b", "a", "c"]}
        mk = Market(caps=caps, tanks=True, dynamic=True, labels=False, prefs=prefs,
                    height=2.7).move_to(LEFT * 2.4 + DOWN * 1.35)
        mk.set_now({("a", "X"): 1, ("a", "Y"): 1, ("b", "Z"): 1, ("c", "Z"): 1})
        self.play(FadeOut(d3), FadeIn(mk))
        e = mk.dashed(("a", "Z"), HL, 6)
        col_x = 4.6
        el = M("e = aZ", 36, HL).move_to([col_x, 0.5, 0])
        self.play(Create(e), FadeIn(el))
        self.next_slide()

        pa, pz = mk.pref["a"], mk.pref["Z"]
        # workers' side
        bxa = SurroundingRectangle(pa.items["Z"], color=HL, buff=0.06)
        oka = check(0.16).next_to(pa.items["X"], DOWN, buff=0.12)
        noa = cross(0.1).next_to(pa.items["Y"], DOWN, buff=0.14)
        dW = mk.mark([("a", "X"), ("a", "Y")], WCOL, 14, opacity=0.3)
        wl = VGroup(T("workers' side does not block", 22, WCOL, weight=BOLD),
                    T("a would drop Y for Z", 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        wl.move_to([col_x, -0.4, 0])
        self.play(Create(ring(mk.node["a"], WCOL)), FadeIn(dW), Create(bxa))
        self.play(FadeIn(oka, scale=1.5))
        self.play(FadeIn(noa, scale=1.5), FadeIn(wl))
        self.next_slide()

        # firms' side
        bxz = SurroundingRectangle(pz.items["a"], color=HL, buff=0.06)
        okz = check(0.16).next_to(pz.items["b"], DOWN, buff=0.12)
        noz = cross(0.1).next_to(pz.items["c"], DOWN, buff=0.14)
        dF = mk.mark([("b", "Z"), ("c", "Z")], FCOL, 14, opacity=0.3)
        fl = VGroup(T("firms' side does not block", 22, FCOL, weight=BOLD),
                    T("Z would drop c for a", 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        fl.move_to([col_x, -1.4, 0])
        self.play(Create(ring(mk.node["Z"], FCOL)), FadeIn(dF), Create(bxz))
        self.play(FadeIn(okz, scale=1.5))
        self.play(FadeIn(noz, scale=1.5), FadeIn(fl))
        verdict = T("aZ blocks x: unstable", 26, BAD, weight=BOLD).move_to([col_x, -2.5, 0])
        self.play(e.animate.set_color(BAD), FadeIn(verdict, scale=1.2))
        self.next_slide()

        newp = MathTex("b", r"\succ", "c", r"\succ", "a", font_size=28, color=FCOL).move_to(pz)
        okz2 = check(0.16).next_to(newp[2], DOWN, buff=0.12)
        okb2 = check(0.16).next_to(newp[0], DOWN, buff=0.12)
        bxz2 = SurroundingRectangle(newp[4], color=HL, buff=0.06)
        fl2 = VGroup(T("firms' side blocks", 22, GOOD, weight=BOLD),
                     T("Z is full with b and c, both ≻ a", 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to(fl)
        v2 = T("aZ is blocked", 26, GOOD, weight=BOLD).move_to(verdict)
        self.play(ReplacementTransform(pz, newp), ReplacementTransform(bxz, bxz2),
                  ReplacementTransform(okz, okb2), ReplacementTransform(noz, okz2))
        self.play(ReplacementTransform(fl, fl2), e.animate.set_color(GOOD), ReplacementTransform(verdict, v2))
        self.end()


class S16_StableMatching(Base):
    section = "3 · Recovering stable matching"

    def construct(self):
        h = self.show_header("Stable matching is a special case")
        prefs = {"a": ["X", "Y", "Z"], "b": ["X", "Z", "Y"], "c": ["Y", "X", "Z"],
                 "X": ["a", "b", "c"], "Y": ["c", "a", "b"], "Z": ["b", "c", "a"]}
        mk = Market(prefs=prefs, height=3.4).shift(DOWN * 0.1)
        self.play(FadeIn(mk))
        cap = VGroup(T("unit capacities,", 26), M(r"x\in\{0,1\}^E", 34), T("→   x is a matching", 26)
                     ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.4)
        mu = mk.mark([("a", "Y"), ("b", "X"), ("c", "Z")], INK, 8)
        self.play(Create(mu), FadeIn(cap))
        self.add_foreground_mobjects(mk.nodes)
        self.next_slide()

        e = mk.dashed(("a", "X"), HL, 6)
        self.play(Create(e))
        cw = VGroup(M(r"\mathrm{dep}_W(x,aX)=\{aX,\ aY\}", 30, WCOL),
                    T("= compare with a's current partner", 22, MUTED)).arrange(DOWN, buff=0.1)
        cw.to_edge(DOWN, buff=0.3)
        self.play(ReplacementTransform(cap, cw), Indicate(mk.pref["a"], color=WCOL))
        xw = cross(0.2).move_to(mk.point_on(("a", "Y"), 0.25) + DOWN * 0.3)
        self.play(FadeIn(xw, scale=1.5))
        self.next_slide()
        cf = VGroup(M(r"\mathrm{dep}_F(x,aX)=\{aX,\ bX\}", 30, FCOL),
                    T("= compare with X's current partner", 22, MUTED)).arrange(DOWN, buff=0.1)
        cf.to_edge(DOWN, buff=0.3)
        self.play(ReplacementTransform(cw, cf), Indicate(mk.pref["X"], color=FCOL))
        xf = cross(0.2).move_to(mk.point_on(("b", "X"), 0.75) + DOWN * 0.3)
        self.play(FadeIn(xf, scale=1.5))
        self.next_slide()
        bp = T("blocked by neither side   ⇔   (a, X) is a blocking pair", 28, BAD).to_edge(DOWN, buff=0.45)
        self.play(ReplacementTransform(cf, bp), e.animate.set_color(BAD))
        self.next_slide()
        mu2 = mk.mark([("a", "X"), ("b", "Z"), ("c", "Y")], GOOD, 8)
        st = T("stable allocation   =   stable matching", 28, GOOD).to_edge(DOWN, buff=0.45)
        self.play(FadeOut(e), FadeOut(xw), FadeOut(xf), ReplacementTransform(mu, mu2), ReplacementTransform(bp, st))
        self.end()


class S17_Generalizations(Base):
    section = "3 · Recovering stable matching"

    def construct(self):
        h = self.show_header("One model, three classics")

        def box(w, hh, col):
            return RoundedRectangle(corner_radius=0.2, width=w, height=hh, color=col, stroke_width=3)

        def lines(title, col, a, b):
            return VGroup(T(title, 26, col, weight=BOLD), a, b).arrange(DOWN, buff=0.12, aligned_edge=LEFT)

        b1 = box(7.0, 1.85, WCOL).move_to(LEFT * 3.3 + UP * 1.2)
        i1 = lens_icon(6, 0.3).scale(0.8).move_to(b1.get_left() + RIGHT * 1.2)
        t1 = lines("Fleiner 2001", WCOL, T("ρ₁, ρ₂ = matroid rank functions", 21),
                   VGroup(M(r"x\in\{0,1\}^E", 28, MUTED), T("(matroid kernels)", 21, MUTED)).arrange(RIGHT, buff=0.15))
        t1.next_to(i1, RIGHT, buff=0.35)

        b2 = box(7.0, 1.85, FCOL).move_to(LEFT * 3.3 + DOWN * 0.9)
        i2 = Market(caps={"a": 2, "b": 1, "c": 1, "X": 1, "Y": 2, "Z": 1}, tanks=True, r=0.3,
                    edges=[("a", "X"), ("a", "Y"), ("b", "Y"), ("c", "Z")]).scale(0.33)
        i2.move_to(b2.get_left() + RIGHT * 1.2)
        t2 = lines("Baïou–Balinski 2002", FCOL, T("capacities on agents & pairs", 21),
                   T("x real   (stable allocations)", 21, MUTED))
        t2.next_to(i2, RIGHT, buff=0.35)

        b3 = box(4.6, 3.95, HL).set_stroke(width=5).move_to(RIGHT * 4.2 + UP * 0.15)
        i3 = pent_icon(0.75).move_to(b3.get_top() + DOWN * 0.85)
        t3 = VGroup(T("Iwata–Yokoi 2016", 26, HL, weight=BOLD), T("any two polymatroids", 21),
                    T("x real or integer", 21, MUTED)).arrange(DOWN, buff=0.12)
        t3.next_to(i3, DOWN, buff=0.3)
        a1 = Arrow(b1.get_right(), b3.get_left() + UP * 0.8, color=HL, stroke_width=5, buff=0.1)
        a2 = Arrow(b2.get_right(), b3.get_left() + DOWN * 0.8, color=HL, stroke_width=5, buff=0.1)

        self.play(Create(b1), FadeIn(i1), FadeIn(t1))
        self.next_slide()
        self.play(Create(b2), FadeIn(i2), FadeIn(t2))
        self.next_slide()
        self.play(GrowArrow(a1), GrowArrow(a2), Create(b3), FadeIn(i3), FadeIn(t3))
        self.next_slide()
        n1 = T("Integer case: inside Eguchi–Fujishige–Tamura (2003). DA finds a stable allocation,\nbut moves one unit at a time, so the running time grows with the capacities",
               21, MUTED, line_spacing=1.15).move_to(DOWN * 2.6)
        n2 = T("Goal: strongly polynomial time", 28, HL, weight=BOLD).next_to(n1, DOWN, buff=0.2)
        self.play(FadeIn(n1))
        self.play(FadeIn(n2, scale=1.1))
        self.end()



# =============================================================== ALGORITHM ===
class S18_DAChain(Base):
    section = "4 · The algorithm"

    def construct(self):
        h = self.show_header("Deferred acceptance, in polymatroid language")
        r1 = VGroup(T("side 1 proposes:", 26, WCOL, weight=BOLD),
                    T("raise x(e) on its favourite element not yet rejected", 24)).arrange(RIGHT, buff=0.25)
        r2 = VGroup(T("side 2 rejects:", 26, FCOL, weight=BOLD),
                    T("if e ∈ sat₂(x), lower its least preferred e' ∈ dep₂(x, e)", 24)).arrange(RIGHT, buff=0.25)
        rules = VGroup(r1, r2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(UP * 1.9)
        self.play(FadeIn(r1, shift=RIGHT * 0.2))
        self.play(FadeIn(r2, shift=RIGHT * 0.2))
        self.next_slide()

        n = 5
        dots = VGroup(*[Dot(radius=0.16, color=INK) for _ in range(n)]).arrange(RIGHT, buff=2.0).move_to(DOWN * 0.2)
        names = VGroup(*[M(("+" if i % 2 == 0 else "-") + f"e_{i+1}", 36, GOOD if i % 2 == 0 else BAD)
                         .next_to(dots[i], DOWN, buff=0.2) for i in range(n)])
        signs = names
        arrs, alabs = VGroup(), VGroup()
        for i in range(n - 1):
            col = FCOL if i % 2 == 0 else WCOL
            a = CurvedArrow(dots[i].get_center() + UP * 0.25, dots[i + 1].get_center() + UP * 0.25,
                            angle=-PI / 3, color=col, stroke_width=4)
            arrs.add(a)
            lab = T("side 2 swaps\nwithin dep₂" if i % 2 == 0 else "side 1 swaps\nwithin dep₁", 18, col,
                    line_spacing=1.0).next_to(a, UP, buff=0.05)
            alabs.add(lab)
        end = T("room on\nside 2: stop", 18, MUTED, line_spacing=1.0).next_to(dots[-1], RIGHT, buff=0.3)
        self.play(FadeIn(dots[0], scale=1.5), FadeIn(names[0]))
        for i in range(n - 1):
            self.play(Create(arrs[i]), FadeIn(alabs[i]), FadeIn(dots[i + 1], scale=1.5),
                      FadeIn(names[i + 1]), run_time=0.8)
        self.play(FadeIn(end))
        self.next_slide()

        # exchange graph in the background
        extra = VGroup()
        rng = np.random.default_rng(3)
        ex_pts = [dots[i].get_center() + np.array([rng.uniform(-0.8, 0.8), s * rng.uniform(1.9, 2.2), 0])
                  for i in range(n) for s in (-1,)]
        ex_dots = VGroup(*[Dot(p, radius=0.11, color=MUTED) for p in ex_pts])
        for i, p in enumerate(ex_pts):
            extra.add(Arrow(p, dots[i].get_center() + DOWN * 0.75, buff=0.1, color=LIGHT, stroke_width=3))
            if i + 1 < n:
                extra.add(Arrow(dots[i].get_center() + DOWN * 0.75 + RIGHT * 0.2, ex_pts[i + 1], buff=0.15, color=LIGHT, stroke_width=3))
        self.play(FadeIn(ex_dots), FadeIn(extra))
        c1 = T("= an augmenting path in the exchange graph of polymatroid intersection", 26, HL)
        c2 = T("standard algorithms pick a shortest path;  here preferences pick the path", 22, MUTED)
        VGroup(c1, c2).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(c1))
        self.play(FadeIn(c2))
        self.next_slide()
        self.play(FadeOut(c1), FadeOut(c2), FadeOut(ex_dots), FadeOut(extra))
        al = VGroup(T("push the whole path at once by", 26),
                    M(r"\alpha = \min\{\text{exchange capacities along the path}\}", 32, HL)).arrange(RIGHT, buff=0.25)
        al.to_edge(DOWN, buff=0.6)
        self.play(FadeIn(al))
        self.play(*[Indicate(s, scale_factor=1.4) for s in signs])
        self.end()


class S19_Run(Base):
    section = "4 · The algorithm"

    def construct(self):
        h = self.show_header("The algorithm on our example")
        caps = {"a": 2, "b": 2, "c": 1, "X": 2, "Y": 2, "Z": 2}
        prefs = {"a": ["X", "Y", "Z"], "b": ["Y", "Z", "X"], "c": ["X", "Y", "Z"],
                 "X": ["c", "a", "b"], "Y": ["a", "b", "c"], "Z": ["b", "a", "c"]}
        mk = Market(caps=caps, tanks=True, dynamic=True, labels=True, prefs=prefs,
                    height=3.2).shift(UP * 0.25)
        self.play(FadeIn(mk))
        self.next_slide()

        cap = T("", 26)
        cap.move_to(DOWN * 2.55)

        def say(s, col=INK):
            nonlocal cap
            new = T(s, 26, col).move_to(DOWN * 2.55)
            self.play(ReplacementTransform(cap, new), run_time=0.5)
            cap = new

        say("a proposes to its favourite, X: accepted")
        self.play(*mk.set_x({("a", "X"): 2}), run_time=1.2)
        self.next_slide()
        say("b proposes to its favourite, Y: accepted")
        self.play(*mk.set_x({("b", "Y"): 2}), run_time=1.2)
        self.next_slide()

        chain = VGroup()
        ypos = DOWN * 3.35

        def push(tex, col):
            m = M(tex, 34, col)
            if len(chain):
                arr = M(r"\to", 34, MUTED)
                chain.add(arr)
                chain.add(m)
                chain.arrange(RIGHT, buff=0.25).move_to(ypos)
                self.play(FadeIn(arr), FadeIn(m, shift=LEFT * 0.2), chain[:-2].animate.move_to(chain[:-2].get_center()), run_time=0.6)
            else:
                chain.add(m)
                chain.move_to(ypos)
                self.play(FadeIn(m), run_time=0.5)

        marks = VGroup()
        say("c proposes to X, but X is full")
        d = mk.dashed(("c", "X"), GOOD, 6)
        marks.add(d)
        self.play(Create(d), Create(ring(mk.node["X"], FCOL)))
        push("+cX", GOOD)
        self.next_slide()
        say("X prefers c to a: rejects a", FCOL)
        m = mk.mark([("a", "X")], BAD, 12, opacity=0.5)
        marks.add(m)
        self.play(FadeIn(m), Indicate(mk.pref["X"], color=FCOL))
        push("-aX", BAD)
        self.next_slide()
        say("a proposes to its next choice, Y, but Y is full", WCOL)
        d = mk.dashed(("a", "Y"), GOOD, 6)
        marks.add(d)
        self.play(Create(d), Indicate(mk.pref["a"], color=WCOL))
        push("+aY", GOOD)
        self.next_slide()
        say("Y prefers a to b: rejects b", FCOL)
        m = mk.mark([("b", "Y")], BAD, 12, opacity=0.5)
        marks.add(m)
        self.play(FadeIn(m), Indicate(mk.pref["Y"], color=FCOL))
        push("-bY", BAD)
        self.next_slide()
        say("b proposes to its next choice, Z: Z has room, the path ends", WCOL)
        d = mk.dashed(("b", "Z"), GOOD, 6)
        marks.add(d)
        self.play(Create(d), Indicate(mk.pref["b"], color=WCOL))
        push("+bZ", GOOD)
        self.next_slide()

        say("push α = 1   (c only has room for 1)", HL)
        self.play(*mk.set_x({("c", "X"): 1, ("a", "X"): 1, ("a", "Y"): 1, ("b", "Y"): 1, ("b", "Z"): 1}),
                  FadeOut(marks), run_time=2.5)
        rings = [m for m in self.mobjects if isinstance(m, Circle)]
        self.play(*[FadeOut(r) for r in rings], run_time=0.3)
        self.next_slide()
        say("everyone is full or out of options: x is stable", GOOD)
        self.play(*[Indicate(t[1], color=GOOD) for t in mk.tank.values()])
        self.end()


class S20_Fast(Base):
    section = "4 · The algorithm"

    def construct(self):
        h = self.show_header("Why this is fast")
        lt = T("DA, one unit at a time", 28, BAD, weight=BOLD).move_to(LEFT * 3.5 + UP * 2.2)
        rt = T("Iwata–Yokoi", 28, GOOD, weight=BOLD).move_to(RIGHT * 3.5 + UP * 2.2)
        sep = DashedLine(UP * 2.5, DOWN * 0.9, color=LIGHT)
        self.play(FadeIn(lt), FadeIn(rt), Create(sep))

        def mini_chain():
            ds = VGroup(*[Dot(radius=0.11, color=INK) for _ in range(5)]).arrange(RIGHT, buff=0.55)
            sg = VGroup(*[M("+" if i % 2 == 0 else "-", 30, GOOD if i % 2 == 0 else BAD).next_to(ds[i], UP, buff=0.1)
                          for i in range(5)])
            ar = VGroup(*[Arrow(ds[i].get_center(), ds[i + 1].get_center(), buff=0.15, color=MUTED, stroke_width=3)
                          for i in range(4)])
            return VGroup(ds, sg, ar)

        lc = mini_chain().move_to(LEFT * 3.5 + UP * 1.1)
        rc = mini_chain().move_to(RIGHT * 3.5 + UP * 1.1)
        note = T("capacities × 1000", 22, MUTED).move_to(LEFT * 3.5 + UP * 0.3)
        cnt = Integer(0, font_size=48, color=BAD).move_to(LEFT * 3.5 + DOWN * 0.3)
        cl = T("times through the same chain", 22, BAD).next_to(cnt, DOWN, buff=0.1)
        self.play(FadeIn(lc), FadeIn(note), FadeIn(cnt), FadeIn(cl))
        self.play(ChangeDecimalToValue(cnt, 1000), Wiggle(lc, n_wiggles=20), run_time=3, rate_func=linear)
        self.next_slide()
        self.play(FadeIn(rc))
        one = M(r"\alpha = 1000", 48, GOOD).move_to(RIGHT * 3.5 + DOWN * 0.3)
        ol = T("found once, pushed once", 22, GOOD).next_to(one, DOWN, buff=0.1)
        self.play(Indicate(rc, color=GOOD), FadeIn(one), FadeIn(ol))
        self.next_slide()
        res = VGroup(M(r"O(n^3\gamma)", 54, HL),
                     T("n = |E|,   γ = time to compute saturation & exchange capacities", 22),
                     T("as fast as the best known algorithm for polymatroid intersection itself", 22, MUTED)
                     ).arrange(DOWN, buff=0.15)
        box = SurroundingRectangle(res, color=HL, buff=0.25, corner_radius=0.15, stroke_width=3)
        VGroup(res, box).to_edge(DOWN, buff=0.3)
        self.play(Create(box), FadeIn(res))
        self.end()


class S21_End(Base):
    section = ""

    def construct(self):
        h = self.show_header("Takeaways")
        chain = VGroup(*[Dot(radius=0.08, color=INK) for _ in range(4)]).arrange(RIGHT, buff=0.3)
        chain.add(*[Arrow(chain[i].get_center(), chain[i + 1].get_center(), buff=0.1, color=HL,
                          stroke_width=3, max_tip_length_to_length_ratio=0.4) for i in range(3)])
        tank = VGroup(Rectangle(height=0.7, width=0.25, stroke_width=0).set_fill(WCOL, 0.85),
                      Rectangle(height=0.7, width=0.25, color=WCOL, stroke_width=2.5))
        icons = [pent_icon(0.45), tank, chain]
        texts = ["Polymatroids carry matroid ideas from sets to real amounts",
                 "sat & dep say who is full and who competes: enough to define stability",
                 "DA = augmenting paths chosen by preferences → strongly polynomial"]
        rows = VGroup()
        for k, (ic, tx) in enumerate(zip(icons, texts)):
            ic.scale_to_fit_width(min(ic.width, 1.0)).move_to([-6.0, 1.4 - 1.25 * k, 0])
            t = T(tx, 26).next_to(ic, RIGHT, buff=0.5).set_x(-5.2, direction=LEFT)
            rows.add(VGroup(ic, t))
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.2))
            self.next_slide()
        ty = T("Thank you!  Questions?", 40, HL, weight=BOLD).to_edge(DOWN, buff=0.7)
        self.play(Write(ty))
