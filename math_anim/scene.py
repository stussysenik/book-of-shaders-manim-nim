from manim import *
from pydantic import BaseModel

config.frame_rate = 30
config.pixel_height = 1080
config.pixel_width = 1920

class ArchitectureModel(BaseModel):
    name: str
    threads: int
    color: str

class CPUvsGPU(Scene):
    def construct(self):
        cpu_config = ArchitectureModel(name="CPU", threads=4, color="#FF5733")
        gpu_config = ArchitectureModel(name="GPU", threads=64, color="#33FF57")
        
        cpu_title = Text(f"{cpu_config.name}: {cpu_config.threads} Pipes", color=cpu_config.color).shift(UP*3 + LEFT*3)
        gpu_title = Text(f"{gpu_config.name}: {gpu_config.threads} Pipes", color=gpu_config.color).shift(UP*3 + RIGHT*3)
        
        self.play(Write(cpu_title), Write(gpu_title))
        
        cpu_pipes = VGroup(*[Cylinder(radius=0.3, height=4, color=cpu_config.color) for _ in range(cpu_config.threads)])
        cpu_pipes.arrange(RIGHT, buff=0.5).shift(LEFT*3)
        
        gpu_pipes = VGroup(*[Line(UP*2, DOWN*2, stroke_width=2, color=gpu_config.color) for _ in range(gpu_config.threads)])
        gpu_pipes.arrange(RIGHT, buff=0.05).shift(RIGHT*3)
        
        self.play(FadeIn(cpu_pipes), FadeIn(gpu_pipes))
        
        self.wait(2)
