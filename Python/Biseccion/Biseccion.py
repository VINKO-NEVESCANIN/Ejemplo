def f(x, a, b, c):
    """ Función cuadrática de la forma ax^2 + bx + c """
    return a*x**2 + b*x + c

def biseccion(a, b, coef_a, coef_b, coef_c, tol=1e-6, max_iter=100):
    """ Método de bisección para encontrar raíces """
    if f(a, coef_a, coef_b, coef_c) * f(b, coef_a, coef_b, coef_c) >= 0:
        print("El intervalo no es válido. La función no cambia de signo.")
        return None


    print("\nIteracion\t a\t\t b\t\t c\t\t f(c)")
    for i in range(1, max_iter +1):
        c = (a + b) / 2  # Punto medio
        f_c = f(c, coef_a, coef_b, coef_c)
        
        print(f"{i}\t {a:.6f}\t {b:.6f}\t {c:.6f}\t {f_c:.6f}")
        
        if abs(f_c) < tol:
            print("\nSe encontro una raiz aproximada.")
            return c
        
        #Evaluar donde esta la raiz y actualizar el intervalo
        if f_c * f(a, coef_a, coef_b, coef_c)<0:
            b = c 
        else:
            a = c
            
    print("\nSe alcanzo el numero maximo de interaciones.")
    return (a + b) / 2 # Aproximacion final

# Pedir los coeficientes al usuario
coef_a = float(input("Ingrese el coeficiente de x^2 (a): "))
coef_b = float(input("Ingrese el coeficiente de x (b): "))
coef_c = float(input("Ingrese el término independiente (c): "))

# Pedir el intervalo
a = float(input("Ingrese el límite inferior del intervalo: "))
b = float(input("Ingrese el límite superior del intervalo: "))

# Llamar al método de bisección
raiz = biseccion(a, b, coef_a, coef_b, coef_c)

# Mostrar el resultado
if raiz is not None:
    print(f"La razi aproximada es: {raiz:.6f}")