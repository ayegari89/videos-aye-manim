from aye.dibujador_de_determinante import DibujadorDeDeterminante
from aye.dibujador_de_determinante_2x2 import DibujadorDeDeterminante2x2
from manimlib.imports import *
from prueba import Determinante2x2


class DibujadorDeDeterminanteDeMasDe2x2(DibujadorDeDeterminante):
    def __init__(self, vector_matrix):
        super().__init__(vector_matrix)
        self.scale_factor = 1

    def draw(self, scene):
        super().draw(scene)

        raise Exception
        # conectores = [TexMobject("=").scale(0.5), TexMobject("+").scale(0.5), TexMobject("+").scale(0.5)]

        pass

    def scale(self, factor):
        self.scale_factor = factor
        return self

    def dibujos(self, matriz_dibujada):
        objetos_linea = [TexMobject("=").scale(self.scale_factor).next_to(matriz_dibujada, 2 * DOWN + 0.5 * LEFT)]
        res_animaciones = [Write(objetos_linea[0])]

        for i in range(3):
            circle = Circle(color=get_color("PURPLE_A")).surround(matriz_dibujada.mob_matrix[2, i])
            res_animaciones.append(Write(circle))
            res_animaciones.append(FadeOut(circle))
            numerito = matriz_dibujada.mob_matrix[2, i].copy().next_to(objetos_linea[len(objetos_linea) - 1], self.scale_factor * RIGHT)
            if self.vector_matrix[2][i] < 0:
                numerito = TexMobject("(" + str(self.vector_matrix[2][i]) + ")").scale(self.scale_factor).next_to(objetos_linea[len(objetos_linea) - 1], self.scale_factor * RIGHT)

            res_animaciones.append(ReplacementTransform(matriz_dibujada.mob_matrix[2, i].copy(), numerito))
            objetos_linea.append(numerito)
            if self.vector_matrix[2][i] != 0:
                conector = TexMobject("\\times {(-1)}^{3+3}").scale(self.scale_factor).next_to(objetos_linea[len(objetos_linea) - 1], self.scale_factor * RIGHT)
                objetos_linea.append(conector)
                res_animaciones.append(Write(conector))
                vec_subM = [[self.vector_matrix[0][j] for j in range(3) if j!=i], [self.vector_matrix[1][j] for j in range(3) if j!=i]]
                sub_detM = Matrix(vec_subM, ['|', '|']).scale(0.5).next_to(objetos_linea[len(objetos_linea) - 1], self.scale_factor * RIGHT)
                objetos_linea.append(sub_detM)
                sub_detM.set_element_color(0, 0, ORANGE)
                sub_detM.set_element_color(1, 1, ORANGE)

                tachonHorizontal = OverlineHorizontal(VGroup(*matriz_dibujada.mob_matrix[2, :]))
                res_animaciones.append(Write(tachonHorizontal))

                tachonVertical = OverlineVertical(VGroup(*matriz_dibujada.mob_matrix[:, i]))
                res_animaciones.append(Write(tachonVertical))

                res_animaciones.append(self.submatrix_replacement_formula_animation(matriz_dibujada, 2, i, sub_detM))
                res_animaciones.append(FadeOut(Group(tachonHorizontal, tachonVertical)))
            if i < 2:
                conector = TexMobject("+").next_to(objetos_linea[len(objetos_linea) - 1], self.scale_factor * RIGHT).scale(self.scale_factor)
                objetos_linea.append(conector)
                res_animaciones.append(Write(conector))

        eq = TexMobject("=").scale(0.5).next_to(objetos_linea[0], 4 * DOWN)
        objetos_linea.append(eq)
        res_animaciones.append(ReplacementTransform(objetos_linea[0].copy(), eq))
        objetos_linea.append(TexMobject(str(self.vector_matrix[2][2]) + " \\times").scale(self.scale_factor).next_to(eq,self.scale_factor * RIGHT))
        res_animaciones.append(ReplacementTransform(VGroup(objetos_linea[len(objetos_linea)-5], objetos_linea[len(objetos_linea)-4]).copy(),objetos_linea[len(objetos_linea)-1]))

        dibujadorDeterminante2x2 = DibujadorDeDeterminante2x2(vec_subM)
        objetos_linea.append(dibujadorDeterminante2x2.get_cuenta_det_2x2(True).scale(0.5).next_to(objetos_linea[len(objetos_linea)-1], RIGHT*0.5))
        res_animaciones.append(ReplacementTransform(sub_detM.copy(), objetos_linea[len(objetos_linea)-1]))
        eq = TexMobject("= ").scale(0.5).next_to(objetos_linea[0], 6 * DOWN)
        objetos_linea.append(eq)
        res_animaciones.append(Write(eq))
        multiplicador = self.vector_matrix[2][2]
        multiplicador_texObjetct =TexMobject(str(multiplicador),"\\times").scale(0.5).next_to(eq, RIGHT*0.5)
        objetos_linea.append(multiplicador_texObjetct)

        cuenta_final = dibujadorDeterminante2x2.cuenta(multiplicador).scale(0.5).next_to(multiplicador_texObjetct, RIGHT*0.5)
        res_animaciones.append(Write(VGroup(multiplicador_texObjetct, cuenta_final)))

        objetos_linea.append(cuenta_final)

        return (res_animaciones, objetos_linea)

    def submatrix_replacement_formula_animation(self, detM, row, column, sub_detM):
        submatrix = []
        for i in range(detM.mob_matrix.shape[1]):
            for j in range(detM.mob_matrix.shape[1]):
                if i!= row and j !=column:
                     submatrix.append(detM.mob_matrix[i, j].copy())
        return ReplacementTransform(VGroup(*submatrix), sub_detM)
