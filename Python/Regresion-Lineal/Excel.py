import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Variables globales
modelo = None
X = None
y = None

# Función para cargar archivo Excel
def cargar_excel():
    global X, y, modelo
    archivo = filedialog.askopenfilename(filetypes=[("Archivos Excel", "*.xlsx")])
    if not archivo:
        return
    try:
        df = pd.read_excel(archivo)
        X = df[['tamaño_m2']].values
        y = df['precio_miles'].values
        modelo = LinearRegression()
        modelo.fit(X, y)
        messagebox.showinfo("Éxito", "Archivo cargado y modelo entrenado correctamente.")
    except Exception as e:
        messagebox.showerror("Error al cargar archivo", str(e))

# Función para predecir
def predecir():
    if modelo is None:
        messagebox.showerror("Error", "Primero carga un archivo Excel.")
        return
    try:
        tamaño = float(entry_tamaño.get())
        nueva_casa = np.array([[tamaño]])
        precio = modelo.predict(nueva_casa)[0]
        resultado_var.set(f"Precio estimado: ${precio:,.0f} mil pesos")
        mostrar_grafica(tamaño, precio)
    except ValueError:
        messagebox.showerror("Error", "Ingresa un número válido.")

# Gráfica
def mostrar_grafica(tamaño, precio):
    plt.figure(figsize=(6, 4))
    plt.scatter(X, y, color='blue', label='Datos reales')
    plt.plot(X, modelo.predict(X), color='red', label='Línea de regresión')
    plt.scatter([tamaño], [precio], color='green', label='Predicción')
    plt.xlabel("Tamaño (m²)")
    plt.ylabel("Precio (miles de pesos)")
    plt.title("Predicción del precio de una casa")
    plt.legend()
    plt.grid(False)
    plt.tight_layout()
    plt.show()

# Interfaz gráfica
ventana = tk.Tk()
ventana.title("Predicción de Precio de Casa")
ventana.geometry("400x250")

tk.Button(ventana, text="Cargar archivo Excel", command=cargar_excel).pack(pady=10)

tk.Label(ventana, text="Tamaño de casa (m²):").pack()
entry_tamaño = tk.Entry(ventana)
entry_tamaño.pack()

tk.Button(ventana, text="Predecir precio", command=predecir).pack(pady=10)

resultado_var = tk.StringVar()
tk.Label(ventana, textvariable=resultado_var, font=("Arial", 14)).pack(pady=10)

ventana.mainloop()
