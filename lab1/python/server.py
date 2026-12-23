from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORT = 3002
BASE_DIR = Path(__file__).resolve().parent
HTML = 'text/html; charset=utf-8'
CSS = 'text/css; charset=utf-8'

# Явна відповідність маршруту й файла
ROUTES = {
    '/': ('index.html', HTML),
    '/about': ('about.html', HTML),
    '/styles.css': ('styles.css', CSS),
}


class Handler(BaseHTTPRequestHandler):
    def send(self, status, content_type, text):
        body = text.encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split('?', 1)[0]  # параметри запиту не впливають на маршрут
        status = 200 if path in ROUTES else 404
        name, content_type = ROUTES.get(path, ('404.html', HTML))
        text = (BASE_DIR / 'public' / name).read_text(encoding='utf-8')
        self.send(status, content_type, text)


if __name__ == '__main__':
    server = ThreadingHTTPServer(('localhost', PORT), Handler)
    print(f'Сервер запущено: http://localhost:{PORT}', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
