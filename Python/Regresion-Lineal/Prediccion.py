from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

# Datos de ejemplo
X = np.array([[1], [2], [3], [4], [5]])  # Horas de estudio
y = np.array([1.5, 3.1, 4.2, 5.0, 7.1])  # Calificaciones

# Crear y entrenar el modelo
modelo = LinearRegression()
modelo.fit(X, y)

# Hacer una predicción (por ejemplo, para 6 horas de estudio)
horas_estudio = np.array([[6]])
prediccion = modelo.predict(horas_estudio)

print(f"Predicción para 6 horas de estudio: {prediccion[0]:.2f}")

# Visualización
plt.scatter(X, y, color='blue', label='Datos reales')
plt.plot(X, modelo.predict(X), color='red', label='Línea de regresión')
plt.scatter(horas_estudio, prediccion, color='green', label='Predicción (6 hrs)')
plt.xlabel("Horas de estudio")
plt.ylabel("Calificación")
plt.legend()
plt.grid(True)
plt.show()
