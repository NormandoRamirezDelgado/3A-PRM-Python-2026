import ttkbootstrap as tb
import tkinter as tk

def al_cambiar(evento):
    nombres = []
    for posicion in lista.curselection():
        nombres.append(lista.get(posicion))
    resultado.config(text=f"Elegiste {len(nombres)}: {nombres}")


ventana = tb.Window()
ventana.title("Talleres")
lista = tk.Listbox(ventana, selectmode="multiple", height=4, width=30)
lista.pack(padx=10, pady=10)
for taller in ["Robótica", "Ajedrez", "Música", "Danza"]:
    lista.insert("end", taller)
lista.bind("<<ListboxSelect>>", al_cambiar)
resultado = tb.Label(ventana, text="Elige uno o varios talleres")
resultado.pack(pady=(0, 10))

ventana.mainloop()