mensaje = "mi buen amor pues la verdad no hay otra cosa que yo pueda hacer tu no cambiaras no me vas a convencer de que ahora si todo va a estar bien"
clave = "nocqponeraqui"
print (clave * len(mensaje))
print (len(clave * len(mensaje)))
print (len(mensaje))

clave_repetida = clave * (len(mensaje)// len(clave))
print (clave_repetida)