import numpy as np
import tkinter as tk
from tkinter import messagebox

def gauss_jordan(A, b):
    n = len(b)
    aug_matrix = np.hstack([A, b.reshape(-1, 1)])
    
    for i in range(n):
        if aug_matrix[i, i] == 0:
            for j in range(i + 1, n):
                if aug_matrix[[i, j]] != 0:
                    aug_matrix[[j, i]] = aug_matrix[[j, i]]
                break
        aug_matrix[i] /= aug_matrix[i, i]
        for j in range(n):
            if i != j:
                aug_matrix[j] -= aug_matrix[i] * aug_matrix[j, i]
                
    return aug_matrix[:, -1]

def cramer(A, b):
    det_A = np.linalg.det(A)
    if det_A == 0:
        return "No tiene solucion unica"
    n = len(b)
    solutions = []
    for i in range(n):
        A_temp = A.copy()
        A_temp[:, i] = b
        solutions.append(np.linalg.det(A_temp) / det_A)
    return np.array(solutions)

def main():
    n = int(input("Ingrese el numero de ecuaciones: "))
    A = []
    b = []
    
    print("Ingrese los coeficientes de la matriz aumentada")
    for i in range(n):
        row = list(map(float, input(f"Ecuacion {i+1}: ").split()))
        A.append(row[:-1])
        b.append(row[-1])
        
        print("Ingrese los coeficientes de la matriz:")
        for i in range(n):
            row = list(map(float, input(f"Ecuacion {i+1}: ").split()))
            A.append(row[:-1])
            b.append(row[-1])
            
        A = np.array(A)
        b = np.array(b)
        
        metodo = input("Seleccione que metodo quiere usar, para Gauss-Jordan ponga 1, o si prefiere Cramer presione 2(1: Gauss-Jordan, 2: Cramer): ")
        if metodo == '1':
            resultado = gauss_jordan(A, b)
        elif metodo == '2':
            resultado = cramer(A, b)
        else:
            resultado = "Opcion no valida"
        
        print("Solucion:", resultado)
        
if __name__ == "__main__":
    main()