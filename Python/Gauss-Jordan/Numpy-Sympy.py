import numpy as np
import sympy as sp

#Definir el siste de escuaciones con Sympy
x, y, z = sp.symbols('x y z')

eq1 = sp.Eq(2*x + y - z, 8)
eq2 = sp.Eq(-3*x + 2*y + 2*z, -11)
eq3 = sp.Eq(-2*x + y +2*z, -3)

#Resolver simbolicamente con SymPy:
sol_sympy = sp.linsolve([eq1, eq2, eq3], (x, y, z))
print("\nSolucion simbolica con SymPy:")
print(sol_sympy)

#Matriz aumentada
A = np.array([[2, 1, -1, 8],
              [-3, 2, 2, -11],
              [-2, 1, 2, -3]], dtype=float)

#Aplicar Gauss-Jordan en NumPy:
rows, cols = A.shape

for i in range(rows):
    A[i] = A[i] / A[i, i]
    
    for j in range(rows):
        if i != j:
            A[j] = A[j] - A[j, i] * A[i]

#Extraer solucion
sol_numpy = A[:, -1]

print("\nSolucion numerica con NumPy usando Gauss-jordan:")
print(sol_numpy)


