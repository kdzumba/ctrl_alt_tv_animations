from manim import *

class NetflixKeyboardScene(Scene):
    def construct(self):
        # --- Define the keyboard layout as a dict ---
        # Top row: special keys only
        keys = {
            "backspace": (0, 0),
            "X": (0, 1),  # cancel button
            "a": (1, 0),
            "b": (1, 1),
            "c": (1, 2),
            "d": (1, 3),
            "e": (1, 4),
            "f": (1, 5),
            "g": (2, 0),
            "h": (2, 1),
            "i": (2, 2),
            "j": (2, 3),
            "k": (2, 4),
            "l": (2, 5),
            "m": (3, 0),
            "n": (3, 1),
            "o": (3, 2),
            "p": (3, 3),
            "q": (3, 4),
            "r": (3, 5),
            "s": (4, 0),
            "t": (4, 1),
            "u": (4, 2),
            "v": (4, 3),
            "w": (4, 4),
            "x": (4, 5),
            "y": (5, 0),
            "z": (5, 1),
            "1": (5, 2),
            "2": (5, 3),
            "3": (5, 4),
            "4": (5, 5),
            "5": (6, 0),
            "6": (6, 1),
            "7": (6, 2),
            "8": (6, 3),
            "9": (6, 4),
            "0": (6, 5),
            " ": (7, 0),  # spacebar in last row
        }

        # --- Parameters for layout ---
        key_width = 0.6
        key_height = 0.6
        x_spacing = 0.7
        y_spacing = 0.7
        start_x = -2  # top-left starting x
        start_y = 3   # top-left starting y

        key_mobjects = {}

        # --- Create all keys ---
        for key, (row, col) in keys.items():
            # For top row, split the row width equally between the two keys
            if row == 0:
                total_width = 2 * key_width + x_spacing
                key_x = start_x + col * (total_width / 2)
            else:
                key_x = start_x + col * x_spacing

            key_y = start_y - row * y_spacing

            # Make special keys slightly wider
            rect_width = key_width * 1.2 if key in ["backspace", "X", " "] else key_width

            rect = RoundedRectangle(
                width=rect_width,
                height=key_height,
                corner_radius=0.1,
                stroke_color=WHITE,
                fill_color=GRAY,
                fill_opacity=0.5,
            ).move_to(key_x * RIGHT + key_y * UP)

            label = Text(key, font_size=24).move_to(rect.get_center())
            key_mobjects[key] = VGroup(rect, label)

        # --- Animate keys appearing row by row ---
        max_row = max(pos[0] for pos in keys.values())
        for row in range(max_row + 1):
            row_keys = [k for k, pos in keys.items() if pos[0] == row]
            for k in row_keys:
                self.play(FadeIn(key_mobjects[k]), run_time=0.05)

        self.wait(2)
