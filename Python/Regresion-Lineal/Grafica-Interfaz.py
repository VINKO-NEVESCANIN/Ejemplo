import tkinter as tk
from tkinter import messagebox
from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

# Datos de entrenamiento
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([1.5, 3.1, 4.2, 5.0, 7.1])

# Crear y entrenar el modelo
modelo = LinearRegression()
modelo.fit(X, y)

# Función para predecir
def predecir():
    try:
        horas = float(entry_horas.get())
        nueva_X = np.array([[horas]])
        prediccion = modelo.predict(nueva_X)
        resultado_var.set(f"Predicción: {prediccion[0]:.2f}")
        mostrar_grafica(horas, prediccion[0])
    except ValueError:
        messagebox.showerror("Error", "Ingresa un número válido.")

# Función para mostrar la gráfica
def mostrar_grafica(horas, prediccion):
    plt.figure(figsize=(6, 4))
    plt.scatter(X, y, color='blue', label='Datos reales')
    plt.plot(X, modelo.predict(X), color='red', label='Línea de regresión')
    plt.scatter([horas], [prediccion], color='green', label='Predicción')
    plt.xlabel("Horas de estudio")
    plt.ylabel("Calificación")
    plt.title("Regresión Lineal")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# Interfaz
ventana = tk.Tk()
ventana.title("Predicción de Calificación")
ventana.geometry("300x200")

tk.Label(ventana, text="Horas de estudio:").pack(pady=10)
entry_horas = tk.Entry(ventana)
entry_horas.pack()

tk.Button(ventana, text="Predecir", command=predecir).pack(pady=10)

resultado_var = tk.StringVar()
tk.Label(ventana, textvariable=resultado_var, font=("Arial", 14)).pack(pady=10)

ventana.mainloop()
