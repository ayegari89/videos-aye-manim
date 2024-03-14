from aye.dibujador_de_determinante_constructor import get_dibujador_de_matriz_para_matriz
from prueba import *


class PropiedadesDeterminante(Scene):
    def construct(self):
        self.prop1()
        self.prop2()
        self.prop3()
        number_4a = self.prop4a()
        number_4b = self.prop4b(number_4a)
        self.prop4c(number_4b)
        self.prop5()
        self.prop6()
        self.prop7()

    def prop1(self):
        title_name = TextMobject("\\textbf{Propiedades del determinante}")
        title_name.set_color(get_color("GREEN")).scale(1.5)
        self.play(Write(title_name))
        self.play(FadeOut(title_name))

        number_2 = TextMobject("\\textbf{1}")
        number_2.scale(3).set_color(get_color("PINK"))

        self.play(
            number_2.scale, 0.25,
            number_2.move_to, RIGHT * 6.75 + UP * 3.5,
            run_time=0.5)
        prop = [TextMobject("\\textbf{Si $A \\in {\mathbb{R}}^{n x n}$ y  $A^t$ la matriz transpuesta}").set_color(
            get_color("YELLOW")).scale(0.9),
                TextMobject("\\textbf{ entonces $det(A^t) = det(A)$}").set_color(get_color("YELLOW")).scale(0.9)]
        prop[1].next_to(prop[0], DOWN)
        self.play(
            prop[0].move_to, UP * 3,
            prop[1].move_to, UP * 2,
            run_time=3)
        vec_M = [[1, 0, 3], [4, 5, 6], [7, 8, 9]]
        detM = Matrix(vec_M, ['|', '|']).scale(0.5)
        matrix_det = TexMobject("Det(A) ", "=").scale(0.5)
        matrix_det.shift(6 * LEFT)
        self.play(Write(matrix_det))
        detM.next_to(matrix_det, RIGHT)
        self.play(Write(detM))
        detM.set_row_color(0, get_color("YELLOW"))
        detM.set_row_color(1, get_color("PURPLE"))
        detM.set_row_color(2, get_color("RED"))
        self.play(ReplacementTransform(detM, detM))
        self.wait()

        vec_Mt = [[1, 4, 7], [0, 5, 8], [3, 6, 9]]
        detMt = Matrix(vec_Mt, ['|', '|']).scale(0.5)
        detMt.set_column_color(0, get_color("YELLOW"))
        detMt.set_column_color(1, get_color("PURPLE"))
        detMt.set_column_color(2, get_color("RED"))
        matrix_det2 = TexMobject("Det(A^t)", "=").scale(0.5)
        matrix_det2.next_to(detM, RIGHT * 3)
        detMt.next_to(matrix_det2, RIGHT * 0.5)
        self.play(Write(matrix_det2))
        self.play(Write(detMt.get_brackets()))
        self.play(ReplacementTransform(detM.get_row(0).copy(), detMt.get_column(0)))
        self.play(ReplacementTransform(detM.get_row(1).copy(), detMt.get_column(1)))
        self.play(ReplacementTransform(detM.get_row(2).copy(), detMt.get_column(2)))

        for i in range(3):
            circleM = Circle(color=get_color("PURPLE_A"))
            circleM.surround(detM.mob_matrix[0, i])

            circleMt = Circle(color=get_color("PURPLE_A"))
            circleMt.surround(detMt.mob_matrix[i, 0])
            self.play(Write(VGroup(circleM, circleMt)))
            self.wait(2)

            tachonHorizontalM = OverlineHorizontal(detM.get_row(0))
            tachonVerticalMt = OverlineVertical(detMt.get_column(0))
            self.play(Write(VGroup(tachonHorizontalM, tachonVerticalMt)))
            self.wait(2)

            tachonVerticalM = OverlineVertical(detM.get_column(i))
            tachonHorizontalMt = OverlineHorizontal(detMt.get_row(i))
            self.play(Write(VGroup(tachonVerticalM, tachonHorizontalMt)))
            self.wait(2)

            self.play(FadeOut(
                Group(circleM, tachonHorizontalM, tachonVerticalM, circleMt, tachonHorizontalMt, tachonVerticalMt)))
        self.play(FadeOut(VGroup(number_2, *prop, matrix_det, detM, matrix_det2, detMt)))

    def prop2(self):

        number_1 = TextMobject("\\textbf{2}")
        number_1.scale(3).set_color(get_color("PINK"))

        self.play(
            number_1.scale, 0.25,
            number_1.move_to, RIGHT * 6.75 + UP * 3.5,
            run_time=0.5)
        prop_1 = TextMobject(
            "\\textbf{Si $A \\in {\mathbb{R}}^{n x n}$ contiene una fila de ceros, entonces $det(A) = 0$}").set_color(
            get_color("YELLOW")).scale(0.9)
        self.play(
            prop_1.move_to, UP * 3,
            run_time=4)

        vec_M = [[1, 0, 3], [0, 0, 0], [7, 8, 9]]

        matrix_det, detM = Determinante2x2.det_presentatition(self, vec_M, 1, False, 6 * LEFT + 2 * UP)
        conectores = [TexMobject("=").scale(0.5), TexMobject("+").scale(0.5), TexMobject("+").scale(0.5)]
        conectores[0].next_to(matrix_det[1], 6 * DOWN)

        self.play(ReplacementTransform(matrix_det[1].copy(), conectores[0]))

        cuenta_det = [TexMobject("0").scale(0.5),
                      TexMobject("0").scale(0.5),
                      TexMobject("0").scale(0.5)]

        cuenta_det[0].next_to(conectores[0], 0.5 * RIGHT)
        conectores[1].next_to(cuenta_det[0], 0.5 * RIGHT)
        cuenta_det[1].next_to(conectores[1], 0.5 * RIGHT)
        conectores[2].next_to(cuenta_det[1], 0.5 * RIGHT)
        cuenta_det[2].next_to(conectores[2], 0.5 * RIGHT)

        for i in range(3):
            if i != 0:
                self.play(Write(conectores[i]))
            to_work = cuenta_det[i]
            circle = Circle(color=get_color("PURPLE_A"))
            circle.surround(detM.mob_matrix[1, i])
            self.play(Write(circle))

            self.play(ReplacementTransform(detM.mob_matrix[1, i].copy(), to_work[0]))
            self.play(FadeOut(circle))

        cuenta_fin = TexMobject("= 0").scale(0.5)
        cuenta_fin.next_to(cuenta_det[2], 0.5 * RIGHT)
        self.play(Write(cuenta_fin))
        self.wait(2)
        prop_2 = TextMobject(
            "\\textbf{Si $A \\in {\mathbb{R}}^{n x n}$ contiene una columna de ceros, entonces $det(A) = 0$}").set_color(
            get_color("YELLOW")).scale(0.9).move_to(2 * DOWN)
        self.play(Write(prop_2))
        self.wait()
        self.play(FadeOut(VGroup(number_1, prop_1, *matrix_det, detM, *cuenta_det, cuenta_fin, *conectores, prop_2)))

    def prop3(self):
        number_2 = TextMobject("\\textbf{3}")
        number_2.scale(3).set_color(get_color("PINK"))

        self.play(
            number_2.scale, 0.25,
            number_2.move_to, RIGHT * 6.75 + UP * 3.5,
            run_time=0.5)
        prop = [TextMobject("\\textbf{Si $A \\in {\mathbb{R}}^{n x n}$ es una matriz triangular,}").set_color(
            get_color("YELLOW")).scale(0.9),
                TextMobject("\\textbf{entonces $det(A)$ es el producto de los elementos de la diagonal}").set_color(
                    get_color("YELLOW")).scale(0.9)]
        prop[1].next_to(prop[0], DOWN)
        self.play(
            prop[0].move_to, UP * 3,
            prop[1].move_to, UP * 2,
            run_time=3.5)

        vec_M = [[1, 4, 7], [0, 5, 8], [0, 0, 9]]
        vec_Mt = [[1, 0, 0], [4, 5, 0], [7, 8, 9]]
        vec_D = [[1, 0, 0], [0, 5, 0], [0, 0, 9]]

        detM = Matrix(vec_M, ['|', '|']).scale(0.5)
        detM.set_row_color(0, get_color("ORANGE"))
        detM.set_element_color(1, 1, get_color("ORANGE"))
        detM.set_element_color(1, 2, get_color("ORANGE"))
        detM.set_element_color(2, 2, get_color("ORANGE"))
        detM.shift(3 * LEFT)

        detMt = Matrix(vec_Mt, ['|', '|']).scale(0.5)
        detMt.set_column_color(0, get_color("ORANGE"))
        detMt.set_element_color(1, 1, get_color("ORANGE"))
        detMt.set_element_color(2, 1, get_color("ORANGE"))
        detMt.set_element_color(2, 2, get_color("ORANGE"))
        detMt.next_to(detM, RIGHT * 6)

        detD = Matrix(vec_D, ['|', '|']).scale(0.5)
        detD.set_element_color(0, 0, get_color("ORANGE"))
        detD.set_element_color(1, 1, get_color("ORANGE"))
        detD.set_element_color(2, 2, get_color("ORANGE"))
        detD.next_to(detMt, RIGHT * 6)

        self.play(Write(detM))
        triangular_superior = TextMobject("Triangular superior").next_to(detM, DOWN).scale(0.5)

        self.play(Write(triangular_superior))
        self.wait(3)
        self.play(Write(detMt.get_brackets()))

        self.play(ReplacementTransform(detM.get_row(0).copy(), detMt.get_column(0)))
        self.play(ReplacementTransform(detM.get_row(1).copy(), detMt.get_column(1)))
        self.play(ReplacementTransform(detM.get_row(2).copy(), detMt.get_column(2)))
        triangular_inferior = TextMobject("Triangular inferior").next_to(detMt, DOWN).scale(0.5)
        self.play(Write(triangular_inferior))
        self.wait()

        self.play(Write(detD))
        diagonal = TextMobject("Diagonal").next_to(detD, DOWN).scale(0.5)
        self.play(Write(diagonal))
        self.wait(3)
        matrix_det2 = TexMobject("Det(A) ", "=", ).scale(0.5).next_to(detM, LEFT * 0.5)
        matrix_det = TexMobject("Det(A) ", "=", ).scale(0.5).next_to(matrix_det2, 6 * DOWN)
        self.play(Write(matrix_det2))
        self.play(ReplacementTransform(matrix_det2.copy(), matrix_det))

        cuenta = TexMobject("1", "\\times", "(-1)^{1+1}", "\\times", "+", "0", "+", "0").scale(0.5).next_to(matrix_det,
                                                                                                            RIGHT * 0.5)

        vec_subM = [[5, 8], [0, 9]]
        sub_detM = Matrix(vec_subM, ['|', '|']).scale(0.5)
        sub_detM.next_to(cuenta[3], 0.5 * RIGHT)
        sub_detM.set_element_color(0, 0, ORANGE)
        sub_detM.set_element_color(1, 1, ORANGE)

        cuenta[4].next_to(sub_detM, 0.5 * RIGHT)
        cuenta[5].next_to(cuenta[4], 0.5 * RIGHT)
        cuenta[6].next_to(cuenta[5], 0.5 * RIGHT)
        cuenta[7].next_to(cuenta[6], 0.5 * RIGHT)
        cuenta[0].set_color(ORANGE)
        detM.set_column_color(0, YELLOW)
        self.play(ReplacementTransform(detM, detM))
        self.wait(3)
        for i in range(3):
            circle = Circle(color=PURPLE_A)
            circle.surround(detM.mob_matrix[i, 0])
            self.play(Write(circle))
            if i == 0:
                self.play(ReplacementTransform(detM.mob_matrix[0, 0].copy(), cuenta[0]))
                self.play(Write(cuenta[1]))
                t_s = TextMobject("$a_{1,1}$").scale(0.4)
                t_s.next_to(detM.mob_matrix[0, 0], UP)
                self.play(Write(t_s))
                self.wait(2)

                self.play(ReplacementTransform(t_s, cuenta[2]))
            else:
                self.play(Write(cuenta[2 * i + 2]))
                self.play(ReplacementTransform(detM.mob_matrix[i, 0].copy(), cuenta[2 * i + 3]))
            tachonHorizontal = OverlineHorizontal(VGroup(*detM.mob_matrix[i, :]))
            self.play(Write(tachonHorizontal))

            tachonVertical = OverlineVertical(VGroup(*detM.mob_matrix[:, 0]))
            self.play(Write(tachonVertical))
            self.wait()
            if i == 0:
                self.play(Write(cuenta[3]))
                Determinante2x2.submatrix_replacement_formula(self, detM, 0, 0, sub_detM)
                self.wait()
                self.play(FadeOut(t_s))

            self.play(FadeOut(Group(circle, tachonHorizontal, tachonVertical)))

        eq = TexMobject("=").scale(0.5)
        cuenta2 = TexMobject("1", "\\times", "5", "\\times", "9").scale(0.5)
        eq.next_to(matrix_det[1], 4 * DOWN)
        cuenta2.next_to(eq, 0.5 * RIGHT)
        cuenta2[0].set_color(ORANGE)
        cuenta2[2].set_color(ORANGE)
        cuenta2[4].set_color(ORANGE)
        detM.set_column_color(0, WHITE)
        detM.set_element_color(0, 0, ORANGE)
        self.play(ReplacementTransform(detM, detM))
        self.play(ReplacementTransform(matrix_det[1].copy(), eq))
        self.play(ReplacementTransform(cuenta[0].copy(), cuenta2[0]))
        self.play(Write(cuenta2[1]))
        self.play(ReplacementTransform(sub_detM.copy(), VGroup(cuenta2[2], cuenta2[3], cuenta2[4])))

        self.play(FadeOut(
            VGroup(number_2, *prop, detM, detMt, detD, triangular_superior, triangular_inferior, diagonal, sub_detM,
                   cuenta, matrix_det, matrix_det2, cuenta2, eq)))

    def prop4a(self):
        number_2 = TextMobject("\\textbf{4}")
        number_2.scale(3).set_color(get_color("PINK"))

        self.play(
            number_2.scale, 0.25,
            number_2.move_to, RIGHT * 6.75 + UP * 3.5,
            run_time=0.5)

        title_name = [TextMobject("\\textbf{¿Qué pasa con el determinante y}").set_color(get_color("GREEN")).scale(1.5),
                      TextMobject("\\textbf{las operaciones permitidas}").set_color(get_color("GREEN")).scale(1.5),
                      TextMobject("\\textbf{en la triangulación de matrices?}").set_color(get_color("GREEN")).scale(
                          1.5)]
        title_name[1].next_to(title_name[0], DOWN)
        title_name[2].next_to(title_name[1], DOWN)
        self.play(Write(VGroup(*title_name)))
        self.wait()
        self.play(FadeOut(VGroup(*title_name)))
        number_4a = TextMobject("\\textbf{4.a}").set_color(get_color("PINK")).move_to(RIGHT * 6.75 + UP * 3.5)

        self.play(
            ReplacementTransform(number_2, number_4a))

        prop = [TextMobject(
            "\\textbf{Si $A'$ es la matriz que se obtiene cuando una sola fila de $A$ se multiplica por una constante k ,}").set_color(
            YELLOW).scale(0.9),
                TextMobject("\\textbf{entonces $det(A') = k det(A)$}").set_color(YELLOW).scale(0.9)]
        prop[1].next_to(prop[0], DOWN)
        self.play(
            prop[0].move_to, UP * 2.8,
            prop[1].move_to, UP * 2,
            run_time=3)
        self.wait()

        vec_M = [[1, 0, 3], [4, 5, 6], [0, 0, -5]]
        vec_M2 = [[1, 0, 3], [-8, -10, -12], [0, 0, -5]]

        self.dibujarMatricesYSusDeterminantes(vec_M, vec_M2, TexMobject("= -2 \cdot Det(A)"),
                                              lambda detM, detM2, matrix_name, matrix_name2:
                                              self.dibujarMatrices(detM, detM2, matrix_name,
                                                                   matrix_name2, TexMobject("-2 \\cdot F_2")))

        prop2 = [TextMobject(
            "\\textbf{Si $A'$ es la matriz que se obtiene cuando una sola ", "columna",
            " de $A$ se multiplica por una constante k ,}").set_color(
            YELLOW).scale(0.8),
                 TextMobject("\\textbf{entonces $det(A') = k det(A)$}").set_color(YELLOW).scale(0.9)]
        prop2[0][1].set_color(RED)
        prop2[1].next_to(prop2[0], DOWN)
        self.play(
            prop2[0].move_to, UP * 1.2,
            prop2[1].move_to, UP * 0.4,
            run_time=3)
        self.wait()
        self.play(FadeOut(VGroup(*prop, *prop2)))
        return number_4a

    def dibujarMatricesYSusDeterminantes(self, vec_M, vec_M2, relacion, dibujarMatrices):
        matrix_name = TexMobject("Det(A) =").scale(0.5)
        detM = Matrix(vec_M, ['|', '|']).scale(0.5)
        matrix_name2 = TexMobject("Det(A') =").scale(0.5)
        detM2 = Matrix(vec_M2, ['|', '|']).scale(0.5)
        detM.shift(5 * LEFT)
        matrix_name.next_to(detM, LEFT * 0.5)
        matrix_name2.next_to(detM, 13 * RIGHT)
        flecha_entre_matrices, multiplicador = dibujarMatrices(detM, detM2, matrix_name, matrix_name2)
        cosas_para_dibujar = [get_dibujador_de_matriz_para_matriz(vec_M).scale(0.5).dibujos(detM),
                              get_dibujador_de_matriz_para_matriz(vec_M2).scale(0.5).dibujos(detM2)]
        for i in range(len(cosas_para_dibujar[0][0])):
            self.play(cosas_para_dibujar[0][0][i], cosas_para_dibujar[1][0][i])
        x = relacion.scale(0.5).next_to(
            cosas_para_dibujar[1][1][len(cosas_para_dibujar[1][1]) - 1], 0.5 * RIGHT)
        self.play(Write(x))
        self.play(FadeOut(
            VGroup(*cosas_para_dibujar[0][1], *cosas_para_dibujar[1][1], x, matrix_name, detM, matrix_name2, detM2,
                   flecha_entre_matrices, multiplicador)))

    def dibujarMatrices(self, detM, detM2, matrix_name, matrix_name2, multiplicador, color_abajo=None,
                        color_arriba=None):
        self.play(Write(VGroup(matrix_name, detM)))
        self.pintarDeColores(color_abajo, color_arriba, detM)
        self.wait()
        self.play(ReplacementTransform(detM, detM))
        self.pintarDeColores(color_abajo, color_arriba, detM2)
        self.play(Write(matrix_name2))
        detM2.next_to(matrix_name2)
        self.play(Write(detM2.get_brackets()))
        if color_arriba is None:
            self.play(Write(detM2.get_row(0)))
        if color_abajo is None:
            self.play(Write(detM2.get_row(2)))
        flecha_entre_matrices = CurvedArrow(0.5 * UP + 5 * LEFT, 0.5 * UP + 0.7 * RIGHT, angle=-TAU / 4)
        self.play(Write(flecha_entre_matrices))
        multiplicador = multiplicador.scale(0.5).next_to(flecha_entre_matrices, 0)
        for j in range(3):
            if color_arriba is None and j == 0 or color_abajo is None and j == 2:
                continue
            idx = 0 if len(multiplicador) == 1 else j
            if len(multiplicador) > 1:
                self.play(Write(multiplicador[idx]))
            else:
                self.play(Write(multiplicador))
            for i in range(3):
                self.play(ReplacementTransform(VGroup(detM.mob_matrix[j][i].copy(), multiplicador[idx].copy()),
                                               detM2.mob_matrix[j][i]))
                self.wait()
        return flecha_entre_matrices, multiplicador

    def pintarDeColores(self, color_abajo, color_arriba, detM):
        if color_arriba is not None:
            detM.set_row_color(0, color_arriba)
        detM.set_row_color(1, YELLOW)
        if color_abajo is not None:
            detM.set_row_color(2, color_abajo)

    def dibujarMatricesSwap(self, detM, detM2, matrix_name, matrix_name2, multiplicador):
        self.play(Write(VGroup(matrix_name, detM)))
        detM.set_row_color(0, get_color("BLUE"))
        detM.set_row_color(1, get_color("PINK"))
        self.wait()
        self.play(ReplacementTransform(detM, detM))
        detM2.set_row_color(1, get_color("BLUE"))
        detM2.set_row_color(0, get_color("PINK"))
        self.play(Write(matrix_name2))
        detM2.next_to(matrix_name2)
        self.play(Write(detM2.get_brackets()))
        self.play(Write(detM2.get_row(2)))
        flecha_entre_matrices = CurvedArrow(0.5 * UP + 5 * LEFT, 0.55 * UP + 1.3 * RIGHT, angle=-TAU / 6)
        self.play(Write(flecha_entre_matrices))
        multiplicador = multiplicador.scale(0.5).next_to(flecha_entre_matrices, 0)
        self.play(Write(multiplicador))
        self.play(ReplacementTransform(VGroup(*[x.copy() for x in detM.mob_matrix[0]], multiplicador.copy()),
                                       detM2.get_row(1)))
        self.play(ReplacementTransform(VGroup(detM.get_row(1).copy(), multiplicador.copy()),
                                       detM2.get_row(0)))
        return flecha_entre_matrices, multiplicador

    def prop4b(self, number_4a):
        number_4b = TextMobject("\\textbf{4.b}").set_color(get_color("PINK")).move_to(RIGHT * 6.75 + UP * 3.5)

        self.play(
            ReplacementTransform(number_4a, number_4b))
        prop = [
            TextMobject("\\textbf{Si $A'$ es la matriz que se obtiene al intercambiar dos filas de $A$,}").set_color(
                YELLOW).scale(0.9),
            TextMobject("\\textbf{entonces $det(A') = -det(A)$}").set_color(YELLOW).scale(0.9)]
        prop[1].next_to(prop[0], DOWN)
        self.play(
            prop[0].move_to, UP * 3,
            prop[1].move_to, UP * 2,
            run_time=3)

        self.wait()

        vec_M = [[1, 0, 3], [4, 5, 6], [0, 0, -5]]
        vec_M2 = [[4, 5, 6], [1, 0, 3], [0, 0, -5]]

        self.dibujarMatricesYSusDeterminantes(vec_M, vec_M2,
                                              TexMobject("= -Det(A)"),
                                              lambda detM, detM2, matrix_name, matrix_name2:
                                              self.dibujarMatricesSwap(detM, detM2, matrix_name, matrix_name2,
                                                                   TexMobject("F_1 \leftrightarrow F_2")))

        self.play(FadeOut(VGroup(*prop)))
        return number_4b

    def prop4c(self, number_4b):
        number_4c = TextMobject("\\textbf{4.c}").set_color(get_color("PINK")).move_to(RIGHT * 6.75 + UP * 3.5)

        self.play(
            ReplacementTransform(number_4b, number_4c))
        prop = [TextMobject("\\textbf{Si $A'$ es la matriz que se obtiene al sumar un múltiplo}").set_color(
            get_color("YELLOW")).scale(0.9),
                TextMobject("\\textbf{de una de las filas de $A$ a otra fila, entonces $det(A) = det(A')$}").set_color(
                    get_color("YELLOW")).scale(0.9)]
        prop[1].next_to(prop[0], DOWN)
        self.play(
            prop[0].move_to, UP * 3,
            prop[1].move_to, UP * 2,
            run_time=3)

        vec_M = [[1, 0, 3], [4, 5, 6], [0, 0, -5]]
        vec_M2 = [[1, 0, 3], [7, 5, 15], [0, 0, -5]]

        self.dibujarMatricesYSusDeterminantes(vec_M, vec_M2, #TexMobject("F_2 + 3 \\cdot F_1 \\rightarrow F_2"),
                                              TexMobject("= Det(A)"),
                                              lambda detM, detM2, matrix_name, matrix_name2:
                                              self.dibujarMatrices(detM, detM2, matrix_name, matrix_name2,
                                                                   TexMobject("F_2 + 3 \\cdot F_1 \\rightarrow F_2")))

        self.wait()
        self.play(FadeOut(VGroup(*prop, number_4c)))

    def prop5(self):
        number_2 = TextMobject("\\textbf{5}")
        number_2.scale(3).set_color(get_color("PINK"))

        self.play(
            number_2.scale, 0.25,
            number_2.move_to, RIGHT * 6.75 + UP * 3.5,
            run_time=0.5)
        prop = [TextMobject("\\textbf{Si $A \\in {\mathbb{R}}^{n x n}$ y $k \\in \mathbb{R}$, entonces}").set_color(
            get_color("YELLOW")).scale(0.9),
                TextMobject("\\textbf{ $det(kA) = k^n  det(A)$}").set_color(get_color("YELLOW")).scale(0.9)]
        prop[1].next_to(prop[0], DOWN)
        self.play(
            prop[0].move_to, UP * 3,
            prop[1].move_to, UP * 2,
            run_time=3)

        vec_M = [[1, 0, 3], [4, 5, 6], [0, 0, -5]]
        vec_M2 = [[-2 * x for x in [1, 0, 3]], [-2 * x for x in [4, 5, 6]], [-2 * x for x in [0, 0, -5]]]

        self.dibujarMatricesYSusDeterminantes(vec_M, vec_M2,
                                              TexMobject("= -8 \\cdot Det(A) = (-2)^3 \\cdot Det(A)"),
                                              lambda detM, detM2, matrix_name, matrix_name2:
                                              self.dibujarMatrices(detM, detM2, matrix_name,
                                                                   matrix_name2, TexMobject("-2 \cdot F_1\\\\", "-2 \cdot F_2\\\\", "-2 \cdot F_3\\\\"),
                                                                   RED, GREEN))

        self.play(FadeOut(VGroup(number_2, *prop)))

    def prop6(self):
        number_2 = TextMobject("\\textbf{6}")
        number_2.scale(3).set_color(get_color("PINK"))

        self.play(
            number_2.scale, 0.25,
            number_2.move_to, RIGHT * 6.75 + UP * 3.5,
            run_time=0.5)
        prop = [TextMobject(
            "\\textbf{Si $A \\in {\mathbb{R}}^{n x n}$ y $B \\in {\mathbb{R}}^{n x n}$ }").set_color(
            get_color("YELLOW")).scale(0.9),
                TextMobject("\\textbf{ entonces $det(AB) = det(A)det(B)$}").set_color(get_color("YELLOW")).scale(0.9)]
        prop[1].next_to(prop[0], DOWN)
        self.play(
            prop[0].move_to, UP * 3,
            prop[1].move_to, UP * 2,
            run_time=3)

        vec_M = [[1, 2, 2], [0, 2, -2], [0, 0, 3]]
        vec_M2 = [[1, -1, 0], [0, 3, -2], [0, 0, 1]]
        vec_M3 = [[1, 5, 2], [0, 6, -6], [0, 0, 3]]

        detM = Matrix(vec_M, ['|', '|']).scale(0.5).shift(5 * LEFT)
        detM2 = Matrix(vec_M2, ['|', '|']).scale(0.5).next_to(detM, 3 * RIGHT)
        detM3 = Matrix(vec_M3, ['|', '|']).scale(0.5).next_to(detM2, 3 * RIGHT)

        conectores = [TexMobject("\\cdot").scale(0.5).next_to(detM, 1.5 * RIGHT), TexMobject("=").scale(0.5).next_to(detM2, 1.5 * RIGHT)]
        self.play(Write(detM), Write(detM2))

        braces = Brace(detM, UP)
        eq_text = braces.get_text("Det(A)").scale(0.5)
        self.play(GrowFromCenter(braces), Write(eq_text))
        braces2 = Brace(detM2, UP)
        eq_text2 = braces2.get_text("Det(B)").scale(0.5)
        self.play(GrowFromCenter(braces2), Write(eq_text2))
        self.play(Write(conectores[0]), Write(conectores[1]))
        self.play(FadeIn(detM3.get_brackets()))
        braces3 = Brace(detM3, UP)
        eq_text3 = braces3.get_text("Det(AB)").scale(0.5)
        self.play(GrowFromCenter(braces3), Write(eq_text3))
        for i in range(3):
            for j in range(3):
                detM.get_row(i).set_color(RED)
                detM2.get_column(j).set_color(RED)

                self.play(ReplacementTransform(detM, detM), ReplacementTransform(detM2, detM2))
                self.play(ReplacementTransform(VGroup(*detM.get_row(i).copy(), *detM2.get_column(j).copy()), detM3.mob_matrix[i][j]))

                detM.get_row(i).set_color(WHITE)
                detM2.get_column(j).set_color(WHITE)

        self.wait()

        for i in range(3):
            detM.mob_matrix[i][i].set_color(PINK)
            detM2.mob_matrix[i][i].set_color(PINK)
            detM3.mob_matrix[i][i].set_color(PINK)

        self.play(ReplacementTransform(detM, detM), ReplacementTransform(detM2, detM2), ReplacementTransform(detM3, detM3))

        cuenta = list(map(lambda x : x.scale(0.5), [TexMobject("(1 \\cdot 2 \\cdot 3)", " \\cdot ", "(1 \\cdot 3 \\cdot 1)", " = ", "(1 \\cdot 6 \\cdot 3)"),
                  TexMobject("6", " \\cdot ", "3", " = ", "18")]))
        cuenta[0][0].next_to(detM, DOWN)
        cuenta[0][1].next_to(cuenta[0][0], 3 * RIGHT)
        cuenta[0][2].next_to(detM2, DOWN)
        cuenta[0][3].next_to(cuenta[0][2], 3 * RIGHT)
        cuenta[0][4].next_to(detM3, DOWN)
        cuenta[1].next_to(cuenta[0], DOWN)

        self.play(ReplacementTransform(VGroup(detM.mob_matrix[0][0].copy(), detM.mob_matrix[1][1].copy(), detM.mob_matrix[2][2].copy()), cuenta[0][0]))
        self.play(ReplacementTransform(conectores[0].copy(), cuenta[0][1]))
        self.play(ReplacementTransform(VGroup(detM2.mob_matrix[0][0].copy(), detM2.mob_matrix[1][1].copy(), detM2.mob_matrix[2][2].copy()), cuenta[0][2]))
        self.play(ReplacementTransform(conectores[1].copy(), cuenta[0][3]))
        self.play(ReplacementTransform(VGroup(detM3.mob_matrix[0][0].copy(), detM3.mob_matrix[1][1].copy(), detM3.mob_matrix[2][2].copy()), cuenta[0][4]))

        for i in range(5):
            self.play(ReplacementTransform(cuenta[0][i].copy(), cuenta[1][i]))

        self.play(FadeOut(VGroup(detM, detM2, detM3, *conectores, number_2, cuenta[0], cuenta[1], braces, eq_text,braces2, eq_text2, braces3, eq_text3)))

        prop2 = [TextMobject(
            "\\textbf{Si $A \\in {\mathbb{R}}^{n x n}$} entonces $det(A^k) = det(A)^k$}").set_color(get_color("YELLOW")).scale(0.9)]
        self.play(
            prop2[0].move_to, UP * 1.2,
            run_time=3)
        self.wait()
        prop3 = TextMobject(" \\textbf{Si $Det(A) = -2$, calcular $Det(A^{1000})$}").scale(0.5).next_to(prop2[0], DOWN*0.5)
        self.play(Write(prop3))
        self.wait()
        prop4 = TexMobject("Det(A^{1000})=","Det(A \\cdot A \\cdot ... \\cdot A)","= Det(A)^{1000}=(-2)^{1000}").scale(0.5).next_to(prop3, DOWN * 0.5)
        braces = Brace(prop4[1], DOWN)
        eq_text = braces.get_text("1000 veces").scale(0.5)
        self.play(Write(VGroup(prop4[0],prop4[1])))
        self.play(GrowFromCenter(braces), Write(eq_text))
        self.play(Write(prop4[2]))
        self.play(FadeOut(VGroup(*prop, *prop2,prop3,prop4,braces,eq_text)))

    def prop7(self):
        number_2 = TextMobject("\\textbf{7}")
        number_2.scale(3).set_color(get_color("PINK"))

        self.play(
            number_2.scale, 0.25,
            number_2.move_to, RIGHT * 6.75 + UP * 3.5,
            run_time=0.5)
        prop = [TextMobject(
            "\\textbf{$A \\in {\mathbb{R}}^{n x n}$ es inversible si, y solo si, $det(A) \\neq 0$}").set_color(
            get_color("YELLOW")).scale(0.9),
                TextMobject(
                    "\\textbf{En el caso de que A sea inversible vale $det(A^{-1}) = \\frac{1}{det(A)}$}").set_color(
                    get_color("YELLOW")).scale(0.9)]
        prop[1].next_to(prop[0], DOWN)
        self.play(
            prop[0].move_to, UP * 3,
            prop[1].move_to, UP * 2,
            run_time=3)

        demo = TexMobject("det(A) \\cdot", " det(A^{-1})", " = det(A \\cdot A^{-1}) = det(I_n)", " = 1")
        self.play(Write(demo))
        self.play(FadeOut(demo[2]))
        to = demo[3].copy().next_to(demo[1])
        self.play(ReplacementTransform(demo[3], to))
        braces = Brace(demo[0], DOWN)
        eq_text = braces.get_text("\\textbf{$\\neq 0$}")
        self.play(GrowFromCenter(braces), Write(eq_text))
        self.wait()
        self.play(FadeOut(VGroup(braces,eq_text)))

        divisionCabeza = TexMobject("/ det(A)").next_to(demo[3])
        self.play(ReplacementTransform(demo[0], divisionCabeza))

        self.wait()

        self.play(FadeOut(VGroup(demo[1], to, divisionCabeza, number_2, *prop)))
