import numpy as np
import sympy as sp

def cramer(A, B):
    det_A = np.linalg.det(A) # Determinante de A
    
    if det_A == 0:
        raise ValueError("El sistema no tiene solucion unica (determinante es 0).")
    
    n = len(B)
    soluciones = []
    
    for i in range(n):
        A_i = A.copy()
        A_i[:, i] = B #Reemplazar la columna i por el vector B
        det_Ai = np.linalg.det(A_i) #Determinante de Ai
        soluciones.append(det_Ai / det_A) #x_i = det(A_i) / det(A)
        
    return soluciones

# Definir matrices
A = np.array([[2, 1],[1, 3]], dtype=float)
B = np.array([8, 13], dtype=float)

# Resolver con Cramer
soluciones = cramer(A, B)

print("Solcion del sistema Crammer")
for i, valor in enumerate(soluciones):
    print(f"x{i+1} = {valor:.2f}")
    
