import sympy as sp

# Definir una matriz simbólica
A = sp.Matrix([[1, 2], [3, 4]])

print("Matriz A:")
sp.pprint(A)

# Calcular la inversa de A
A_inv = A.inv()
print("\nMatriz Inversa de A:")
sp.pprint(A_inv)
