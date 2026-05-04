from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

# Datos de entrenamiento: [Tamaño en m²], Precio en miles de pesos
X = np.array([[50], [60], [70], [80], [100], [120], [150]])  # Tamaño
y = np.array([850, 1000, 1150, 1300, 1600, 1900, 2300])       # Precio (en miles)

# Entrenamos el modelo
modelo = LinearRegression()
modelo.fit(X, y)

# Tamaño de una casa nueva
nueva_casa = np.array([[110]])  # 110 m²
prediccion = modelo.predict(nueva_casa)

print(f"Predicción de precio para casa de 110 m²: ${prediccion[0]:,.0f} mil pesos")

# Visualización
plt.scatter(X, y, color='blue', label='Datos reales')
plt.plot(X, modelo.predict(X), color='red', label='Línea de regresión')
plt.scatter(nueva_casa, prediccion, color='green', label='Predicción (110 m²)')
plt.xlabel("Tamaño (m²)")
plt.ylabel("Precio (miles de pesos)")
plt.title("Predicción del precio de una casa")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
