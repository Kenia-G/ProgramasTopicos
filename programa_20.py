a = [4, 3, 2, 3.6, "python"]
b = (4, -1, 4.6, "hola")
c = "python"

for x in b:
    print(x)

for y in a:
    print(y)

# "y" no tiene un tipo definido, se le va asignando el tipo segun el tipo de datos
# que tenga almacenado el objeto iterador

for z in c:
    print(z)