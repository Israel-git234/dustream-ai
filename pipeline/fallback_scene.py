from __future__ import annotations

FALLBACK_SCENE = '''\
from manim import *


class LessonScene(Scene):
    def construct(self):
        self.camera.background_color = "#1B4D3E"

        title = Text("{title}", color=WHITE, font_size=36).to_edge(UP, buff=0.4)
        kw1 = Text("{kw1}", color=YELLOW, font_size=22)
        kw2 = Text("{kw2}", color=YELLOW, font_size=22)
        kw3 = Text("{kw3}", color=YELLOW, font_size=22)
        keywords = VGroup(kw1, kw2, kw3).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        keywords.to_edge(RIGHT, buff=0.5).shift(DOWN * 0.3)

        axes = Axes(
            x_range=[-2, 3, 1],
            y_range=[-1, 2, 1],
            x_length=5.5,
            y_length=3.5,
            axis_config={{"color": GREY_B, "include_tip": True}},
        ).shift(LEFT * 0.8 + DOWN * 0.2)

        curve = axes.plot(lambda x: 0.3 * x * x - 0.2, x_range=[-1.5, 2.5], color=WHITE)
        dot_a = Dot(axes.c2p(-1, 0.1), color=YELLOW)
        dot_b = Dot(axes.c2p(2, 1.0), color=YELLOW)
        arrow = Arrow(
            axes.c2p(-1, 0.1),
            axes.c2p(2, 1.0),
            buff=0.08,
            color=BLUE,
            stroke_width=3,
        )
        caption = Text("{caption}", color=WHITE, font_size=24).to_edge(DOWN, buff=0.35)

        self.play(Write(title), run_time=1.0)
        self.play(Create(axes), run_time=1.2)
        self.play(Create(curve), run_time=1.5)
        self.play(GrowFromCenter(dot_a), GrowFromCenter(dot_b), run_time=0.8)
        self.play(Create(arrow), run_time=1.0)
        self.play(FadeIn(kw1), FadeIn(kw2), FadeIn(kw3), Write(caption), run_time=1.5)
        self.wait(3)
'''
