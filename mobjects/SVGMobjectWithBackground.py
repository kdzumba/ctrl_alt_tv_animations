from manim import *


class SVGMobjectWithBackground(VGroup):
    def __init__(self, svg_path, svg_color=WHITE, background_color=BLACK, padding=0.1, **kwargs):
        super().__init__(**kwargs)

        self.svg = SVGMobject(svg_path, **kwargs)
        self.svg.set_fill(svg_color, opacity=1)
        self.svg.set_stroke(svg_color, width=1)

        if not width:
            width = self.svg.width + padding
        if not height:
            height = self.svg.height + padding

        self.background = Rectangle(
            width=width,
            height=height,
            fill_color=background_color,
            fill_opacity=1,
            stroke_width=0
        )
        self.background.move_to(self.svg.get_center())
        self.add(self.background, self.svg)
