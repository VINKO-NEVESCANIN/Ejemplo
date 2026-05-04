from google.colab import files
import pandas as pd
import io
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, clear_output

# Crear widgets
cargar_button = widgets.Button(description="Cargar archivo CSV")
entrada = widgets.IntSlider(value=2025, min=1900, max=2030, step=1, description='Año:')
boton_calcular = widgets.Button(description="Calcular")
output = widgets.Output()

df = None  # Variable global para almacenar los datos

# Función para cargar el archivo
def cargar_archivo(b):
    global df
    output.clear_output()
    with output:
        try:
            archivos = files.upload()
            nombre_archivo = list(archivos.keys())[0]
            df = pd.read_csv(io.BytesIO(archivos[nombre_archivo]))
            df.columns = df.columns.str.strip()  # Limpiar espacios en nombres de columnas

            columnas_requeridas = ['Fecha', 'Población', 'Edad promedio', 'Hombres', 'Mujeres',
                                   'Empleo', 'Nivel de educacion', 'Migracion', 'Economia']
            if not all(col in df.columns for col in columnas_requeridas):
                print("❌ El archivo debe contener las siguientes columnas:")
                print(columnas_requeridas)
                return
            print("✅ Archivo cargado correctamente:")
            print(df.head())
        except Exception as e:
            print(f"⚠️ Ocurrió un error al cargar el archivo: {e}")

# Función para interpolar todas las variables y graficarlas
def calcular_poblacion(b):
    global df
    output.clear_output(wait=True)
    with output:
        if df is None:
            print("⚠️ Primero debes cargar el archivo.")
            return

        try:
            # Extraer año de la columna 'Fecha'
            df['Año'] = df['Fecha'].str[:4].astype(int)

            # Columnas a interpolar
            columnas = ['Población', 'Edad promedio', 'Hombres', 'Mujeres',
                        'Empleo', 'Nivel de educacion', 'Migracion', 'Economia']
            
            año_futuro = entrada.value
            resultados = {}

            # Interpolación y graficado por columna
            for col in columnas:
                agrupado = df.groupby('Año')[col].mean().reset_index()
                x = agrupado["Año"].values
                y = agrupado[col].values

                valor_interp = np.interp(año_futuro, x, y)
                resultados[col] = valor_interp

                # Graficar
                plt.figure(figsize=(8, 4))
                plt.plot(x, y, 'o-', label=f'{col} original')
                plt.plot(año_futuro, valor_interp, 'ro', label=f'Interpolado')
                plt.xlabel('Año')
                plt.ylabel(col)
                plt.title(f'Aproximación de {col} para el año {año_futuro}')
                plt.legend()
                plt.grid(True)
                plt.show()

            # Mostrar resultados interpolados
            print(f"\n🔍 Resultados aproximados para el año {año_futuro}:")
            for col, val in resultados.items():
                print(f"  {col}: {val:,.2f}")

        except Exception as e:
            print(f"⚠️ Ocurrió un error al calcular la interpolación: {e}")

# Conectar botones a funciones
cargar_button.on_click(cargar_archivo)
boton_calcular.on_click(calcular_poblacion)

# Mostrar interfaz
display(cargar_button, entrada, boton_calcular, output)
