mensaje = input("Ingresa el mensaje: ")
llave = int(input("Ingresa la llave de encriptado: "))
tex_encriptado = ""
tex_desencriptado = ""
alfabeto = "abcdefghijklmnñopqrstuvwxzyABCDEFGHIJKLMNÑOPQRSTUVWXYZ"

for letra in mensaje:
    if letra in alfabeto:
        posicion = alfabeto.index(letra)
        nueva_posicion = (posicion + llave) % len(alfabeto)
        tex_encriptado += alfabeto[nueva_posicion]
print(tex_encriptado)

for letra in tex_encriptado:
    if letra in alfabeto:
        posicion = alfabeto.index(letra)
        nueva_posicion = (posicion - llave) % len(alfabeto)
        tex_desencriptado += alfabeto[nueva_posicion]
print(tex_desencriptado)
