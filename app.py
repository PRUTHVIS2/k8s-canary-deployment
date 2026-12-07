import os
from http.server import BaseHTTPRequestHandler, HTTPServer

# The version comes from the Docker image (set by the Dockerfile below)
VERSION = os.environ.get("VERSION", "unknown")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(f"Hello from {VERSION} (new release)\n".encode())

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
