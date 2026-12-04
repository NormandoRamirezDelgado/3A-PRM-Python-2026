import ttkbootstrap as tb

ventana = tb.Window()
ventana.title("Imágenes")
ventana.geometry("360x360")

escudo = tb.PhotoImage(file="escudo.png")
foto = tb.Label(ventana, image=escudo)
foto.pack(pady=10)
chico = escudo.subsample(2)
boton = tb.Button(ventana, text="Aceptar", image=chico, compound="left")
boton.pack()

ventana.mainloop()