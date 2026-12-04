from manim import *

class SquareToCircleTransformation(Scene):
    def construct(self):
        # 1. Create geometric shapes and style them
        square = Square(side_length=2, color=BLUE, fill_opacity=0.4)
        circle = Circle(radius=1.2, color=RED, fill_opacity=0.4)
        
        # Position the square to the left initially
        square.shift(LEFT * 2)
        circle.shift(RIGHT * 2)

        # 2. Display the square on screen
        self.play(Create(square), run_time=1)
        self.wait(0.5)

        # 3. Rotate the square
        self.play(Rotate(square, angle=PI / 4), run_time=1)

        # 4. Transform the square into the circle
        self.play(Transform(square, circle), run_time=1.5)
        
        # 5. Fade everything out
        self.play(FadeOut(square), run_time=1)