# funcion con parametros por defecto
# funcion que calcule el cuadrado de unn numero

def calcular_cuadrado(numero = 0):
    return numero ** 2

x = calcular_cuadrado()
print(x)
y = calcular_cuadrado(7)
print(y)