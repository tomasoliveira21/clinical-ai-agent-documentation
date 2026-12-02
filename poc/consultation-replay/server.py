"""Loopback-only demo, isolated replay per browser session; Python standard library."""
import argparse
import asyncio
from copy import deepcopy
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import secrets
import sqlite3
import threading
from time import monotonic
from urllib.parse import parse_qs, urlsplit
from engine import Replay, read
from fhir_export import Review
from audio_live import AudioConsultation, now
from local_models import status as model_status
from terminology import CATALOG
from audio_limits import MAX_AUDIO_BYTES,MAX_JSON_BYTES
from beta_access import BETA_COOKIE, SESSION_LIFETIME, local_account
from beta_workspace import DEFAULT_PATIENT, context_at, patient_catalog, with_reviewed_history
from consultation_store import ConsultationStore
from hybrid_retrieval import vectors_ready
from history_graph import tracking_graph

ROOT = Path(__file__).resolve().parent
ARCHITECTURE_DIR = ROOT.parent.parent / 'docs' / 'architecture' / 'module-2-live-consultation'
BETA_DIAGRAMS = {
    '/api/beta/architecture.svg': ARCHITECTURE_DIR / 'implemented-architecture.svg',
    '/api/beta/exemplo-omeprazol.svg': ARCHITECTURE_DIR / 'exemplo-omeprazol.svg',
}
BETA_ASSETS = {
    '/beta/style.css': ('beta/style.css', 'text/css'),
    '/beta/login.js': ('beta/login.js', 'text/javascript'),
    '/beta/workspace.js': ('beta/workspace.js', 'text/javascript'),
}
SESSION_LIMIT = 100


class ConsultationServer(ThreadingHTTPServer):
    def __init__(self, address, beta=None, storage_path=':memory:'):
        self.beta = beta
        self.beta_case = Replay('complete-consultation') if beta else None
        self.patients = patient_catalog(self.beta_case) if beta else {}
        self.sessions = {}
        self.lock = threading.Lock()
        super().__init__(address, Handler)
        try:
            self.store = ConsultationStore(storage_path) if beta else None
        except (OSError, sqlite3.Error):
            super().server_close()
            raise
        self.beta_cookie = f'{BETA_COOKIE}_{self.server_port}'

    def server_close(self):
        super().server_close()
        if self.store is not None:
            self.store.close()

    def patient_history(self, code, cutoff):
        return with_reviewed_history(self.patients[code], self.store, cutoff)


class Handler(BaseHTTPRequestHandler):
    def json_response(self, value, status=200, cookie=None, beta_cookie=None):
        body = json.dumps(value, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        if cookie and not self.server.beta:
            self.send_header('Set-Cookie', f'replay={cookie}; HttpOnly; SameSite=Strict; Path=/')
        if beta_cookie is not None:
            age = SESSION_LIFETIME if beta_cookie else 0
            self.send_header('Set-Cookie', f'{self.server.beta_cookie}={beta_cookie}; HttpOnly; SameSite=Strict; Path=/; Max-Age={age}')
        self.end_headers()
        self.wfile.write(body)

    def valid_host(self):
        return self.headers.get('Host') == f'127.0.0.1:{self.server.server_port}'

    def cookie_value(self, name):
        cookies = SimpleCookie(self.headers.get('Cookie', ''))
        return cookies[name].value if name in cookies else None

    def session_id(self):
        if not self.server.beta:
            return self.cookie_value('replay')
        sid = self.cookie_value(self.server.beta_cookie)
        with self.server.lock:
            session = self.server.sessions.get(sid)
            if session and session['expires_at'] > monotonic():
                return sid
            self.server.sessions.pop(sid, None)
        return None

    def beta_login(self):
        if self.headers.get_content_type() != 'application/json':
            return self.json_response({'error': 'É necessário JSON.'}, 415)
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if not 0 < length <= 4096:
                raise ValueError
            payload = json.loads(self.rfile.read(length))
            email, password = payload['email'], payload['password']
            if not isinstance(email, str) or not isinstance(password, str):
                raise ValueError
            email.encode()
            password.encode()
        except (ValueError, KeyError, TypeError):
            return self.json_response({'error': 'Pedido de login inválido.'}, 400)
        result = self.server.beta.verify(email, password)
        if result == 429:
            return self.json_response({'error': 'Demasiadas tentativas. Aguarde um minuto.'}, 429)
        if result == 401:
            return self.json_response({'error': 'E-mail ou palavra-passe inválidos.'}, 401)
        now = monotonic()
        sid = secrets.token_urlsafe(32)
        with self.server.lock:
            sessions = self.server.sessions
            expired = [token for token, session in sessions.items() if session['expires_at'] <= now]
            for token in expired:
                del sessions[token]
            sessions.pop(self.cookie_value(self.server.beta_cookie), None)
            if len(sessions) >= SESSION_LIMIT:
                return self.json_response({'error': 'Demasiadas sessões abertas.'}, 503)
            sessions[sid] = {'expires_at': now + SESSION_LIFETIME}
        return self.json_response({'ok': True}, beta_cookie=sid)

    def redirect(self, location):
        self.send_response(303)
        self.send_header('Location', location)
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', '0')
        self.end_headers()

    def serve_asset(self, path, mime, workspace=False):
        body = (ROOT / path).read_bytes()
        if workspace:
            body = body.replace(b'</head>', b'<link rel="stylesheet" href="/beta/style.css"></head>', 1)
            body = body.replace(b'<body>', b'<body class="beta-workspace">', 1)
            architecture = (ROOT / 'beta/architecture.html').read_bytes()
            validation = (ROOT / 'beta/validation.html').read_bytes()
            footer = b'<footer class="footer">'
            body = body.replace(footer, architecture + validation + footer, 1)
            body = body.replace(b'</body>', b'<script src="/beta/workspace.js"></script></body>', 1)
        self.send_response(200)
        self.send_header('Content-Type', f'{mime}; charset=utf-8' if mime.startswith('text/') else mime)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Permissions-Policy', 'microphone=(self), camera=()')
        self.end_headers()
        self.wfile.write(body)

    def patient_code(self):
        return self.headers.get('X-Patient-Id', DEFAULT_PATIENT) if self.server.beta else DEFAULT_PATIENT

    def beta_workspace(self, sid):
        code = self.patient_code()
        if code not in self.server.patients:
            return self.json_response({'error': 'Utente desconhecido.'}, 404)
        patient = self.server.patients[code]
        with self.server.lock:
            session = self.server.sessions.get(sid)
            if session is None:
                return self.json_response({'error': 'Inicie sessão para continuar.'}, 401)
            default = self.server.beta_case
            replay = session.get('replay') if code == DEFAULT_PATIENT else None
            replay_state = deepcopy(replay.state) if replay else None
            audio = session.get('audio_by_patient', {}).get(code)
        replay_case = replay or default
        replay_cutoff = (replay_state or {}).get('cutoff') or replay_case.case['start_at']
        if audio is not None:
            with audio.lock:
                audio_state = audio.view()
        else:
            audio_state = None
        cutoff = now()
        active_history = self.server.patient_history(code, cutoff)
        return self.json_response({
            'patient': patient.summary(),
            'patients': [item.summary() for item in self.server.patients.values()],
            'audio': audio_state,
            'replay': replay_state,
            'context': {
                'audio': context_at(active_history, cutoff),
                'replay': context_at(replay_case, replay_cutoff) if code == DEFAULT_PATIENT else None,
            },
        })

    def do_GET(self):
        if not self.valid_host():
            return self.json_response({'error': 'Host inválido'}, 403)
        if self.server.beta:
            if self.path == '/':
                if self.session_id():
                    return self.redirect('/consulta')
                return self.serve_asset('beta/login.html', 'text/html')
            url = urlsplit(self.path)
            if url.path == '/consulta':
                if not self.session_id():
                    return self.redirect('/')
                code = parse_qs(url.query).get('utente', [DEFAULT_PATIENT])[0]
                if code not in self.server.patients:
                    return self.redirect('/consulta')
                return self.serve_asset('index.html', 'text/html', workspace=True)
            if self.path in BETA_ASSETS:
                return self.serve_asset(*BETA_ASSETS[self.path])
            if self.path.startswith('/api/'):
                sid = self.session_id()
                if not sid:
                    return self.json_response({'error': 'Inicie sessão para continuar.'}, 401)
                if self.path == '/api/beta/workspace':
                    return self.beta_workspace(sid)
                diagram = BETA_DIAGRAMS.get(self.path)
                if diagram and diagram.is_file():
                    return self.serve_asset(diagram, 'image/svg+xml')
                if self.path == '/api/beta/exemplo-conflito-alergia.png':
                    return self.serve_asset('beta/exemplo-conflito-alergia.png', 'image/png')
        if self.path == '/':
            return self.serve_asset('index.html', 'text/html')
        elif self.path == '/audio.js':
            return self.serve_asset('audio.js', 'text/javascript')
        elif self.path == '/api/audio/config':
            self.json_response({**model_status(), 'terminology': CATALOG, 'rag_hybrid_ready': vectors_ready(),
                                'written_consultation': True, 'tracking_rdf': True})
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
        if self.server.beta and self.path == '/api/beta/login':
            return self.beta_login()
        sid = self.session_id()
        if self.server.beta:
            if not sid:
                return self.json_response({'error': 'Inicie sessão para continuar.'}, 401)
            if self.path == '/api/beta/logout':
                with self.server.lock:
                    self.server.sessions.pop(sid, None)
                return self.json_response({'ok': True}, beta_cookie='')
            if self.path.startswith('/api/beta/'):
                return self.json_response({'error': 'Operação indisponível.'}, 404)
        if self.path.startswith('/api/audio/'):
            return self.audio_request(sid)
        if self.server.beta and self.patient_code() != DEFAULT_PATIENT:
            return self.json_response({'error': 'Os guiões pertencem ao caso V01.'}, 400)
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
            with self.server.lock:
                sessions = self.server.sessions
                if self.server.beta and sid not in sessions:
                    return self.json_response({'error': 'Inicie sessão para continuar.'}, 401)
                if self.path == '/api/reset':
                    if sid not in sessions and len(sessions) >= SESSION_LIMIT:
                        return self.json_response({'error': 'Demasiadas sessões abertas.'}, 503)
                    sid = sid if sid in sessions else secrets.token_urlsafe(24)
                    replay = Replay(payload.get('scenario', 'complete-consultation'))
                    session = sessions.setdefault(sid, {})
                    session.update(replay=replay, review=Review(replay))
                    value = replay.state
                elif self.path == '/api/next' and 'replay' in sessions.get(sid, {}):
                    session = sessions[sid]
                    before = session['replay'].index
                    value = asyncio.run(session['replay'].step())
                    if session['replay'].index != before:
                        session['review'].approved = None
                elif self.path == '/api/review' and 'review' in sessions.get(sid, {}):
                    value, _ = sessions[sid]['review'].preview()
                elif self.path == '/api/approve' and 'review' in sessions.get(sid, {}):
                    value = sessions[sid]['review'].approve(payload.get('review_token'), payload.get('note'), payload.get('confirmed'))
                elif self.path == '/api/export' and 'review' in sessions.get(sid, {}):
                    content = sessions[sid]['review'].export(payload.get('approval_id'))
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
                if self.server.beta and self.path in ('/api/reset', '/api/next'):
                    replay = sessions[sid]['replay']
                    cutoff = value.get('cutoff') or replay.case['start_at']
                    value = {**value, 'historical_context': context_at(replay, cutoff)}
            self.json_response(value, cookie=sid)
        except (ValueError, TypeError, KeyError) as error:
            self.json_response({'error': str(error)}, 400)


    def audio_request(self, sid):
        code = self.patient_code()
        if self.server.beta and code not in self.server.patients:
            return self.json_response({'error': 'Utente desconhecido.'}, 404)
        try:
            length=int(self.headers.get('Content-Length','0'))
            is_upload=self.path=='/api/audio/chunk'
            if not 0<length<=(MAX_AUDIO_BYTES if is_upload else MAX_JSON_BYTES):raise ValueError('Tamanho do pedido inválido.')
            if not is_upload and self.headers.get_content_type()!='application/json':raise ValueError('É necessário JSON.')
            body=self.rfile.read(length)
            payload={} if is_upload else json.loads(body)
            if not isinstance(payload,dict):raise ValueError('Pedido inválido.')
            with self.server.lock:
                sessions = self.server.sessions
                if self.server.beta and sid not in sessions:
                    return self.json_response({'error': 'Inicie sessão para continuar.'}, 401)
                if self.path == '/api/audio/reset':
                    if sid not in sessions:
                        if len(sessions) >= SESSION_LIMIT:
                            raise ValueError('Demasiadas sessões abertas.')
                        sid = secrets.token_urlsafe(24)
                        sessions[sid] = {}
                    patient = self.server.patient_history(code, now()) if self.server.beta else None
                    sessions[sid].setdefault('audio_by_patient', {})[code] = AudioConsultation(patient)
                audio = sessions.get(sid, {}).get('audio_by_patient', {}).get(code)
                if audio is None:
                    raise ValueError('Comece uma nova consulta por áudio para este utente.')
            # Long inference never holds the global session lock; each patient session is isolated.
            with audio.lock:
                if self.path=='/api/audio/reset':value=audio.view()
                elif self.path=='/api/audio/chunk':
                    value=audio.add_audio(body,self.headers.get('X-Chunk-Id',''))
                elif self.path=='/api/audio/text':value=audio.add_text(payload.get('segments'))
                elif self.path=='/api/audio/written':value=audio.add_written(payload.get('text'))
                elif self.path=='/api/audio/edit':value=audio.edit(payload.get('segments'))
                elif self.path=='/api/audio/split':value=audio.split(payload.get('segment_id'),payload.get('position'))
                elif self.path=='/api/audio/analyze':value=audio.analyze()
                elif self.path=='/api/audio/revise':value=audio.revise_facts(payload.get('clinical'))
                elif self.path=='/api/audio/finish':value=audio.finish()
                elif self.path=='/api/audio/approve':
                    if not audio.state.get('audio_finished'):raise ValueError('Prepare e reveja o relatório antes de aprovar.')
                    previous = audio.review.approved
                    value = audio.review.approve(payload.get('review_token'), payload.get('note', ''), payload.get('confirmed'))
                    if self.server.store is not None:
                        try:
                            self.server.store.save(audio, value)
                        except (OSError, sqlite3.Error):
                            audio.review.approved = previous
                            return self.json_response({'error': 'A consulta revista não pôde ser guardada. Tente novamente.'}, 503)
                        cutoff = now()
                        value = {**value, 'historical_context': context_at(self.server.patient_history(code, cutoff), cutoff)}
                elif self.path == '/api/audio/graph':
                    if audio.analyzed_version != audio.version or not audio.state.get('cutoff'):
                        raise ValueError('Analise primeiro a consulta atual.')
                    graph = tracking_graph(audio.case['patient_id'], audio.case['encounter_id'], audio.state)
                    content = graph.serialize(format='turtle', encoding='utf-8')
                    self.send_response(200)
                    self.send_header('Content-Type', 'text/turtle; charset=utf-8')
                    self.send_header('Content-Disposition', 'attachment; filename="estado-consulta.ttl"')
                    self.send_header('Content-Length', str(len(content)))
                    self.send_header('Cache-Control', 'no-store')
                    self.end_headers()
                    self.wfile.write(content)
                    return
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
    parser.add_argument('--port', type=int)
    parser.add_argument('--data-dir', type=Path, default=ROOT / 'local-data',
                        help='Pasta local para guardar consultas revistas da beta.')
    parser.add_argument('--beta', action='store_true', help='Ativar o login local e a área /consulta.')
    args = parser.parse_args()
    try:
        beta = local_account() if args.beta else None
    except (ValueError, EOFError) as error:
        parser.error(str(error) or 'Indique as credenciais num terminal interativo.')
    port = args.port if args.port is not None else (8766 if beta else 8765)
    server = ConsultationServer(('127.0.0.1', port), beta=beta,
                                storage_path=args.data_dir / 'consultations.sqlite3')
    mode = 'Clinical · Beta local' if beta else 'PoC'
    print(f'{mode}: http://127.0.0.1:{server.server_port} — Ctrl+C para terminar', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
