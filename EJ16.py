# ANDRES IVAN FLORES ANGUIANO
# PROGRAMACION B


import tkinter as tk
from tkinter import messagebox

def calcular_promedios():   
    suma_promedios = 0
    materias_validas = 0

    for i in range(len(filas)):
        try:
            cal1 = float(filas[i][1].get())
            cal2 = float(filas[i][2].get())
            cal3 = float(filas[i][3].get())
            promedio = (cal1 + cal2 + cal3) / 3
            filas[i][4].config(text=f"{promedio:.2f}")
            suma_promedios += promedio
            materias_validas += 1
        except ValueError:
            messagebox.showerror("Error", f"Registr Producto{i+1}")

    if materias_validas > 0:
        promedio_final = suma_promedios / materias_validas
        messagebox.showinfo("Promedio", f"La Calificación General es: {promedio_final:.2f}")
    else:
        messagebox.showwarning("Advertencia", "No hay materias válidas para calcular promedio.")

ventana = tk.Tk()
ventana.title("Boleta de Calificaciones")

tk.Label(ventana, text="Nombre del Alumno").grid(row=0, column=0, sticky="w")
entry_nombre = tk.Entry(ventana, width=40)
entry_nombre.grid(row=0, column=1, columnspan=4, sticky="we")

encabezados = ["Materia", "Unidad1", "Unidad2", "Unidad3", "Promedio"]
for col, encabezado in enumerate(encabezados):
    tk.Label(ventana, text=encabezado, font=('Arial', 10, 'bold')).grid(row=1, column=col, padx=5, pady=5)

filas = []
for i in range(3):  
    fila = []
    
    entry_materia = tk.Entry(ventana)
    entry_materia.grid(row=i+2, column=0, padx=5, pady=5)
    fila.append(entry_materia)

    for j in range(1, 4):
        entry_cal = tk.Entry(ventana, width=10)
        entry_cal.grid(row=i+2, column=j, padx=5)
        fila.append(entry_cal)
    
    label_promedio = tk.Label(ventana, text="0.00", width=10, bg="lightgray")
    label_promedio.grid(row=i+2, column=4, padx=5)
    fila.append(label_promedio)

    filas.append(fila)

# btn para calcular
btn_calcular = tk.Button(ventana, text="Calcular", command=calcular_promedios)
btn_calcular.grid(row=7, column=0, columnspan=5, pady=10)

ventana.mainloop()
