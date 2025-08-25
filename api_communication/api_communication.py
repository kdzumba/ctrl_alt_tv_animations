from manim import *


class ApiCommunication(Scene):
    def construct(self):
        # Title
        title = Tex(r"API as a Translator", font_size=48).to_edge(UP)
        self.play(Write(title))

        # Person
        person = SVGMobject("assets\\person.svg").scale(0.8)
        person.move_to(LEFT * 2.5)
        self.play(FadeIn(person))

        # API
        api = SVGMobject("assets\\api.svg").scale(0.5).set_color(GREEN)
        api.move_to([0, 0, 0])
        self.add(api)

        # TV
        tv = Rectangle(width=2, height=1, stroke_width=4, stroke_color=BLUE, fill_color=BLACK, fill_opacity=1)
        tv.move_to(RIGHT * 2.5)
        self.add(tv)

        tv_stand = Rectangle(width=1, height=0.1, stroke_width=3, stroke_color=BLUE, fill_color=BLUE, fill_opacity=1)
        tv_stand.next_to(tv, DOWN, buff=0.1)
        self.add(tv_stand)

        # Repeat the ON/OFF sequence
        for _ in range(3):  # change 3 to however many loops you want
            # ON sequence
            on_text = Tex("{\"ON\"}", font_size=20, color=WHITE)
            on_text.next_to(person, RIGHT, buff=0.2)
            self.add(on_text)
            self.play(on_text.animate.move_to(api.get_center()), run_time=2, rate_func=linear)
            self.play(FadeOut(on_text))

            binary_text = Tex("1111", font_size=20, color=GREEN)
            binary_text.next_to(api, RIGHT, buff=0.2)
            self.add(binary_text)
            self.play(binary_text.animate.move_to(tv.get_center()), run_time=2, rate_func=linear)
            self.play(FadeOut(binary_text))
            self.play(tv.animate.set_fill(WHITE, opacity=1), run_time=1)
            self.wait(0.5)

            # OFF sequence
            off_text = Tex("{\"OFF\"}", font_size=20, color=WHITE)
            off_text.next_to(person, RIGHT, buff=0.2)
            self.add(off_text)
            self.play(off_text.animate.move_to(api.get_center()), run_time=2, rate_func=linear)
            self.play(FadeOut(off_text))

            off_hex = Tex("0000", font_size=20, color=GREEN)
            off_hex.next_to(api, RIGHT, buff=0.2)
            self.add(off_hex)
            self.play(off_hex.animate.move_to(tv.get_center()), run_time=2, rate_func=linear)
            self.play(FadeOut(off_hex))
            self.play(tv.animate.set_fill(BLACK, opacity=1), run_time=1)
            self.wait(0.5)
