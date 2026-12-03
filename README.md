# trabajo-tendencias

Aplicación web desarrollada en **Python (Flask)** que ya no solo tiene lógica de negocio, ahora es una **aplicación web funcional** lista para empaquetarse y publicarse en **GitHub Container Registry (GHCR)**.

## 📋 Requisitos previos

- Python 3.12+
- [Docker](https://docs.docker.com/get-docker/) instalado
- [GitHub CLI](https://cli.github.com/) (opcional, para verificar el paquete)

## 📂 Estructura del proyecto

```
trabajo-tendencias/
├── app.py                        <- Código de la aplicación web (Flask)
├── requirements.txt              <- Dependencias (flask, pytest)
├── Dockerfile                    <- Imagen Docker de la app
├── .dockerignore                 <- Archivos excluidos del contexto de build
├── .gitignore
├── conftest.py                   <- Ruta del proyecto para los tests
├── tests/
│   └── test_app.py               <- Pruebas unitarias con Pytest (Flask test client)
└── .github/
    └── workflows/
        └── workflow.yml          <- CI: pruebas + build/push a GHCR
```

## ✅ Pruebas unitarias con Pytest

Las pruebas usan el **Flask test client**, que permite simular peticiones HTTP
(`GET /`, `GET /saludo/<nombre>`, `GET /health`) sin levantar el servidor.

```bash
pip install -r requirements.txt
pytest -v
```

## 🐳 Docker

Construir la imagen:

```bash
docker build -t mi-app-web .
```

Ejecutar el contenedor:

```bash
docker run -p 5000:5000 mi-app-web
```

Probar la app:

```bash
curl http://localhost:5000/
curl http://localhost:5000/saludo/Maria
curl http://localhost:5000/health
```

## ⚙️ Workflow de GitHub Actions (`.github/workflows/workflow.yml`)

El workflow se ejecuta en cada `push` o `pull_request` hacia `main` e integra:

1. **Job `pruebas`**: checkout → setup Python → `pip install -r requirements.txt` → `pytest -v`
2. **Job `docker`**: depende del job de pruebas (`needs: pruebas`), solo se ejecuta si las pruebas pasan (`if: github.event_name == 'push'`), hace login a `ghcr.io` y ejecuta `docker/build-push-action` para **publicar la imagen en GHCR**.

### Variables / secret

- Se usa el `GITHUB_TOKEN` por defecto de GitHub Actions (permiso `packages: write`).
- No requiere secret adicional configurado.

### Pasos para publicar (una vez configurado el repo)

1. Subir el código a la rama `main` del repositorio público.
2. El workflow debe estar habilitado (Actions → "Workflows" → el workflow debe estar en estado *Enabled*).
3. Al hacer push, el job de pruebas debe pasar y el job de Docker debe publicar la imagen.

## 📦 Publicación en GitHub Container Registry (GHCR)

La imagen se publica en:

```
ghcr.io/beapolo-code/trabajo-tendencias:latest
```

### Hacer el paquete público

Por defecto el paquete se crea como **Private**. Para que sea público:

1. En GitHub → **Packages** → seleccionar el paquete creado por el repositorio.
2. En **Package settings** → **Change visibility** → seleccionar **Public**.

### Verificar que la imagen se descargue correctamente

```bash
docker pull ghcr.io/beapolo-code/trabajo-tendencias:latest

docker run -p 5000:5000 ghcr.io/beapolo-code/trabajo-tendencias:latest

curl http://localhost:5000/
```

## 📸 Evidencias para la entrega

- Captura de pantalla de la ejecución exitosa de `pytest -v` en el workflow.
- Captura de pantalla del workflow finalizado con estado **green**.
- Captura de pantalla del paquete publicado en GHCR con visibilidad **Public**.
- Evidencia de `docker pull` de la imagen y respuesta exitosa de la app (`curl`).

## 🏆 Rubrica

| Criterio                                   | Puntaje |
| ------------------------------------------ | ------- |
| Repositorio público y aplicación web funcional | 1.0     |
| Implementación y ejecución correcta de pruebas con Pytest | 2.0     |
| Creación y configuración del Dockerfile     | 1.5     |
| Configuración y ejecución del workflow de GitHub Actions | 2.0     |
| Publicación de la imagen en GHCR como paquete público | 2.0     |
| Evidencias de ejecución y descarga de la imagen Docker | 1.5     |
| **Total**                                   | **10.0** |
