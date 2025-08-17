from tkinter import *
from tkinter import messagebox
import tkinter.ttk as ttk

# Crear ventana principal
ventana = Tk()
ventana.title("Hola Mundo Tkinter")
ventana.geometry("420x420")
ventana.configure(bg="#E3F2FD")  # color de fondo azul claro

# ----- Función del botón -----
def saludar():
    nombre = entrada.get()  # obtiene lo que escribas
    if nombre.strip() == "":
        messagebox.showwarning("Aviso", "Por favor escribe tu nombre.")
    else:
        messagebox.showinfo("Saludo", f"Hola {nombre} de 3N")

# ----- Marco principal -----
marco = Frame(ventana, bg="#BBDEFB", bd=5, relief="ridge")
marco.place(x=50, y=80, width=320, height=200)

# Etiqueta
etiqueta1 = Label(marco, text="Ingresa nombre:", bg="#BBDEFB", font=("Arial", 12, "bold"))
etiqueta1.place(x=20, y=20)

# Entrada de texto
entrada = Entry(marco, width=25, bd=3, relief="sunken", font=("Arial", 11))
entrada.place(x=20, y=60)

# Botón
boton = Button(marco, text="Saludar", bg="#64B5F6", fg="white",
               font=("Arial", 11, "bold"), bd=3, relief="raised",
               command=saludar)
boton.place(x=90, y=110, width=120, height=40)

# Loop principal
ventana.mainloop()


