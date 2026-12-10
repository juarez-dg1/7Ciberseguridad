mensaje_encriptado = input("Mensaje a encriptar: ")
alfabeto = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLOPQRSTUVWXYZ" 
cripto = ""

for posicion in range(len(alfabeto)):
    for letra in mensaje_encriptado:
        if letra in alfabeto:
            indice = alfabeto.index(letra)
            nueva_posicion = (indice - posicion) % len(alfabeto)
            cripto += alfabeto[nueva_posicion]
    print (f"Posicion: {posicion}: {cripto} resultado")
    cripto = ""