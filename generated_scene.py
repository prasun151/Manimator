from manim import *

class VLAModels(Scene):
    def construct(self):
        # --- Introduction ---
        title = Text("VLA Models in Robotics", color=TEAL).scale(1.5)
        self.play(Write(title))
        self.wait(2)
        self.play(FadeOut(title))
        self.clear()

        # --- What are VLA Models? ---
        what_are_vla = Text("What are VLA Models?", color=BLUE).scale(1.2)
        self.play(Write(what_are_vla))
        self.wait(1)

        vla_definition = Tex(r"VLA stands for", r"\textbf{Vector Linear Actuator}", r"Models", color=GOLD)
        vla_definition.arrange(RIGHT)
        vla_definition.next_to(what_are_vla, DOWN)
        self.play(Write(vla_definition))
        self.wait(3)

        self.play(FadeOut(what_are_vla, vla_definition))
        self.clear()
        
        # --- Illustration of a simple robot arm with VLA ---
        robot_arm_title = Text("Robot Arm Example", color=BLUE).scale(1.2)
        self.play(Write(robot_arm_title))
        self.wait(1)

        # Robot Arm Components
        base = Rectangle(width=1, height=0.5, color=MAROON).shift(DOWN*2)
        link1 = Rectangle(width=0.1, height=2, color=TEAL)
        link2 = Rectangle(width=0.1, height=2, color=TEAL)

        #VLAs
        vla1 = Line(start=link1.get_top(), end=link2.get_bottom() + UP * 0.5, color=GOLD)
        vla2 = Line(start=base.get_top() + RIGHT*0.5, end=link1.get_bottom() + UP * 0.5, color=GOLD)
        
        arm_group = VGroup(base, link1, link2, vla1, vla2)
        arm_group.move_to(ORIGIN)
        
        link2.next_to(link1, UP, buff=0)

        self.play(Create(base), Create(link1), Create(link2))
        self.play(Create(vla1), Create(vla2))
        self.wait(2)

        # Add labels
        base_label = Text("Base", color=MAROON).scale(0.7).next_to(base, DOWN)
        link1_label = Text("Link 1", color=TEAL).scale(0.7).next_to(link1, LEFT)
        link2_label = Text("Link 2", color=TEAL).scale(0.7).next_to(link2, RIGHT)
        vla1_label = Text("VLA 1", color=GOLD).scale(0.7).next_to(vla1, RIGHT)
        vla2_label = Text("VLA 2", color=GOLD).scale(0.7).next_to(vla2, UP)

        self.play(Write(base_label), Write(link1_label), Write(link2_label), Write(vla1_label), Write(vla2_label))
        self.wait(3)

        #Animate the VLAs extending/retracting
        new_vla1 = Line(start=link1.get_top(), end=link2.get_bottom() + UP * 0.8, color=GOLD)
        new_vla2 = Line(start=base.get_top() + RIGHT*0.5, end=link1.get_bottom() + UP * 0.3, color=GOLD)

        self.play(Transform(vla1, new_vla1), Transform(vla2, new_vla2),
                  link1.animate.shift(UP*0.2), link2.animate.shift(UP*0.4))
        self.wait(2)

        self.play(FadeOut(robot_arm_title, base, link1, link2, vla1, vla2, base_label, link1_label, link2_label, vla1_label, vla2_label))
        self.clear()

        # --- Advantages and Disadvantages ---
        advantages_title = Text("Advantages", color=BLUE).scale(1.2)
        advantages_title.to_edge(UP)
        self.play(Write(advantages_title))

        advantages_list = VGroup(
            Text("Simple control", color=TEAL).scale(0.8),
            Text("High speed", color=TEAL).scale(0.8),
            Text("Compact Design", color=TEAL).scale(0.8)
        ).arrange(DOWN, aligned_edge=LEFT).next_to(advantages_title, DOWN, aligned_edge=LEFT)
        self.play(Write(advantages_list))
        self.wait(3)

        disadvantages_title = Text("Disadvantages", color=BLUE).scale(1.2).next_to(advantages_list, DOWN*3, aligned_edge=LEFT)
        self.play(Write(disadvantages_title))

        disadvantages_list = VGroup(
            Text("Limited workspace", color=TEAL).scale(0.8),
            Text("Accuracy can be affected", color=TEAL).scale(0.8),
        ).arrange(DOWN, aligned_edge=LEFT).next_to(disadvantages_title, DOWN, aligned_edge=LEFT)
        self.play(Write(disadvantages_list))
        self.wait(3)

        self.play(*[FadeOut(mob) for mob in self.mobjects])
        self.clear()

        # --- Applications ---
        applications_title = Text("Applications", color=BLUE).scale(1.2)
        self.play(Write(applications_title))

        applications_list = VGroup(
            Text("Pick-and-place robots", color=TEAL).scale(0.8),
            Text("Delta robots", color=TEAL).scale(0.8),
            Text("Parallel robots", color=TEAL).scale(0.8)
        ).arrange(DOWN).next_to(applications_title, DOWN)
        self.play(Write(applications_list))
        self.wait(3)

        self.play(FadeOut(applications_title, applications_list))
        self.clear()

        # --- Conclusion ---
        conclusion = Text("VLA models offer a simple and effective solution for certain robotic applications.", color=TEAL).scale(0.9)
        self.play(Write(conclusion))
        self.wait(3)
        self.play(FadeOut(conclusion))
        self.clear()