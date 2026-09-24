# crea un programa para calcular la distancia entre dos puntos en un plano cartesiano

from customtkinter import *

def calcular_distancia(x1, y1, x2, y2):
    distancia = ((int(x2.get()) - int(x1.get()))**2 + (int(y2.get()) - int(y1.get()))**2)**0.5
    resultado.configure(text = f"{distancia:.2f}")

ventanita = CTk()
ventanita.geometry("500x500+100+100")

texto01 = CTkLabel(ventanita, text = "dame x1")
texto01.pack()
entrada01 = CTkEntry(ventanita)
entrada01.pack()

texto02 = CTkLabel(ventanita, text = "dame y1")
texto02.pack()
entrada02 = CTkEntry(ventanita)
entrada02.pack()

texto03 = CTkLabel(ventanita, text = "dame x2")
texto03.pack()
entrada03 = CTkEntry(ventanita)
entrada03.pack()

texto04 = CTkLabel(ventanita, text = "dame y2") 
#esta forma de mostrar un mensaje en la ventana deja que despues podamos modificarlo
texto04.pack()
entrada04 = CTkEntry(ventanita)
entrada04.pack()


#CTkLabel(ventanita, text = "resultado").pack()
#esta otra forma de mostrar un mensaje en la ventana NO DEJA que despues podamos modificarlo

CTkButton(ventanita, text = "calcular", command =lambda: calcular_distancia(entrada01, entrada02, entrada03, entrada04)).pack(pady = 10)

resultado = CTkLabel(ventanita, text = "0.0", font = ("Arial", 25), text_color = "red")
resultado.pack()









ventanita.mainloop()