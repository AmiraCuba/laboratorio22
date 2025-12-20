import json
import os
import mimetypes
from wsgiref.simple_server import make_server

DIRECTORIO_BASE = os.path.dirname(os.path.abspath(__file__))
equipos = [
    {"id": 1, "nombre": "Real Madrid", "ciudad": "Madrid", "nivelAtaque": 10, "nivelDefensa": 9},
    {"id": 2, "nombre": "Barcelona", "ciudad": "Barcelona", "nivelAtaque": 9, "nivelDefensa": 8},
    {"id": 3, "nombre": "Melgar", "ciudad": "Arequipa", "nivelAtaque": 5, "nivelDefensa": 4}
]

def app(environ, start_response):
    path = environ.get("PATH_INFO", "")
    metodo = environ.get("REQUEST_METHOD", "GET")
    
    if path.startswith("/static/"):
        ruta_relativa = path.lstrip("/") 
        archivo_path = os.path.join(DIRECTORIO_BASE, ruta_relativa)
        if os.path.exists(archivo_path) and os.path.isfile(archivo_path):
            mime_type, _ = mimetypes.guess_type(archivo_path)
            if mime_type is None:
                mime_type = 'application/octet-stream'
            
            start_response("200 OK", [("Content-Type", mime_type)])
            with open(archivo_path, 'rb') as f:
                return [f.read()]
        else:
            print(" -> ERROR: No se encontró el archivo.")
            start_response("404 Not Found", [("Content-Type", "text/plain")])
            return [b"Archivo no encontrado"]

    elif metodo == "GET" and path == "/equipos":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(equipos).encode("utf-8")]

    elif metodo == "POST" and path == "/equipos":
        try:
            length = int(environ.get("CONTENT_LENGTH", 0))
            body = environ["wsgi.input"].read(length)
            nuevo_equipo = json.loads(body)        
            if equipos:
                nuevo_id = max(e["id"] for e in equipos) + 1
            else:
                nuevo_id = 1
            nuevo_equipo["id"] = nuevo_id
            equipos.append(nuevo_equipo)
            start_response("201 Created", [("Content-Type", "application/json")])
            return [json.dumps(nuevo_equipo).encode("utf-8")]
        except:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"Error en el JSON enviado"]

    elif metodo == "GET" and path.startswith("/equipos/"):
        try:
            id_str = path.split("/")[-1]
            id_buscado = int(id_str)          
            equipo_encontrado = next((e for e in equipos if e["id"] == id_buscado), None)
            if equipo_encontrado:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(equipo_encontrado).encode("utf-8")]
            else:
                start_response("404 Not Found", [("Content-Type", "text/plain")])
                return [b"Equipo no encontrado"]
        except ValueError:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"El ID debe ser un numero"]

    else:
        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"Ruta no encontrada"]

if __name__ == "__main__":
    port = 8000
    server = make_server("localhost", port, app)
    server.serve_forever()