# Imagen para el despliegue de la API de inferencia (FastAPI) que sirve,
# además, la interfaz Svelte ya compilada.
#
# Contexto de construcción: la raíz del proyecto ACA1_AprendizajeAutomatico_ML
#   docker build -f deploy/Dockerfile -t aca1-riesgo .
#
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Primero las dependencias: así la capa se cachea entre despliegues.
COPY deploy/requirements.txt /app/deploy/requirements.txt
RUN pip install --no-cache-dir -r /app/deploy/requirements.txt

# Código, modelos, figuras y capturas.
COPY backend_api /app/backend_api
COPY modelos /app/modelos
COPY figuras /app/figuras
COPY capturas /app/capturas
COPY frontend_svelte/dist /app/frontend_svelte/dist

# Render y las plataformas equivalentes pasan el puerto por variable de entorno.
EXPOSE 8000

CMD ["sh", "-c", "uvicorn app_api:app --app-dir backend_api --host 0.0.0.0 --port ${PORT:-8000}"]
