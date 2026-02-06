from manim import *
import numpy as np

# ─────────────────────────────────────────────────────────────────────
#  Color Palette (3Blue1Brown inspired)
# ─────────────────────────────────────────────────────────────────────
BG_COLOR       = "#1b1b2f"
ACCENT_BLUE    = "#4fc3f7"
ACCENT_ORANGE  = "#ffb74d"
ACCENT_GREEN   = "#81c784"
ACCENT_RED     = "#e57373"
ACCENT_YELLOW  = "#fff176"
ACCENT_PURPLE  = "#ce93d8"
SOFT_WHITE     = "#e0e0e0"
DARK_PANEL     = "#252545"

config.background_color = BG_COLOR


# ── Helper: build axes with non-overlapping full labels ──
def build_labeled_axes(x_len=6.5, y_len=5, shift_pos=ORIGIN, font_sz=18, num_font=18):
    """Returns (axes, x_label_mob, y_label_mob) with labels placed OUTSIDE the plot."""
    axes = Axes(
        x_range=[0, 10, 1], y_range=[0, 10, 1],
        x_length=x_len, y_length=y_len,
        axis_config={
            "include_numbers": True,
            "font_size": num_font,
            "color": SOFT_WHITE,
            "include_tip": True,
            "tip_length": 0.15,
        },
    ).move_to(shift_pos)

    x_label = VGroup(
        MathTex("x_1", font_size=font_sz + 4, color=ACCENT_BLUE),
        Text("(Horas de Estudio)", font_size=font_sz - 4, color=ACCENT_BLUE),
    ).arrange(RIGHT, buff=0.1)
    x_label.next_to(axes.x_axis, DOWN, buff=0.35)

    y_label = VGroup(
        MathTex("x_2", font_size=font_sz + 4, color=ACCENT_GREEN),
        Text("(Horas de Sueño)", font_size=font_sz - 4, color=ACCENT_GREEN),
    ).arrange(RIGHT, buff=0.1)
    y_label.next_to(axes.y_axis, UP, buff=0.2)

    return axes, x_label, y_label


# =====================================================================
#  SCENE 1 — INTRO  (0:00 – 0:50)
# =====================================================================
class Intro(Scene):
    def construct(self):
        # ── Particle background effect ──
        np.random.seed(42)
        dots_bg = VGroup(*[
            Dot(point=[np.random.uniform(-7, 7), np.random.uniform(-4, 4), 0],
                radius=0.02, color=ACCENT_BLUE, fill_opacity=np.random.uniform(0.1, 0.4))
            for _ in range(120)
        ])
        self.add(dots_bg)

        # ── UTEC Logo / Title ──
        utec = Text("UTEC", font_size=72, color=ACCENT_BLUE, weight=BOLD)
        ml_text = Text("Machine Learning", font_size=40, color=SOFT_WHITE)
        ml_text.next_to(utec, DOWN, buff=0.3)
        utec_group = VGroup(utec, ml_text)

        self.play(
            FadeIn(utec, shift=UP * 0.5, run_time=1.2),
            FadeIn(ml_text, shift=UP * 0.3, run_time=1.5),
        )
        self.wait(1.5)

        # ── Transform to project title ──
        project_title = Text(
            "Classification Demo",
            font_size=52, color=WHITE, weight=BOLD
        )
        subtitle = Text(
            "KNN  vs  Decision Trees",
            font_size=36, color=ACCENT_ORANGE
        )
        subtitle.next_to(project_title, DOWN, buff=0.4)

        self.play(
            ReplacementTransform(utec_group, project_title, run_time=1.2),
        )
        self.play(FadeIn(subtitle, shift=UP * 0.3))
        self.wait(1)

        # ── Separator line ──
        line = Line(LEFT * 4, RIGHT * 4, color=ACCENT_BLUE, stroke_width=2)
        line.next_to(subtitle, DOWN, buff=0.5)
        self.play(Create(line, run_time=0.8))

        # ── Authors ──
        integrantes_label = Text("Integrantes — Group 6", font_size=22, color=ACCENT_YELLOW)
        integrantes_label.next_to(line, DOWN, buff=0.4)

        names = VGroup(
            Text("Roque Castillo, Franco Nicolas", font_size=20, color=SOFT_WHITE),
            Text("Flores Pascual, Juan Renato", font_size=20, color=SOFT_WHITE),
            Text("Velo Poma, Juan David", font_size=20, color=SOFT_WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        names.next_to(integrantes_label, DOWN, buff=0.3)

        self.play(Write(integrantes_label, run_time=0.7))
        self.play(AnimationGroup(*[FadeIn(n, shift=RIGHT * 0.3) for n in names], lag_ratio=0.25))
        self.wait(2)

        # ── Problem Statement ──
        problem_box = RoundedRectangle(
            corner_radius=0.2, width=11, height=2.8,
            fill_color=DARK_PANEL, fill_opacity=0.85,
            stroke_color=ACCENT_BLUE, stroke_width=2
        ).shift(DOWN * 0.2)

        problem_title = Text("Problema", font_size=28, color=ACCENT_YELLOW)
        problem_title.next_to(problem_box.get_top(), DOWN, buff=0.25)

        problem_desc = Text(
            "¿Aprobará un estudiante basándonos en sus\nHoras de Estudio (x₁) y Horas de Sueño (x₂)?",
            font_size=22, color=SOFT_WHITE, line_spacing=1.3
        )
        problem_desc.next_to(problem_title, DOWN, buff=0.25)

        self.play(
            FadeOut(VGroup(project_title, subtitle, line, integrantes_label, names)),
            run_time=0.8
        )
        self.play(FadeIn(problem_box), Write(problem_title))
        self.play(FadeIn(problem_desc, shift=UP * 0.2))
        self.wait(3)

        # ── Variables visual ──
        x1_icon = VGroup(
            MathTex("x_1", font_size=42, color=ACCENT_BLUE),
            Text("Horas de Estudio", font_size=18, color=SOFT_WHITE)
        ).arrange(DOWN, buff=0.1).shift(LEFT * 3 + DOWN * 2.5)

        x2_icon = VGroup(
            MathTex("x_2", font_size=42, color=ACCENT_GREEN),
            Text("Horas de Sueño", font_size=18, color=SOFT_WHITE)
        ).arrange(DOWN, buff=0.1).shift(RIGHT * 3 + DOWN * 2.5)

        arrow_x = Arrow(x1_icon.get_right(), x2_icon.get_left(), color=ACCENT_ORANGE, buff=0.4)
        y_label = MathTex("y \\in \\{0, 1\\}", font_size=32, color=ACCENT_ORANGE).next_to(arrow_x, UP, buff=0.15)

        self.play(
            FadeIn(x1_icon, shift=UP * 0.3),
            FadeIn(x2_icon, shift=UP * 0.3),
        )
        self.play(GrowArrow(arrow_x), Write(y_label))
        self.wait(3)

        self.play(*[FadeOut(m) for m in self.mobjects])
        self.wait(0.5)


# =====================================================================
#  SCENE 2 — DATA SPACE  (transition)
# =====================================================================
class DataSpace(Scene):
    def construct(self):
        # ── Section header ──
        header = Text("Espacio de Características", font_size=44, color=ACCENT_BLUE, weight=BOLD)
        underline = Line(LEFT * 3.5, RIGHT * 3.5, color=ACCENT_ORANGE, stroke_width=3)
        underline.next_to(header, DOWN, buff=0.15)
        self.play(Write(header), Create(underline))
        self.wait(1)
        self.play(FadeOut(header), FadeOut(underline))

        # ── Build axes — labels placed OUTSIDE plot area ──
        axes, x_label, y_label = build_labeled_axes(
            x_len=7, y_len=5, shift_pos=DOWN * 0.2 + LEFT * 0.3, font_sz=20, num_font=18
        )

        self.play(Create(axes, run_time=1.5), Write(x_label), Write(y_label))

        # ── Data points ──
        aprobados_data = [(8, 7), (7, 6), (9, 5), (6, 8), (7, 4), (8, 8), (6, 7), (9, 6), (7, 7), (8, 5)]
        fallidos_data = [(2, 5), (3, 8), (1, 3), (4, 2), (2, 1), (3, 3), (1, 6), (2, 4), (4, 3), (3, 2)]

        aprobados = VGroup(*[
            Dot(axes.c2p(x, y), radius=0.08, color=ACCENT_BLUE, fill_opacity=0.9)
            for x, y in aprobados_data
        ])
        fallidos = VGroup(*[
            Dot(axes.c2p(x, y), radius=0.08, color=ACCENT_RED, fill_opacity=0.9)
            for x, y in fallidos_data
        ])

        # Legend in upper-right, outside plot
        legend = VGroup(
            VGroup(
                Dot(color=ACCENT_BLUE, radius=0.08),
                Text("Aprobado (y=1)", font_size=18, color=ACCENT_BLUE)
            ).arrange(RIGHT, buff=0.15),
            VGroup(
                Dot(color=ACCENT_RED, radius=0.08),
                Text("Reprobado (y=0)", font_size=18, color=ACCENT_RED)
            ).arrange(RIGHT, buff=0.15),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_corner(UR, buff=0.5)

        legend_box = SurroundingRectangle(legend, color=SOFT_WHITE, buff=0.15, corner_radius=0.1, stroke_width=1)

        self.play(AnimationGroup(*[FadeIn(d, scale=0.5) for d in aprobados], lag_ratio=0.08, run_time=1.5))
        self.play(AnimationGroup(*[FadeIn(d, scale=0.5) for d in fallidos], lag_ratio=0.08, run_time=1.5))
        self.play(FadeIn(legend), Create(legend_box))
        self.wait(1)

        # ── Query point ──
        query = Dot(axes.c2p(5, 6), radius=0.12, color=ACCENT_YELLOW, fill_opacity=1)
        query_glow = Dot(axes.c2p(5, 6), radius=0.25, color=ACCENT_YELLOW, fill_opacity=0.15)
        q_label = MathTex("?", font_size=36, color=ACCENT_YELLOW).next_to(query, UR, buff=0.1)
        q_info = Text("(5, 6)", font_size=18, color=ACCENT_YELLOW).next_to(query, DOWN, buff=0.15)

        self.play(
            FadeIn(query_glow, scale=2),
            FadeIn(query, scale=0.3),
            Write(q_label),
            Write(q_info),
            run_time=1.2
        )
        self.wait(2)

        # ── Explanation text — positioned at very bottom edge, no overlap ──
        explain_box = RoundedRectangle(
            width=9, height=0.7, corner_radius=0.1,
            fill_color=DARK_PANEL, fill_opacity=0.85,
            stroke_color=ACCENT_YELLOW, stroke_width=1
        ).to_edge(DOWN, buff=0.15)
        explain = Text(
            "Estudiante: 5h estudio, 6h sueño — ¿Aprobará?",
            font_size=20, color=ACCENT_YELLOW
        ).move_to(explain_box)
        self.play(FadeIn(explain_box), Write(explain))
        self.wait(3)

        self.play(*[FadeOut(m) for m in self.mobjects])
        self.wait(0.5)


# =====================================================================
#  SCENE 3 — KNN THEORY  (0:50 – 2:00)
# =====================================================================
class KNNTheory(Scene):
    def construct(self):
        # ── Section Title ──
        section = Text("K-Nearest Neighbors", font_size=48, color=ACCENT_BLUE, weight=BOLD)
        tagline = Text("Lazy Learning  ·  Instance-Based", font_size=24, color=ACCENT_ORANGE)
        tagline.next_to(section, DOWN, buff=0.3)
        self.play(Write(section, run_time=1), FadeIn(tagline, shift=UP * 0.2))
        self.wait(1.5)
        self.play(FadeOut(section), FadeOut(tagline))

        # ── Core Idea Panel ──
        idea_title = Text("Idea Central", font_size=30, color=ACCENT_YELLOW, weight=BOLD).to_edge(UP, buff=0.6)
        self.play(Write(idea_title))

        bullets = VGroup(
            Text("•  No tiene fase de entrenamiento explícita", font_size=22, color=SOFT_WHITE),
            Text("•  Almacena todos los ejemplos etiquetados", font_size=22, color=SOFT_WHITE),
            Text("•  Clasifica nuevos puntos por proximidad", font_size=22, color=SOFT_WHITE),
            Text("•  Aproximación local: f(x) se estima con vecinos", font_size=22, color=SOFT_WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(idea_title, DOWN, buff=0.5).shift(LEFT * 1.5)

        for bullet in bullets:
            self.play(FadeIn(bullet, shift=RIGHT * 0.3, run_time=0.6))
            self.wait(0.5)
        self.wait(1)

        # ── Lazy vs Eager diagram ──
        self.play(FadeOut(bullets))

        lazy_box = RoundedRectangle(
            width=4, height=2.5, corner_radius=0.15,
            fill_color="#1a237e", fill_opacity=0.6,
            stroke_color=ACCENT_BLUE, stroke_width=2
        ).shift(LEFT * 3)
        lazy_title = Text("Lazy Learning", font_size=22, color=ACCENT_BLUE, weight=BOLD)
        lazy_title.next_to(lazy_box.get_top(), DOWN, buff=0.2)
        lazy_desc = Text("Almacena datos\nClasifica al consultar\nEj: KNN", font_size=17, color=SOFT_WHITE, line_spacing=1.2)
        lazy_desc.next_to(lazy_title, DOWN, buff=0.2)

        eager_box = RoundedRectangle(
            width=4, height=2.5, corner_radius=0.15,
            fill_color="#4a1a00", fill_opacity=0.6,
            stroke_color=ACCENT_ORANGE, stroke_width=2
        ).shift(RIGHT * 3)
        eager_title = Text("Eager Learning", font_size=22, color=ACCENT_ORANGE, weight=BOLD)
        eager_title.next_to(eager_box.get_top(), DOWN, buff=0.2)
        eager_desc = Text("Construye modelo\nGeneraliza reglas\nEj: SVM, Árboles", font_size=17, color=SOFT_WHITE, line_spacing=1.2)
        eager_desc.next_to(eager_title, DOWN, buff=0.2)

        vs_text = Text("vs", font_size=32, color=ACCENT_YELLOW, weight=BOLD)

        self.play(
            FadeIn(lazy_box), Write(lazy_title), FadeIn(lazy_desc),
            FadeIn(eager_box), Write(eager_title), FadeIn(eager_desc),
            Write(vs_text),
            run_time=1.5
        )
        self.wait(3)

        self.play(FadeOut(VGroup(lazy_box, lazy_title, lazy_desc, eager_box, eager_title, eager_desc, vs_text, idea_title)))

        # ── Distance Metrics ──
        dist_title = Text("Métricas de Distancia", font_size=30, color=ACCENT_YELLOW, weight=BOLD).to_edge(UP, buff=0.6)
        self.play(Write(dist_title))

        euclidean = MathTex(
            r"d_{\text{Euclidean}}(\mathbf{x}_i, \mathbf{x}_q) = \sqrt{\sum_{j=1}^{d} (x_{ij} - x_{qj})^2}",
            font_size=36, color=ACCENT_BLUE
        ).shift(UP * 0.8)
        eucl_label = Text("Distancia Euclídea", font_size=20, color=ACCENT_BLUE).next_to(euclidean, DOWN, buff=0.2)

        manhattan = MathTex(
            r"d_{\text{Manhattan}}(\mathbf{x}_i, \mathbf{x}_q) = \sum_{j=1}^{d} |x_{ij} - x_{qj}|",
            font_size=36, color=ACCENT_GREEN
        ).shift(DOWN * 1.2)
        manh_label = Text("Distancia Manhattan", font_size=20, color=ACCENT_GREEN).next_to(manhattan, DOWN, buff=0.2)

        self.play(Write(euclidean, run_time=1.5), FadeIn(eucl_label))
        self.wait(1.5)
        self.play(Write(manhattan, run_time=1.5), FadeIn(manh_label))
        self.wait(2)

        # ── KNN Algorithm pseudocode — proper math notation ──
        self.play(FadeOut(VGroup(euclidean, eucl_label, manhattan, manh_label, dist_title)))

        algo_title = Text("Algoritmo KNN", font_size=30, color=ACCENT_YELLOW, weight=BOLD).to_edge(UP, buff=0.6)
        self.play(Write(algo_title))

        # Use MathTex where subscripts are needed
        line1 = MathTex(
            r"\text{1. Almacenar conjunto de entrenamiento } D",
            font_size=28, color=SOFT_WHITE
        )
        line2 = MathTex(
            r"\text{2. Para un nuevo punto } x_q \text{:}",
            font_size=28, color=SOFT_WHITE
        )
        line3a = MathTex(
            r"\quad \text{a) Calcular } d(x_i, x_q) \;\; \forall \; x_i \in D",
            font_size=28, color=ACCENT_BLUE
        )
        line3b = MathTex(
            r"\quad \text{b) Seleccionar los } k \text{ vecinos más cercanos}",
            font_size=28, color=ACCENT_BLUE
        )
        line3c = MathTex(
            r"\quad \text{c) Votación de mayoría} \rightarrow \text{clase predicha}",
            font_size=28, color=ACCENT_GREEN
        )
        line4 = MathTex(
            r"\text{3. Retornar } \hat{y} = \arg\max(\text{votos})",
            font_size=28, color=ACCENT_ORANGE
        )

        pseudo = VGroup(line1, line2, line3a, line3b, line3c, line4)
        pseudo.arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(LEFT * 0.5)

        box = SurroundingRectangle(pseudo, color=ACCENT_BLUE, buff=0.3, corner_radius=0.15, stroke_width=1.5)

        self.play(Create(box))
        for step in pseudo:
            self.play(FadeIn(step, shift=RIGHT * 0.3, run_time=0.5))
            self.wait(0.3)
        self.wait(2)

        self.play(*[FadeOut(m) for m in self.mobjects])
        self.wait(0.5)


# =====================================================================
#  SCENE 4 — KNN APPLICATION  (2:00 – 3:15)
# =====================================================================
class KNNApplication(Scene):
    def construct(self):
        # ── Section header ──
        header = Text("KNN: Aplicación Práctica", font_size=40, color=ACCENT_BLUE, weight=BOLD)
        self.play(Write(header))
        self.wait(0.8)
        self.play(header.animate.scale(0.6).to_corner(UL, buff=0.4))

        # ── Build axes with FULL labels, no overlap ──
        axes, x_lab, y_lab = build_labeled_axes(
            x_len=6, y_len=4.5, shift_pos=LEFT * 1.2 + DOWN * 0.4, font_sz=18, num_font=16
        )
        self.play(Create(axes, run_time=1), Write(x_lab), Write(y_lab))

        # ── Data ──
        aprobados_data = [(8, 7), (7, 6), (9, 5), (6, 8), (7, 4), (8, 8), (6, 7), (9, 6), (7, 7), (8, 5)]
        fallidos_data = [(2, 5), (3, 8), (1, 3), (4, 2), (2, 1), (3, 3), (1, 6), (2, 4), (4, 3), (3, 2)]

        all_data = [(x, y, 1) for x, y in aprobados_data] + [(x, y, 0) for x, y in fallidos_data]

        dots = VGroup()
        for x, y, c in all_data:
            color = ACCENT_BLUE if c == 1 else ACCENT_RED
            dots.add(Dot(axes.c2p(x, y), radius=0.07, color=color, fill_opacity=0.9))

        self.play(AnimationGroup(*[FadeIn(d, scale=0.3) for d in dots], lag_ratio=0.05, run_time=1.5))

        # ── Query ──
        qx, qy = 5, 6
        query = Dot(axes.c2p(qx, qy), radius=0.12, color=ACCENT_YELLOW)
        q_label = Text("(5, 6)", font_size=16, color=ACCENT_YELLOW).next_to(query, UR, buff=0.1)
        glow = Dot(axes.c2p(qx, qy), radius=0.3, color=ACCENT_YELLOW, fill_opacity=0.12)

        self.play(FadeIn(glow, scale=2), FadeIn(query, scale=0.3), Write(q_label), run_time=1)
        self.wait(1)

        # ── Distance calculation demo ──
        info_panel = RoundedRectangle(
            width=4.8, height=5.2, corner_radius=0.15,
            fill_color=DARK_PANEL, fill_opacity=0.9,
            stroke_color=ACCENT_BLUE, stroke_width=1.5
        ).to_edge(RIGHT, buff=0.2)
        panel_title = Text("Cálculo de Distancias", font_size=18, color=ACCENT_YELLOW, weight=BOLD)
        panel_title.next_to(info_panel.get_top(), DOWN, buff=0.2)
        self.play(FadeIn(info_panel), Write(panel_title))

        # Compute distances and find 3 nearest
        distances = []
        for x, y, c in all_data:
            d = np.sqrt((x - qx)**2 + (y - qy)**2)
            distances.append((x, y, c, d))
        distances.sort(key=lambda t: t[3])

        # Show top 6 distances
        dist_texts = VGroup()
        for i, (x, y, c, d) in enumerate(distances[:6]):
            label_c = "Apro" if c == 1 else "Repro"
            color = ACCENT_BLUE if c == 1 else ACCENT_RED
            t = Text(f"({x},{y}) → d={d:.2f}  [{label_c}]", font_size=14, color=color)
            dist_texts.add(t)
        dist_texts.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        dist_texts.next_to(panel_title, DOWN, buff=0.3)

        dashed_lines = VGroup()
        for i, dt in enumerate(dist_texts):
            self.play(FadeIn(dt, shift=LEFT * 0.2, run_time=0.4))
            x, y, c, d = distances[i]
            color = ACCENT_BLUE if c == 1 else ACCENT_RED
            dash = DashedLine(
                axes.c2p(qx, qy), axes.c2p(x, y),
                color=color, stroke_width=1.5, dash_length=0.08
            )
            if i < 3:
                self.play(Create(dash, run_time=0.5))
                dashed_lines.add(dash)
            self.wait(0.3)

        self.wait(1)

        # ── Highlight k=3 neighbors with halo + numbering (NO big circle) ──
        k_label = Text("k = 3", font_size=22, color=ACCENT_YELLOW, weight=BOLD)
        k_label.next_to(axes, UP, buff=0.15).shift(RIGHT * 0.5)
        self.play(Write(k_label))

        neighbor_highlights = VGroup()
        for rank, (x, y, c, d) in enumerate(distances[:3]):
            pt = axes.c2p(x, y)
            # Glowing halo
            halo = Circle(radius=0.22, color=ACCENT_YELLOW, stroke_width=2, fill_color=ACCENT_YELLOW, fill_opacity=0.12)
            halo.move_to(pt)
            # Rank number
            num = Text(str(rank + 1), font_size=14, color=ACCENT_YELLOW, weight=BOLD)
            num.next_to(halo, UL, buff=0.02)
            neighbor_highlights.add(halo, num)

        self.play(
            AnimationGroup(*[FadeIn(h) for h in neighbor_highlights], lag_ratio=0.15, run_time=1)
        )
        self.wait(1.5)

        # ── Voting visualization ──
        vote_title = Text("Votación de Mayoría", font_size=18, color=ACCENT_YELLOW, weight=BOLD)
        vote_title.next_to(dist_texts, DOWN, buff=0.35)
        self.play(Write(vote_title))

        votes_1 = sum(1 for _, _, c, _ in distances[:3] if c == 1)
        votes_0 = 3 - votes_1

        v1_bar = Rectangle(width=votes_1 * 0.6, height=0.35, fill_color=ACCENT_BLUE, fill_opacity=0.8, stroke_width=0)
        v0_bar = Rectangle(width=max(votes_0 * 0.6, 0.01), height=0.35, fill_color=ACCENT_RED, fill_opacity=0.8, stroke_width=0)
        v1_label = Text(f"Aprobado: {votes_1}", font_size=14, color=ACCENT_BLUE)
        v0_label = Text(f"Reprobado: {votes_0}", font_size=14, color=ACCENT_RED)

        vote_group = VGroup(
            VGroup(v1_label, v1_bar).arrange(RIGHT, buff=0.15),
            VGroup(v0_label, v0_bar).arrange(RIGHT, buff=0.15),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        vote_group.next_to(vote_title, DOWN, buff=0.2)

        self.play(FadeIn(vote_group, shift=UP * 0.2))
        self.wait(1)

        # ── Result ──
        if votes_1 > votes_0:
            result_text = Text("→ Predicción: APROBADO ✓", font_size=18, color=ACCENT_GREEN, weight=BOLD)
            self.play(query.animate.set_color(ACCENT_BLUE))
        else:
            result_text = Text("→ Predicción: REPROBADO ✗", font_size=18, color=ACCENT_RED, weight=BOLD)
            self.play(query.animate.set_color(ACCENT_RED))

        result_text.next_to(vote_group, DOWN, buff=0.2)
        self.play(Write(result_text), Flash(query, color=ACCENT_GREEN, flash_radius=0.4))
        self.wait(2)

        # ── Curse of Dimensionality warning ──
        self.play(*[FadeOut(m) for m in self.mobjects if m != header])

        warn_title = Text("⚠ Limitaciones de KNN", font_size=30, color=ACCENT_RED, weight=BOLD).to_edge(UP, buff=1)
        self.play(Write(warn_title))

        warnings = VGroup(
            Text("•  Sensible al ruido en los datos", font_size=22, color=SOFT_WHITE),
            Text("•  Maldición de la dimensionalidad", font_size=22, color=ACCENT_ORANGE),
            Text("•  Costoso computacionalmente con muchos datos", font_size=22, color=SOFT_WHITE),
            Text("•  Requiere normalización de features", font_size=22, color=SOFT_WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(warn_title, DOWN, buff=0.5)

        curse_formula = MathTex(
            r"\text{En } d \text{ dimensiones: volumen crece como } r^d",
            font_size=28, color=ACCENT_RED
        ).next_to(warnings, DOWN, buff=0.5)

        for w in warnings:
            self.play(FadeIn(w, shift=RIGHT * 0.3, run_time=0.5))
            self.wait(0.3)
        self.play(Write(curse_formula))
        self.wait(3)

        self.play(*[FadeOut(m) for m in self.mobjects])
        self.wait(0.5)


# =====================================================================
#  SCENE 5 — DECISION TREE THEORY  (3:15 – 4:30)
# =====================================================================
class DecisionTreeTheory(Scene):
    def construct(self):
        # ── Section Title ──
        section = Text("Árboles de Decisión", font_size=48, color=ACCENT_GREEN, weight=BOLD)
        tagline = Text("Entropía  ·  Ganancia de Información", font_size=24, color=ACCENT_ORANGE)
        tagline.next_to(section, DOWN, buff=0.3)
        self.play(Write(section, run_time=1), FadeIn(tagline, shift=UP * 0.2))
        self.wait(1.5)
        self.play(FadeOut(section), FadeOut(tagline))

        # ── What is a Decision Tree ──
        concept_title = Text("Estructura Jerárquica de Decisiones", font_size=28, color=ACCENT_YELLOW, weight=BOLD)
        concept_title.to_edge(UP, buff=0.6)
        self.play(Write(concept_title))

        desc_bullets = VGroup(
            Text("•  Modelo de clasificación supervisado", font_size=20, color=SOFT_WHITE),
            Text("•  Divide datos en subconjuntos cada vez más puros", font_size=20, color=SOFT_WHITE),
            Text("•  Estructura de arriba hacia abajo (top-down)", font_size=20, color=SOFT_WHITE),
            Text("•  Nodos internos = pruebas / Hojas = predicciones", font_size=20, color=SOFT_WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(concept_title, DOWN, buff=0.4).shift(LEFT * 1)

        for b in desc_bullets:
            self.play(FadeIn(b, shift=RIGHT * 0.3, run_time=0.5))
            self.wait(0.3)
        self.wait(1)

        self.play(FadeOut(desc_bullets))

        # ── Information Theory: Entropy ──
        entropy_title = Text("Entropía de Shannon", font_size=28, color=ACCENT_YELLOW, weight=BOLD)
        entropy_title.next_to(concept_title, DOWN, buff=0.3)
        self.play(Write(entropy_title))

        entropy_formula = MathTex(
            r"H(X) = -\sum_{i=1}^{n} p(x_i) \log_2 p(x_i)",
            font_size=40, color=ACCENT_BLUE
        ).next_to(entropy_title, DOWN, buff=0.4)

        entropy_box = SurroundingRectangle(entropy_formula, color=ACCENT_BLUE, buff=0.2, corner_radius=0.1, stroke_width=1.5)

        self.play(Write(entropy_formula, run_time=2), Create(entropy_box))
        self.wait(1.5)

        # ── Entropy interpretation ──
        interp = VGroup(
            Text("H = 0  →  Conjunto puro (una sola clase)", font_size=18, color=ACCENT_GREEN),
            Text("H = 1  →  Máximo desorden (distribución uniforme)", font_size=18, color=ACCENT_RED),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(entropy_box, DOWN, buff=0.3)

        self.play(FadeIn(interp, shift=UP * 0.2))
        self.wait(2)

        # ── Entropy visual: curve ──
        self.play(FadeOut(VGroup(interp, entropy_formula, entropy_box, entropy_title)))

        ent_title = Text("Entropía Binaria", font_size=24, color=ACCENT_YELLOW, weight=BOLD)
        ent_title.next_to(concept_title, DOWN, buff=0.3)
        self.play(Write(ent_title))

        # Axes for entropy curve — labels manually placed OUTSIDE
        ent_axes = Axes(
            x_range=[0, 1, 0.25], y_range=[0, 1.1, 0.25],
            x_length=5, y_length=3,
            axis_config={"include_numbers": True, "font_size": 16, "color": SOFT_WHITE},
        ).shift(DOWN * 0.8)

        ent_x_label = MathTex("p", font_size=24, color=SOFT_WHITE)
        ent_x_label.next_to(ent_axes.x_axis, DOWN, buff=0.3)

        ent_y_label = MathTex("H(p)", font_size=24, color=SOFT_WHITE)
        ent_y_label.next_to(ent_axes.y_axis, UP, buff=0.2)

        def entropy_func(p):
            if p <= 0.001 or p >= 0.999:
                return 0
            return -(p * np.log2(p) + (1 - p) * np.log2(1 - p))

        graph = ent_axes.plot(entropy_func, x_range=[0.01, 0.99], color=ACCENT_BLUE, stroke_width=3)

        self.play(Create(ent_axes), Write(ent_x_label), Write(ent_y_label))
        self.play(Create(graph, run_time=2))

        peak_dot = Dot(ent_axes.c2p(0.5, 1), radius=0.07, color=ACCENT_RED)
        peak_label = Text("Máx desorden", font_size=14, color=ACCENT_RED).next_to(peak_dot, UR, buff=0.1)
        self.play(FadeIn(peak_dot, scale=0.3), Write(peak_label))
        self.wait(2)

        self.play(FadeOut(VGroup(ent_axes, ent_x_label, ent_y_label, graph, peak_dot, peak_label, ent_title)))

        # ── Information Gain ──
        ig_title = Text("Ganancia de Información", font_size=28, color=ACCENT_YELLOW, weight=BOLD)
        ig_title.next_to(concept_title, DOWN, buff=0.3)
        self.play(Write(ig_title))

        ig_formula = MathTex(
            r"IG(S, A) = H(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} H(S_v)",
            font_size=34, color=ACCENT_GREEN
        ).next_to(ig_title, DOWN, buff=0.4)

        ig_box = SurroundingRectangle(ig_formula, color=ACCENT_GREEN, buff=0.2, corner_radius=0.1, stroke_width=1.5)

        self.play(Write(ig_formula, run_time=2), Create(ig_box))
        self.wait(1)

        ig_explain = VGroup(
            Text("Seleccionamos la feature con mayor IG", font_size=18, color=ACCENT_ORANGE),
            Text("= Mayor reducción de incertidumbre", font_size=18, color=SOFT_WHITE),
        ).arrange(DOWN, buff=0.1).next_to(ig_box, DOWN, buff=0.3)
        self.play(FadeIn(ig_explain))
        self.wait(2)

        self.play(FadeOut(VGroup(ig_formula, ig_box, ig_explain, ig_title)))

        # ── Gini Impurity ──
        gini_title = Text("Impureza de Gini", font_size=28, color=ACCENT_YELLOW, weight=BOLD)
        gini_title.next_to(concept_title, DOWN, buff=0.3)
        self.play(Write(gini_title))

        gini_formula = MathTex(
            r"Gini(S) = 1 - \sum_{i=1}^{C} p_i^2",
            font_size=38, color=ACCENT_PURPLE
        ).next_to(gini_title, DOWN, buff=0.4)

        gini_box = SurroundingRectangle(gini_formula, color=ACCENT_PURPLE, buff=0.2, corner_radius=0.1, stroke_width=1.5)

        self.play(Write(gini_formula, run_time=1.5), Create(gini_box))

        gini_explain = Text("Probabilidad de clasificación incorrecta", font_size=18, color=SOFT_WHITE)
        gini_explain.next_to(gini_box, DOWN, buff=0.3)
        self.play(FadeIn(gini_explain))
        self.wait(3)

        self.play(*[FadeOut(m) for m in self.mobjects])
        self.wait(0.5)


# =====================================================================
#  SCENE 6 — DECISION TREE APPLICATION  (4:30 – 5:45)
# =====================================================================
class DecisionTreeApplication(Scene):
    def construct(self):
        # ── Header ──
        header = Text("Árbol de Decisión: Aplicación", font_size=40, color=ACCENT_GREEN, weight=BOLD)
        self.play(Write(header))
        self.wait(0.8)
        self.play(header.animate.scale(0.55).to_corner(UL, buff=0.3))

        # ── Axes with FULL labels, no overlap ──
        axes, x_lab, y_lab = build_labeled_axes(
            x_len=5, y_len=4, shift_pos=LEFT * 3.2 + DOWN * 0.4, font_sz=16, num_font=14
        )
        self.play(Create(axes, run_time=0.8), Write(x_lab), Write(y_lab))

        aprobados_data = [(8, 7), (7, 6), (9, 5), (6, 8), (7, 4), (8, 8), (6, 7), (9, 6), (7, 7), (8, 5)]
        fallidos_data = [(2, 5), (3, 8), (1, 3), (4, 2), (2, 1), (3, 3), (1, 6), (2, 4), (4, 3), (3, 2)]

        ap_dots = VGroup(*[Dot(axes.c2p(x, y), radius=0.06, color=ACCENT_BLUE) for x, y in aprobados_data])
        fa_dots = VGroup(*[Dot(axes.c2p(x, y), radius=0.06, color=ACCENT_RED) for x, y in fallidos_data])
        query = Dot(axes.c2p(5, 6), radius=0.1, color=ACCENT_YELLOW)

        self.play(FadeIn(ap_dots), FadeIn(fa_dots), FadeIn(query, scale=0.3))
        self.wait(0.5)

        # ── Split 1: x1 > 4.5 (vertical) ──
        split_v = DashedLine(
            axes.c2p(4.5, 0), axes.c2p(4.5, 10),
            color=ACCENT_YELLOW, stroke_width=2.5, dash_length=0.1
        )
        split_v_label = MathTex(r"x_1 > 4.5\,?", font_size=20, color=ACCENT_YELLOW)
        split_v_label.next_to(split_v, LEFT, buff=0.08).shift(UP * 1.5)

        self.play(Create(split_v, run_time=1), Write(split_v_label))
        self.wait(1)

        # ── Split 2: x2 > 5 (horizontal, only on right side) ──
        split_h = DashedLine(
            axes.c2p(4.5, 5), axes.c2p(10, 5),
            color=ACCENT_GREEN, stroke_width=2.5, dash_length=0.1
        )
        split_h_label = MathTex(r"x_2 > 5\,?", font_size=20, color=ACCENT_GREEN)
        split_h_label.next_to(split_h, DOWN, buff=0.08).shift(RIGHT * 0.8)

        self.play(Create(split_h, run_time=1), Write(split_h_label))
        self.wait(1)

        # ── Highlight regions ──
        left_region = Rectangle(
            width=axes.c2p(4.5, 0)[0] - axes.c2p(0, 0)[0],
            height=axes.c2p(0, 10)[1] - axes.c2p(0, 0)[1],
            fill_color=ACCENT_RED, fill_opacity=0.08, stroke_width=0
        ).move_to(axes.c2p(2.25, 5))

        # Right-bottom (x1>4.5, x2<=3) — reprobado
        rb_region = Rectangle(
            width=axes.c2p(10, 0)[0] - axes.c2p(4.5, 0)[0],
            height=axes.c2p(0, 3)[1] - axes.c2p(0, 0)[1],
            fill_color=ACCENT_RED, fill_opacity=0.06, stroke_width=0
        ).move_to(axes.c2p(7.25, 1.5))

        # Right-top (x1>4.5, x2>3) — aprobado
        rt_region = Rectangle(
            width=axes.c2p(10, 0)[0] - axes.c2p(4.5, 0)[0],
            height=axes.c2p(0, 10)[1] - axes.c2p(0, 3)[1],
            fill_color=ACCENT_BLUE, fill_opacity=0.08, stroke_width=0
        ).move_to(axes.c2p(7.25, 6.5))

        self.play(FadeIn(left_region), FadeIn(rb_region), FadeIn(rt_region))
        self.wait(1.5)

        # ── Build the tree visually ──
        # Root node
        root = RoundedRectangle(
            width=2.5, height=0.7, corner_radius=0.1,
            fill_color=DARK_PANEL, fill_opacity=0.9,
            stroke_color=ACCENT_YELLOW, stroke_width=2
        ).shift(RIGHT * 3 + UP * 2.5)
        root_text = MathTex(r"x_1 > 4.5\,?", font_size=20, color=ACCENT_YELLOW).move_to(root)

        # Left child (No → Reprobado)
        left_child = RoundedRectangle(
            width=2, height=0.6, corner_radius=0.1,
            fill_color="#4a1a00", fill_opacity=0.7,
            stroke_color=ACCENT_RED, stroke_width=1.5
        ).shift(RIGHT * 1.5 + DOWN * 0)
        left_text = Text("Reprobado", font_size=16, color=ACCENT_RED).move_to(left_child)

        # Right child (Sí → check x2)
        right_child = RoundedRectangle(
            width=2.2, height=0.6, corner_radius=0.1,
            fill_color=DARK_PANEL, fill_opacity=0.9,
            stroke_color=ACCENT_GREEN, stroke_width=1.5
        ).shift(RIGHT * 4.5 + DOWN * 0)
        right_text = MathTex(r"x_2 > 5\,?", font_size=18, color=ACCENT_GREEN).move_to(right_child)

        # Right-Left leaf (No → Reprobado)
        rl_child = RoundedRectangle(
            width=1.8, height=0.5, corner_radius=0.1,
            fill_color="#4a1a00", fill_opacity=0.7,
            stroke_color=ACCENT_RED, stroke_width=1.5
        ).shift(RIGHT * 3.5 + DOWN * 1.5)
        rl_text = Text("Reprobado", font_size=14, color=ACCENT_RED).move_to(rl_child)

        # Right-Right leaf (Sí → Aprobado)
        rr_child = RoundedRectangle(
            width=1.8, height=0.5, corner_radius=0.1,
            fill_color="#0d3320", fill_opacity=0.7,
            stroke_color=ACCENT_GREEN, stroke_width=1.5
        ).shift(RIGHT * 5.5 + DOWN * 1.5)
        rr_text = Text("Aprobado", font_size=14, color=ACCENT_GREEN).move_to(rr_child)

        # Edges
        edge_root_left = Line(root.get_bottom(), left_child.get_top(), color=ACCENT_RED, stroke_width=1.5)
        label_no = Text("No", font_size=14, color=ACCENT_RED).next_to(edge_root_left, LEFT, buff=0.05)

        edge_root_right = Line(root.get_bottom(), right_child.get_top(), color=ACCENT_GREEN, stroke_width=1.5)
        label_yes = Text("Sí", font_size=14, color=ACCENT_GREEN).next_to(edge_root_right, RIGHT, buff=0.05)

        edge_right_rl = Line(right_child.get_bottom(), rl_child.get_top(), color=ACCENT_RED, stroke_width=1.5)
        label_no2 = Text("No", font_size=12, color=ACCENT_RED).next_to(edge_right_rl, LEFT, buff=0.05)

        edge_right_rr = Line(right_child.get_bottom(), rr_child.get_top(), color=ACCENT_GREEN, stroke_width=1.5)
        label_yes2 = Text("Sí", font_size=12, color=ACCENT_GREEN).next_to(edge_right_rr, RIGHT, buff=0.05)

        # Animate tree construction
        self.play(FadeIn(root), Write(root_text))
        self.wait(0.5)
        self.play(
            Create(edge_root_left), Create(edge_root_right),
            Write(label_no), Write(label_yes),
        )
        self.play(
            FadeIn(left_child), Write(left_text),
            FadeIn(right_child), Write(right_text),
        )
        self.wait(0.5)
        self.play(
            Create(edge_right_rl), Create(edge_right_rr),
            Write(label_no2), Write(label_yes2),
        )
        self.play(
            FadeIn(rl_child), Write(rl_text),
            FadeIn(rr_child), Write(rr_text),
        )
        self.wait(1.5)

        # ── Trace path for query (5, 6) ──
        trace_box = RoundedRectangle(
            width=12, height=0.6, corner_radius=0.1,
            fill_color=DARK_PANEL, fill_opacity=0.85,
            stroke_color=ACCENT_YELLOW, stroke_width=1
        ).to_edge(DOWN, buff=0.7)

        trace_text = Text(
            "Estudiante (5, 6):", font_size=16, color=ACCENT_YELLOW
        ).move_to(trace_box).shift(LEFT * 4.2)
        self.play(FadeIn(trace_box), Write(trace_text))

        # Highlight root
        self.play(root.animate.set_stroke(color=WHITE, width=4), run_time=0.5)
        step1 = MathTex(r"x_1=5 > 4.5 \rightarrow \text{Sí} \; \checkmark", font_size=22, color=ACCENT_GREEN)
        step1.next_to(trace_text, RIGHT, buff=0.3)
        self.play(Write(step1))
        self.play(Indicate(edge_root_right, color=WHITE, scale_factor=1.05))
        self.wait(0.5)

        # Highlight right child
        self.play(right_child.animate.set_stroke(color=WHITE, width=4), run_time=0.5)
        step2 = MathTex(r"x_2=6 > 5 \rightarrow \text{Sí} \; \checkmark", font_size=22, color=ACCENT_GREEN)
        step2.next_to(step1, RIGHT, buff=0.3)
        self.play(Write(step2))
        self.play(Indicate(edge_right_rr, color=WHITE, scale_factor=1.05))
        self.wait(0.5)

        # Highlight leaf
        self.play(rr_child.animate.set_stroke(color=WHITE, width=4), run_time=0.5)
        self.play(Flash(rr_child, color=ACCENT_GREEN, flash_radius=0.6))

        result = Text("→ Predicción: APROBADO ✓", font_size=22, color=ACCENT_GREEN, weight=BOLD)
        result.to_edge(DOWN, buff=0.2)
        self.play(Write(result))
        self.play(query.animate.set_color(ACCENT_GREEN))
        self.wait(2)

        # ── Overfitting warning ──
        self.play(*[FadeOut(m) for m in self.mobjects if m != header])

        warn_title = Text("⚠ Limitaciones", font_size=30, color=ACCENT_RED, weight=BOLD).shift(UP * 1.5)
        self.play(Write(warn_title))

        warns = VGroup(
            Text("•  Propenso al overfitting sin poda", font_size=22, color=SOFT_WHITE),
            Text("•  Inestable: pequeños cambios → árbol diferente", font_size=22, color=SOFT_WHITE),
            Text("•  Sensible a outliers", font_size=22, color=SOFT_WHITE),
            Text("•  Solución: Random Forest (ensemble)", font_size=22, color=ACCENT_GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(warn_title, DOWN, buff=0.4)

        for w in warns:
            self.play(FadeIn(w, shift=RIGHT * 0.3, run_time=0.5))
            self.wait(0.3)
        self.wait(3)

        self.play(*[FadeOut(m) for m in self.mobjects])
        self.wait(0.5)


# =====================================================================
#  SCENE 7 — METRICS  (5:45 – 7:00)
# =====================================================================
class Metrics(Scene):
    def construct(self):
        # ── Section Title ──
        section = Text("Evaluación del Modelo", font_size=48, color=ACCENT_PURPLE, weight=BOLD)
        tagline = Text("Matriz de Confusión  ·  Métricas de Clasificación", font_size=24, color=ACCENT_ORANGE)
        tagline.next_to(section, DOWN, buff=0.3)
        self.play(Write(section, run_time=1), FadeIn(tagline, shift=UP * 0.2))
        self.wait(1.5)
        self.play(FadeOut(section), FadeOut(tagline))

        # ── Confusion Matrix ──
        cm_title = Text("Matriz de Confusión", font_size=30, color=ACCENT_YELLOW, weight=BOLD).to_edge(UP, buff=0.5)
        self.play(Write(cm_title))

        # Build a visual confusion matrix — shifted LEFT to make room
        cell_size = 1.2
        matrix_group = VGroup()
        cm_data = [
            [("TP", ACCENT_GREEN, "45"), ("FN", ACCENT_ORANGE, "5")],
            [("FP", ACCENT_ORANGE, "3"), ("TN", ACCENT_GREEN, "47")],
        ]

        for i, row in enumerate(cm_data):
            for j, (label, color, val) in enumerate(row):
                cell = Square(side_length=cell_size, fill_color=color, fill_opacity=0.15, stroke_color=color, stroke_width=2)
                cell.move_to(np.array([(j - 0.5) * cell_size, -(i - 0.5) * cell_size, 0]))

                label_tex = Text(label, font_size=18, color=color, weight=BOLD)
                label_tex.move_to(cell.get_center() + UP * 0.2)

                val_tex = Text(val, font_size=22, color=WHITE, weight=BOLD)
                val_tex.move_to(cell.get_center() + DOWN * 0.2)

                matrix_group.add(cell, label_tex, val_tex)

        # Labels for matrix
        pred_pos = Text("Pred +", font_size=14, color=SOFT_WHITE).next_to(matrix_group, UP, buff=0.12).shift(LEFT * cell_size / 2)
        pred_neg = Text("Pred –", font_size=14, color=SOFT_WHITE).next_to(matrix_group, UP, buff=0.12).shift(RIGHT * cell_size / 2)
        act_pos = Text("Real +", font_size=14, color=SOFT_WHITE).next_to(matrix_group, LEFT, buff=0.12).shift(UP * cell_size / 2)
        act_neg = Text("Real –", font_size=14, color=SOFT_WHITE).next_to(matrix_group, LEFT, buff=0.12).shift(DOWN * cell_size / 2)

        full_matrix = VGroup(matrix_group, pred_pos, pred_neg, act_pos, act_neg)
        # Push matrix far left to avoid overlap with formulas
        full_matrix.shift(LEFT * 4.2 + DOWN * 0.5)

        self.play(AnimationGroup(*[FadeIn(m) for m in matrix_group], lag_ratio=0.1, run_time=1.5))
        self.play(Write(pred_pos), Write(pred_neg), Write(act_pos), Write(act_neg))
        self.wait(1)

        # ── Type I and Type II errors ──
        errors_group = VGroup(
            VGroup(
                Text("Error Tipo I (FP)", font_size=16, color=ACCENT_RED, weight=BOLD),
                Text("Falso Positivo — Falsa alarma", font_size=14, color=SOFT_WHITE),
            ).arrange(DOWN, buff=0.05),
            VGroup(
                Text("Error Tipo II (FN)", font_size=16, color=ACCENT_ORANGE, weight=BOLD),
                Text("Falso Negativo — No detectado", font_size=14, color=SOFT_WHITE),
            ).arrange(DOWN, buff=0.05),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).shift(RIGHT * 3 + UP * 1.5)

        self.play(FadeIn(errors_group, shift=LEFT * 0.3))
        self.wait(1.5)

        # ── Metrics formulas — pushed RIGHT to avoid overlap with matrix ──
        self.play(FadeOut(errors_group))

        accuracy = MathTex(
            r"\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}",
            font_size=26, color=ACCENT_BLUE
        )
        acc_val = MathTex(r"= \frac{45 + 47}{100} = 0.92", font_size=22, color=ACCENT_BLUE)

        precision = MathTex(
            r"\text{Precision} = \frac{TP}{TP + FP}",
            font_size=26, color=ACCENT_GREEN
        )
        prec_val = MathTex(r"= \frac{45}{48} = 0.938", font_size=22, color=ACCENT_GREEN)

        recall = MathTex(
            r"\text{Recall} = \frac{TP}{TP + FN}",
            font_size=26, color=ACCENT_ORANGE
        )
        rec_val = MathTex(r"= \frac{45}{50} = 0.90", font_size=22, color=ACCENT_ORANGE)

        f1 = MathTex(
            r"F_1 = 2 \cdot \frac{\text{Prec} \cdot \text{Rec}}{\text{Prec} + \text{Rec}}",
            font_size=26, color=ACCENT_PURPLE
        )
        f1_val = MathTex(r"= 2 \cdot \frac{0.938 \times 0.90}{1.838} = 0.919", font_size=22, color=ACCENT_PURPLE)

        formulas = VGroup(
            VGroup(accuracy, acc_val).arrange(RIGHT, buff=0.2),
            VGroup(precision, prec_val).arrange(RIGHT, buff=0.2),
            VGroup(recall, rec_val).arrange(RIGHT, buff=0.2),
            VGroup(f1, f1_val).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        # Position formulas clearly to the right of the matrix
        formulas.shift(RIGHT * 2.5 + DOWN * 0.5)

        for formula_group in formulas:
            self.play(Write(formula_group[0], run_time=0.8))
            self.play(FadeIn(formula_group[1], shift=LEFT * 0.3, run_time=0.5))
            self.wait(0.5)

        self.wait(1)

        # ── Why F1? — positioned at very bottom, no overlap ──
        f1_box = RoundedRectangle(
            width=12, height=0.9, corner_radius=0.15,
            fill_color=DARK_PANEL, fill_opacity=0.9,
            stroke_color=ACCENT_PURPLE, stroke_width=2
        ).to_edge(DOWN, buff=0.15)
        f1_text = Text(
            "F1-Score: Media armónica — balance entre Precision y Recall · Ideal para datos desbalanceados",
            font_size=16, color=SOFT_WHITE
        ).move_to(f1_box)

        self.play(FadeIn(f1_box), Write(f1_text))
        self.wait(3)

        self.play(*[FadeOut(m) for m in self.mobjects])
        self.wait(0.5)


# =====================================================================
#  SCENE 8 — COMPARISON  (bonus)
# =====================================================================
class Comparison(Scene):
    def construct(self):
        title = Text("KNN vs Árboles de Decisión", font_size=44, color=WHITE, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.scale(0.7).to_edge(UP, buff=0.4))

        # ── Comparison table ──
        headers = VGroup(
            Text("Criterio", font_size=18, color=ACCENT_YELLOW, weight=BOLD),
            Text("KNN", font_size=18, color=ACCENT_BLUE, weight=BOLD),
            Text("Árbol de Decisión", font_size=18, color=ACCENT_GREEN, weight=BOLD),
        ).arrange(RIGHT, buff=1.5).shift(UP * 2)

        separator = Line(LEFT * 6, RIGHT * 6, color=SOFT_WHITE, stroke_width=0.5).next_to(headers, DOWN, buff=0.15)

        rows_data = [
            ("Tipo", "Lazy Learning", "Eager Learning"),
            ("Entrenamiento", "No requiere (almacena)", "Construye modelo"),
            ("Interpretabilidad", "Baja (caja negra)", "Alta (reglas IF/ELSE)"),
            ("Sensibilidad al ruido", "Alta", "Moderada"),
            ("Escalabilidad", "Baja (costoso)", "Alta"),
            ("Overfitting", "Con k pequeño", "Sin poda"),
            ("Predicción", "Distancias + votación", "Recorrido del árbol"),
        ]

        rows = VGroup()
        for criteria, knn_val, dt_val in rows_data:
            row = VGroup(
                Text(criteria, font_size=15, color=SOFT_WHITE, weight=BOLD),
                Text(knn_val, font_size=15, color=ACCENT_BLUE),
                Text(dt_val, font_size=15, color=ACCENT_GREEN),
            ).arrange(RIGHT, buff=1.5)
            rows.add(row)

        rows.arrange(DOWN, buff=0.2, aligned_edge=LEFT).next_to(separator, DOWN, buff=0.2)

        for row in rows:
            row[0].align_to(headers[0], LEFT)
            row[1].align_to(headers[1], LEFT)
            row[2].align_to(headers[2], LEFT)

        self.play(Write(headers), Create(separator))
        for row in rows:
            self.play(FadeIn(row, shift=RIGHT * 0.2, run_time=0.4))
            self.wait(0.2)

        self.wait(3)

        # ── Both predict APROBADO — text on TWO lines to fit in box ──
        result_box = RoundedRectangle(
            width=10, height=1.4, corner_radius=0.15,
            fill_color=DARK_PANEL, fill_opacity=0.9,
            stroke_color=ACCENT_GREEN, stroke_width=2
        ).to_edge(DOWN, buff=0.3)
        result_text = Text(
            "Ambos modelos predicen: APROBADO\npara el estudiante (5h estudio, 6h sueño)",
            font_size=20, color=ACCENT_GREEN, weight=BOLD, line_spacing=1.2
        ).move_to(result_box)

        self.play(FadeIn(result_box), Write(result_text))
        self.wait(3)

        self.play(*[FadeOut(m) for m in self.mobjects])
        self.wait(0.5)


# =====================================================================
#  SCENE 9 — OUTRO
# =====================================================================
class Outro(Scene):
    def construct(self):
        np.random.seed(99)
        dots_bg = VGroup(*[
            Dot(point=[np.random.uniform(-7, 7), np.random.uniform(-4, 4), 0],
                radius=0.02, color=ACCENT_BLUE, fill_opacity=np.random.uniform(0.1, 0.35))
            for _ in range(100)
        ])
        self.add(dots_bg)

        thanks = Text("Gracias por su atención", font_size=48, color=ACCENT_YELLOW, weight=BOLD)
        self.play(Write(thanks, run_time=1.5))
        self.wait(1)
        self.play(thanks.animate.shift(UP * 1))

        line = Line(LEFT * 4, RIGHT * 4, color=ACCENT_BLUE, stroke_width=2)
        line.next_to(thanks, DOWN, buff=0.4)
        self.play(Create(line))

        group_label = Text("Group 6", font_size=24, color=ACCENT_ORANGE, weight=BOLD)
        group_label.next_to(line, DOWN, buff=0.3)

        names = VGroup(
            Text("Roque Castillo, Franco Nicolas", font_size=20, color=SOFT_WHITE),
            Text("Flores Pascual, Juan Renato", font_size=20, color=SOFT_WHITE),
            Text("Velo Poma, Juan David", font_size=20, color=SOFT_WHITE),
        ).arrange(DOWN, buff=0.12)
        names.next_to(group_label, DOWN, buff=0.3)

        self.play(Write(group_label), AnimationGroup(*[FadeIn(n, shift=UP * 0.2) for n in names], lag_ratio=0.2))
        self.wait(1)

        course = Text("CS3061 — Machine Learning · UTEC 2026", font_size=18, color=ACCENT_BLUE)
        course.next_to(names, DOWN, buff=0.5)
        self.play(FadeIn(course))
        self.wait(3)

        self.play(*[FadeOut(m) for m in self.mobjects])
        self.wait(1)


# =====================================================================
#  COMBINED SCENE — Full video in one render
# =====================================================================
class FullVideo(Scene):
    """
    Renders all scenes sequentially into a single video file.
    Use: manim -pqh main.py FullVideo
    """
    def construct(self):
        Intro.construct(self)
        DataSpace.construct(self)
        KNNTheory.construct(self)
        KNNApplication.construct(self)
        DecisionTreeTheory.construct(self)
        DecisionTreeApplication.construct(self)
        Metrics.construct(self)
        Comparison.construct(self)
        Outro.construct(self)
