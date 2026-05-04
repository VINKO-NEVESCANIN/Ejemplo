import numpy as np

def get_vector():
    x = float(input("Ingresa la coordenada x del vector: "))
    y = float(input("Ingresa la coordenada y del vector: "))
    return np.array([x, y])

def rotation_matrix(angle):
    """Devuelve la matriz de rotación en 2D para un ángulo dado (en grados)."""
    theta = np.radians(angle)  # Convertimos grados a radianes
    return np.array([
        [np.cos(theta), -np.sin(theta)],
        [np.sin(theta),  np.cos(theta)]
    ])

# Definir matrices de transformación
scale_matrix = np.array([[2, 0], [0, 2]])  # Escalamiento
reflection_matrix = np.array([[1, 0], [0, -1]])  # Reflexión

# Ingresar el vector manualmente
v = get_vector()

# Mostrar opciones al usuario
print("\nElige una transformación:")
print("1. Escalamiento (Multiplica por 2)")
print("2. Reflexión respecto al eje X")
print("3. Rotación en un ángulo personalizado")
print("4. Todas las anteriores")

opcion = int(input("Ingresa el número de la opción: "))

# Aplicar transformación según la opción elegida
if opcion == 1:
    v_transformed = scale_matrix @ v
    print("Vector escalado:", v_transformed)

elif opcion == 2:
    v_transformed = reflection_matrix @ v
    print("Vector reflejado:", v_transformed)

elif opcion == 3:
    angle = float(input("Ingresa el ángulo de rotación en grados: "))
    rot_matrix = rotation_matrix(angle)
    v_transformed = rot_matrix @ v
    print(f"Vector rotado {angle}°:", v_transformed)

elif opcion == 4:
    angle = float(input("Ingresa el ángulo de rotación en grados: "))
    rot_matrix = rotation_matrix(angle)
    combined_matrix = rot_matrix @ reflection_matrix @ scale_matrix
    v_transformed = combined_matrix @ v
    print(f"Vector transformado (Escalamiento + Reflexión + Rotación {angle}°):", v_transformed)

else:
    print("Opción no válida")
