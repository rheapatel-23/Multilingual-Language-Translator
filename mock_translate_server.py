import json
import http.server
import socketserver


class MockTranslateHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/translate":
            self.send_response(404)
            self.end_headers()
            return

        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        try:
            data = json.loads(body.decode())
        except Exception:
            self.send_response(400)
            self.end_headers()
            return

        q = data.get("q", "")
        target = data.get("target", "en")
        translated = f"{q} (mock-{target})"

        resp = {"translatedText": translated}
        resp_bytes = json.dumps(resp).encode()

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(resp_bytes)))
        self.end_headers()
        self.wfile.write(resp_bytes)


def run(host: str = "127.0.0.1", port: int = 8000):
    with socketserver.TCPServer((host, port), MockTranslateHandler) as httpd:
        print(f"Mock translate server listening on http://{host}:{port}/translate")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description="Run a mock translate server")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8000)
    args = p.parse_args()
    run(args.host, args.port)
