import tkinter as tk
from tkinter import messagebox
from sklearn.linear_model import LinearRegression
import numpy as np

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
        prediccion = modelo.predict(np.array([[horas]]))
        resultado_var.set(f"Predicción: {prediccion[0]:.2f}")
    except ValueError:
        messagebox.showerror("Error", "Ingresa un número válido.")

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
