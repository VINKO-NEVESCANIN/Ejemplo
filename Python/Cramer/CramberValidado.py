import numpy as np
import sympy as sp

def cramer_manual():
    # Pedir el número de ecuaciones (y variables)
    n = int(input("Ingrese el número de ecuaciones (y variables): "))

    # Crear listas vacías para la matriz de coeficientes y el vector de términos independientes
    A = []
    B = []

    # Ingresar la matriz de coeficientes
    print("\nIngrese los coeficientes de la matriz A (separados por espacios):")
    for i in range(n):
        fila = list(map(float, input(f"Fila {i+1}: ").split()))
        if len(fila) != n:
            print("Error: Debes ingresar exactamente", n, "valores por fila.")
            return
        A.append(fila)

    # Ingresar los términos independientes (vector B)
    print("\nIngrese los términos independientes (vector B):")
    for i in range(n):
        B.append(float(input(f"b{i+1}: ")))

    # Convertir a NumPy para cálculos numéricos
    A_np = np.array(A, dtype=float)
    
    B_np = np.array(B, dtype=float)

    # Determinante de la matriz A
    det_A = np.linalg.det(A_np)

    if np.isclose(det_A, 0):  # Verifica si el determinante es 0 (sistema sin solución única)
        print("\nEl sistema no tiene solución única porque el determinante es 0.")
        return None

    # Resolver por la regla de Cramer
    soluciones = []
    for i in range(n):
        A_i = A_np.copy()
        A_i[:, i] = B_np  # Reemplazar la columna i con el vector B
        det_Ai = np.linalg.det(A_i)
        soluciones.append(det_Ai / det_A)

    # Mostrar resultados numéricos
    print("\n🔹 Solución usando el método de Cramer con NumPy:")
    for i, sol in enumerate(soluciones):
        print(f"x{i+1} = {sol:.6f}")

    # Verificación con SymPy
    print("\n🔹 Verificación con SymPy:")
    variables = sp.symbols(f"x1:{n+1}")  # Crear variables simbólicas x1, x2, ..., xn
    ecuaciones = []

    # Convertir A y B en matrices de SymPy
    A_sym = sp.Matrix(A)
    B_sym = sp.Matrix(B)

    # Crear ecuaciones simbólicas y resolver
    for i in range(n):
        ecuacion = sum(A_sym[i, j] * variables[j] for j in range(n)) - B_sym[i]
        ecuaciones.append(sp.Eq(ecuacion, 0))

    sol_sympy = sp.solve(ecuaciones, variables)

    # Imprimir soluciones simbólicas correctamente alineadas
    for var, val in sol_sympy.items():
        print(f"{var} = {val}")

# Ejecutar el método con ingreso manual
cramer_manual()
