from manim import *

from mobjects.SVGMobjectWithBackground import SVGMobjectWithBackground
from mobjects.tv import TV
from mobjects.pipe import Pipe


class ClickSequenceTranslation(Scene):
    def construct(self):
        # --- title ---
        title = Tex("Command Sequence Translation", font_size=48).to_edge(UP)
        self.play(Write(title))

        # --- elements ---
        search_icon = SVGMobject("assets/search.svg").set_color(BLUE).scale(0.6)
        translator = SVGMobjectWithBackground(
            "assets/machine_brain.svg", svg_color=GREEN
        ).scale(0.6)
        translator.set_z_index(2)

        mobile_group = VGroup(search_icon, translator).arrange(RIGHT, buff=1)
        mobile_group.move_to(UP * 1 + LEFT * 3)

        # --- Animate Mobile App components ---
        self.play(FadeIn(search_icon), FadeIn(translator))

        mobile_box = SurroundingRectangle(
            mobile_group, color=YELLOW, buff=0.4, corner_radius=0.1, stroke_width=1
        )
        mobile_label = Tex("Mobile App", font_size=28, color=YELLOW).next_to(mobile_box, LEFT)
        self.play(DrawBorderThenFill(mobile_box), Write(mobile_label))

        # --- ESP32 server ---
        mcu_server = SVGMobjectWithBackground(
            "assets/microchip2.svg",
            stroke_width=1,
            z_index=2,
            corner_radius=0.4,
            svg_color=PURPLE,
            width=3.5,
            height=3.5
        ).scale(0.6)
        mcu_server.next_to(mobile_group, DOWN, buff=2)
        self.play(FadeIn(mcu_server))

        esp_group = VGroup(mcu_server.background, mcu_server)
        esp_label = Tex("ESP32 Server", font_size=28, color=ORANGE).next_to(esp_group[0], LEFT)
        self.play(FadeIn(esp_group), Write(esp_label))

        http_start = mobile_box.get_bottom()
        http_end = esp_group[0].get_top()
        http_pipe = Pipe(http_start, http_end, width=0.5, color=PURPLE)
        http_label = Tex("HTTP", font_size=24, color=WHITE).next_to(http_pipe, LEFT)
        self.play(FadeIn(http_pipe), Write(http_label))

        # --- TV ---
        tv = TV(z_index=1).scale(1).next_to(mcu_server, RIGHT, buff=3)
        self.play(FadeIn(tv))

        ir_start = esp_group[0].get_right()
        ir_end = tv.get_left()
        ir_pipe = Pipe(ir_start, ir_end, width=0.5, color=PURPLE, z_index=0)
        ir_label = Tex("NEC Infrared", font_size=24, color=WHITE).next_to(ir_pipe, UP)
        self.play(FadeIn(ir_pipe), Write(ir_label))

        # --- Incoming ESC ---
        search_text = Tex("\"ESC\"", font_size=20, color=WHITE).next_to(search_icon, RIGHT, buff=0.1)
        search_text.set_z_index(1)
        self.add(search_text)
        self.play(search_text.animate.move_to(translator.get_center()), run_time=3, rate_function=linear)
        self.remove(search_text)

        # --- Commands ---
        commands = ["RIGHT", "SELECT", "DOWN", "DOWN", "LEFT", "SELECT", "UP", "DOWN", "SELECT"]

        for cmd in commands:
            cmd_text = Tex(cmd, z_index=0, font_size=16, color=RED).move_to(http_start)
            cmd_text.set_z_index(0)  # lower than boxes
            self.add(cmd_text)

            # Move along HTTP pipe
            self.play(MoveAlongPath(cmd_text, http_pipe.get_path()), run_time=1.5, rate_function=linear)

            # Move to center of MCU server
            mcu_center = mcu_server.get_center()
            self.play(cmd_text.animate.move_to(mcu_center), run_time=0.5, rate_function=linear)

            # Move along NEC IR pipe to TV
            self.play(MoveAlongPath(cmd_text, ir_pipe.get_path()), run_time=1.5, rate_function=linear)
            self.remove(cmd_text)

            # Flash TV arrow
            tv.flash_arrow(cmd, self)

        self.wait(2)
