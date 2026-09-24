# CLASES Y OBJETOS EN PYTHON
class Persona:

    #__init__ es el constructor de una clase en python
    def __init__(self, nombre, estatura, edad):
        self.__nombre = nombre
        self.__estatura = estatura
        self.__edad = edad

    @property
    def nombre(self):
        return self.__nombre

    @property
    def estatura(self):
        return self.__estatura

    @property
    def edad(self):
        return self.__edad

    

    def comer(self):
        print("estoy comiendo")

    def respirar(self):
        print("estoy respirando")

    def dormir(self):
        print("estoy durmiendo")




beto = Persona("alberto", 1.78, 57)

print(f"mi nombre es: {beto.nombre}")
print(f"mi estatura es: {beto.estatura}")
print(f"mi edad es: {beto.edad}")

print()

alex = Persona("alex", 1.83, 21)
print(f"el nombre es: {alex.nombre}")
print(f"la estatura es: {alex.estatura}")
print(f"la edad es: {alex.edad}")

beto.dormir()
beto.respirar()
beto.comer()

print()

alex.dormir()
alex.respirar()
alex.comer()