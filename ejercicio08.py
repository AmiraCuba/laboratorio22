from wsgiref.simple_server import make_server
import json

libros = [
    { "id": 1, "titulo": "1984", "autor": "George Orwell", "anio": 1949 },
    { "id": 2, "titulo": "Cien años de soledad", "autor": "Gabriel García Márquez", "anio": 1967 },
    { "id": 3, "titulo": "Don Quijote de la Mancha", "autor": "Miguel de Cervantes", "anio": 1605 },
    { "id": 4, "titulo": "El Principito", "autor": "Antoine de Saint-Exupéry", "anio": 1943 },
    { "id": 5, "titulo": "Orgullo y prejuicio", "autor": "Jane Austen", "anio": 1813 },
    { "id": 6, "titulo": "El Señor de los Anillos", "autor": "J.R.R. Tolkien", "anio": 1954 },
    { "id": 7, "titulo": "Crónica de una muerte anunciada", "autor": "Gabriel García Márquez", "anio": 1981 },
    { "id": 8, "titulo": "Crimen y castigo", "autor": "Fiódor Dostoyevski", "anio": 1866 },
    { "id": 9, "titulo": "Harry Potter y la piedra filosofal", "autor": "J.K. Rowling", "anio": 1997 },
    { "id": 10, "titulo": "Rayuela", "autor": "Julio Cortázar", "anio": 1963 }
]

def app(environ, start_response):
    metodo = environ["REQUEST_METHOD"]
    path = environ["PATH_INFO"]

    if metodo == "GET" and path == "/libros":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(libros).encode()]

    elif metodo == "POST" and path == "/libros":
        try:
            length = int(environ.get("CONTENT_LENGTH", 0))
            body = environ["wsgi.input"].read(length)
            nuevo_libro = json.loads(body)
        except:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"Error al leer JSON"]
        if libros:
            nuevo_id = max(libro["id"] for libro in libros) + 1
        else:
            nuevo_id = 1        
        nuevo_libro["id"] = nuevo_id
        libros.append(nuevo_libro)
        start_response("201 Created", [("Content-Type", "application/json")])
        return [json.dumps(nuevo_libro).encode()]
    
    elif metodo == "GET" and path.startswith("/libros/"):
        try:
            id_buscado = int(path.split("/")[-1])            
            libro_encontrado = None
            for libro in libros:
                if libro["id"] == id_buscado:
                    libro_encontrado = libro
                    break
            
            if libro_encontrado:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(libro_encontrado).encode()]
            else:
                start_response("404 Not Found", [("Content-Type", "text/plain")])
                return [b"Libro no encontrado"]
                
        except ValueError:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"El ID debe ser un numero"]
    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"Ruta no encontrada"]

server = make_server("localhost", 8000, app)
print("Servidor WSGI escuchando en http://localhost:8000")
server.serve_forever()