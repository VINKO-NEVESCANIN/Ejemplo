import numpy as np

def f(x):
    return x**2 - 4 # Funcion f(x) = x^2 - 4

def df(x):
    return 2*x # Derivida f(x) = 2x

def newton_raphson(x0, tol=1e-6, max_iter = 100):
    x_n = x0 # valor inicial
    for i in range(max_iter):
        f_x = f(x_n)
        df_x = df(x_n)
    
        if abs(f_x) < tol: # Si la aproximacion es suficiente, se detiene
            print(f"Raiz econtrada en x = {x_n:.6f}, interaciones: {i}")
            return x_n
    
        if df_x == 0: #Evitar division por cero
            print("Derivida cero, el metodo falla")
            return None
    
        x_n = x_n - f_x / df_x # Formula de Newton-Raphson
        print(f"Interacion {i+1}: x = {x_n:.6f}")
    
    print("Numero maximo de interacions alcanzado")
    return x_n

# Valor inicial cercano a la raiz
raiz = newton_raphson(3)
print(f"\nRaiz Aproximada: {raiz:.6f}")