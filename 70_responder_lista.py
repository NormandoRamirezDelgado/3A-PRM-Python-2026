import ttkbootstrap as tb

def al_elegir(evento):
    resultado.config(text=f"Elegiste {lista.get()}")


ventana = tb.Window()
ventana.title("Elegir")
ventana.geometry("280x90")
lista = tb.Combobox(ventana, values=["Programación", "Contabilidad", "Electrónica"], state="readonly")
lista.pack(pady=8)
lista.bind("<<ComboboxSelected>>", al_elegir)
resultado = tb.Label(ventana, text="Elige una carrera")
resultado.pack()

ventana.mainloop()