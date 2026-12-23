import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';

const PORT = 3001;
const HTML = 'text/html; charset=utf-8';
const CSS = 'text/css; charset=utf-8';

// Читання файла з public/ відносно розташування server.mjs
function load(name, type) {
  return { type, body: readFileSync(new URL(`./public/${name}`, import.meta.url)) };
}

// Явна відповідність маршруту й файла
const routes = new Map([
  ['/', load('index.html', HTML)],
  ['/about', load('about.html', HTML)],
  ['/styles.css', load('styles.css', CSS)],
]);
const notFound = load('404.html', HTML);

const server = createServer((req, res) => {
  const path = req.url.split('?')[0]; // параметри запиту не впливають на маршрут
  const page = routes.get(path);
  const { type, body } = page ?? notFound;

  res.writeHead(page ? 200 : 404, {
    'Content-Type': type,
    'Content-Length': body.length,
  });
  res.end(body);
});

server.listen(PORT, () => {
  console.log(`Сервер запущено: http://localhost:${PORT}`);
});
