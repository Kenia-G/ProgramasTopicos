import customtkinter as ctk

ventanita = ctk.CTk()
#crea ventana


ventanita.geometry("400x200+200+200")
#ancho, alto, posicion x, posicion y. de la ventana en la pantalla


ventanita.title("python")
#para darle un titulo a la ventana

ventanita.configure(fg_color="blue")
#para cambiar el color de fondo de la ventana

ventanita.configure(fg_color="#1F2937")
#tambien se puede cambiar el color con el codigo hexadecimal

ventanita.resizable(False, False)
#para que la ventana no se pueda redimensionar, es decir, que no se pueda cambiar el tamaño de la ventana

ventanita.iconbitmap("iconogatito.ico")

ventanita.mainloop()
#para que la ventana se mantenga abierta, es decir, que no se cierre inmediatamente