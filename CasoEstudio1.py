def perimetro_triangulo(cateto1: float, cateto2: float) ->float:
    hipotenusa = calcular_hip(cateto1, cateto2)
    return cateto1 + cateto2 + hipotenusa

def calcular_hip(cateto1: float, cateto2: float)->float:
    suma_cuadrados = (cateto1 ** 2) + (cateto2 ** 2)
    #La funcion Pow no se que es 
    #Por esa razon lo busque y lo que encontre 
    #Es que sirve para realizar una potenciacion
    #Toma pow(base, exponente) en este caso
    #La base es el resultado guardado en suma_cuadrados
    #Y el exponente es 0.5
    hipotenusa = pow(suma_cuadrados, 0.5)
    return hipotenusa

cadena_cat_1 = input("Indique la Longitud del primer cateto")
cadena_cat_2 = input("Indique la Longitud del segundo cateto")
cat_1 = float(cadena_cat_1)
cat_2 = float(cadena_cat_2)

perimetro = perimetro_triangulo(cat_1, cat_2)

print ("El perimetro de un triangulo rectangulo que catetos de longitud", cat_1, "y", cat_2, "es", perimetro)