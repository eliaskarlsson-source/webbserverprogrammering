from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from pathlib import Path
 
class LoggHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        print(f"GET-förfrågan till: {self.path}")
        print(f"Headers: {dict(self.headers)}")

        if self.path in ("/", "/5.3.html"):
            html_path = Path(__file__).with_name("5.3.html")
            if html_path.exists():
                content = html_path.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)
            else:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b"Hittar inte register.html")
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Sidan finns inte")
 
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        raw_body = self.rfile.read(content_length).decode('utf-8')
        print(f"POST-data: {raw_body}")

        if self.path == "/register":
            fields = parse_qs(raw_body)
            name = fields.get("name", [""])[0]
            email = fields.get("email", [""])[0]
            age = fields.get("age", [""])[0]
            terms = "Ja" if fields.get("terms", [""])[0] else "Nej"

            response_html = f"""
            <!doctype html>
            <html lang=\"sv\">
            <meta charset=\"utf-8\">
            <title>Tack för registrering</title>
            <body>
              <h1>Tack!</h1>
              <p>Namn: {name}</p>
              <p>E-post: {email}</p>
              <p>Ålder: {age}</p>
              <p>Godkänt villkor: {terms}</p>
              <p><a href=\"/\">Tillbaka</a></p>
            </body>
            </html>
            """.encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(response_html)))
            self.end_headers()
            self.wfile.write(response_html)
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Fel endpoint")
 
httpd = HTTPServer(('localhost', 8080), LoggHandler)
httpd.serve_forever()