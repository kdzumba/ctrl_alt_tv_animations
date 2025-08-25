from manim import *
import numpy as np

from mobjects.tv import TV


class NECProtocol(Scene):
    def construct(self):
        title = Tex("NEC Infrared Communication", font_size=48).to_edge(UP)
        self.play(Write(title))

        remote = SVGMobject("assets/remote.svg").move_to(LEFT * 6).scale(0.2).set_color(GREEN)
        self.add(remote)

        duration = 5  # seconds

        # --- Carrier wave ---
        carrier_freq = 5  # kHz
        carrier_amp = 0.4
        def carrier_square_wave(t):
            return carrier_amp * np.sign(np.sin(2 * np.pi * carrier_freq * t))

        carrier_wave = FunctionGraph(
            carrier_square_wave,
            x_range=[0, duration],
            color=BLUE,
            stroke_width=3,
            use_smoothing=False
        )
        carrier_wave.align_to(LEFT * 4, LEFT)
        carrier_label = Tex("38kHz Carrier Signal", font_size=20)
        carrier_label.next_to(carrier_wave.get_top(), UP, buff=0.2)

        # --- Code wave ---
        code_freq = 0.5  # Hz
        code_amp = 0.4
        def code_square_wave(t):
            return code_amp * np.sign(np.sin(2 * np.pi * code_freq * t))

        code_wave = FunctionGraph(
            code_square_wave,
            x_range=[0, duration],
            color=YELLOW,
            stroke_width=3,
            use_smoothing=False
        )
        code_wave.align_to(carrier_wave.get_left(), LEFT)
        code_wave.next_to(carrier_wave, DOWN, buff=1)
        code_label = Tex("Data / Code Signal", font_size=20)
        code_label.next_to(code_wave.get_top(), UP, buff=0.2)

        # --- Modulated signal ---
        def modulated_signal(t):
            return carrier_square_wave(t) * ((code_square_wave(t) > 0) * 1)

        mod_wave = FunctionGraph(
            modulated_signal,
            x_range=[0, duration],
            color=RED,
            stroke_width=3,
            use_smoothing=False
        )
        mod_wave.align_to(carrier_wave.get_left(), LEFT)
        mod_wave.next_to(code_wave, DOWN, buff=1)
        mod_label = Tex("Transmitted Signal (Carrier $\\times$ Code)", font_size=20)
        mod_label.next_to(mod_wave.get_top(), UP, buff=0.2)

        # --- Group all waves and shift up ---
        all_waves = VGroup(
            carrier_wave, carrier_label,
            code_wave, code_label,
            mod_wave, mod_label
        )
        all_waves.shift(UP * 1)  # shift everything up

        # --- TV to the right ---
        tv = TV().next_to(mod_wave.get_right(), RIGHT, buff=2)

        # --- Arrow from transmitted signal to TV ---
        arrow = Arrow(
            start=mod_wave.get_right(),
            end=tv.get_left(),
            buff=0,
            color=WHITE,
            stroke_width=2
        )

        # --- Play animations ---
        self.play(Create(carrier_wave), Write(carrier_label))
        self.play(Create(code_wave), Write(code_label))
        self.play(Create(mod_wave), Write(mod_label))
        self.play(FadeIn(tv))
        self.play(Create(arrow))

        self.wait(8)