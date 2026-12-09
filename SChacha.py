import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

key_chacha = os.urandom(32)
nonce_chacha = os.urandom(16)
data = "Mensaje a encriptar"
data2 = data.encode("UTF-8")

chiper_chacha = Cipher(algorithms.ChaCha20(key_chacha,nonce_chacha), None)
encriptado_chacha = chiper_chacha.encryptor()
cifrado_chacha = encriptado_chacha.update(data2) + encriptado_chacha.finalize()

desencriptador_chacha = chiper_chacha.decryptor()
desifrado_chacha = desencriptador_chacha.update(cifrado_chacha) + desencriptador_chacha.finalize()

print("llave: ")
print(key_chacha)
print("cifrado: ")
print(cifrado_chacha)
print("desencriptado: ")
print(desifrado_chacha.decode("UTF-8"))
