"""A web server with NO framework, using only Python's standard library.

Run it:   python raw_server.py
Visit:    http://localhost:5555/  and  http://localhost:5555/nope

Watch the terminal: every HTTP request the browser sends is printed.
Notice how much plumbing we do by hand (status line, headers, routing).
That plumbing is exactly what Flask takes off our plate.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 5555


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # 1. The REQUEST: method + path + HTTP version, then headers.
        print("\n========== REQUEST ==========")
        print(self.requestline)
        print(self.headers)

        # 2. "Routing" by hand: we inspect the path ourselves.
        if self.path == "/":
            status = 200
            body = "<h1>Hello from a raw Python server!</h1>"
        else:
            status = 404
            body = f"<h1>404: nothing lives at {self.path}</h1>"

        # 3. The RESPONSE: status line, headers, blank line, body.
        encoded = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)
        print(f"========== RESPONSE: {status} ==========")


if __name__ == "__main__":
    print(f"Listening on http://localhost:{PORT} (Ctrl+C to stop)")
    HTTPServer(("localhost", PORT), Handler).serve_forever()
