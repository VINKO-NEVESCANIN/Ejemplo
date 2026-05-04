import numpy as np

# Definimos una matriz de transformación (ejemplo: rotación 90°)
theta = np.pi / 2  # 90 grados en radianes
A = np.array([[np.cos(theta), -np.sin(theta)],
              [np.sin(theta),  np.cos(theta)]])

# Definimos un vector
v = np.array([1, 0])

# Aplicamos la transformación lineal
v_transformed = A @ v  # Multiplicación matriz-vector

print("Vector original:", v)
print("Vector transformado:", v_transformed)

