from aye.dibujador_de_determinante_constructor import get_dibujador_de_matriz_para_matriz
from manimlib.scene.scene import Scene


class FrutaTest(Scene):
    def construct(self):
        self.prueba_2x2()
        #self.prueba_3x3()
        pass

    def prueba_2x2(self):
        get_dibujador_de_matriz_para_matriz([[1, 2], [3, 4]]).draw(self)

    def prueba_3x3(self):
        get_dibujador_de_matriz_para_matriz([[1, 2, -3], [3, -4, 5], [-1, -1, -1]]).draw(self)
