import ttkbootstrap as tb
import tkinter as tk

def agregar():
    texto = entrada.get()
    if texto != "":
        lista.insert("end", texto)
        entrada.delete(0, "end")


def eliminar():
    elegidos = lista.curselection()
    if len(elegidos) == 0:
        aviso.config(text="Primero elige una materia")
    else:
        lista.delete(elegidos[0])
        aviso.config(text="")


ventana = tb.Window()
ventana.title("Mis materias")
lista = tk.Listbox(ventana, width=28, height=6)
lista.pack(padx=10, pady=10)
for materia in ["Programación", "Matemáticas", "Física"]:
    lista.insert("end", materia)
entrada = tb.Entry(ventana, width=28)
entrada.pack()
botones = tb.Frame(ventana)
botones.pack(pady=6)
boton_agregar = tb.Button(botones, text="Agregar", command=agregar)
boton_agregar.pack(side="left", padx=4)
boton_eliminar = tb.Button(botones, text="Eliminar elegida", command=eliminar)
boton_eliminar.pack(side="left", padx=4)
aviso = tb.Label(ventana, text="", bootstyle="danger")
aviso.pack(pady=(0, 8))

ventana.mainloop()