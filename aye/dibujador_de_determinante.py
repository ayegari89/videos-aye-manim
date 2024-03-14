from manimlib.imports import *


class DibujadorDeDeterminante:

    def __init__(self, vector_matrix):
        self.colors = [get_color("RED"), get_color("PURPLE")]
        self.vector_matrix = vector_matrix
        self.matrix = Matrix(vector_matrix, ['|', '|'])
        self.first_equals_from_det = ""

    def draw(self, scene):
        self.draw_matrix_and_get_equals(scene)

    def draw_matrix_and_get_equals(self, scene):
        scene.play(Write(self.matrix))
        scene.wait()
        first_equals = TexMobject("=").next_to(self.matrix, RIGHT)
        scene.play(Write(first_equals))
        equals_from_det = TexMobject("=")
        equals_from_det.next_to(self.matrix, 6 * DOWN + 2 * LEFT)
        scene.play(ReplacementTransform(first_equals.copy(), equals_from_det))
        self.first_equals_from_det = equals_from_det
