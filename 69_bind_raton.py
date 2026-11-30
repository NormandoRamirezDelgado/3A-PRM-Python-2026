import ttkbootstrap as tb

def entrar(evento):
    zona.config(bootstyle="inverse-success")


def salir(evento):
    zona.config(bootstyle="inverse-secondary")


def clic(evento):
    posicion.config(text=f"Clic en x={evento.x}, y={evento.y}")


ventana = tb.Window()
ventana.title("Ratón")
zona = tb.Label(ventana, text="Pasa el ratón y da clic aquí", bootstyle="inverse-secondary", padding=30)
zona.pack(padx=10, pady=10)
zona.bind("<Enter>", entrar)
zona.bind("<Leave>", salir)
zona.bind("<Button-1>", clic)
posicion = tb.Label(ventana, text="")
posicion.pack(pady=(0, 10))

ventana.mainloop()