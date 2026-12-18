"""API de la practica: informa su estado general y su salud."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            codigo = 200
            response = {"aplicacion": "DevOps Demo", "estado": "funcionando"}
        elif self.path == "/health":
            codigo = 200
            response = {"status": "error"}
        else:
            codigo = 404
            response = {"error": "Recurso no encontrado"}

        self.send_response(codigo)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())


server = HTTPServer(("0.0.0.0", 5000), Handler)
print("Servidor iniciado en puerto 5000", flush=True)
server.serve_forever()
