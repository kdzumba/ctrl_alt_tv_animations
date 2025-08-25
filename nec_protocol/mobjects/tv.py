from manim import *


class TV(VGroup):
    def __init__(self, width=2, height=1, color=BLUE, fill_color=WHITE,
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
