# una funcion que retorna dos valores
def calcular_per_area(lado, ancho):
    area = lado*ancho
    perimetro = 2*lado + 2*ancho
    return [area, perimetro] #cuando se pone lo del retorno asi, se genera una tuple

# si agregamos [] y en medio los valores que devuelven, se vuelven de tipo lista

resultado = calcular_per_area(3, 4)

print(resultado, type(resultado))
area = resultado[0]
perimetro = resultado[1]
print("area: ", area, "perimetro: ", perimetro)

area, perimetro = calcular_per_area(7, 10)
print(f"area: {area} perimetro: {perimetro}")