from typing_extensions import Required
from google.colab import files
import pandas as pd
import io
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, clear_output

# Botón para cargar archivo
cargar_button = widgets.Button(description="Cargar archivo CSV")
entrada = widgets.IntSlider(value=2025, min=1900, max=2030, step=1, description='Año:')
boton_calcular = widgets.Button(description="Calcular")
output = widgets.Output()

df = None  # Variable global para almacenar los datos

# Función para cargar archivo CSV
def cargar_archivo(b):
    global df
    output.clear_output()
    with output:
        try:
            archivos = files.upload()
            nombre_archivo = list(archivos.keys())[0]
            df = pd.read_csv(io.BytesIO(archivos[nombre_archivo]))
            df.columns = df.columns.str.strip()  # Limpiar espacios
            Required_columns = ['Fecha', 'Población', 'Edad promedio', 'Hombres', 'Mujeres', 'Empleo', 'Nivel de educacion', 'Migracion', 'Economia']
            if not all(col in df.columns for col in Required_columns):
                print("El archivo debe contener las columnas con los nombres correspondientes.")
                return
            print("Archivo cargado correctamente.")
            print(df.head())
        except Exception as e:
            print(f"Ocurrió un error: {e}")

# Función para interpolar y graficar población
def calcular_poblacion(b):
    global df
    output.clear_output(wait=True)
    with output:
        if df is None:
            print("Primero debes cargar el archivo.")
            return

        try:
            df['Año'] = df['Fecha'].str[:4].astype(int)
            agrupado = df.groupby('Año')['Población'].mean().reset_index()

            x = agrupado["Año"].values
            y = agrupado["Población"].values
            año_futuro = entrada.value

            poblacion_aproximada = np.interp(año_futuro, x, y)
            print(f"Población aproximada para {año_futuro}: {poblacion_aproximada:,.0f}")

            plt.figure(figsize=(10, 5))
            plt.plot(x, y, 'o-', label='Población simulada')
            plt.plot(año_futuro, poblacion_aproximada, 'ro', label='Aproximación')
            plt.xlabel('Año')
            plt.ylabel('Población')
            plt.title('Aproximación de la población de México (simulada)')
            plt.legend()
            plt.grid(True)
            plt.show()
        except Exception as e:
            print(f"Ocurrió un error al calcular la población: {e}")

# Conectar botones a funciones
cargar_button.on_click(cargar_archivo)
boton_calcular.on_click(calcular_poblacion)

# Mostrar la interfaz
display(cargar_button, entrada, boton_calcular, output)