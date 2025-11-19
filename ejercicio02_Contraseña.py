import tkinter as tk
from tkinter import messagebox
from tkinter import font


def abrir_ventana_principal():
    ventana_principal = tk.Tk()
    ventana_principal.title("Menú Principal")
    ventana_principal.geometry("350x200")
    ventana_principal.configure(bg="#f0f5f8") # color de fondo claro

    mensaje = tk.Label(
        ventana_principal,
        text="¡Bienvenido al sistema de Dulce!",
        font=("Helvetica", 16, "bold"),
        bg="#e0f7fa",
        fg="#00796B"
    )
    mensaje.pack(pady=60)

    ventana_principal.mainloop()

# Función para verificar la contraseña
def verificar_password():
    password = entrada_password.get()
    if password == "234":
        messagebox.showinfo("Acceso", "Acceso correcto")
        ventana.destroy()  # Cierra la ventana de login
        abrir_ventana_principal()  # Abre la nueva ventana
    else:
        messagebox.showerror("Acceso", "Acceso denegado")


ventana = tk.Tk()
ventana.title("Sistema de Acceso")
ventana.geometry("350x200")
ventana.configure(bg="#139cec")  # fondo claro

# Fuentes personalizadas
fuente_titulo = font.Font(family="Helvetica", size=14, weight="bold")
fuente_normal = font.Font(family="Helvetica", size=10)

# Marco centrado
marco = tk.Frame(ventana, bg="#ec00d8", bd=2, relief="groove")
marco.place(relx=0.5, rely=0.5, anchor="center")

# Etiqueta de título
titulo = tk.Label(marco, text="Ingrese su contraseña", font=fuente_titulo, bg="#ffffff")
titulo.pack(padx=20, pady=(15, 5))

# Campo de entrada
entrada_password = tk.Entry(marco, show="*", font=fuente_normal, width=25, bd=2, relief="solid")
entrada_password.pack(pady=5, padx=20)

# Botón de verificación
boton_verificar = tk.Button(
    marco, text="Verificar acceso", command=verificar_password,
    bg="#9017F3", fg="white", font=fuente_normal, padx=10, pady=5,
    activebackground="#0703f4", relief="flat"
)
boton_verificar.pack(pady=(10, 15))


# Ejecutar la aplicación
ventana.mainloop()