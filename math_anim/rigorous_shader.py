from manim import *
from pydantic import BaseModel
from typing import Tuple

config.frame_rate = 30
config.pixel_height = 1080
config.pixel_width = 1920
config.background_color = "#0a0a0a"

class ColorSpace(BaseModel):
    r: float
    g: float
    b: float

class FragmentShaderScene(ThreeDScene):
    def construct(self):
        # 1. Coordinate Space Rigor
        axes = ThreeDAxes(
            x_range=[0, 1, 0.2],
            y_range=[0, 1, 0.2],
            z_range=[0, 1, 0.2],
            axis_config={"color": BLUE_D}
        )
        
        # Using Text instead of MathTex to avoid LaTeX/dvisvgm issues
        formula = Text(
            "color = f(st) = [r, g, b]",
            font_size=42,
            font="Monospace"
        ).to_corner(UL)
        
        st_label = Text(
            "st = gl_FragCoord.xy / u_resolution.xy",
            font_size=36,
            color=YELLOW,
            font="Monospace"
        ).next_to(formula, DOWN, aligned_edge=LEFT)

        self.add_fixed_in_frame_mobjects(formula, st_label)
        
        # 3D Grid representing the Screen Space
        grid = NumberPlane(
            x_range=[0, 1, 0.1],
            y_range=[0, 1, 0.1],
            background_line_style={
                "stroke_color": GREY_E,
                "stroke_width": 1,
                "stroke_opacity": 0.5
            }
        )
        
        # Shader Surface (The result of the function)
        shader_surface = Surface(
            lambda u, v: np.array([u, v, 0]),
            u_range=[0, 1],
            v_range=[0, 1],
            resolution=(10, 10),
            should_make_jagged=True,
            fill_opacity=0.8,
        )
        shader_surface.set_fill_by_checkerboard(ORANGE, BLUE, opacity=0.5)

        # Introduction
        self.set_camera_orientation(phi=75 * DEGREES, theta=-45 * DEGREES)
        self.play(Create(axes), Write(formula))
        self.play(FadeIn(grid), Write(st_label))
        self.begin_ambient_camera_rotation(rate=0.1)
        
        # Animation: Mapping a pixel to a color
        pixel_point = Dot3D(point=[0.7, 0.3, 0], color=RED)
        pixel_label = Text("(0.7, 0.3)", font_size=24).next_to(pixel_point, UP)
        
        self.play(FadeIn(pixel_point), Write(pixel_label))
        
        # Pulse animation (Simulating thread execution)
        self.play(pixel_point.animate.scale(2), run_time=0.5)
        self.play(pixel_point.animate.scale(0.5), run_time=0.5)
        
        # Full Surface generation
        self.play(Create(shader_surface), run_time=3)
        self.wait(2)
        self.stop_ambient_camera_rotation()
