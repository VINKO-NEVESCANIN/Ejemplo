import sympy as sp

#Definir una matriz

A = sp.Matrix([[2, -1, 1, 8],
               [1, 3, 2, 13],
               [1, -1, 2, 7]])

#Aplicar reduccion Gauss-Jordan
rref_matrix, pivots = A.rref()

print("\nMatriz reducida por Gauss-Jordan:")
sp.pprint(rref_matrix)

#Extraer soluciones
soluciones = rref_matrix[:, -1]
print("\nSolucion del sistema:")
sp.pprint(soluciones)

