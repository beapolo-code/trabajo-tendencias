import pytest

from app import app


class TestApp:

    def setup_method(self):
        # El test_client de Flask es el equivalente al @BeforeEach de JUnit:
        # crea un cliente de pruebas que simula peticiones HTTP sin levantar el server.
        self.client = app.test_client()

    # ---------- GET / ----------

    def test_get_raiz_devuelve_200(self):
        respuesta = self.client.get("/")
        assert respuesta.status_code == 200

    def test_get_raiz_devuelve_json(self):
        respuesta = self.client.get("/")
        assert "application/json" in respuesta.content_type

    def test_get_raiz_devuelve_mensaje(self):
        respuesta = self.client.get("/")
        assert respuesta.json["mensaje"] == "Hola, mundo!"
        assert respuesta.json["status"] == "ok"

    # ---------- GET /saludo/<nombre> ----------

    def test_get_saludo_devuelve_el_saludo(self):
        respuesta = self.client.get("/saludo/Maria")
        assert respuesta.status_code == 200
        assert respuesta.json["saludo"] == "Hola, Maria!"

    @pytest.mark.parametrize(
        ("nombre", "esperado"),
        [
            ("Ana", "Hola, Ana!"),
            ("Carlos", "Hola, Carlos!"),
            ("Usuario", "Hola, Usuario!"),
        ],
    )
    def test_saludos_parametrizados(self, nombre, esperado):
        respuesta = self.client.get(f"/saludo/{nombre}")
        assert respuesta.json["saludo"] == esperado

    # ---------- GET /version ----------

    def test_get_version(self):
        respuesta = self.client.get("/version")
        assert respuesta.status_code == 200
        assert respuesta.json["status"] == "ok"
        assert respuesta.json["app"] == "Mi App Web"

    # ---------- GET /health ----------

    def test_get_health(self):
        respuesta = self.client.get("/health")
        assert respuesta.status_code == 200
        assert respuesta.json["status"] == "ok"
