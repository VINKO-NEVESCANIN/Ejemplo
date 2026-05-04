import numpy as np


# Crear una matriz 3x3
A = np.array([[1, 2, 3], 
              [4, 5, 6], 
              [7, 8, 9]])

B = np.array([[9, 8, 7], 
              [6, 5, 4], 
              [3, 2, 1]])

# Suma de matrices
C = A + B
print("\nSuma de matrices A + B:")
print(C)

# Multiplicación de matrices (producto punto)
D = np.dot(A, B)
print("\nMultiplicación de matrices A * B:")
print(D)

# Transpuesta de una matriz
print("\nTranspuesta de A:")
print(A.T)

# Determinante de una matriz
det_A = np.linalg.det(A)
print("\nDeterminante de A:", det_A)
