import sympy as sp

# Definir los simbolos
x, y = sp.symbols('x y')

# Definir sistema de ecuaciones
eq1 = sp.Eq(2*x + y, 8) # 2x + y = 8
eq2 = sp.Eq(x + 3*y, 13) # x + 3y = 13


# Representar las ecuaciones en forma de matriz
A = sp.Matrix([[2, 1], [1, 3]]) # Matriz de coeficientes
B = sp.Matrix([8, 13]) # Vector de terminos independientes

# Calcular el determinante de A
det_A = A.det()

if det_A == 0:
    print("El sistema no tiene solucion unica porque el determinante es 0.")
else:
    # Calcular determinates de las matrices modificadas
    A_x = A.copy()
    A_x[:, 0] = B # Reemplazar primera columna con B
    det_Ax = A_x.det()
    
    A_y = A.copy()
    A_y[:, 1] = B # Reemplazar segunda columna con B
    det_Ay = A_y.det()
    
    # Aplicar la regla de Crammer
    x_sol = det_Ax / det_A
    y_sol = det_Ay / det_A
    
    # Mostrar los resultados simbolicos
    print("\n Solucion usando el metodo de Cramer:")
    print(f"x = {x_sol}, y = {y_sol}")
    
    # Verificacion son SymPy
    sol = sp.solve((eq1, eq2), (x, y))
    print("\n Verificacion con SymPy:", sol)
    
    
    print("\n🔹 Solución usando el método de Cramer:")
    print(f"x = {x_sol}")
    print(f"y = {y_sol}")

    # Verificación con SymPy
    print("\n🔹 Verificación con SymPy:")
    print(f"x = {sol[x]}")
    print(f"y = {sol[y]}")

    
    