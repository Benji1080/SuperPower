import express from 'express';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const app = express();
const PORT = Number(process.env.PORT) || 3000;
const HOST = '0.0.0.0';
const docsDir = path.join(__dirname, 'docs');

app.use(express.static(docsDir));

app.get('/README.md', (_req, res) => {
  res.type('text/plain; charset=utf-8').sendFile(path.join(__dirname, 'README.md'));
});

app.get('/README.en.md', (_req, res) => {
  res.type('text/plain; charset=utf-8').sendFile(path.join(__dirname, 'README.en.md'));
});

app.get('/CHANGELOG.md', (_req, res) => {
  res.type('text/plain; charset=utf-8').sendFile(path.join(__dirname, 'CHANGELOG.md'));
});

app.get('/LICENSE', (_req, res) => {
  res.type('text/plain; charset=utf-8').sendFile(path.join(__dirname, 'LICENSE'));
});

app.get('*', (_req, res) => {
  res.sendFile(path.join(docsDir, 'index.html'));
});

app.listen(PORT, HOST, () => {
  console.log(`Server listening on http://${HOST}:${PORT}`);
});
