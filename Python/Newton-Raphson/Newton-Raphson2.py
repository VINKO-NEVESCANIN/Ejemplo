import pandas as pd
import sympy as sp
import numpy as np  # Importamos numpy

# Definir la variable simbólica
x = sp.symbols('x')

# Definir la función de forma simbólica
f = x**2 - 4  

# Calcular la derivada automáticamente con SymPy
df = sp.diff(f, x)

# Convertir a funciones evaluables en Python usando numpy
f_lambdified = sp.lambdify(x, f, "numpy")
df_lambdified = sp.lambdify(x, df, "numpy")

def newton_raphson_sympy():
    # Pedir valores manualmente
    x0 = float(input("Ingrese el valor inicial x0: "))
    tol = float(input("Ingrese la tolerancia (ejemplo: 1e-6): "))
    max_iter = int(input("Ingrese el número máximo de iteraciones: "))

    x_n = x0
    iteraciones = []
    iteracion = 1

    # Usamos un while en vez de un for
    while iteracion <= max_iter:
        f_x = f_lambdified(x_n)
        df_x = df_lambdified(x_n)

        # Verificamos si hemos alcanzado la tolerancia
        if abs(f_x) < tol:
            print(f"\nRaíz encontrada en x = {x_n:.6f}, iteraciones: {iteracion}")
            break

        # Verificamos si la derivada es cero (para evitar división por cero)
        if df_x == 0:
            print("\nDerivada cero, el método falla.")
            return None

        # Calculamos el siguiente valor de x
        x_nuevo = x_n - f_x / df_x
        iteraciones.append([iteracion, x_n, f_x, df_x, x_nuevo])

        # Actualizamos el valor de x_n para la siguiente iteración
        x_n = x_nuevo
        iteracion += 1

    # Si alcanzamos el número máximo de iteraciones sin encontrar la raíz
    if iteracion > max_iter:
        print("\nNúmero máximo de iteraciones alcanzado.")

    # Crear tabla con Pandas
    df_table = pd.DataFrame(iteraciones, columns=["Iteración", "x", "f(x)", "f'(x)", "x nuevo"])
    print("\nTabla de iteraciones:")
    print(df_table.to_string(index=False))

    return x_n

# Ejecutamos el método
raiz = newton_raphson_sympy()
print(f"\nRaíz aproximada: {raiz:.6f}")
