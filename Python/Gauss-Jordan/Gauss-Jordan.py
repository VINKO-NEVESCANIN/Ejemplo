import numpy as np

def gauss_jordan(A,b):
    """Aplicar el metodo Gauss-Jordan para resolver Ax = b"""
    n = len(A)
    #Convertir a tipo flotante
    A = A.astype(float)
    b = b.astype(float)
    
    # Matriz aumenta [A|b]
    Ab = np.hstack([A, b.reshape(-1,1)])
    
    for i in range(n):
        #Pivoteo: Asegurar que el pivote sea 1
        Ab[i] = Ab[i] / Ab[i, i]
        
        #Hacer ceros en la columna del pivote
        for j in range(n):
            if i != j:
                Ab[j] -= Ab[i] * Ab[j, i]
                
    #Extraer la solucion
    x = Ab[:, -1]
    return x

#Definir sistema de ecuaciones: Ax = b
A = np.array([[2, -1, 1],
              [1,  3, 2],
              [1, -1, 2]])

b = np.array([8, 13, 7])

#Resolver con Gauss-Jordan
solucion = gauss_jordan(A, b)
print("\nSolucion del sistema:")
print(solucion)
    