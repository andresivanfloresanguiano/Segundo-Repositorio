# Galvan Dulce
# PROGRAMACION B

import tkinter as tk
import os
from tkinter import ttk
from PIL import Image , ImageTk


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
figuras = {
 "manzana": os.path.join(BASE_DIR,"manzana.png"),
  "pera": os.path.join(BASE_DIR,"pera.png"),
  "cereza": os.path.join(BASE_DIR,"cereza.png"),
  "uva": os.path.join(BASE_DIR,"uva.png"),
}

def mostrar_imagen(event):
    seleccion = lista_figuras.get(lista_figuras.curselection())
    ruta = figuras.get(seleccion)
    imagen = Image.open(ruta)
    imagen = imagen.resize((200,200))
    imagen_tk = Image.Photoimage(imagen)
    etiqueta_imagen.cofig( image = imagen_tk)
    etiqueta_imagen.image = imagen_tk
    
ventana = tk.Tk()
ventana.title("Ejercicio 03: imagenes")
ventana.geometry("400x400")

titulo = tk.Label(ventana,text="seleciona una figura", font=("Arial",14))
titulo.pack(pady=10)

lista_figuras=tk.Listbox(ventana, font=("Arial",12), height=4)
for figura in figuras.keys():
    lista_figuras.insert(tk.END,figura)
    lista_figuras.pack()

etiqueta_imagen = tk.Label(ventana) 
etiqueta_imagen.pack(pady=20)
 

lista_figuras.bind("<<listboxSelect>>",mostrar_imagen)

ventana.mainloop()

