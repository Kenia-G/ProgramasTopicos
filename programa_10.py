# calcular el area de un circulo
# f-string = secuencia de caracteres con formato
# a una cadena se le puede agregar valores de objetos
# y darle formato

# 

print("dame radio: ")
radio = float(input())

area = radio*radio*3.1416

print("el area es:", area)
print(f"el area es: {area:.2f} metros cuadrados")