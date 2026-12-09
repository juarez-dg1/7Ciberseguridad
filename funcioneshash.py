import hashlib

texto = "prueba de hash"
hash_fijo = hashlib.sha1(texto.encode("UTF-8")).hexdigest()
print("Texto original: ", texto)
print("Hash SHA-1: ", hash_fijo)
hash_fijo2 = hashlib.sha256(texto.encode("UTF-8")).hexdigest()
print("Hash SHA-256: ", hash_fijo2)

with open("yare.jpg", "rb") as file:
    ujum = file.read()
    hash_ujum = hashlib.sha256(ujum).hexdigest()
    file.close
print("Hash SHA-256 de ujum.jpg: ", hash_ujum)