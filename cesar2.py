def encriptar():
    nombre_archivo = input ("Ingrese el nombre del archivo: ")
    mensaje = leer_archivo(nombre_archivo)
    llave = input("Ingresa la llave: ")
    tex_ecriptado = ""
    for letra in mensaje:
        if letra == " ":  
            tex_ecriptado += " "
        else:
            cod_letra = ord(letra)
            new_letra = cod_letra + int(llave)
            tex_ecriptado += chr(new_letra)
    print(tex_ecriptado)
    escribir_archivo("mensaje_encriptado.txt", tex_ecriptado)
    return tex_ecriptado

def descriptado():
    mensaje = input("Ingresa el mensaje: ")
    llave = int(input("Ingresa la llave: "))
    llave = llave * (-1)
    tex_desencriptado = ""
    for letra in mensaje:
        if letra == " ": 
            tex_desencriptado += " "
        else:
            cod_letra = ord(letra)
            new_letra = cod_letra + llave
            tex_desencriptado += chr(new_letra)
    print(tex_desencriptado)
    return tex_desencriptado

def leer_archivo(nombre_archivo):
    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
        contenido = archivo.read()
    return contenido

def escribir_archivo(nombre_archivo, contenido):
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        nombre_archivo = ("texto_encriptado.txt")
        archivo.write(contenido)

if __name__ == "__main__":
    
    encriptar()
    #descriptado()
