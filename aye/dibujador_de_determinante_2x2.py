from aye.dibujador_de_determinante import DibujadorDeDeterminante
from aye.dibujador_de_determinante_helpers import to_string_with_parentheses_if_negative
from manimlib.animation.creation import Write
from manimlib.animation.transform import ReplacementTransform
from manimlib.constants import RIGHT, DOWN, LEFT
from manimlib.mobject.svg.tex_mobject import TexMobject


class DibujadorDeDeterminante2x2(DibujadorDeDeterminante):
    def __init__(self, vector_matrix):
        super().__init__(vector_matrix)
        self.cuenta_det = self.get_cuenta_det_2x2()

    def draw(self, scene):
        super().draw(scene)
        self.cuenta_det.next_to(self.first_equals_from_det, RIGHT)
        scene.wait()

        self.move_and_draw_diagonal(scene)
        self.draw_connectors(scene)
        self.move_and_draw_antidiagonal(scene)
        self.draw_missing_connectors(scene)
        scene.wait()

        self.draw_result(scene)
        scene.wait(3)

    def draw_result(self, scene):
        resultado_det = self.resultado_cuenta()
        resultado_det.next_to(self.cuenta_det, RIGHT)
        scene.play(Write(resultado_det))

    def draw_missing_connectors(self, scene):
        scene.add(self.cuenta_det)

    def move_and_draw_antidiagonal(self, scene):
        self.color_anti_diagonal_2x2(scene, self.colors[1])
        scene.play(
            ReplacementTransform(self.matrix.mob_matrix[0, 1].copy(), self.cuenta_det[4]),
            ReplacementTransform(self.matrix.mob_matrix[1, 0].copy(), self.cuenta_det[6]))

    def move_and_draw_diagonal(self, scene):
        self.color_diagonal_2x2(scene, self.colors[0])
        scene.play(ReplacementTransform(self.matrix.mob_matrix[0, 0].copy(), self.cuenta_det[0]),
                   ReplacementTransform(self.matrix.mob_matrix[1, 1].copy(), self.cuenta_det[2]))

    def draw_connectors(self, scene):
        scene.play(Write(self.cuenta_det[1]))
        scene.play(Write(self.cuenta_det[3]))

    def get_cuenta_det_2x2(self, parentesis=False):
        det_elements = list(map(to_string_with_parentheses_if_negative,
                                [self.vector_matrix[0][0], self.vector_matrix[1][1], self.vector_matrix[0][1],
                                 self.vector_matrix[1][0]]))
        central = [det_elements[0], "\\times", det_elements[1], " - ", det_elements[2], "\\times", det_elements[3]]
        if parentesis:
            to_use = ['('] + central + [')']
            start = 1
        else:
            to_use = central
            start = 0
        cuenta_det = TexMobject(*to_use)
        cuenta_det[start + 0].set_color(self.colors[0])
        cuenta_det[start + 2].set_color(self.colors[0])
        cuenta_det[start + 4].set_color(self.colors[1])
        cuenta_det[start + 6].set_color(self.colors[1])
        return cuenta_det

    def color_diagonal_2x2(self, scene, color):
        self.matrix.set_element_color(0, 0, color)
        self.matrix.set_element_color(1, 1, color)
        scene.play(ReplacementTransform(self.matrix, self.matrix))

    def color_anti_diagonal_2x2(self, scene, color):
        self.matrix.set_element_color(0, 1, color)
        self.matrix.set_element_color(1, 0, color)
        scene.play(ReplacementTransform(self.matrix, self.matrix))

    def cuenta(self, multiplicador=1):
        first_sum = self.vector_matrix[0][0] * self.vector_matrix[1][1]
        second_sum = self.vector_matrix[0][1] * self.vector_matrix[1][0]
        result = multiplicador * (first_sum - second_sum)
        resultado_det = TexMobject("(", str(first_sum), " - ", str(second_sum), ") = ", str(result))
        resultado_det[1].set_color(self.colors[0])
        resultado_det[3].set_color(self.colors[1])
        return resultado_det

    def resultado_cuenta(self):
        first_sum = self.vector_matrix[0][0] * self.vector_matrix[1][1]
        second_sum = self.vector_matrix[0][1] * self.vector_matrix[1][0]
        result = first_sum - second_sum
        resultado_det = TexMobject(" = ", str(first_sum), " - ", str(second_sum), " = ", str(result))
        resultado_det[1].set_color(self.colors[0])
        resultado_det[3].set_color(self.colors[1])
        return resultado_det