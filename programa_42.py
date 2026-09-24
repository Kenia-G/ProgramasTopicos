from customtkinter import *

ventanita = CTk()

ventanita.geometry("900x300+200+200")

ventanita.title("EL PEAK DE LA INGENIERIA")

texto1 = CTkLabel(ventanita, text="holanda")
texto1.pack()

texto2 = CTkLabel(ventanita, text="holandaaaaa", font=("Arial", 20), text_color="red")
texto2.pack()

texto3 = CTkLabel(ventanita, text="bienvenido", font=("Arial", 50, "italic"), text_color="red")
texto3.pack()

ventanita.mainloop()