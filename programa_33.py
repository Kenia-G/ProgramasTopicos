# funcion para determinar si los angulos de un triangulo
# suman 180 grados

def determinar_180grados(a = 0, b = 0, c = 0):
    print(a, b, c)
    if a + b +c == 0: 
        return True
    else: return False

r1 =  determinar_180grados()
print(r1)

r2 = determinar_180grados(3)
print(r2)

r3 = determinar_180grados(7, 90)
print(r3)

r4 = determinar_180grados(90, 70, 20)
print(r4)

r5 = determinar_180grados()
print(r5)
