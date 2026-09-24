# estructura for
# range() es una funcion para crear una secuencia
# de numeros enteros, no es una lista ni tupla
# es estructura que almacena NUMEROS ENTEROS

a = range(5)

# a es un objeto de tipo range
# range es una funcion
# 0, 1, 2, 3, 4, esa es su secuencia

for _ in a:
    print("hola")

# for _ in a, a es una secuencia, 0, 1, 2, 3, 4
# el print intera cada elemento de esa secuencia hasta que ya
# no exista
# el for necesita un objeto interador

# un objeto interador es un objeto que tiene una secuencia de 
# elementos, del tipo que sea

# for _, "_" es un OBJETO ANONIMO

# cuando ocupar un objeto anonimo? cuando quiero que un ciclo 
# se repita las veces que quiera


# el objeto iterador puede ser una lista, tupla, range y un string

for x in a:
    print(".python")
    print(x)

for _ in range(3):
    print("topicos")

for pares in range(0, 31, 2):
    print(pares)

for numero in range(10, -5, -1):
    print(numero)

for numeroos in range(-10, 6, +1):
    print(numeroos)

