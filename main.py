from manim import *

class ControlViaAPI(Scene):
    def construct(self):
        # Person and TV
        person = SVGMobject("person_icon.svg").scale(1.0)
        tv = SVGMobject("tv_icon.svg").scale(1.5).set_color(BLUE)

        person.to_edge(LEFT)
        tv.to_edge(RIGHT)

        # Initial fuzzy wave (confused signal)
        fuzzy_wave = FunctionGraph(
            lambda x: 0.4 * np.sin(10 * x) + 0.1 * np.sin(50 * x),
            x_range=[-2, 2],
            color=GRAY,
        ).scale(0.7).move_to(ORIGIN)

        # Add person, TV, and fuzzy signal
        self.play(FadeIn(person), FadeIn(tv))
        self.play(Create(fuzzy_wave))
        self.wait(1)

        # Search for API
        magnifying_glass = SVGMobject("magnifying_glass.svg").scale(0.8).next_to(person, UP)
        search_label = Text("Searching for TV's API", font_size=28).next_to(magnifying_glass, UP)

        self.play(FadeIn(magnifying_glass), Write(search_label))
        self.wait(1)

        # Transform fuzzy wave into structured data (e.g., binary stream)
        binary_stream = Text("{  \"command\": \"power_on\"  }", font_size=24).move_to(ORIGIN).set_color(YELLOW)
        self.play(Transform(fuzzy_wave, binary_stream))
        self.wait(1)

        # API document icon
        api_doc = SVGMobject("api_icon.svg").scale(0.8).set_color(GREEN).move_to(ORIGIN)
        self.play(FadeIn(api_doc))
        self.wait(0.5)

        # Arrow from person to TV
        arrow = Arrow(start=person.get_right(), end=tv.get_left(), buff=0.6, color=GREEN, stroke_width=6)
        self.play(FadeOut(fuzzy_wave), FadeOut(binary_stream), FadeIn(api_doc), Create(arrow))
        self.wait(1)

        # TV turns on (highlight)
        highlight = SurroundingRectangle(tv, color=YELLOW, buff=0.2)
        self.play(Create(highlight))
        self.wait(1)

        # End scene
        self.play(FadeOut(search_label), FadeOut(magnifying_glass), FadeOut(api_doc), FadeOut(arrow), FadeOut(highlight))
        self.wait(0.5)
