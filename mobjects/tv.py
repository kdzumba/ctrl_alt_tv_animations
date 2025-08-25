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
        arrow_size = 0.2
        self.arrows = {
            "UP": Triangle(color=YELLOW).scale(arrow_size).next_to(self.tv.get_top(), DOWN, buff=0.1),
            "DOWN": Triangle(color=YELLOW).scale(arrow_size).rotate(PI).next_to(self.tv.get_bottom(), UP, buff=0.1),
            "LEFT": Triangle(color=YELLOW).scale(arrow_size).rotate(PI/2).next_to(self.tv.get_left(), RIGHT, buff=0.1),
            "RIGHT": Triangle(color=YELLOW).scale(arrow_size).rotate(-PI/2).next_to(self.tv.get_right(), LEFT, buff=0.1),
        }

        for arrow in self.arrows.values():
            arrow.set_fill(opacity=0)  # start hidden
            self.add(arrow)
