import http.server
import socketserver
import platform

PORT = 8000

class MyHandler(http.server.SimpleHTTPRequestHandler):

    def do_GET(self):
        if self.path == '/':
            html = f"""
            <html>
            <head>
                <title>Laptop Specifications</title>
            </head>
            <body>
                <h1>Laptop Device Specifications</h1>

                <h3>Device Details</h3>

                <p>Computer Name: {platform.node()}</p>
                <p>Operating System: {platform.system()}</p>
                <p>OS Version: {platform.version()}</p>
                <p>Processor: {platform.processor()}</p>
                <p>Architecture: {platform.machine()}</p>

            </body>
            </html>
            """

            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(html.encode())

        else:
            self.send_error(404, "Page Not Found")

with socketserver.TCPServer(("", PORT), MyHandler) as server:
    print("Server started at http://127.0.0.1:8000")
    server.serve_forever()