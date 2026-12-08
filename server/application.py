"""Simple HTTP server demo module."""

import http.server
import socketserver

PORT = 8000

class TestMe:
    """Demo helper class for unit testing."""

    def take_five(self):
        """Return 5."""
        return 5

    def port(self):
        """Return configured server port."""
        return PORT

if __name__ == "__main__":
    Handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("serving at port", PORT)
        httpd.serve_forever()
