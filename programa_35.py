# CLASES Y OBJETOS EN PYTHON
class Persona:

    #__init__ es el constructor de una clase en python
    def __init__(self):
        self.nombre = "alberto"
        self.estatura = 1.78
        self.edad = 57

    def comer(self):
        print("estoy comiendo")

    def respirar(self):
        print("estoy respirando")

    def dormir(self):
        print("estoy durmiendo")

beto = Persona()

print(f"mi nombre es: {beto.nombre}")
print(f"mi estatura es: {beto.estatura}")
print(f"mi edad es: {beto.edad}")

alex = Persona()
print(f"el nombre es: {alex.nombre}")
print(f"la estatura es: {alex.estatura}")
print(f"la edad es: {alex.edad}")
