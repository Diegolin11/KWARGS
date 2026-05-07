





def devolver_distintos():
    lista = []
    for i in range(3):
        numero = int(input("Dime un numero: "))
        lista.append(numero)
    
    return sum(lista)


print(devolver_distintos())



def nombrees():
    letras = []

    nombre = input("Dime tu nombre: ").replace(" ","").lower()
    lista_completa = list(nombre)
    lista_completa.sort()


    for letra in lista_completa:
        if letra not in letras:
            letras.append(letra)

    return letras

print (nombrees())