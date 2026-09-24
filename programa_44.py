from customtkinter import *

def imprimir():
    nombre = entrada.get()
    print(nombre)

ventanita = CTk()

ventanita.geometry("500x500+100+100")

texto = CTkLabel(ventanita, text = "dame tu nombre")
texto.pack()

entrada = CTkEntry(ventanita, placeholder_text="escribe tu nombre aqui")
entrada.pack()

boton = CTkButton(ventanita, text = "imprimir nombre", command=imprimir)
boton.pack()


ventanita.mainloop()