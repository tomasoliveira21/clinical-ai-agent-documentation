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

    def request(self, method, path, payload=None, cookie=None, origin=None, patient=None):
        port = self.server.server_port
        headers = {"Origin": origin or f"http://127.0.0.1:{port}"}
        if cookie:
            headers["Cookie"] = cookie
        if patient:
            headers["X-Patient-Id"] = patient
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

    def test_architecture_tab_and_diagram_require_beta_login(self):
        image_path = '/api/beta/architecture.svg'
        example_path = '/api/beta/exemplo-omeprazol.svg'
        self.assertNotIn(b'id="beta-architecture"', self.request('GET', '/')[2])
        self.assertEqual(self.request('GET', image_path)[0], 401)
        self.assertEqual(self.request('GET', example_path)[0], 401)

        cookie = self.login()
        status, _, page = self.request('GET', '/consulta', cookie=cookie)
        self.assertEqual(status, 200)
        self.assertIn(b'id="beta-architecture"', page)
        self.assertIn('Notas clínicas'.encode(), page)
        self.assertIn(b'<ul class="beta-architecture-concepts">', page)
        self.assertIn(image_path.encode(), page)
        self.assertIn(f'<a href="{example_path}" target="_blank" rel="noopener">Exemplo prático'.encode(), page)
        self.assertNotIn(f'src="{example_path}"'.encode(), page)

        status, headers, image = self.request('GET', image_path, cookie=cookie)
        self.assertEqual(status, 200)
        self.assertEqual(headers['Content-Type'], 'image/svg+xml')
        self.assertTrue(image.startswith(b'<svg '))
        self.assertIn('SNOMED CT · 5 conceitos'.encode(), image)

        status, headers, example = self.request('GET', example_path, cookie=cookie)
        self.assertEqual(status, 200)
        self.assertEqual(headers['Content-Type'], 'image/svg+xml')
        self.assertTrue(example.startswith(b'<svg '))
        self.assertIn('Já não tomo omeprazol'.encode(), example)

    def test_validation_checklist_is_available_after_beta_login(self):
        image_path = '/api/beta/exemplo-conflito-alergia.png'
        self.assertNotIn(b'id="beta-validation"', self.request('GET', '/')[2])
        self.assertEqual(self.request('GET', image_path)[0], 401)

        cookie = self.login()
        status, _, page = self.request('GET', '/consulta', cookie=cookie)
        self.assertEqual(status, 200)
        self.assertIn(b'id="beta-validation"', page)
        self.assertIn(b'Por Validar', page)
        self.assertEqual(page.count(b'class="beta-validation-choices"'), 2)
        self.assertIn(f'src="{image_path}"'.encode(), page)

        status, headers, image = self.request('GET', image_path, cookie=cookie)
        self.assertEqual(status, 200)
        self.assertEqual(headers['Content-Type'], 'image/png')
        self.assertTrue(image.startswith(b'\x89PNG\r\n\x1a\n'))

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


    def test_switching_patients_keeps_histories_and_drafts_separate(self):
        cookie = self.login()

        def workspace(patient):
            status, _, body = self.request("GET", "/api/beta/workspace", cookie=cookie, patient=patient)
            self.assertEqual(status, 200)
            return json.loads(body)

        self.assertEqual(self.request("GET", "/consulta?utente=V02", cookie=cookie)[0], 200)
        v02 = workspace("V02")
        self.assertEqual(v02["patient"]["code"], "V02")
        self.assertIn("PT-V02-H1", {n["note_id"] for n in v02["context"]["audio"]["notes"]})
        self.assertIsNone(v02["context"]["replay"])
        v03 = workspace("V03")
        self.assertEqual({n["note_id"] for n in v03["context"]["audio"]["notes"]}, {"PT-V03-H2"})
        self.assertIsNone(v03["audio"])

        for code, text in (("V02", "Fala do V02."), ("V03", "Fala do V03.")):
            self.assertEqual(self.request("POST", "/api/audio/reset", {}, cookie, patient=code)[0], 200)
            segment = {"speaker": "doente", "text": text}
            self.assertEqual(self.request("POST", "/api/audio/text", {"segments": [segment]}, cookie, patient=code)[0], 200)
        self.assertEqual(workspace("V02")["audio"]["segments"][0]["text"], "Fala do V02.")
        self.assertEqual(workspace("V03")["audio"]["segments"][0]["text"], "Fala do V03.")
        self.assertIsNone(workspace("V01")["audio"])
        self.assertEqual(self.request("POST", "/api/audio/reset", {}, cookie, patient="outro")[0], 404)
        self.assertEqual(self.request("GET", "/api/beta/workspace", patient="V02")[0], 401)


    def test_synthea_cohort_covers_the_pinned_sample_and_keeps_sources_per_patient(self):
        from collections import Counter
        from engine import read

        manifest = read("source-manifest.json")["counts"]
        cookie = self.login()

        def workspace(patient):
            status, _, body = self.request("GET", "/api/beta/workspace", cookie=cookie, patient=patient)
            self.assertEqual(status, 200)
            return json.loads(body)

        initial = workspace("V01")
        synthea = [patient for code, patient in self.server.patients.items() if code not in {"V02", "V03"}]
        self.assertEqual(len(initial["patients"]), manifest["patients"] + 2)
        self.assertEqual(len({patient.case["patient_id"] for patient in synthea}), manifest["patients"])
        totals = Counter()
        for patient in synthea:
            patient_id = patient.case["patient_id"]
            self.assertTrue(all(event["patient_id"] == patient_id for event in patient.history))
            self.assertTrue(all(note["patient_id"] == patient_id for note in patient.notes))
            totals.update(event["kind"] for event in patient.history if event["origin"] == "synthea")
        self.assertEqual(totals["medication_record"], manifest["medications"])
        self.assertEqual(totals["allergy_record"], manifest["allergies"])

        empty = next(patient for patient in synthea if not patient.history)
        self.assertEqual(workspace(empty.code)["context"]["audio"]["notes"], [])
        populated = next(patient for patient in synthea if patient.code != "V01" and patient.history)
        selected = workspace(populated.code)
        notes = selected["context"]["audio"]["notes"]
        self.assertTrue(notes)
        self.assertTrue(all(note["patient_id"] == populated.case["patient_id"] for note in notes))
        self.assertIsNone(selected["replay"])

        for code in ("V01", populated.code):
            status, _, _ = self.request("POST", "/api/audio/reset", {}, cookie, patient=code)
            self.assertEqual(status, 200)
            segment = {"speaker": "doente", "text": f"Consulta de {code}."}
            status, _, _ = self.request("POST", "/api/audio/text", {"segments": [segment]}, cookie, patient=code)
            self.assertEqual(status, 200)
        self.assertEqual(workspace("V01")["audio"]["segments"][0]["text"], "Consulta de V01.")
        self.assertEqual(workspace(populated.code)["audio"]["segments"][0]["text"], f"Consulta de {populated.code}.")


    def test_written_consultation_uses_the_active_patient(self):
        cookie = self.login()
        self.assertEqual(self.request("POST", "/api/audio/reset", {}, cookie, patient="V03")[0], 200)
        data = {"text": "Médico: Como está?\nUtente: Continuo a tomar a medicação."}
        status, _, body = self.request("POST", "/api/audio/written", data, cookie, patient="V03")
        self.assertEqual(status, 200)
        segments = json.loads(body)["segments"]
        self.assertEqual([item["speaker"] for item in segments], ["médico", "doente"])
        status, _, body = self.request("GET", "/api/beta/workspace", cookie=cookie, patient="V02")
        self.assertEqual(status, 200)
        self.assertIsNone(json.loads(body)["audio"])

    def test_rdf_export_exposes_allergy_conflict_and_both_sources(self):
        from unittest.mock import patch
        from rdflib import Graph
        from history_graph import query_tracking
        from test_audio_live import fact, filtered

        cookie = self.login()
        self.assertEqual(self.request("POST", "/api/audio/reset", {}, cookie, patient="V02")[0], 200)
        self.assertEqual(self.request("POST", "/api/audio/graph", {}, cookie, patient="V02")[0], 400)
        quote = "Não tenho alergia à amoxicilina."
        self.assertEqual(self.request("POST", "/api/audio/written", {"text": "Utente: " + quote},
                                      cookie, patient="V02")[0], 200)
        denial = dict(fact('A1', quote), section='alergias', allergen='amoxicilina',
                      allergy_state='refuted', assertion='absent')
        with patch('audio_live.clinical_filter', return_value=filtered([denial])), \
                patch('hybrid_retrieval.vectors_ready', return_value=False):
            self.assertEqual(self.request("POST", "/api/audio/analyze", {}, cookie, patient="V02")[0], 200)
        status, headers, body = self.request("POST", "/api/audio/graph", {}, cookie, patient="V02")
        self.assertEqual(status, 200)
        self.assertIn("text/turtle", headers["Content-Type"])
        results = query_tracking(Graph().parse(data=body.decode(), format='turtle'), 'demo-pt-V02')
        self.assertEqual({str(row.status) for row in results}, {'conflict'})
        self.assertEqual(len({str(row.sourceId) for row in results}), 2)
        self.assertIn('V02-H1@1', {str(row.sourceId) for row in results})
