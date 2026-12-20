import unittest

from fastapi.testclient import TestClient

from app.main import app, tarefas


class TestAPI(unittest.TestCase):
    def setUp(self):
        tarefas.clear()
        self.client = TestClient(app)
        self.addCleanup(self.client.close)
        self.addCleanup(tarefas.clear)

    def test_health(self):
        resposta = self.client.get("/health")
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.json(), {"status": "ok"})

    def test_fluxo_completo(self):
        self.assertEqual(self.client.get("/tarefas").json(), [])
        primeira = {"titulo": "estudar APIs", "id": 1, "concluida": False}
        criada = self.client.post("/tarefas", json={"titulo": primeira["titulo"]})
        self.assertEqual(criada.status_code, 201)
        self.assertEqual(criada.json(), primeira)
        self.assertEqual(self.client.get("/tarefas/1").json(), primeira)
        segunda = self.client.post("/tarefas", json={"titulo": "Revisão"}).json()
        self.assertEqual(segunda["id"], 2)
        dados = {"titulo": "estudar APIs REST", "concluida": True}
        alterada = self.client.put("/tarefas/1", json=dados)
        self.assertEqual(alterada.status_code, 200)
        self.assertEqual(alterada.json(), {"id": 1, **dados})
        self.assertEqual(self.client.get("/tarefas/1").json(), alterada.json())
        lista = self.client.get("/tarefas")
        self.assertEqual(lista.status_code, 200)
        self.assertEqual(lista.json(), [alterada.json(), segunda])

    def test_inexistente(self):
        self.assertEqual(self.client.get("/tarefas/1").status_code, 404)
        dados = {"titulo": "teste", "concluida": True}
        self.assertEqual(self.client.put("/tarefas/1", json=dados).status_code, 404)
        self.assertEqual(self.client.get("/tarefas").json(), [])

    def test_campos_obrigatorios(self):
        self.assertEqual(self.client.post("/tarefas", json={}).status_code, 422)
        self.client.post("/tarefas", json={"titulo": "A"})
        incompleta = self.client.put("/tarefas/1", json={"titulo": "B"})
        self.assertEqual(incompleta.status_code, 422)
        self.assertEqual(self.client.get("/tarefas/1").json()["titulo"], "A")
