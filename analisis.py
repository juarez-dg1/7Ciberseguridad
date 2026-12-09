#programa para contar frecuencias de palabras en texto

#crear el archivo
#crear metodo o función
#mandar a llamar el archivo txt
#limpiar el archivo
#contar las letras, contabilizar

import matplotlib.pyplot as plt

def leer_archivo(nombre_archivo):
    with open(nombre_archivo, "r") as archivo:
        contenido = archivo.read()

        contenido_limpio = contenido.lower()
        contenido_limpio = contenido_limpio.replace(" ","")
        contenido_limpio = contenido_limpio.replace("\n","")
        contenido_limpio = contenido_limpio.replace("\t","")
        contenido_limpio = contenido_limpio.replace("á","a")
        contenido_limpio = contenido_limpio.replace("é","e")
        contenido_limpio = contenido_limpio.replace("í","i")
        contenido_limpio = contenido_limpio.replace("ó","o")
        contenido_limpio = contenido_limpio.replace("ú","u")
        contenido_limpio = contenido_limpio.replace("&","")
        contenido_limpio = contenido_limpio.replace("$","")
        return contenido_limpio

def contar_letras(contenido_limpio):
    diccionario={}
    if contenido_limpio is None:
        return None
    for letra in contenido_limpio:
        if letra in diccionario:
            diccionario[letra]+=1
        else:
            diccionario[letra]=1
    return diccionario

def graficar_frecuencias(frecuencias):
    if frecuencias is None:
        return
    caracteres = list(frecuencias.keys())
    valores = list(frecuencias.values())
    plt.bar(caracteres, valores) 
    plt.xlabel('Caracteres')
    plt.ylabel('Frecuencia')
    plt.title('Frecuencia de caracteres en el archivo: ')
    plt.show()

def identifica_moda(frecuencias):
    max_frecuencia = max(frecuencias.values())
    moda = {letra for letra, frecuencia in frecuencias.items() if frecuencia == max_frecuencia}
    return moda

def obtener_llaves(moda):
    letra_moda = next(iter(moda))

    ascii_moda = ord(letra_moda)

    llave_a = ascii_moda - ord('a')
    llave_e = ascii_moda - ord('e')

    print("Si la moda representa 'a', la posible llave es:", llave_a)
    print("Si la moda representa 'e', la posible llave es:", llave_e)

    return llave_a, llave_e

if __name__=="__main__":
    nombre_archivo = input("Ingresa el nombre del archivo: ")
    archivo = leer_archivo(nombre_archivo)
    frecuencias = contar_letras(archivo)
    print("Frecuencias de letras: ", frecuencias)
    graficar_frecuencias(frecuencias)
    moda = identifica_moda(frecuencias)
    print("La letra con mayor frecuencia es: ", moda)

    llave1, llave2 = obtener_llaves(moda)