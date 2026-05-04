import numpy as np

# Función para solicitar valores al usuario
def get_vector():
    x = float(input("Ingresa la coordenada x del vector: "))
    y = float(input("Ingresa la coordenada y del vector: "))
    return np.array([x, y])

# Definir matrices de transformación
scale_matrix = np.array([[2, 0], [0, 2]])  # Escala por 2
reflection_matrix = np.array([[1, 0], [0, -1]])  # Reflexión en el eje X


# Ingresar el vector manualmente
v = get_vector()

# Mostrar opciones al usuario
print("\nElige una transformación:")
print("1. Escalamiento (Multiplica por 2)")
print("2. Reflexión respecto al eje X")
print("3. Ambas (Escalamiento + Reflexión)")

opcion = int(input("Ingresa el número de la opción: "))

# Aplicar la transformación seleccionada
if opcion == 1:
    v_transformed = scale_matrix @ v
    print("Vector escalado:", v_transformed)
elif opcion == 2:
    v_transformed = reflection_matrix @ v
    print("Vector reflejado:", v_transformed)
elif opcion == 3:
    combined_matrix = reflection_matrix @ scale_matrix
    v_transformed = combined_matrix @ v
    print("Vector transformado (Escalamiento + Reflexión):", v_transformed)

else:
    print("Opción no válida")
 