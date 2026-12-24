"""
ACA 1 - Aprendizaje Automático y Redes Neuronales
API de inferencia para la interfaz Svelte.

Expone los mismos artefactos que consume la aplicación de Streamlit:
el preprocesador guardado y los tres modelos reentrenados. El servicio
también sirve la interfaz Svelte compilada y los archivos estáticos de
evidencia (figuras y capturas), de modo que la aplicación completa se
levanta con un solo proceso.

Ejecución:
    python -m uvicorn app_api:app --host 127.0.0.1 --port 8000
"""

import json
import shutil
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

RAIZ = Path(__file__).resolve().parent.parent
DIR_MODELOS = RAIZ / "modelos"
DIR_FIGURAS = RAIZ / "figuras"
DIR_CAPTURAS = RAIZ / "capturas"
DIR_DIST = RAIZ / "frontend_svelte" / "dist"

app = FastAPI(title="ACA 1 - Riesgo de entrega tardía", version="1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------------------------------- #
# Carga de artefactos
# --------------------------------------------------------------------------- #
ARTEFACTOS = {}


def _cargar():
    preprocesador = joblib.load(DIR_MODELOS / "preprocesador.joblib")
    with open(DIR_MODELOS / "mapa_modelos.json", encoding="utf-8") as fh:
        mapa = json.load(fh)
    modelos = {nombre: joblib.load(DIR_MODELOS / f"modelo_{slug}.joblib")
               for nombre, slug in mapa.items()}
    with open(DIR_MODELOS / "resumen.json", encoding="utf-8") as fh:
        resumen = json.load(fh)
    with open(DIR_MODELOS / "rangos_inputs.json", encoding="utf-8") as fh:
        rangos = json.load(fh)
    metricas = pd.read_csv(DIR_MODELOS / "metricas_modelos.csv")
    temporal = pd.read_csv(DIR_MODELOS / "validacion_temporal.csv")
    ganancia = pd.read_csv(DIR_MODELOS / "ganancia_acumulada.csv")
    coeficientes = pd.read_csv(DIR_MODELOS / "coeficientes_logistica.csv")
    ARTEFACTOS.update(preprocesador=preprocesador, modelos=modelos, resumen=resumen,
                      rangos=rangos, metricas=metricas, temporal=temporal,
                      ganancia=ganancia, coeficientes=coeficientes)
    return ARTEFACTOS


_cargar()

NUMERICAS = [
    "valor_items", "flete", "peso_total", "volumen_total", "n_items",
    "n_vendedores", "fotos_prom", "payment_value", "payment_installments",
    "distancia_km", "dias_promesa", "dias_aprobacion", "hora", "dia_semana",
    "mes", "es_quinta", "dias_al_viernes", "retraso_hist_vendedor",
    "dias_preparacion_vendedor", "pedidos_vendedor_14d",
]
CATEGORICAS = ["product_category_name", "payment_type", "customer_state", "seller_state"]


# --------------------------------------------------------------------------- #
# Contrato de la API
# --------------------------------------------------------------------------- #
class Entrada(BaseModel):
    """Descripción de una orden. Todos los campos son opcionales: si falta
    alguno se completa con la mediana observada en el corpus."""

    valor_items: float | None = None
    flete: float | None = None
    peso_total: float | None = None
    volumen_total: float | None = None
    n_items: int | None = None
    n_vendedores: int | None = None
    fotos_prom: int | None = None
    payment_value: float | None = None
    payment_installments: int | None = None
    distancia_km: float | None = None
    dias_promesa: float | None = None
    dias_aprobacion: float | None = None
    hora: int | None = None
    dia_semana: int | None = None
    mes: int | None = None
    es_quinta: int | None = None
    dias_al_viernes: int | None = None
    retraso_hist_vendedor: float | None = None
    dias_preparacion_vendedor: float | None = None
    pedidos_vendedor_14d: int | None = None
    product_category_name: str | None = None
    payment_type: str | None = None
    customer_state: str | None = None
    seller_state: str | None = None


@app.get("/api/meta")
def meta():
    """Metadatos del proyecto: rangos, categorías, métricas y umbrales."""
    r = ARTEFACTOS
    resumen = r["resumen"]
    metricas = r["metricas"]
    temporal = r["temporal"]
    ganancia = r["ganancia"]
    coeficientes = r["coeficientes"]

    return JSONResponse({
        "objetivo": resumen["objetivo"],
        "base_rate": resumen["base_rate"],
        "n_observaciones": int(resumen["n_observaciones"]),
        "n_train": int(resumen["n_train"]),
        "n_test": int(resumen["n_test"]),
        "modelos": {
            nombre: {
                "umbral_operativo": float(datos["umbral_operativo"]),
                "roc_auc": float(datos["roc_auc"]),
                "f1": float(datos["f1"]),
                "recall": float(datos["recall"]),
                "precision": float(datos["precision"]),
                "accuracy": float(datos["accuracy"]),
                "balanced_accuracy": float(datos["balanced_accuracy"]),
            } for nombre, datos in resumen["modelos"].items()
        },
        "rangos": {k: v for k, v in r["rangos"].items()},
        "metricas": metricas.to_dict(orient="records"),
        "validacion_temporal": temporal.to_dict(orient="records"),
        "ganancia": ganancia.to_dict(orient="records"),
        "coeficientes": coeficientes.to_dict(orient="records"),
        "top_variables": resumen.get("top_variables", []),
    })


@app.post("/api/predict")
def predict(entrada: Entrada):
    """Calcula la probabilidad de entrega tardía con los tres modelos."""
    r = ARTEFACTOS
    rangos = r["rangos"]
    categorias = rangos["categorias_disponibles"]
    datos = entrada.model_dump()

    fila = {}
    for columna in NUMERICAS:
        valor = datos.get(columna)
        if valor is None:
            valor = rangos[columna]["mediana"]
        fila[columna] = float(valor)
    for columna in CATEGORICAS:
        valor = datos.get(columna)
        if valor is None or valor not in categorias[columna]:
            valor = categorias[columna][0]
        fila[columna] = valor

    marco = pd.DataFrame([fila])
    matriz = r["preprocesador"].transform(marco)

    predicciones = []
    for nombre, modelo in r["modelos"].items():
        probabilidad = float(modelo.predict_proba(matriz)[0, 1])
        umbral = float(r["resumen"]["modelos"][nombre]["umbral_operativo"])
        predicciones.append({
            "modelo": nombre,
            "probabilidad": probabilidad,
            "umbral_operativo": umbral,
            "decision": "Retraso" if probabilidad >= umbral else "Sin retraso",
        })

    base = float(r["resumen"]["base_rate"])
    prob_ref = next(p["probabilidad"] for p in predicciones if p["modelo"] == "Bosque aleatorio")
    if prob_ref < base:
        nivel, icono = "Bajo", "verde"
    elif prob_ref <= 0.25:
        nivel, icono = "Moderado", "ambar"
    else:
        nivel, icono = "Alto", "rojo"

    return JSONResponse({
        "predicciones": predicciones,
        "nivel_riesgo": nivel,
        "icono_riesgo": icono,
        "base_rate": base,
        "diferencia_vs_base": prob_ref - base,
        "entradas": fila,
    })


@app.get("/api/salud")
def salud():
    return {"estado": "ok", "modelos": list(ARTEFACTOS["modelos"].keys())}


# --------------------------------------------------------------------------- #
# Archivos estáticos de evidencia
# --------------------------------------------------------------------------- #
if DIR_FIGURAS.exists():
    app.mount("/figuras", StaticFiles(directory=DIR_FIGURAS), name="figuras")
if DIR_CAPTURAS.exists():
    app.mount("/capturas", StaticFiles(directory=DIR_CAPTURAS), name="capturas")


# --------------------------------------------------------------------------- #
# Interfaz Svelte compilada
# --------------------------------------------------------------------------- #
if (DIR_DIST / "assets").exists():
    app.mount("/assets", StaticFiles(directory=DIR_DIST / "assets"), name="assets")


@app.get("/{ruta:path}")
def spa(ruta: str):
    """Sirve la interfaz Svelte; cualquier ruta desconocida devuelve el index."""
    destino = DIR_DIST / ruta
    if ruta and destino.is_file():
        return FileResponse(destino)
    indice = DIR_DIST / "index.html"
    if indice.exists():
        return FileResponse(indice)
    raise HTTPException(status_code=404, detail="Interfaz Svelte no compilada: ejecute "
                                                 "npm run build en frontend_svelte/")
