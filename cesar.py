def encriptar():
    mensaje = input("Ingresa el mensaje: ")
    llave = input("Ingresa la lleve: ")
    tex_ecriptado = ""
    for letra in mensaje:
        cod_letra = ord(letra)
        new_letra = cod_letra + int(llave)
        tex_ecriptado += chr(new_letra)
    print (tex_ecriptado)
    return tex_ecriptado

def descriptado():
    mensaje = input("Ingresa el mensaje: ")
    llave = int(input("Ingresa la llave: "))
    llave = llave*(-1)
    tex_desencriptado = ""
    for letra in mensaje:
        cod_letra = ord(letra)
        new_letra = cod_letra + llave
        tex_desencriptado += chr(new_letra)
    print(tex_desencriptado)
    return tex_desencriptado

encriptar()
descriptado()