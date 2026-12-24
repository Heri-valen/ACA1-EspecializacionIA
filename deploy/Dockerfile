# Imagen de despliegue del ACA 1 de Aprendizaje Automático.
#
# Una sola imagen sirve el backend (API de inferencia FastAPI) y los dos
# frontends del proyecto:
#   · API de inferencia + interfaz Svelte  →  uvicorn app_api:app (puerto 8000)
#   · Interfaz Streamlit                   →  streamlit run app/app.py (puerto 8501)
# El comando de arranque lo define cada servicio al crearlo.
#
# Contexto de construcción: la raíz del proyecto ACA1_AprendizajeAutomatico_ML
#   docker build -f deploy/Dockerfile -t aca1-riesgo .
#
# La interfaz Svelte se compila dentro de la imagen (etapa node), de modo que
# no hace falta versionar dist/ en el repositorio.

# --------------------------------------------------------------------------- #
# Etapa 1: compilar la interfaz Svelte 5 con Vite
# --------------------------------------------------------------------------- #
FROM node:22-alpine AS frontend

WORKDIR /build

# Primero los manifiestos: la capa de node_modules se cachea entre despliegues.
COPY frontend_svelte/package.json frontend_svelte/package-lock.json ./
RUN npm ci

COPY frontend_svelte/ ./
# Vite copia también frontend_svelte/public/figuras dentro de dist/.
RUN npm run build

# --------------------------------------------------------------------------- #
# Etapa 2: runtime de Python
# --------------------------------------------------------------------------- #
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Primero las dependencias: así la capa se cachea entre despliegues.
COPY deploy/requirements.txt /app/deploy/requirements.txt
RUN pip install --no-cache-dir -r /app/deploy/requirements.txt \
    && pip install --no-cache-dir "streamlit==1.68.0"

# Código, modelos, figuras y capturas.
COPY backend_api /app/backend_api
COPY app /app/app
COPY modelos /app/modelos
COPY figuras /app/figuras
COPY capturas /app/capturas

# La interfaz compilada en la etapa anterior.
COPY --from=frontend /build/dist /app/frontend_svelte/dist

# Las figuras del repositorio son la fuente única: se vuelven a copiar sobre
# dist/figuras para que la imagen sirva exactamente los PNG del notebook.
COPY figuras /app/frontend_svelte/dist/figuras

# Render y las plataformas equivalentes pasan el puerto por variable de entorno.
EXPOSE 8000

CMD ["sh", "-c", "uvicorn app_api:app --app-dir backend_api --host 0.0.0.0 --port ${PORT:-8000}"]
