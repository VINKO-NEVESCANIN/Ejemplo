print("Calculadora de Promedio - ¿Aprobaste o reprobaste?")

# Entrada de datos
cal1 = float(input("Ingresa la primera calificación: "))
cal2 = float(input("Ingresa la segunda calificación: "))
cal3 = float(input("Ingresa la tercera calificación: "))

# Cálculo del promedio
promedio = (cal1 + cal2 + cal3) / 3

# Mostrar resultado
print("Tu promedio es:", promedio)

# Evaluar si aprobó
if promedio >= 70:
    print("✅ ¡Felicidades, aprobaste!")
else:
    print("❌ Lo siento, reprobaste.")





