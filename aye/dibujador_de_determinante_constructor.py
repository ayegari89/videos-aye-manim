from aye.dibujador_de_determinante_2x2 import DibujadorDeDeterminante2x2
from aye.dibujador_de_determinante_mas_de_2x2 import DibujadorDeDeterminanteDeMasDe2x2


def get_dibujador_de_matriz_para_matriz(vector_matrix):
    if len(vector_matrix) < 2 or len(vector_matrix[0]) < 2:
        raise (Exception("Determinante de matriz de menos de 2x2?"))
    elif len(vector_matrix[0]) == 2:
        return DibujadorDeDeterminante2x2(vector_matrix)
    else:
        return DibujadorDeDeterminanteDeMasDe2x2(vector_matrix)