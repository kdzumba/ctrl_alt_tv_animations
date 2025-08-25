import sys
import os

from manim import *

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from mobjects.tv import TV


class InfraredCommunication(Scene):
    def construct(self):
        # Title
        title = Tex("Infrared Communication", font_size=48).to_edge(UP)
        self.play(Write(title))

        # Remote rectangle (on the left)
        remote = Rectangle(width=1, height=0.5, stroke_width=2, stroke_color=BLUE, fill_color=BLUE, fill_opacity=0.8)
        remote.move_to(LEFT * 6 + UP * 1)
        self.add(remote)

        # TV starting position (center-right)
        scene_tv = TV()
        scene_tv.move_to(RIGHT * 2.5 + DOWN * 1)
        self.add(scene_tv)
        self.wait(0.5)

        # Infrared beam from remote to TV bottom center
        tv_bottom = scene_tv.get_bottom()
        beam = Line(start=remote.get_right(), end=remote.get_right(), color=RED, stroke_width=4)
        self.add(beam)
        self.play(
            beam.animate.put_start_and_end_on(remote.get_right(), tv_bottom),
            run_time=1.5,
            rate_func=linear
        )
        self.wait(0.3)

        # Animate TV shrinking while moving to bottom-right
        final_tv_pos = RIGHT * 5 + DOWN * 2
        self.play(
            scene_tv.animate.move_to(final_tv_pos).scale(0.7),
            run_time=1.5,
            rate_func=linear
        )
        scene_tv.move_to(final_tv_pos)
        scene_tv.scale(0.7)

        # Remove the beam after it hits the TV
        self.play(FadeOut(beam))

        # Final position and size for the receiver rectangle
        final_pos = LEFT * 4 + DOWN * 1
        final_width = 3
        final_height = 2

        # Lines from TV to rectangle corners
        offsets = [
            np.array([-1, 1, 0]),  # UL
            np.array([1, 1, 0]),  # UR
            np.array([1, -1, 0]),  # DR
            np.array([-1, -1, 0])  # DL
        ]
        lines = VGroup()
        for offset in offsets:
            line = Line(start=tv_bottom, end=tv_bottom, color=YELLOW)
            lines.add(line)
            self.add(line)

        # Animate lines extending to rectangle corners
        self.play(
            *[
                line.animate.put_start_and_end_on(
                    tv_bottom,
                    final_pos + offset * [final_width / 2, final_height / 2, 0]
                )
                for line, offset in zip(lines, offsets)
            ],
            run_time=2,
            rate_func=linear
        )

        # Draw the receiver rectangle after lines finish
        receiver = Rectangle(
            width=final_width,
            height=final_height,
            stroke_width=3,
            stroke_color=GREEN,
            fill_color=BLACK,
            fill_opacity=0.5
        )
        receiver.move_to(final_pos)
        self.play(FadeIn(receiver), run_time=1)

        self.wait(2)
