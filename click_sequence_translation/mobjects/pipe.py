from manim import *


class Pipe(VGroup):
    def __init__(self, start, end, width=0.4, color=RED_C, **kwargs):
        super().__init__(**kwargs)

        # direction vector and perpendicular
        direction = end - start
        direction /= np.linalg.norm(direction)
        perp = np.array([-direction[1], direction[0], 0]) * (width / 2)

        # parallel lines (walls)
        top_line = Line(start + perp, end + perp, color=color, stroke_width=1)
        bottom_line = Line(start - perp, end - perp, color=color, stroke_width=1)

        # circular caps
        radius = width / 2
        start_cap = Circle(radius=radius, color=color, stroke_width=1).move_to(start)
        end_cap = Circle(radius=radius, color=color, stroke_width=1).move_to(end)

        self.add(top_line, bottom_line, start_cap, end_cap)

        # central path for animating objects
        self.center_path = Line(start, end)

    def get_path(self):
        """Return the central line to animate objects along the pipe"""
        return self.center_path
