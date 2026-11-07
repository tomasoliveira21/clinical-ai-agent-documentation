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
from audio_live import AudioConsultation
from local_models import status as model_status
from terminology import CATALOG
from audio_limits import MAX_AUDIO_BYTES,MAX_JSON_BYTES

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
        elif self.path == '/audio.js':
            body=(ROOT/'audio.js').read_bytes();self.send_response(200);self.send_header('Content-Type','text/javascript; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
        elif self.path == '/api/audio/config':
            self.json_response({**model_status(),'terminology':CATALOG})
        elif self.path == '/api/audio/example':
            self.json_response(read('audio-example.json'))
        elif self.path == '/api/scenarios':
            self.json_response({k:v['title'] for k,v in read('scenarios.json').items()})
        else:
            self.json_response({'error': 'Not found'}, 404)

    def do_POST(self):
        expected = f'http://127.0.0.1:{self.server.server_port}'
        if not self.valid_host() or self.headers.get('Origin') not in (None, expected):
            return self.json_response({'error': 'Origem inválida'}, 403)
        if self.path.startswith('/api/audio/'):
            return self.audio_request()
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
                    previous=SESSIONS.get(sid,{})
                    SESSIONS[sid] = {**previous,'replay': replay, 'review': Review(replay)}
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


    def audio_request(self):
        try:
            length=int(self.headers.get('Content-Length','0'))
            is_upload=self.path=='/api/audio/chunk'
            if not 0<length<=(MAX_AUDIO_BYTES if is_upload else MAX_JSON_BYTES):raise ValueError('Tamanho do pedido inválido.')
            if not is_upload and self.headers.get_content_type()!='application/json':raise ValueError('É necessário JSON.')
            body=self.rfile.read(length)
            payload={} if is_upload else json.loads(body)
            if not isinstance(payload,dict):raise ValueError('Pedido inválido.')
            cookies=SimpleCookie(self.headers.get('Cookie',''));sid=cookies['replay'].value if 'replay' in cookies else None
            with LOCK:
                if self.path=='/api/audio/reset':
                    if sid not in SESSIONS:
                        if len(SESSIONS)>=100:raise ValueError('Demasiadas sessões abertas.')
                        sid=secrets.token_urlsafe(24);SESSIONS[sid]={}
                    SESSIONS[sid]['audio']=AudioConsultation()
                if sid not in SESSIONS or 'audio' not in SESSIONS[sid]:raise ValueError('Comece uma nova consulta por áudio.')
                audio=SESSIONS[sid]['audio']
            # Long inference never holds the global session lock; each patient session is isolated.
            with audio.lock:
                if self.path=='/api/audio/reset':value=audio.view()
                elif self.path=='/api/audio/chunk':
                    speaker={'doctor':'médico','patient':'doente','unknown':'por identificar'}.get(self.headers.get('X-Speaker','unknown'))
                    value=audio.add_audio(body,speaker,self.headers.get('X-Chunk-Id',''))
                elif self.path=='/api/audio/text':value=audio.add_text(payload.get('segments'))
                elif self.path=='/api/audio/edit':value=audio.edit(payload.get('segments'))
                elif self.path=='/api/audio/split':value=audio.split(payload.get('segment_id'),payload.get('position'))
                elif self.path=='/api/audio/analyze':value=audio.analyze()
                elif self.path=='/api/audio/revise':value=audio.revise_facts(payload.get('clinical'))
                elif self.path=='/api/audio/finish':value=audio.finish()
                elif self.path=='/api/audio/approve':
                    if not audio.state.get('audio_finished'):raise ValueError('Prepare e reveja o relatório antes de aprovar.')
                    value=audio.review.approve(payload.get('review_token'),payload.get('note',''),payload.get('confirmed'))
                elif self.path=='/api/audio/export':
                    content=audio.review.export(payload.get('approval_id'));self.send_response(200)
                    self.send_header('Content-Type','application/fhir+json; charset=utf-8');self.send_header('Content-Length',str(len(content)))
                    self.send_header('Content-Disposition','attachment; filename="consulta-audio-fhir-r4.json"');self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(content);return
                else:raise ValueError('Operação de áudio desconhecida.')
            self.json_response(value,cookie=sid)
        except (ValueError,TypeError,KeyError) as error:self.json_response({'error':str(error)},400)
        except TimeoutError:self.json_response({'error':'O modelo local demorou demasiado. Teste uma gravação mais curta.'},504)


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
