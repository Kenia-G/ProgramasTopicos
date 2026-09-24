# funcion muchos parametros o desconocidos

def calcular_algo(*parametros):
    print(parametros)
    print(type(parametros))

calcular_algo()
calcular_algo(4, 3)
calcular_algo(4, 6,"hola")