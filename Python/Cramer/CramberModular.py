import numpy as np
import sympy as sp

def cramer_manual():
    # Pedir el número de ecuaciones (y variables)
    n = int(input("Ingrese el número de ecuaciones (y variables): "))

    # Crear matrices vacías
    A = []
    B = []

    # Ingresar la matriz de coeficientes y el vector de términos independientes
    print("\nIngrese los coeficientes de la matriz A (separados por espacios):")
    for i in range(n):
        fila = list(map(sp.Rational, input(f"Fila {i+1}: ").split()))
        if len(fila) != n:
            print("Error: debes ingresar exactamente", n, "valores por fila")
            return
        A.append(fila)

    print("\nIngrese los términos independientes (vector B):")
    for i in range(n):
        B.append(sp.Rational(input(f"b{i+1}: ")))
        
        
    # Convertir matriz  de Sympy
    A_sym = sp.Matrix(A)
    B_sym = sp.Matrix(B)
    
    # Determinate de la matrix
    det_A =A_sym.det()

    
    if det_A == 0:
        print("\nEl sistema no tiene solución única porque el determinante es 0.")
        return None

    # Resolver por Cramer
    soluciones = []
    for i in range(n):
        A_i = A_sym.copy()
        A_i[:, i] = B_sym # Reemplazar la columna i con el vector B
        det_Ai = A_i.det()
        soluciones.append(det_Ai / det_A)

    # Mostrar resultados
    print("\n🔹 Solución usando el método de Cramer con NumPy:")
    for i, sol in enumerate(soluciones):
        print(f"x{i+1} = {sol}")

    # verifiacion con SymPy
    #print("\n🔹 Verificación con SymPy:")
    variables = sp.symbols(f"x1:{n+1}")  # Crear variables simbólicas x1, x2, ..., xn
    ecuaciones = []
    
    for i in range(n):
        ecuacion = sum(A_sym[i, j] * variables[j] for j in range(n)) - B_sym[i]
        ecuaciones.append(sp.Eq(ecuacion, 0))

    sol_sympy = sp.solve(ecuaciones, variables)
    
    print("\n🔹 Verifacion con SymPy:")
    for var, val in sol_sympy.items():
        print(f"{var} = {val}") #Ahora si imprimira fracciones

# Ejecutar el método con ingreso manual
cramer_manual()