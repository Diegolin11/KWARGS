
lista = [2,5,8,9,4,10,15,24,0]

def contar_primos(*args):
    lista_nueva=[]
    contador = 0
    args = [numero for numero in args if numero != 0]
    
    for numero in args:
        
        
        if numero %2 == 0:
            
            contador += 1
            lista_nueva.append(numero)
    return(f"la cantidad de numero primos es {contador}\n La lista de numero primos es {lista_nueva}")

print(contar_primos(*lista))


