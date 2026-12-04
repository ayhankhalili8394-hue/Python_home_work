from manim import *

class CompleteEvolutionaryStory(Scene):
    def construct(self):
        # --- STAGE SETUP ---
        grid = NumberPlane(
            x_range=[-9, 9, 1],
            y_range=[-5, 5, 1],
            background_line_style={
                "stroke_color": BLUE_D,
                "stroke_width": 1,
                "stroke_opacity": 0.2
            }
        )
        self.add(grid)

        # Colors for emotional storytelling
        COLOR_PROTAG = YELLOW
        COLOR_REJECTING = BLUE
        COLOR_KINDRED = GREEN
        COLOR_DEPRESSED = GRAY

        # --- ACT 1: THE LONELY BEGINNING ---
        triangle = Polygon(
            LEFT*0.8 + DOWN*0.6, RIGHT*0.8 + DOWN*0.6, UP*0.8,
            color=COLOR_PROTAG, fill_opacity=0.8
        ).move_to(LEFT * 6 + DOWN * 2)

        eye = Dot(color=WHITE).scale(0.6)
        eye.move_to(triangle.get_top() + DOWN * 0.3)
        character = VGroup(triangle, eye)

        # Intro animation
        self.play(DrawBorderThenFill(triangle), run_time=1.5)
        self.play(FadeIn(eye), run_time=0.5)
        self.wait(1)

        # Heavy, weary movement using standard smooth rate
        self.play(
            character.animate.shift(RIGHT * 3),
            run_time=3,
            rate_func=smooth
        )
        self.wait(1)

        # --- ACT 2: THE SIX REJECTIONS ---
        # Defining Diamond manually using Polygon to avoid undefined shape errors
        diamond_shape = Polygon(
            UP*1, RIGHT*0.8, DOWN*1, LEFT*0.8,
            color=COLOR_REJECTING, fill_opacity=0.5
        )

        shapes_to_emulate = [
            ("Circle", Circle(radius=0.8, color=COLOR_REJECTING, fill_opacity=0.5)),
            ("Square", Square(side_length=1.4, color=COLOR_REJECTING, fill_opacity=0.5)),
            ("Pentagon", RegularPolygon(n=5, radius=0.9, color=COLOR_REJECTING, fill_opacity=0.5)),
            ("Hexagon", RegularPolygon(n=6, radius=0.9, color=COLOR_REJECTING, fill_opacity=0.5)),
            ("Star", Star(n=5, outer_radius=1, inner_radius=0.4, color=COLOR_REJECTING, fill_opacity=0.5)),
            ("Diamond", diamond_shape)
        ]

        rejection_positions = [
            RIGHT*3 + UP*2,
            RIGHT*4 + DOWN*1,
            RIGHT*2 + UP*3,
            RIGHT*5 + UP*0,
            RIGHT*3 + DOWN*2.5,
            RIGHT*4 + UP*1.5
        ]

        for i, (name, peer_shape) in enumerate(shapes_to_emulate):
            pos = rejection_positions[i]
            peer_shape.move_to(pos)

            # 1. Peer appears
            self.play(FadeIn(peer_shape, scale=0.5), run_time=1)

            # 2. Protagonist approaches timidly
            self.play(
                character.animate.move_to(pos + LEFT*2),
                run_time=2,
                rate_func=there_and_back
            )
            self.wait(0.5)

            # 3. Desperate, painful transformation attempt
            temp_target = peer_shape.copy()
            temp_target.set_color(COLOR_PROTAG)
            
            # Fixed syntax block
            self.play(
                Transform(triangle, temp_target),
                Wiggle(triangle),
                run_time=1.5
            )
            self.wait(1)

            # 4. Rejection
            self.play(
                peer_shape.animate.shift(UP * 1 + RIGHT * 1),
                run_time=1
            )

            # 5. Heartbreak
            current_pos = triangle.get_center()
            heartbroken_triangle = Polygon(
                LEFT*0.8 + DOWN*0.6, RIGHT*0.8 + DOWN*0.6, UP*0.8,
                color=COLOR_DEPRESSED, fill_opacity=0.6
            ).move_to(current_pos)

            self.play(
                Transform(triangle, heartbroken_triangle),
                run_time=1
            )
            # Eye droops down
            self.play(eye.animate.next_to(triangle.get_bottom(), UP * 0.1), run_time=0.3)
            self.wait(1.5)

            # Clean up peer
            self.play(FadeOut(peer_shape), run_time=0.5)

        # Transition out of rejection phase
        self.play(
            character.animate.shift(LEFT * 4 + DOWN * 2),
            run_time=3,
            rate_func=there_and_back
        )
        self.wait(1)

        # --- ACT 3: THE CLIMAX & DISCOVERY ---
        self.play(triangle.animate.rotate(PI/4), run_time=1)
        self.wait(2)

        kindred_group = VGroup()
        for offset in [LEFT*3, ORIGIN, RIGHT*3]:
             kindred = Polygon(
                LEFT*0.8 + DOWN*0.6, RIGHT*0.8 + DOWN*0.6, UP*0.8,
                color=COLOR_KINDRED, fill_opacity=0.9
            ).move_to(RIGHT*6 + DOWN*1 + offset)
             kindred_group.add(kindred)

        self.play(Write(kindred_group), run_time=2)
        self.wait(1)

        self.play(
            kindred_group.animate.move_to(RIGHT*1 + DOWN*1),
            run_time=3,
            rate_func=there_and_back
        )
        self.wait(1)

        # --- ACT 4: BELONGING & RESOLUTION ---
        final_tri = Polygon(
            LEFT*0.8 + DOWN*0.6, RIGHT*0.8 + DOWN*0.6, UP*0.8,
            color=COLOR_PROTAG, fill_opacity=1
        ).move_to(triangle.get_center())

        self.play(
            Transform(triangle, final_tri),
            eye.animate.next_to(triangle.get_top(), DOWN * 0.5),
            run_time=1.5
        )
        
        all_shapes = VGroup(triangle, kindred_group)
        self.play(
            all_shapes.animate.arrange(RIGHT, buff=0.5).move_to(ORIGIN),
            run_time=2
        )
        
        self.play(Rotate(all_shapes, angle=2*PI), run_time=4, rate_func=linear)
        self.wait(2)

        self.play(FadeOut(all_shapes), FadeOut(grid), run_time=2)