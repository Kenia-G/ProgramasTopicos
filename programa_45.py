from customtkinter import *

def sumar(entrada01, entrada02):
    suma = (int(entrada01.get()) + int(entrada02.get()))
    texto04.configure(text = suma)

ventanita = CTk()
ventanita.geometry("500x500+100+100")

texto01 = CTkLabel(ventanita, text = "dame A")
texto01.pack()

entrada01 = CTkEntry(ventanita)
entrada01.pack()

texto02 = CTkLabel(ventanita, text = "dame B")
texto02.pack()

entrada02 = CTkEntry(ventanita)
entrada02.pack()

boton = CTkButton(ventanita, text = "sumar", command =lambda: sumar(entrada01, entrada02))
boton.pack()


texto03 = CTkLabel(ventanita, text = "resultado")
texto03.pack()

texto04 = CTkLabel(ventanita, text = "0", font = ("Arial", 20), text_color = "red")
texto04.pack()







ventanita.mainloop()