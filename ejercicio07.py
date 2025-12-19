from wsgiref.simple_server import make_server
def app(environ, start_response):
    path = environ["PATH_INFO"]
    if path == "/":
        status = "200 OK"
        respuesta = b"Inicio"
    elif path == "/saludo":
        status = "200 OK"
        respuesta = b"Hola mundo desde WSGI"
    else:
        status = "404 Not Found"
        respuesta = b"404 - Pagina no encontrada"
    start_response(status, [("Content-Type", "text/plain")])
    return [respuesta]
server = make_server("localhost", 8000, app)
print("WSGI corriendo en http://localhost:8000")
server.serve_forever()