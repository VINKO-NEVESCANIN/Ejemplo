import numpy as np
import tkinter as tk
from tkinter import messagebox

def gauss_jordan(A, b):
    n = len(b)
    aug_matrix = np.hstack([A, b.reshape(-1, 1)])
    
    for i in range(n):
        if aug_matrix[i, i] == 0:
            for j in range(i + 1, n):
                if aug_matrix[j, i] != 0:
                    aug_matrix[[i, j]] = aug_matrix[[j, i]]
                    break
        aug_matrix[i] /= aug_matrix[i, i]
        for j in range(n):
            if i != j:
                aug_matrix[j] -= aug_matrix[i] * aug_matrix[j, i]
    
    return aug_matrix[:, -1]

def cramer(A, b):
    det_A = np.linalg.det(A)
    if det_A == 0:
        return "No tiene solución única"
    n = len(b)
    solutions = []
    for i in range(n):
        A_temp = A.copy()
        A_temp[:, i] = b
        solutions.append(np.linalg.det(A_temp) / det_A)
    return np.array(solutions)

def calcular():
    try:
        n = int(entry_n.get())
        A = []
        b = []
        for i in range(n):
            valores = list(map(float, entries[i].get().split()))
            A.append(valores[:-1])
            b.append(valores[-1])
        
        A = np.array(A)
        b = np.array(b)
        
        metodo = metodo_var.get()
        if metodo == 1:
            resultado = gauss_jordan(A, b)
        elif metodo == 2:
            resultado = cramer(A, b)
        else:
            resultado = "Seleccione un método"
        
        messagebox.showinfo("Solución", f"Resultado: {resultado}")
    except Exception as e:
        messagebox.showerror("Error", f"Entrada inválida: {e}")

def crear_campos():
    for widget in frame.winfo_children():
        widget.destroy()
    
    try:
        n = int(entry_n.get())
        global entries
        entries = []
        for i in range(n):
            lbl = tk.Label(frame, text=f"Ecuación(Separadas por espacio) {i+1}:")
            lbl.pack()
            entry = tk.Entry(frame, width=40)
            entry.pack()
            entries.append(entry)
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número válido de ecuaciones")

root = tk.Tk()
root.title("Calculadora de Sistemas de Ecuaciones")

tk.Label(root, text="Número de ecuaciones:").pack()
entry_n = tk.Entry(root)
entry_n.pack()
tk.Button(root, text="Generar Campos", command=crear_campos).pack()

frame = tk.Frame(root)
frame.pack()

metodo_var = tk.IntVar()
tk.Radiobutton(root, text="Gauss-Jordan", variable=metodo_var, value=1).pack()
tk.Radiobutton(root, text="Cramer", variable=metodo_var, value=2).pack()

tk.Button(root, text="Calcular", command=calcular).pack()
root.mainloop()
