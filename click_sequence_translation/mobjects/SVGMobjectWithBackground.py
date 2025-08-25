from manim import *


class SVGMobjectWithBackground(VGroup):
    def __init__(self, svg_path, svg_color=WHITE, background_color=BLACK, padding=0.1, stroke_width=0, width=None,
                 height=None, corner_radius=0, **kwargs):
        super().__init__(**kwargs)

        self.svg = SVGMobject(svg_path, **kwargs)
        self.svg.set_color(svg_color)

        self.background = RoundedRectangle(
            width=width if width else self.svg.width + padding,
            height=height if height else self.svg.height + padding,
            fill_color=background_color,
            fill_opacity=1,
            stroke_width=stroke_width,
            color=ORANGE,
            corner_radius=corner_radius
        )
        self.background.move_to(self.svg.get_center())
        self.add(self.background, self.svg)
