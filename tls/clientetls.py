import socket, ssl

HOST = '192.168.6.4'
PORT = 4001

contexto = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
contexto.check_hostname = False
contexto.verify_mode = ssl.CERT_NONE 

with socket.create_connection((HOST, PORT)) as sock:
    with contexto.wrap_socket(sock, server_hostname=HOST) as cliente:
        print("Conectado con versión:", cliente.version())
        cliente.sendall(b"ola de ola no ola de ola de mar\n")