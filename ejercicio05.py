from http.server import BaseHTTPRequestHandler, HTTPServer
import json
class Servidor(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            mensaje = """
            <html>
                <body>
                    <h1>Servidor Nativo</h1>
                    <p>Esto es HTML</p>
                </body>
            </html>
            """
            self.wfile.write(mensaje.encode())
        elif self.path == '/saludo':
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            mensaje = {"msg": "Hola"}
            self.wfile.write(json.dumps(mensaje).encode())

server = HTTPServer(("localhost", 8000), Servidor)
server.serve_forever()