from manim import *
import numpy as np

class ScalarMultiplicationAssignment(Scene):
    def construct(self):
        # 1. Title Introduction
        self.show_title()
        
        # 2. Main demonstration
        self.vector_demonstration()
        
        # 3. Summary
        self.show_summary()

    def show_title(self):
        """Title aur introduction show karein"""
        title = Text("SCALAR MULTIPLICATION", font_size=60, color=BLUE_B)
        subtitle = Text("of Vectors", font_size=40, color=BLUE_D)
        
        title.move_to(ORIGIN)
        subtitle.next_to(title, DOWN, buff=0.3)
        
        # Animation sequence
        self.play(Write(title), run_time=1.5)
        self.play(Write(subtitle), run_time=1)
        self.wait(1)
        
        # Fade out title
        self.play(FadeOut(title), FadeOut(subtitle))

    def vector_demonstration(self):
        """Main vector demonstration"""
        # Axes create karein
        axes = Axes(
            x_range=[-6, 6, 1],
            y_range=[-4, 4, 1],
            x_length=10,
            y_length=6,
            axis_config={"color": WHITE, "stroke_width": 3},
            tips=True
        )
        
        # Coordinate labels with simple text (LaTeX avoid)
        x_label = Text("X-axis", font_size=24).next_to(axes.x_axis.get_right(), DOWN)
        y_label = Text("Y-axis", font_size=24).next_to(axes.y_axis.get_top(), LEFT)
        
        self.play(Create(axes), Write(x_label), Write(y_label))
        self.wait(0.5)
        
        # Original vector definition
        original_end = np.array([2.0, 1.0, 0.0])
        original_vector = Arrow(
            start=ORIGIN, 
            end=original_end, 
            color=GREEN, 
            buff=0,
            stroke_width=8,
            max_tip_length_to_length_ratio=0.15
        )
        
        # Vector label with dot and text
        dot_at_end = Dot(original_end, color=GREEN, radius=0.06)
        vector_label = Text("Original Vector v", font_size=20, color=GREEN)
        vector_label.next_to(original_end, UP + RIGHT, buff=0.3)
        
        # Coordinates display
        coords_text = Text("Coordinates: (2, 1)", font_size=18, color=GREEN)
        coords_text.to_edge(UP).shift(DOWN * 0.5)
        
        self.play(Write(coords_text))
        self.play(GrowArrow(original_vector), Create(dot_at_end), Write(vector_label))
        self.wait(1)
        
        # Positive scalar multiplication demonstration
        self.show_positive_scalars(axes, original_end, original_vector)
        
        # Negative scalar multiplication demonstration  
        self.show_negative_scalars(axes, original_end, original_vector)
        
        # Cleanup for summary
        self.play(
            FadeOut(axes), FadeOut(x_label), FadeOut(y_label),
            FadeOut(coords_text)
        )

    def show_positive_scalars(self, axes, original_end, original_vector):
        """Positive scalars ka demonstration"""
        positive_title = Text("POSITIVE SCALAR MULTIPLICATION", font_size=30, color=YELLOW)
        positive_title.to_edge(UP)
        self.play(Write(positive_title))
        
        positive_scalars = [
            (0.5, "0.5 × v", ORANGE, "Shorter vector"),
            (2.0, "2 × v", YELLOW, "Double length"), 
            (3.0, "3 × v", GOLD, "Triple length")
        ]
        
        for scalar, label, color, desc in positive_scalars:
            # Calculate new vector
            new_end = original_end * scalar
            new_vector = Arrow(
                ORIGIN, new_end, 
                color=color, 
                buff=0,
                stroke_width=6
            )
            
            # Labels
            vector_label = Text(label, font_size=18, color=color)
            vector_label.next_to(new_end, UP, buff=0.2)
            
            desc_text = Text(desc, font_size=16, color=color)
            desc_text.to_edge(DOWN)
            
            # Animation
            self.play(
                TransformFromCopy(original_vector, new_vector),
                Write(vector_label),
                Write(desc_text)
            )
            self.wait(1.5)
            
            # Temporary highlight
            self.play(new_vector.animate.set_stroke_width(10), run_time=0.3)
            self.play(new_vector.animate.set_stroke_width(6), run_time=0.3)
            
            # Fade out for next iteration
            self.play(FadeOut(new_vector), FadeOut(vector_label), FadeOut(desc_text))
        
        self.play(FadeOut(positive_title))

    def show_negative_scalars(self, axes, original_end, original_vector):
        """Negative scalars ka demonstration"""
        negative_title = Text("NEGATIVE SCALAR MULTIPLICATION", font_size=30, color=RED)
        negative_title.to_edge(UP)
        self.play(Write(negative_title))
        
        negative_scalars = [
            (-0.5, "-0.5 × v", PINK, "Shorter, opposite"),
            (-1.0, "-1 × v", RED, "Same length, opposite"),
            (-2.0, "-2 × v", MAROON, "Double length, opposite")
        ]
        
        for scalar, label, color, desc in negative_scalars:
            # Calculate new vector
            new_end = original_end * scalar
            new_vector = Arrow(
                ORIGIN, new_end,
                color=color,
                buff=0, 
                stroke_width=6
            )
            
            # Labels
            vector_label = Text(label, font_size=18, color=color)
            
            # Position label based on vector direction
            if scalar < 0:
                vector_label.next_to(new_end, DOWN, buff=0.2)
            else:
                vector_label.next_to(new_end, UP, buff=0.2)
                
            desc_text = Text(desc, font_size=16, color=color)
            desc_text.to_edge(DOWN)
            
            # Animation
            self.play(
                TransformFromCopy(original_vector, new_vector),
                Write(vector_label), 
                Write(desc_text)
            )
            self.wait(1.5)
            
            # Highlight effect
            self.play(new_vector.animate.set_stroke_width(10), run_time=0.3)
            self.play(new_vector.animate.set_stroke_width(6), run_time=0.3)
            
            # Fade out
            self.play(FadeOut(new_vector), FadeOut(vector_label), FadeOut(desc_text))
        
        self.play(FadeOut(negative_title))

    def show_summary(self):
        """Final summary show karein"""
        summary_title = Text("SUMMARY: Scalar Multiplication Effects", font_size=35, color=BLUE)
        summary_title.to_edge(UP)
        
        summary_points = VGroup(
            Text("• Positive scalar: Same direction, changes magnitude", font_size=24, color=GREEN),
            Text("• Scalar > 1: Vector becomes longer", font_size=24, color=YELLOW),
            Text("• Scalar between 0-1: Vector becomes shorter", font_size=24, color=ORANGE),
            Text("• Negative scalar: Opposite direction", font_size=24, color=RED),
            Text("• Zero scalar: Vector becomes point (zero vector)", font_size=24, color=WHITE)
        )
        
        # Arrange points vertically
        summary_points.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        summary_points.move_to(ORIGIN)
        
        # Animation sequence
        self.play(Write(summary_title))
        self.wait(0.5)
        
        for point in summary_points:
            self.play(Write(point), run_time=0.8)
        
        self.wait(2)
        
        # Final thank you
        thank_you = Text("Thank You!", font_size=50, color=GOLD)
        self.play(ReplacementTransform(VGroup(summary_title, summary_points), thank_you))
        self.wait(2)

# Additional scene for quick rendering (backup)
class QuickDemo(Scene):
    def construct(self):
        """Quick demonstration agar time kam ho"""
        # Simple axes
        axes = NumberPlane(x_range=[-5,5,1], y_range=[-3,3,1])
        
        # Original vector
        v_orig = Arrow(ORIGIN, [2,1,0], color=GREEN, stroke_width=10)
        label_orig = Text("v", color=GREEN).next_to([2,1,0], UP)
        
        # Scaled vectors
        v_double = Arrow(ORIGIN, [4,2,0], color=YELLOW, stroke_width=8) 
        label_double = Text("2v", color=YELLOW).next_to([4,2,0], UP)
        
        v_negative = Arrow(ORIGIN, [-2,-1,0], color=RED, stroke_width=8)
        label_negative = Text("-v", color=RED).next_to([-2,-1,0], DOWN)
        
        # Animation
        self.play(Create(axes))
        self.play(GrowArrow(v_orig), Write(label_orig))
        self.wait(0.5)
        self.play(GrowArrow(v_double), Write(label_double))
        self.wait(0.5)
        self.play(GrowArrow(v_negative), Write(label_negative))
        self.wait(2)