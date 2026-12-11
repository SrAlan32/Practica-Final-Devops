import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_ruta_principal_responde_200(client):
    respuesta = client.get("/")
    assert respuesta.status_code == 200

def test_ruta_principal_devuelve_hola_mundo(client):
    respuesta = client.get("/")
    assert b"Hola Mundo" in respuesta.data

def test_health_devuelve_json(client):
    respuesta = client.get("/health")
    assert respuesta.get_json() == {"status": "ok"}

def test_ruta_inexistente_devuelve_404(client):
    respuesta = client.get("/no-existe")
    assert respuesta.status_code == 404