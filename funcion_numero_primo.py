#funcion para saber si un numero es primo o no
def es_primo(a):
    if a<2:
        return False
    
    for i in range(2,int(a**0.5)+1):
        if a%i==0:
            return False
    return True

