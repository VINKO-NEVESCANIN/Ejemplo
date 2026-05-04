import numpy as np
from prettytable import PrettyTable

def f(x, a, b, c):
    """ Función cuadrática """
    return a*x**2 + b*x + c

def biseccion(a, b, coef_a, coef_b, coef_c, tol=1e-6, max_iter=100):
    """ Método de bisección con salida en tabla """
    if f(a, coef_a, coef_b, coef_c) * f(b, coef_a, coef_b, coef_c) >= 0:
        print("El intervalo no es válido. La función no cambia de signo.")
        return None

    table = PrettyTable()
    table.field_names = ["Iteración", "a", "b", "c", "f(c)"]

    for i in range(1, max_iter + 1):
        c = (a + b) / 2  # Punto medio
        f_c = f(c, coef_a, coef_b, coef_c)

        # Agregar fila a la tabla
        table.add_row([i, f"{a:.6f}", f"{b:.6f}", f"{c:.6f}", f"{f_c:.6f}"])

        if abs(f_c) < tol:
            print("\nSe encontró una raíz aproximada.\n")
            print(table)
            return c  

        if f_c * f(a, coef_a, coef_b, coef_c) < 0:
            b = c  
        else:
            a = c  

    print("\nSe alcanzó el número máximo de iteraciones.")
    print(table)
    return (a + b) / 2  

# 🔹 Datos de la tabla
x_vals = np.array([5, 4, 3, 2, 1, 0, -1, -2, -3, -4, -5])
y_vals = np.array([89, 59, 35, 17, 5, -1, -1, 5, 17, 35, 59])

# 🔹 Ajuste de la ecuación cuadrática
coef_a, coef_b, coef_c = np.polyfit(x_vals, y_vals, 2)

print(f"\nFunción ajustada: f(x) = {coef_a:.6f}x² + {coef_b:.6f}x + {coef_c:.6f}")

# 🔹 Encontrar raíces con bisección
x1 = biseccion(-3, 0, coef_a, coef_b, coef_c)  # Intervalo izquierdo
x2 = biseccion(0, 3, coef_a, coef_b, coef_c)  # Intervalo derecho

# 🔹 Resultado final
print(f"\nLas raíces aproximadas son: x1 = {x1:.6f}, x2 = {x2:.6f}")
