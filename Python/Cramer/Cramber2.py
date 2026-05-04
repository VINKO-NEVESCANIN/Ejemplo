import numpy as np
import sympy as sp

# Definir el sistema de ecuaciones en forma matricial
A = np.array([[2, 1],  # Matriz de coeficientes
              [1, 3]])

B = np.array([8, 13])  # Vector de términos independientes

# Calcular el determinante de A
det_A = np.linalg.det(A)

if det_A == 0:
    print("El sistema no tiene solución única porque el determinante es 0.")
else:
    # Crear matrices modificadas reemplazando cada columna con B
    A_x = A.copy()
    A_x[:, 0] = B  # Reemplazar la primera columna

    A_y = A.copy()
    A_y[:, 1] = B  # Reemplazar la segunda columna

    # Calcular determinantes
    det_Ax = np.linalg.det(A_x)
    det_Ay = np.linalg.det(A_y)

    # Aplicar la regla de Cramer
    x_sol = det_Ax / det_A
    y_sol = det_Ay / det_A

    # Mostrar los resultados
    print("\n🔹 Solución usando el método de Cramer con NumPy:")
    print(f"x = {x_sol}")
    print(f"y = {y_sol}")

    # Validación con SymPy
    x, y = sp.symbols('x y')
    eq1 = sp.Eq(2*x + y, 8)
    eq2 = sp.Eq(x + 3*y, 13)

    sol = sp.solve((eq1, eq2), (x, y))
    print("\n🔹 Verificación con SymPy:")
    print(f"x = {sol[x]}")
    print(f"y = {sol[y]}")
