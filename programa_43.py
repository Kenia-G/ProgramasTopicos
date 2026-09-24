from customtkinter import *

def imprimir():
    print("hola")

ventanita = CTk()
texto01 = CTkLabel(ventanita, text="baila como juana la cubana")
texto01.pack()

boton = CTkButton(ventanita, text="okey")
boton.pack()

boton02 = CTkButton(ventanita, text="si", command = imprimir)
boton02.pack()







ventanita.mainloop()