import ttkbootstrap as tb

def pintar(color):
    muestra.config(background=color, text=f"Color: {color}")


ventana = tb.Window()
ventana.title("Colores")
muestra = tb.Label(ventana, text="Elige un color", width=24, padding=20, foreground="white", background="gray")
muestra.pack(padx=10, pady=10)
botones = tb.Frame(ventana)
botones.pack(pady=(0, 10))

boton_rojo = tb.Button(botones, text="Rojo", command=lambda: pintar("red"))
boton_rojo.pack(side="left", padx=4)

boton_verde = tb.Button(botones, text="Verde", command=lambda: pintar("green"))
boton_verde.pack(side="left", padx=4)

boton_azul = tb.Button(botones, text="Azul", command=lambda: pintar("blue"))
boton_azul.pack(side="left", padx=4)

ventana.mainloop()