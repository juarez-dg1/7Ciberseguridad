# programa para contar frecuencias en palabras de texto
import matplotlib.pyplot as plt

def leer_archivo(nombre_archivo):
    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
        contenido = archivo.read()

    contenido_limpio = contenido.lower()
    contenido_limpio = contenido_limpio.lstrip()
    contenido_limpio = contenido_limpio.replace(" ", "")
    contenido_limpio = contenido_limpio.replace("\n", "")
    contenido_limpio = contenido_limpio.replace("\t", "")
    contenido_limpio = contenido_limpio.replace("é", "e")
    contenido_limpio = contenido_limpio.replace("á", "a")
    contenido_limpio = contenido_limpio.replace("í", "i")
    contenido_limpio = contenido_limpio.replace("ó", "o")
    contenido_limpio = contenido_limpio.replace("ú", "u")
    return contenido_limpio

def convertir_minusculas(texto):
    return texto.lower()

def contar_letras(contenido_limpio):
    diccionario = {}
    if contenido_limpio is None:
        return None
    for letra in contenido_limpio:
        if letra in diccionario:
            diccionario[letra] += 1
        else:
            diccionario[letra] = 1
    return diccionario

def graficar_frecuencias(frecuencias):
    if frecuencias is None:
        print("No hay frecuencias para graficar.")
        return

    caracteres = list(frecuencias.keys())
    valores = list(frecuencias.values())
    plt.bar(caracteres, valores)
    plt.xlabel("Caracteres")
    plt.ylabel("Frecuencia")
    plt.title("Frecuencia de caracteres en el archivo")
    plt.show()

def identifica_moda(frecuencias):
   max_frecuencia = max(frecuencias.values())
   moda = [letra for letra, frecuencia in frecuencias.items() if frecuencia == max_frecuencia]
   return moda

def diferencia_ascii_moda(moda):
    for letra in moda:
        diferencia_a = abs(ord(letra) - ord('a'))
        diferencia_e = abs(ord(letra) - ord('e'))
        #diferencia_o = abs(ord(letra) - ord('o'))
        print(f"Diferencia ASCII entre '{letra}' y 'a': {diferencia_a}")
        print(f"Diferencia ASCII entre '{letra}' y 'e': {diferencia_e}")
        #print(f"Diferencia ASCII entre '{letra}' y 'o': {diferencia_o}")

if __name__ == "__main__":
    nombre_archivo = input ("Ingrese el nombre del archivo: ")
    archivo = leer_archivo(nombre_archivo)
    archivo = convertir_minusculas(archivo) 
    frecuencias = contar_letras(archivo)
    graficar_frecuencias(frecuencias)
    moda = identifica_moda(frecuencias)
    print ("Letras más repetidas (moda): ", moda)
    diferencia_ascii_moda(moda)  
