"""Loopback-only demo, isolated replay per browser session; Python standard library."""
import argparse
import asyncio
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import secrets
import threading
from urllib.parse import urlparse
from engine import Replay, read
from fhir_export import Review

ROOT = Path(__file__).resolve().parent
SESSIONS = {}
LOCK = threading.Lock()


class Handler(BaseHTTPRequestHandler):
    def json_response(self, value, status=200, cookie=None):
        body = json.dumps(value, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        if cookie:
            self.send_header('Set-Cookie', f'replay={cookie}; HttpOnly; SameSite=Strict; Path=/')
        self.end_headers()
        self.wfile.write(body)

    def valid_host(self):
        return self.headers.get('Host') == f'127.0.0.1:{self.server.server_port}'

    def do_GET(self):
        if not self.valid_host():
            return self.json_response({'error': 'Host inválido'}, 403)
        if self.path == '/':
            body = (ROOT / 'index.html').read_bytes()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(body)
        elif self.path == '/api/scenarios':
            self.json_response({k:v['title'] for k,v in read('scenarios.json').items()})
        else:
            self.json_response({'error': 'Not found'}, 404)

    def do_POST(self):
        expected = f'http://127.0.0.1:{self.server.server_port}'
        if not self.valid_host() or self.headers.get('Origin') not in (None, expected):
            return self.json_response({'error': 'Origem inválida'}, 403)
        if self.headers.get_content_type() != 'application/json':
            return self.json_response({'error': 'JSON required'}, 415)
        try:
            length = int(self.headers.get('Content-Length', 0))
        except ValueError:
            return self.json_response({'error': 'Invalid body size'}, 400)
        if not 0 < length <= 65536:
            return self.json_response({'error': 'Invalid body size'}, 400)
        try:
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError('Expected a JSON object')
            cookies = SimpleCookie(self.headers.get('Cookie', ''))
            sid = cookies['replay'].value if 'replay' in cookies else None
            with LOCK:
                if self.path == '/api/reset':
                    if len(SESSIONS) > 100:
                        SESSIONS.clear()
                    sid = sid if sid in SESSIONS else secrets.token_urlsafe(24)
                    replay = Replay(payload.get('scenario', 'complete-consultation'))
                    SESSIONS[sid] = {'replay': replay, 'review': Review(replay)}
                    value = replay.state
                elif self.path == '/api/next' and sid in SESSIONS:
                    session = SESSIONS[sid]
                    before = session['replay'].index
                    value = asyncio.run(session['replay'].step())
                    if session['replay'].index != before:
                        session['review'].approved = None
                elif self.path == '/api/review' and sid in SESSIONS:
                    value, _ = SESSIONS[sid]['review'].preview()
                elif self.path == '/api/approve' and sid in SESSIONS:
                    value = SESSIONS[sid]['review'].approve(payload.get('review_token'), payload.get('note'), payload.get('confirmed'))
                elif self.path == '/api/export' and sid in SESSIONS:
                    content = SESSIONS[sid]['review'].export(payload.get('approval_id'))
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/fhir+json; charset=utf-8')
                    self.send_header('Content-Disposition', 'attachment; filename="consulta-sintetica-fhir-r4.json"')
                    self.send_header('Content-Length', str(len(content)))
                    self.send_header('Cache-Control', 'no-store')
                    self.end_headers()
                    self.wfile.write(content)
                    return
                else:
                    return self.json_response({'error': 'Reinicie o cenário'}, 400)
            self.json_response(value, cookie=sid)
        except (ValueError, TypeError, KeyError) as error:
            self.json_response({'error': str(error)}, 400)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8765)
    args = parser.parse_args()
    server = ThreadingHTTPServer(('127.0.0.1', args.port), Handler)
    print(f'PoC: http://127.0.0.1:{server.server_port} — Ctrl+C para terminar', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
