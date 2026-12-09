
from flask import Flask, render_template, request
import rsa
import hashlib
import os

app = Flask(__name__)

# Carpeta donde se guardarán temporalmente los archivos
CARPETA_ARCHIVOS = "archivos"

# Crear la carpeta si no existe
os.makedirs(CARPETA_ARCHIVOS, exist_ok=True)


# Cargar llave pública
def llave_publica():
    with open("public_key1.pem", "rb") as file:
        public_key = rsa.PublicKey.load_pkcs1(file.read())
        return public_key


# Cargar llave privada
def llave_privada():
    with open("private_key1.pem", "rb") as file:
        private_key = rsa.PrivateKey.load_pkcs1(file.read())
        return private_key


# Obtener hash del documento
def hash_documento(documento_path):

    sha = hashlib.sha256()

    with open(documento_path, "rb") as file:

        for bloques in iter(lambda: file.read(2048), b""):
            sha.update(bloques)

    return sha.digest()


# Firmar documento con llave privada
def firma_documento(documento_path, llave_privada):

    hash_doc = hash_documento(documento_path)

    firma = rsa.sign(
        hash_doc,
        llave_privada,
        "SHA-256"
    )

    with open("firma_documento.bin", "wb") as f:
        f.write(firma)

    return "Documento firmado correctamente."


# Verificar firma con llave pública
def verificar_firma(documento_path, llave_publica):

    hash_doc = hash_documento(documento_path)

    try:

        with open("firma_documento.bin", "rb") as file:
            firma = file.read()

        rsa.verify(
            hash_doc,
            firma,
            llave_publica
        )

        return "La firma es válida. El documento no ha sido alterado."

    except FileNotFoundError:

        return "No existe una firma. Primero debe firmar el documento."

    except rsa.VerificationError:

        return "La firma NO es válida. El documento ha sido alterado."

    except Exception as e:

        return f"Error al verificar la firma: {e}"


# Página principal
@app.route("/", methods=["GET", "POST"])
def inicio():

    mensaje = ""

    if request.method == "POST":

        # Verificar que se haya enviado un archivo
        if "archivo" not in request.files:
            mensaje = "No se seleccionó ningún archivo."

            return render_template(
                "index.html",
                mensaje=mensaje
            )

        archivo = request.files["archivo"]

        # Verificar que tenga nombre
        if archivo.filename == "":
            mensaje = "No se seleccionó ningún archivo."

            return render_template(
                "index.html",
                mensaje=mensaje
            )

        # Guardar archivo
        documento_path = os.path.join(
            CARPETA_ARCHIVOS,
            archivo.filename
        )

        archivo.save(documento_path)

        # Cargar llaves existentes
        pub = llave_publica()
        priv = llave_privada()

        accion = request.form["accion"]

        # Firmar
        if accion == "firmar":

            mensaje = firma_documento(
                documento_path,
                priv
            )

        # Verificar
        elif accion == "verificar":

            mensaje = verificar_firma(
                documento_path,
                pub
            )

    return render_template(
        "index.html",
        mensaje=mensaje
    )


if __name__ == "__main__":
    app.run(debug=True)