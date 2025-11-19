import tkinter as tk
from tkinter import messagebox
def abrir_ventana_principal():
    ventana_principal = tk.Tk()
    ventana_principal.title("Ventana Principal")
    ventana_principal.geometry("400x200")
    
    mensaje_bienvenida = tk.Label(ventana_principal, text="¡Bienvenido al sistema!", font=("Arial", 16))
    mensaje_bienvenida.pack(expand=True)
    
    ventana_principal.mainloop()

# Función para verificar la contraseña
def verificar_password():
    password = entrada_password.get()
    if password == "admin123":
        messagebox.showinfo("Resultado", "Acceso correcto")
        ventana.destroy()  # Cierra la ventana de login
        abrir_ventana_principal()  # Abre la ventana principal
    else:
        messagebox.showwarning("Resultado", "Acceso denegado")

# Crear ventana principal (login)
ventana = tk.Tk()
ventana.title("Verificador de acceso")
ventana.geometry("300x150")

# Etiqueta
etiqueta = tk.Label(ventana, text="Ingresa la contraseña:")
etiqueta.pack(pady=10)

# Cuadro de texto (password)
entrada_password = tk.Entry(ventana, show="*")
entrada_password.pack()

# Botón
boton_verificar = tk.Button(ventana, text="Verificar", command=verificar_password)
boton_verificar.pack(pady=10)

# Ejecutar la aplicación
ventana.mainloop()
