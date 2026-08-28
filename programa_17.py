# dado el nombre del dia de la semana
# determinar que numero de dia es, ejem lunes=1...

dia = input()
# dia = input().lower()
# el .lower convierte los caracteres intruducidos a minusculas

if dia == "lunes":
    print(1)
elif dia == " martes":
    print(2)
elif dia == "miercoles":
    print(3)
elif dia == "jueves":
    print(4)
elif dia == "viernes":
    print(5)
else:
    print("opcion invalida")