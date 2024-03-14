from manimlib.imports import *
from manimlib.constants import *
#from big_ol_pile_of_manim_imports import *

class Determinante2x2(Scene):
    def construct(self):
        self.add_definition()
        self.add_determinant_2x2()
        self.add_determinant_3x3()
        self.add_determinant_4x4()

    def det_presentatition(self, vec_M, i, by_column, position):
        matrix_det = TexMobject("Det(A) ", "=").scale(0.5)
        matrix_det.shift(position)
        self.play(Write(matrix_det))
        
        detM = Matrix(vec_M, ['|', '|']).scale(0.5)
        detM.next_to(matrix_det, RIGHT)
        self.play(Write(detM))
        if by_column:
            detM.set_column_color(i, get_color("YELLOW"))
        else:
            detM.set_row_color(i, get_color("YELLOW"))
        self.wait()
        self.play(ReplacementTransform(detM, detM))
        self.wait(2)
        return matrix_det, detM
        
    def add_definition(self):
        question = TextMobject("¿Qué es el determinante?")
        answers = [TextMobject("El ", "determinante", " es una función que,"),
                   TextMobject("cuando la aplicamos a matrices en ${\mathbb{R}}^{n x n}$ (matrices cuadradas), nos devuelve un número real"), 
		           TextMobject("A este número real lo llamamos determinante de la matriz, y nos da datos interesantes sobre dicha matriz.")]
        for ans in answers:
           ans.scale(0.5)
        answers[0][1].set_color(get_color("PINK"))
        answers[1].next_to(answers[0], DOWN)
        answers[2].next_to(answers[1], DOWN)
        self.play(Write(answers[0]))
        self.play(Write(answers[1]))
        self.play(Write(answers[2]))
        self.wait(2)
        self.play(FadeOut(Group(answers[0], answers[1], answers[2])))
        
    def color_diagonal_2x2(self, detM, color):
        detM.set_element_color(0, 0, color)
        detM.set_element_color(1, 1, color)
        self.play(ReplacementTransform(detM, detM))
            
    def color_anti_diagonal_2x2(self, detM, color):
        detM.set_element_color(0, 1, color)
        detM.set_element_color(1, 0, color)
        self.play(ReplacementTransform(detM, detM))
        
    def maybe_add_parentesis(self, value):
        if value < 0:
            return "(" + str(value) + ")"
        else: 
            return str(value)
        
    def get_cuenta_det_2x2(self,M,parentesis=False):
        central = [self.maybe_add_parentesis(M[0][0]), "\\times",self.maybe_add_parentesis(M[1][1]), " - ",self.maybe_add_parentesis(M[0][1]), "\\times",self.maybe_add_parentesis(M[1][0])]
        if parentesis:
            to_use = ['('] + central + [')']
            start = 1
        else:
            to_use = central
            start = 0
        cuenta_det = TexMobject(*to_use)
        cuenta_det[start + 0].set_color(get_color("RED"))
        cuenta_det[start + 2].set_color(get_color("RED"))
        cuenta_det[start + 4].set_color(get_color("PURPLE"))
        cuenta_det[start + 6].set_color(get_color("PURPLE"))
        return cuenta_det
        
    def resultado_cuenta(self,M):
        first_sum = M[0][0]*M[1][1]
        second_sum = M[0][1]*M[1][0]
        result = first_sum -second_sum
        resultado_det = TexMobject(" = ", str(first_sum), " - ", str(second_sum), " = ", str(result))
        resultado_det[1].set_color(get_color("RED"))
        resultado_det[3].set_color(get_color("PURPLE"))
        return resultado_det
        
    def add_determinant_2x2(self):
        title_name = TextMobject("Caso para matrices de 2x2")
        title_name.set_color(get_color("GREEN"))
        title_name.shift(LEFT + 3.5 * UP)
        self.play(Write(title_name))
        matrix_name = TexMobject("A =")
        matrix_name.shift(LEFT + 2 * UP)
        
        self.play(Write(matrix_name))
        vec_M = [[1, 2], [3, 4]]
        M = Matrix(vec_M, ['(', ')'])
        M.next_to(matrix_name, RIGHT)
        self.play(Write(M))
        self.wait()
        
        matrix_det = TexMobject("Det(A) ", "=", " |A| = ")
        matrix_det.next_to(matrix_name, 6 * DOWN)
        self.play(Write(matrix_det))
        
        detM = Matrix(vec_M, ['|', '|'])
        detM.next_to(matrix_det, RIGHT)
        self.play(Write(detM))
        self.wait()
        
        equalsFromDet = TexMobject("=")
        equalsFromDet.next_to(matrix_det[1], 6 * DOWN)
        self.play(ReplacementTransform(matrix_det[1].copy(), equalsFromDet))
        self.wait()
        
        self.color_diagonal_2x2(detM, get_color("RED"))
        
        cuenta_det = self.get_cuenta_det_2x2(vec_M)
        cuenta_det.next_to(equalsFromDet, RIGHT)
        self.play(ReplacementTransform(detM.mob_matrix[0, 0].copy(), cuenta_det[0]),
        ReplacementTransform(detM.mob_matrix[1, 1].copy(), cuenta_det[2]))

        self.play(Write(cuenta_det[1]))
        self.play(Write(cuenta_det[3]))
        self.color_anti_diagonal_2x2(detM, get_color("PURPLE"))
        
        self.play(
        ReplacementTransform(detM.mob_matrix[0, 1].copy(), cuenta_det[4]),
        ReplacementTransform(detM.mob_matrix[1, 0].copy(), cuenta_det[6]))
        self.add(cuenta_det)
        
        self.wait()
        
        resultado_det = self.resultado_cuenta(vec_M)
        resultado_det.next_to(cuenta_det, RIGHT)
        self.play(Write(resultado_det))
        self.wait(3)
        self.play(FadeOut(Group(title_name, matrix_name, M, matrix_det, detM, cuenta_det, resultado_det, equalsFromDet)))

    def set_submatrix_color(self, detM, row, column, color):
        for i in range(detM.mob_matrix.shape[1]):
            for j in range(detM.mob_matrix.shape[1]):
                if i!= row and j !=column:
                     detM.set_element_color(i, j, color)
        self.play(ReplacementTransform(detM, detM))

    def submatrix_replacement_formula(self, detM, row, column, sub_detM):
        submatrix = []
        for i in range(detM.mob_matrix.shape[1]):
            for j in range(detM.mob_matrix.shape[1]):
                if i!= row and j !=column:
                     submatrix.append(detM.mob_matrix[i, j].copy())
        self.play(ReplacementTransform(VGroup(*submatrix), sub_detM))


    def add_determinant_3x3(self):
        title_name = TextMobject("Caso para matrices de 3x3")
        title_name.set_color(get_color("GREEN"))
        title_name.shift(3.5 * UP)
        self.play(Write(title_name))
        #matrix_name = TexMobject("A =").scale(0.5)
        #matrix_name.shift(3 * RIGHT + 2.5 * UP)
        #self.play(Write(matrix_name))
        vec_M = [[1, 0, 3], [4, 5, 6], [7, 8, 9]]
        M = Matrix(vec_M, ['(', ')']).scale(0.5)
        #M.next_to(matrix_name, RIGHT)
        #self.play(Write(M))
        #self.wait()
        matrix_det, detM = self.det_presentatition(vec_M, 0, False, 6 * LEFT + 2.5 * UP)
      
        conectores = [TexMobject("=").scale(0.5), TexMobject("+").scale(0.5), TexMobject("+").scale(0.5)]
        conectores[0].next_to(matrix_det[1], 5 * DOWN)

        self.play(ReplacementTransform(matrix_det[1].copy(), conectores[0]))
        
        cuenta_det =[TexMobject("1", "\\times ", "(-1)^{1+1}","\\times ").scale(0.5),
                     TexMobject("0", "\\times", "(-1)^{1+2}","\\times ").scale(0.5),
                     TexMobject("3", "\\times", "(-1)^{1+3}","\\times ").scale(0.5)]
        cuenta_det[0][0].set_color(get_color("YELLOW"))
        cuenta_det[1][0].set_color(get_color("YELLOW"))
        cuenta_det[2][0].set_color(get_color("YELLOW"))

        #cuenta_det[0].scale(0.5)
        M_11 = [[5, 6],[8, 9]]
        M_12 = [[4, 6],[7, 9]]
        M_13 = [[4, 5],[7, 8]]
        sub_detM = [Matrix(M_11, ['|', '|']).scale(0.5),
                    Matrix(M_12, ['|', '|']).scale(0.5),
                    Matrix(M_13, ['|', '|']).scale(0.5)]

        cuenta_det[0].next_to(conectores[0], 0.5 * RIGHT)
        sub_detM[0].next_to(cuenta_det[0], 0.5 * RIGHT)
        conectores[1].next_to(sub_detM[0], 0.5 * RIGHT)
        cuenta_det[1].next_to(conectores[1], 0.5 * RIGHT)
        sub_detM[1].next_to(cuenta_det[1], 0.5 * RIGHT)
        conectores[2].next_to(sub_detM[1], 0.5 * RIGHT)
        cuenta_det[2].next_to(conectores[2], 0.5 * RIGHT)
        sub_detM[2].next_to(cuenta_det[2], 0.5 * RIGHT)

        for i in range(3):
            if i != 0:
               self.play(Write(conectores[i]))
            to_work = cuenta_det[i]
            circle = Circle(color=get_color("PURPLE_A"))
            circle.surround(detM.mob_matrix[0, i])
            self.play(Write(circle))
            
            self.play(ReplacementTransform(detM.mob_matrix[0, i].copy(), to_work[0]))
            self.play(Write(to_work[1]))
            #llave_s = Brace(detM.mob_matrix[0, i], UP, buff = SMALL_BUFF)
            t_s = TextMobject("$a_{1," + str(i + 1) + "}$").scale(0.45)
            t_s.next_to(detM.mob_matrix[0, i], UP)

            self.play(Write(t_s))
            self.wait(2)
            #self.play(FadeOut(t_s))

            self.play(ReplacementTransform(t_s, to_work[2]))
        
            tachonHorizontal = OverlineHorizontal(VGroup(*detM.mob_matrix[0,:]))
            self.play(Write(tachonHorizontal))
            
            tachonVertical = OverlineVertical(VGroup(*detM.mob_matrix[:, i]))
            self.play(Write(tachonVertical))
            self.play(ReplacementTransform(t_s, to_work[3]))
            self.set_submatrix_color(detM, 0, i, get_color("PINK"))
            self.submatrix_replacement_formula(detM, 0, i, sub_detM[i])
            self.wait()            			
            self.play(FadeOut(Group(circle, tachonHorizontal, tachonVertical, t_s)))
            self.set_submatrix_color(detM, 0, i, get_color("WHITE"))

        conectores2 = [TexMobject("=").scale(0.5), TexMobject("+").scale(0.5), TexMobject("+").scale(0.5)]
        conectores2[0].next_to(conectores[0], 4 * DOWN)
        self.play(ReplacementTransform(conectores[0].copy(), conectores2[0]))

        cuentas_det = [self.get_cuenta_det_2x2(M_11, True).scale(0.5),
                       self.get_cuenta_det_2x2(M_12, True).scale(0.5),
                       self.get_cuenta_det_2x2(M_13, True).scale(0.5)]

        cuenta_det2 = [TexMobject("1", "\\times ", "1","\\times").scale(0.5),
                       TexMobject("0", "\\times", "(-1)","\\times").scale(0.5),
                       TexMobject("3", "\\times", "1","\\times").scale(0.5)]
        for i in range(3):
            cuenta_det2[i][0].set_color(get_color("YELLOW"))

        for i in range(3):
            cuenta_det2[i].next_to(conectores2[i], 0.5 * RIGHT)
            cuentas_det[i].next_to(cuenta_det2[i], 0.5 * RIGHT)
            if i!=2: 
                conectores2[i+1].next_to(cuentas_det[i], 0.5 * RIGHT)

        for i in range(3):
            self.play(ReplacementTransform(Group(cuenta_det[i][0:2].copy()), Group(cuenta_det2[i][0:2])))
            self.play(ReplacementTransform(Group(cuenta_det[i][2:4].copy()), Group(cuenta_det2[i][2:4])))
            self.color_diagonal_2x2(sub_detM[i], get_color("RED"))
            self.color_anti_diagonal_2x2(sub_detM[i], get_color("PURPLE"))
            self.play(ReplacementTransform(sub_detM[i].copy(), cuentas_det[i]))
            if i < 2: self.play(Write(conectores2[i + 1]))

        conectores3 = [TexMobject("=").scale(0.5), TexMobject("+").scale(0.5), TexMobject("+").scale(0.5)]
        conectores3[0].next_to(conectores2[0], 4 * DOWN)

        resultados_parciales = [TexMobject("(-3)").scale(0.5), TexMobject("0").scale(0.5), TexMobject("(-9)").scale(0.5)]

        for i in range(3):
            resultados_parciales[i].next_to(conectores3[i], 0.5 * RIGHT)
            if i < 2: conectores3[i + 1].next_to(resultados_parciales[i], 0.5 * RIGHT)

        for i in range(3):
            self.play(Write(conectores3[i]))
            self.play(ReplacementTransform(VGroup(cuenta_det2[i], cuentas_det[i]).copy(), resultados_parciales[i]))

        conectores4 = [TexMobject("=").scale(0.5)]
        conectores4[0].next_to(conectores3[0], 4 * DOWN)

        self.play(Write(conectores4[0]))
        res_final = TexMobject("-12").scale(0.5).next_to(conectores4[0], 0.5 * RIGHT)
        self.play(ReplacementTransform(VGroup(*resultados_parciales, conectores3[1], conectores3[2]).copy(), res_final))

        self.wait()

        self.play(FadeOut(VGroup(*resultados_parciales, *conectores4, *conectores3, *conectores2, *conectores, res_final, *cuenta_det, *cuentas_det, *cuenta_det2, *sub_detM, title_name, matrix_det, detM)))
        
    def det_3x3(self, sub_detM, cuenta):
        vec_sub_subM=[[1, 1],[-2, -5]]
        sub_sub_detM = Matrix(vec_sub_subM, ['|', '|']).scale(0.5)
        sub_sub_detM.next_to(cuenta, 0.5 * RIGHT)
        
        sub_detM.set_column_color(1, get_color("YELLOW"))
        self.play(ReplacementTransform(sub_detM, sub_detM))
        self.wait(3)
        
        circle = Circle(color=get_color("PURPLE_A"))
        circle.surround(sub_detM.mob_matrix[1, 1])
        self.play(Write(circle))
        self.play(ReplacementTransform(sub_detM.mob_matrix[1, 1].copy(), cuenta[0]))
        self.play(Write(cuenta[1]))
        t_s = TextMobject("$a_{2,2}$").scale(0.4)
        t_s.next_to(sub_detM.mob_matrix[1,1], 0.4*UP + 0.4*RIGHT)
        self.play(Write(t_s))
        self.wait(2)

        self.play(ReplacementTransform(t_s, cuenta[2]))
        tachonHorizontal = OverlineHorizontal(VGroup(*sub_detM.mob_matrix[1,:]))
        self.play(Write(tachonHorizontal))
            
        tachonVertical = OverlineVertical(VGroup(*sub_detM.mob_matrix[:, 1]))
        self.play(Write(tachonVertical))
        self.set_submatrix_color(sub_detM, 1, 1, get_color("PINK"))
        self.play(ReplacementTransform(t_s, cuenta[3]))
        self.submatrix_replacement_formula(sub_detM, 1, 1, sub_sub_detM)
        self.wait()            			
        self.play(FadeOut(Group(circle, tachonHorizontal, tachonVertical)))
        self.play(FadeOut(t_s))
        self.set_submatrix_color(sub_detM, 1, 1, get_color("WHITE"))
        return cuenta, sub_sub_detM, vec_sub_subM
   
    def add_determinant_4x4(self):
        title_name = TextMobject("Caso para matrices de 4x4 y generalización")
        title_name.set_color(get_color("GREEN"))
        title_name.shift(LEFT + 3.5 * UP)
        self.play(Write(title_name))
        #matrix_name = TexMobject("A =").scale(0.5)
        #matrix_name.shift(6 * LEFT + 2.5 * UP)
        #self.play(Write(matrix_name))
        
        vec_M = [[1, 0, 0, 1], [1, 0, 3, -2],[3, 1, 1, 4],[-2, 0, 0, -5]]
        M = Matrix(vec_M, ['(', ')']).scale(0.5)
        #M.next_to(matrix_name, RIGHT)
        #self.play(Write(M))
        #self.wait()
                
        matrix_det, detM = self.det_presentatition(vec_M, 1, True, 6 * LEFT + 2.5 * UP)
       
        conectores = [TexMobject("=").scale(0.5), TexMobject("+").scale(0.5), TexMobject("+").scale(0.5),TexMobject("+").scale(0.5)]
        conectores[0].next_to(matrix_det[1], 6 * DOWN)

        self.play(ReplacementTransform(matrix_det[1].copy(), conectores[0]))
 
        cuenta_det =[TexMobject("0").scale(0.5),
                     TexMobject("0").scale(0.5),
                     TexMobject("1", "\\times", "(-1)^{3+2}","\\times ").scale(0.5),
                     TexMobject("0").scale(0.5)]
        cuenta_det[0].set_color(get_color("YELLOW"))
        cuenta_det[1].set_color(get_color("YELLOW"))
        cuenta_det[2][0].set_color(get_color("YELLOW"))
        cuenta_det[3].set_color(get_color("YELLOW"))

        M_32 = [[1, 0, 1],[1, 3, -2],[-2, 0, -5]]
        sub_detM = Matrix(M_32, ['|', '|']).scale(0.5)

        cuenta_det[0].next_to(conectores[0], 0.5 * RIGHT)
        conectores[1].next_to(cuenta_det[0], 0.5 * RIGHT)
        cuenta_det[1].next_to(conectores[1], 0.5 * RIGHT)
        conectores[2].next_to(cuenta_det[1], 0.5 * RIGHT)
        cuenta_det[2].next_to(conectores[2], 0.5 * RIGHT)
        sub_detM.next_to(cuenta_det[2], 0.5 * RIGHT)
        conectores[3].next_to(sub_detM[2], 0.5 * RIGHT)
        cuenta_det[3].next_to(conectores[3], 0.5 * RIGHT)
        for i in range(4):
            if i != 0:
               self.play(Write(conectores[i]))
            to_work = cuenta_det[i]
            circle = Circle(color=get_color("PURPLE_A"))
            circle.surround(detM.mob_matrix[i, 1])
            self.play(Write(circle))
            
            self.play(ReplacementTransform(detM.mob_matrix[i, 1].copy(), to_work[0]))
            if len(to_work) < 2:
                self.wait(3)
            else:
                self.play(Write(to_work[1]))
                t_s = TextMobject("$a_{" + str(i + 1) + ",2}$").scale(0.4)
                t_s.next_to(detM.mob_matrix[i,1], 0.4*UP + 0.4*RIGHT)

                self.play(Write(t_s))
                self.wait(2)

                self.play(ReplacementTransform(t_s, to_work[2]))
        
            tachonHorizontal = OverlineHorizontal(VGroup(*detM.mob_matrix[i,:]))
            self.play(Write(tachonHorizontal))
            
            tachonVertical = OverlineVertical(VGroup(*detM.mob_matrix[:, 1]))
            self.play(Write(tachonVertical))
            self.set_submatrix_color(detM, i, 1, get_color("PINK"))
            if len(to_work) >= 2:
                self.play(ReplacementTransform(t_s, to_work[3]))
                self.submatrix_replacement_formula(detM, i, 1, sub_detM)
            self.wait()            			
            self.play(FadeOut(Group(circle, tachonHorizontal, tachonVertical)))
            if len(to_work) >= 2:
                self.play(FadeOut(t_s))
            self.set_submatrix_color(detM, i, 1, get_color("WHITE"))

        equalsFromDet2 = TexMobject("=").scale(0.5)
        equalsFromDet2.next_to(conectores[0], 4 * DOWN)
        self.play(ReplacementTransform(conectores[0].copy(), equalsFromDet2))
        res_calculo_det_3x3 = TexMobject("-1 \\times").scale(0.5)
        res_calculo_det_3x3.next_to(equalsFromDet2, 0.5 * RIGHT)
        self.play(ReplacementTransform(VGroup(*cuenta_det[2].copy()),res_calculo_det_3x3))
        new_cuenta =TexMobject("3", "\\times", "(-1)^{2+2}","\\times ").scale(0.5).next_to(res_calculo_det_3x3, 0.5 * RIGHT)
		
        cuenta, sub_sub_detM ,vec_sub_subM= self.det_3x3(sub_detM, new_cuenta)  
        
        equalsFromDet3 = TexMobject("=").scale(0.5)
        equalsFromDet3.next_to(equalsFromDet2, 4 * DOWN)
        self.play(ReplacementTransform(equalsFromDet2.copy(), equalsFromDet3))
        casi_final = TexMobject("-3 \\times").scale(0.5).next_to(equalsFromDet3,0.5* RIGHT)
        self.play(ReplacementTransform(new_cuenta.copy(), casi_final))
        cuenta_det2x2 =self.get_cuenta_det_2x2(vec_sub_subM, True).scale(0.5).next_to(casi_final,0.5* RIGHT)
         
        self.color_diagonal_2x2(sub_sub_detM, get_color("RED"))
        self.color_anti_diagonal_2x2(sub_sub_detM, get_color("PURPLE"))
        self.play(ReplacementTransform(sub_sub_detM.copy(), cuenta_det2x2))
        
        equalsFromDet4 = TexMobject("=").scale(0.5)
        equalsFromDet4.next_to(equalsFromDet3, 4 * DOWN)
        self.play(ReplacementTransform(equalsFromDet3.copy(), equalsFromDet4))
        
        res_final = TexMobject("9").scale(0.5).next_to(equalsFromDet4, 0.5 * RIGHT)
        self.play(ReplacementTransform(VGroup(casi_final, cuenta_det2x2).copy(), res_final))

        self.wait()
