from http.server import BaseHTTPRequestHandler, HTTPServer
import json
class Servidor(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers["Content-Length"])
        body = self.rfile.read(length)
        data = json.loads(body)
        respuesta = {"recibido": data['a'] + data['b']}
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(respuesta).encode())

server = HTTPServer(("localhost", 8000), Servidor)
server.serve_forever()