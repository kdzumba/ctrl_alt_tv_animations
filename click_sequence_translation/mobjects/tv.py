from manim import *

class TV(VGroup):
    def __init__(self, width=2, height=1, color=BLUE, fill_color=BLACK,
                 stand_width=1, stand_height=0.1, **kwargs):
        super().__init__(**kwargs)
        self.tv = Rectangle(
            width=width,
            height=height,
            stroke_width=4,
            stroke_color=color,
            fill_color=fill_color,
            fill_opacity=1
        )

        self.stand = Rectangle(
            width=stand_width,
            height=stand_height,
            stroke_width=3,
            stroke_color=color,
            fill_color=color,
            fill_opacity=1
        )

        self.stand.next_to(self.tv, DOWN, buff=0.1)
        self.add(self.tv, self.stand)

        # Navigation arrows inside TV
        arrow_size = 0.1
        self.arrows = {
            "UP": Triangle(color=WHITE).scale(arrow_size).next_to(self.tv.get_center(), UP * 2, buff=0.1),
            "DOWN": Triangle(color=WHITE).scale(arrow_size).rotate(PI).next_to(self.tv.get_center(), DOWN * 2, buff=0.1),
            "LEFT": Triangle(color=WHITE).scale(arrow_size).rotate(PI / 2).next_to(self.tv.get_center(), LEFT * 2, buff=0.1),
            "RIGHT": Triangle(color=WHITE).scale(arrow_size).rotate(-PI / 2).next_to(self.tv.get_center(), RIGHT * 2, buff=0.1),
            "SELECT": Circle(color=WHITE).scale(0.12).move_to(self.tv.get_center()),  # extra for SELECT
        }

        for arrow in self.arrows.values():
            arrow.set_fill(opacity=0)  # start hidden
            self.add(arrow)

    def flash_arrow(self, direction, scene, duration=0.5):
        """Light up the arrow briefly"""
        arrow = self.arrows.get(direction)
        if arrow:
            scene.play(arrow.animate.set_fill(RED, opacity=1), run_time=0.2)
            scene.wait(duration)
            scene.play(arrow.animate.set_fill(opacity=0), run_time=0.2)
