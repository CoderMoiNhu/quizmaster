"""Server xem trước trên máy cá nhân; tự quét thư mục mỗi khi tải danh sách."""
import argparse
import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
from generate_manifest import ROOT, manifest


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def do_GET(self):
        if urlsplit(self.path).path == '/decks/manifest.json':
            try:
                body = json.dumps(manifest(), ensure_ascii=False).encode('utf-8')
            except ValueError as exc:
                self.send_error(422, explain=str(exc))
                return
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().do_GET()


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=8000)
    args = parser.parse_args()
    with ThreadingHTTPServer(('127.0.0.1', args.port), Handler) as server:
        print(f'Mở http://localhost:{args.port} — Ctrl+C để dừng.', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
