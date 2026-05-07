

lista = [1,2,3,4,6,8,9,10]


def conteo(*args):
    contador = 0
    chequeo = str(args).count("0")
    if chequeo == 2:
        return True
    return False

print(conteo(lista))


texto = str(input("Ingres un pueño texto")).lower()



def conteo_letras(listaaa):
    contador = 0
    for letra in listaaa:
        contador += str(letra).count("m")
    return f"la letra m en tu texto esta {contador} veces"

   

print (conteo_letras(texto))


