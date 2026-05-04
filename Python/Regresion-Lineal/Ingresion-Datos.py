import tkinter as tk
from tkinter import messagebox
from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

# Datos de entrenamiento: [Tamaño en m²], Precio en miles de pesos
X = np.array([[50], [60], [70], [80], [100], [120], [150], [170],[200],[220]])  # Tamaño
y = np.array([850, 1000, 1150, 1300, 1600, 1900, 2300, 2600, 3000, 3500])       # Precio

# Entrenar el modelo
modelo = LinearRegression()
modelo.fit(X, y)

# Función para predecir
def predecir():
    try:
        tamaño = float(entry_tamaño.get())
        nueva_casa = np.array([[tamaño]])
        precio = modelo.predict(nueva_casa)[0]
        resultado_var.set(f"Precio estimado: ${precio:,.0f} mil pesos")
        mostrar_grafica(tamaño, precio)
    except ValueError:
        messagebox.showerror("Error", "Ingresa un número válido.")

# Mostrar gráfica
def mostrar_grafica(tamaño, precio):
    plt.figure(figsize=(6, 4))
    plt.scatter(X, y, color='blue', label='Datos reales')
    plt.plot(X, modelo.predict(X), color='red', label='Línea de regresión')
    plt.scatter([tamaño], [precio], color='green', label='Predicción')
    plt.xlabel("Tamaño (m²)")
    plt.ylabel("Precio (miles de pesos)")
    plt.title("Predicción del precio de una casa")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# Interfaz
ventana = tk.Tk()
ventana.title("Predicción de Precio de Casa")
ventana.geometry("350x200")

tk.Label(ventana, text="Tamaño de casa (m²):").pack(pady=10)
entry_tamaño = tk.Entry(ventana)
entry_tamaño.pack()

tk.Button(ventana, text="Predecir precio", command=predecir).pack(pady=10)

resultado_var = tk.StringVar()
tk.Label(ventana, textvariable=resultado_var, font=("Arial", 16)).pack(pady=10)

ventana.mainloop()
