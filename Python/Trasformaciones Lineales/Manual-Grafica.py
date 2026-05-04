import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk

def rotation_matrix(angle):
    """Devuelve la matriz de rotación en 2D para un ángulo dado (en grados)."""
    theta = np.radians(angle)
    return np.array([
        [np.cos(theta), -np.sin(theta)],
        [np.sin(theta),  np.cos(theta)]
    ])

def apply_transformation():
    try:
        # Leer valores ingresados
        x = float(entry_x.get())
        y = float(entry_y.get())
        scale_factor = float(entry_scale.get())
        angle = float(entry_angle.get())

        # Crear vector inicial
        v = np.array([x, y])

        # Definir matrices de transformación
        scale_matrix = np.array([[scale_factor, 0], [0, scale_factor]])  # Escalamiento
        reflection_matrix = np.array([[1, 0], [0, -1]])  # Reflexión
        rot_matrix = rotation_matrix(angle)  # Rotación

        # Aplicar transformaciones
        v_transformed = v
        if scale_var.get():
            v_transformed = scale_matrix @ v_transformed
        if reflect_var.get():
            v_transformed = reflection_matrix @ v_transformed
        if rotate_var.get():
            v_transformed = rot_matrix @ v_transformed

        # Graficar resultado
        plot_vectors(v, v_transformed)

    except ValueError:
        result_label.config(text="❌ Error: Ingresa valores numéricos válidos.")

def plot_vectors(original, transformed):
    """Grafica el vector original y el transformado."""
    plt.figure(figsize=(5, 5))
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    plt.grid(True, linestyle="--", linewidth=0.5)

    # Dibujar vectores
    plt.quiver(0, 0, original[0], original[1], angles='xy', scale_units='xy', scale=1, color='blue', label="Original")
    plt.quiver(0, 0, transformed[0], transformed[1], angles='xy', scale_units='xy', scale=1, color='red', label="Transformado")

    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    plt.legend()
    plt.title("Transformación Lineal")
    plt.show()

# Interfaz gráfica con tkinter
root = tk.Tk()
root.title("Transformaciones Lineales")

# Campos de entrada
ttk.Label(root, text="Vector X:").grid(row=0, column=0)
entry_x = ttk.Entry(root)
entry_x.grid(row=0, column=1)

ttk.Label(root, text="Vector Y:").grid(row=1, column=0)
entry_y = ttk.Entry(root)
entry_y.grid(row=1, column=1)

ttk.Label(root, text="Factor de Escalamiento:").grid(row=2, column=0)
entry_scale = ttk.Entry(root)
entry_scale.grid(row=2, column=1)
entry_scale.insert(0, "1")  # Valor por defecto

ttk.Label(root, text="Ángulo de Rotación (°):").grid(row=3, column=0)
entry_angle = ttk.Entry(root)
entry_angle.grid(row=3, column=1)
entry_angle.insert(0, "0")  # Valor por defecto

# Opciones de transformación
scale_var = tk.BooleanVar()
reflect_var = tk.BooleanVar()
rotate_var = tk.BooleanVar()

ttk.Checkbutton(root, text="Escalar", variable=scale_var).grid(row=4, column=0, columnspan=2)
ttk.Checkbutton(root, text="Reflejar en eje X", variable=reflect_var).grid(row=5, column=0, columnspan=2)
ttk.Checkbutton(root, text="Rotar", variable=rotate_var).grid(row=6, column=0, columnspan=2)

# Botón para aplicar transformación
apply_button = ttk.Button(root, text="Aplicar Transformación", command=apply_transformation)
apply_button.grid(row=7, column=0, columnspan=2)

# Etiqueta para mensajes de error
result_label = ttk.Label(root, text="")
result_label.grid(row=8, column=0, columnspan=2)

root.mainloop()
