import ttkbootstrap as tb

def saludar(evento=None):
    resultado.config(text=f"¡Hola, {entrada.get()}!")


ventana = tb.Window()

ventana.title("Enter")
ventana.geometry("280x110")
entrada = tb.Entry(ventana, width=25)
entrada.pack(pady=5)
entrada.focus()
entrada.bind("<Return>", saludar)
boton = tb.Button(ventana, text="Saludar", command=saludar)
boton.pack()
resultado = tb.Label(ventana, text="", font=("Arial", 13))
resultado.pack()

ventana.mainloop()