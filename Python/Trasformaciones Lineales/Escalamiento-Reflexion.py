import numpy as np

# Definir matrices de transformación
scale_matrix = np.array([[2, 0],
                         [0, 2]])

reflection_matrix = np.array([[1,  0],
                              [0, -1]])

# Vector original
vector = np.array([3, 4])

# Aplicar transformaciones
v_scaled = scale_matrix @ vector
v_reflected = reflection_matrix @ vector
combined_matrix = reflection_matrix @ scale_matrix
v_combined = combined_matrix @ vector

# Mostrar resultados
print("Vector original:", vector)
print("Vector escalado:", v_scaled)
print("Vector reflejado:", v_reflected)
print("Vector transformado (Escalamiento + Reflexión):", v_combined)
