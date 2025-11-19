

import tkinter as tk

# Diccionario de operaciones
operaciones = {
    "Sumar": lambda x, y: f"La suma de {x} y {y} es: {x + y}",
    "Restar": lambda x, y: f"La resta de {x} y {y} es: {x - y}",
    "Multiplicar": lambda x, y: f"La multiplicación de {x} y {y} es: {x * y}",
    "Dividir": lambda x, y: f"La división de {x} entre {y} es: {x / y}" if y != 0 else "Error: División entre cero"
}

# Función para ejecutar la operación seleccionada
def operar(tipo):
    num1 = float(entrada1.get())
    num2 = float(entrada2.get())
    mensaje = operaciones[tipo](num1, num2)
    resultado.config(text=mensaje)

# Crear ventana
ventana = tk.Tk()
ventana.title("Calculadora sin condicionales")
ventana.geometry("350x300")

# Entradas
entrada1 = tk.Entry(ventana)
entrada2 = tk.Entry(ventana)
entrada1.pack(pady=5)
entrada2.pack(pady=5)

# Botones (usando los nombres clave del diccionario)
for tipo in operaciones:
    tk.Button(ventana, text=tipo, command=lambda t=tipo: operar(t)).pack(pady=3)

# Etiqueta resultado
resultado = tk.Label(ventana, text="Resultado:")
resultado.pack(pady=10)

# Ejecutar
ventana.mainloop()
