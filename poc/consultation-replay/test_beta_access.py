"""Check beta authentication at the HTTP entry points."""

from http.client import HTTPConnection
import json
import secrets
from threading import Thread
from time import monotonic
import unittest

from beta_access import BetaAccess
from server import ConsultationServer


class BetaAccessTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.email = "reviewer@example.invalid"
        cls.password = secrets.token_urlsafe(18)
        cls.server = ConsultationServer(("127.0.0.1", 0), BetaAccess(cls.email, cls.password))
        cls.thread = Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def request(self, method, path, payload=None, cookie=None, origin=None):
        port = self.server.server_port
        headers = {"Origin": origin or f"http://127.0.0.1:{port}"}
        if cookie:
            headers["Cookie"] = cookie
        if payload is not None:
            headers["Content-Type"] = "application/json"
        with_connection = HTTPConnection("127.0.0.1", port)
        try:
            with_connection.request(method, path, json.dumps(payload) if payload is not None else None, headers)
            response = with_connection.getresponse()
            return response.status, response.headers, response.read()
        finally:
            with_connection.close()

    def login(self):
        status, headers, _ = self.request("POST", "/api/beta/login", {"email": self.email, "password": self.password})
        self.assertEqual(status, 200)
        self.assertIn("HttpOnly", headers["Set-Cookie"])
        self.assertIn("SameSite=Strict", headers["Set-Cookie"])
        return headers["Set-Cookie"].split(";")[0]

    def test_unauthenticated_consultation_and_apis_are_protected(self):
        status, headers, body = self.request("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn(b'id="beta-login"', body)
        status, headers, _ = self.request("GET", "/consulta")
        self.assertEqual((status, headers["Location"]), (303, "/"))
        self.assertEqual(self.request("GET", "/api/scenarios", cookie="replay=invented")[0], 401)
        self.assertEqual(self.request("GET", "/api/beta/workspace")[0], 401)
        self.assertEqual(self.request("POST", "/api/audio/reset", {})[0], 401)
        self.assertEqual(self.request("POST", "/api/beta/register", {})[0], 401)

    def test_login_opens_the_workspace_and_logout_revokes_the_session(self):
        bad_login = {"email": self.email, "password": "incorrect"}
        self.assertEqual(self.request("POST", "/api/beta/login", bad_login)[0], 401)
        self.assertEqual(self.request("POST", "/api/beta/login", bad_login, origin="https://example.invalid")[0], 403)
        cookie = self.login()
        status, headers, _ = self.request("GET", "/", cookie=cookie)
        self.assertEqual((status, headers["Location"]), (303, "/consulta"))
        status, _, body = self.request("GET", "/consulta", cookie=cookie)
        self.assertEqual(status, 200)
        self.assertIn(b'/beta/workspace.js', body)
        self.assertEqual(self.request("GET", "/api/scenarios", cookie=cookie)[0], 200)
        self.assertEqual(self.request("POST", "/api/beta/register", {}, cookie)[0], 404)
        status, headers, _ = self.request("POST", "/api/reset", {}, cookie)
        self.assertEqual(status, 200)
        self.assertIsNone(headers.get("Set-Cookie"))
        self.assertEqual(self.request("POST", "/api/next", {}, cookie)[0], 200)
        self.assertEqual(self.request("POST", "/api/audio/reset", {}, cookie)[0], 200)
        status, headers, _ = self.request("POST", "/api/beta/logout", cookie=cookie)
        self.assertEqual(status, 200)
        self.assertIn("Max-Age=0", headers["Set-Cookie"])
        self.assertEqual(self.request("GET", "/api/scenarios", cookie=cookie)[0], 401)

    def test_sessions_expire_and_replays_are_isolated(self):
        first = self.login()
        second = self.login()
        self.assertEqual(self.request("POST", "/api/reset", {}, first)[0], 200)
        self.assertEqual(self.request("POST", "/api/next", {}, second)[0], 400)
        with self.server.lock:
            self.server.sessions[first.split("=", 1)[1]]["expires_at"] = monotonic() - 1
        self.assertEqual(self.request("POST", "/api/next", {}, first)[0], 401)
        status, headers, _ = self.request("GET", "/consulta", cookie=second)
        self.assertEqual(status, 200)

    def test_audio_workspace_does_not_ask_for_a_speaker_before_recording(self):
        status, _, body = self.request("GET", "/consulta", cookie=self.login())
        self.assertEqual(status, 200)
        self.assertIn(b'id="audio-start"', body)
        self.assertNotIn(b'id="audio-speaker"', body)

    def test_workspace_shows_history_and_restores_each_consultation_in_memory(self):
        cookie = self.login()
        status, _, body = self.request("GET", "/api/beta/workspace", cookie=cookie)
        self.assertEqual(status, 200)
        initial = json.loads(body)
        self.assertIsNone(initial["audio"])
        self.assertIsNone(initial["replay"])
        self.assertTrue(initial["context"]["audio"]["medication"])
        self.assertGreater(initial["context"]["audio"]["allergies"], 0)
        self.assertIn("Alergias", {note["topic"] for note in initial["context"]["audio"]["notes"]})
        self.assertEqual(self.request("POST", "/api/reset", {}, cookie)[0], 200)
        self.assertEqual(self.request("POST", "/api/next", {}, cookie)[0], 200)
        self.assertEqual(self.request("POST", "/api/audio/reset", {}, cookie)[0], 200)
        phrase = {"speaker": "doente", "text": "Tenho tosse há três dias."}
        self.assertEqual(self.request("POST", "/api/audio/text", {"segments": [phrase]}, cookie)[0], 200)
        status, _, body = self.request("GET", "/api/beta/workspace", cookie=cookie)
        self.assertEqual(status, 200)
        resumed = json.loads(body)
        self.assertEqual(resumed["replay"]["step"], 1)
        self.assertEqual(resumed["audio"]["segments"][0]["text"], phrase["text"])
        separate = json.loads(self.request("GET", "/api/beta/workspace", cookie=self.login())[2])
        self.assertIsNone(separate["audio"])
        self.assertIsNone(separate["replay"])
