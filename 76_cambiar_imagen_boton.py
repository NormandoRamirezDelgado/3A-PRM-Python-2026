import ttkbootstrap as tb

def agrandar():
    vista.config(image=grande)
    boton.config(text="Ya está al doble", state="disabled")


ventana = tb.Window()
ventana.title("Zoom")
ventana.geometry("600x640")
normal = tb.PhotoImage(file="escudo.png")
grande = normal.zoom(3)
vista = tb.Label(ventana, image=normal)
vista.pack(pady=10)
boton = tb.Button(ventana, text="Agrandar", command=agrandar)
boton.pack()

ventana.mainloop()