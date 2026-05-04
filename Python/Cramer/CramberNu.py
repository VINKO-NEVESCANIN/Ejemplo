import numpy as np
import sympy as sp

def ingresar_matriz(n):
    """Solicita al usuario ingresar los coeficientes de la matriz A y el vector B."""
    A = []
    B = []

    print("\nIngrese los coeficientes de la matriz A:")
    for i in range(n):
        fila = list(map(float, input(f"Fila {i+1} separada por espacios: ").split()))
        if len(fila) != n:
            print("Error: Debes ingresar exactamente", n, "números por fila.")
            return None, None
        A.append(fila)

    print("\nIngrese los valores del vector B:")
    for i in range(n):
        B.append(float(input(f"B[{i+1}]: ")))

    return sp.Matrix(A), sp.Matrix(B)

def resolver_cramer(A_sym, B_sym):
    """Resuelve el sistema de ecuaciones usando la regla de Cramer."""
    n = A_sym.shape[0]
    det_A = A_sym.det()

    if det_A == 0:
        print("El sistema no tiene solución única porque el determinante es 0.")
        return None

    soluciones = {}
    for i in range(n):
        A_i = A_sym.copy()
        A_i[:, i] = B_sym  # Reemplazar la columna i con el vector B
        soluciones[f"x{i+1}"] = A_i.det() / det_A

    return soluciones

def resolver_numpy(A_sym, B_sym):
    """Convierte las matrices de SymPy a NumPy y resuelve con NumPy."""
    A_np = np.array(A_sym).astype(float)  # Sin evalf, mantener como simbólico
    B_np = np.array(B_sym).astype(float)  # Sin evalf, mantener como simbólico

    sol_np = np.linalg.solve(A_np, B_np)  # Resolver sistema Ax = B
    return sol_np


# Solicitar el tamaño de la matriz
n = int(input("Ingrese el número de ecuaciones: "))

# Ingresar valores manualmente
A_sym, B_sym = ingresar_matriz(n)

if A_sym is not None and B_sym is not None:
    print("\n🔹 Matriz A ingresada:\n", A_sym)
    print("\n🔹 Vector B ingresado:\n", B_sym)

    # Resolver con la regla de Cramer en SymPy
    soluciones_sympy = resolver_cramer(A_sym, B_sym)
    if soluciones_sympy:
        print("\n🔹 Solución con SymPy (en fracciones):")
        for var, sol in soluciones_sympy.items():
            print(f"{var} = {sol}")

    # Resolver con NumPy
    soluciones_numpy = resolver_numpy(A_sym, B_sym)
    if soluciones_numpy is not None:
        print("\n🔹 Solución con NumPy (en decimales):")
        for i, sol in enumerate(soluciones_numpy.flatten()):
            print(f"x{i+1} = {sol:.6f}")
