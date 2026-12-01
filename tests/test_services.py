"""Contrato da API e comportamento Web quando o segundo serviço falha."""
import unittest
from unittest.mock import patch
from urllib.error import URLError
import analyzer_api
import app as web


class ServiceTests(unittest.TestCase):
    def setUp(self):
        self.api = analyzer_api.app.test_client()
        self.web = web.app.test_client()

    def test_api_example(self):
        response = self.api.post("/analyze", json={"text": "Olá, mundo! Tudo bem?"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"words": 4, "characters": 21, "sentences": 2, "reading_seconds": 2})

    def test_invalid_payloads(self):
        for data in [None, [], {}, {"text": 5}, {"text": "  "}, {"text": "a" * 20001}]:
            with self.subTest(data_type=type(data).__name__):
                self.assertEqual(self.api.post("/analyze", json=data).status_code, 400)

    def test_cloud_token(self):
        with patch.object(analyzer_api, "API_TOKEN", "test-only"):
            self.assertEqual(self.api.post("/analyze", json={"text": "Oi"}).status_code, 401)
            self.assertEqual(self.api.post("/analyze", json={"text": "Oi"}, headers={"Authorization": "Bearer test-only"}).status_code, 200)

    def test_unavailable_analyzer_preserves_text(self):
        with patch.object(web, "call_analyzer", side_effect=URLError("offline")):
            response = self.web.post("/", data={"text": "Meu texto de teste"})
        self.assertEqual(response.status_code, 503)
        self.assertIn("Meu texto de teste", response.text)

    def test_web_limits(self):
        self.assertIn("Digite ou cole", self.web.post("/", data={"text": " "}).text)
        self.assertIn("até 20.000", self.web.post("/", data={"text": "a" * 20001}).text)
        self.assertEqual(self.web.post("/", data={"text": "a" * 300000}).status_code, 413)
