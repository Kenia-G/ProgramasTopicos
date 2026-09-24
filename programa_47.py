# calcular de pesos a dolares y euros

from customtkinter import *

def calcularD(entrada):
    pesos = float(entrada.get())
    dolares = pesos / 18.5
    euros = pesos / 19.89

    resultadoD.configure(text=f"{dolares:.2f} dolares")
    resultadoE.configure(text=f"{euros:.2f} euros")


ventanita = CTk()
ventanita.geometry("400x200+100+100")

texto01 = CTkLabel(ventanita, text = "dame la cantidad de pesos")
texto01.pack()

entrada01 = CTkEntry(ventanita)
entrada01.pack()


boton = CTkButton(ventanita, text = "convertir", command = lambda: calcularD(entrada01))
boton.pack(pady = 10)

resultadoD = CTkLabel(ventanita, text = "0.0 dolares", font = ("Arial", 20), text_color = "blue")
resultadoD.pack(pady = 2)

resultadoE = CTkLabel(ventanita, text = "0.0 euros", font = ("Arial", 20), text_color = "red")
resultadoE.pack(pady = 2)

ventanita.mainloop()