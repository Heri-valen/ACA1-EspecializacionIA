# ACA 1 · Aprendizaje Automático y Redes Neuronales (Grupo 22)

Corporación Unificada Nacional de Educación Superior — CUN
Escuela de Ingeniería · Especialización en Inteligencia Artificial

Esta rama (`aca1-aprendizaje-automatico`) contiene **solo** este proyecto, con
el proyecto en la raíz del repositorio: es la rama que alimenta los despliegues
de AWS Amplify (frontend Svelte) y de Streamlit Community Cloud (app de
Streamlit). El repositorio completo, con los dos ACA 1 del equipo, está en la
rama `main`.

**Problema:** en el corpus de 96.470 órdenes del marketplace, el 8,11 % se
entrega con retraso y el operador reparte el esfuerzo por orden de llegada en
lugar de por riesgo.

**Decisión de método:** el objetivo inicial era la fuga de clientes (Tema 2 del
catálogo), pero al medir la tasa base se vio que solo el 1,29 % de los clientes
repite: el problema es degenerado. El equipo migró al objetivo de **retraso en
la entrega** (Tema 3, ERP y SCM) y dejó el cambio documentado con evidencia en
la Figura 2 del notebook.

**Resultados** (prueba de 19.294 órdenes, umbral calibrado por validación
cruzada fuera de muestra, no 0,5):

| Modelo | AUC ROC | F1 | Exhaustividad | Umbral |
|---|---|---|---|---|
| **Bosque aleatorio** | **0,781** | 0,358 | 0,428 | 0,49 |
| Red neuronal (MLP) | 0,748 | 0,306 | 0,399 | 0,15 |
| Regresión logística | 0,698 | 0,244 | 0,423 | 0,60 |

Revisando primero el 10 % de las órdenes se captura el **40,0 %** de los
retrasos (lift 4,00×). La validación temporal (entrenar 2017, probar 2018) deja
el AUC en 0,668 / 0,639 / 0,634: el equipo lo declara como hallazgo y pide
recalibrar antes de operar.

## Enlaces públicos

| Qué | Dónde |
|---|---|
| Repositorio del equipo (los dos ACA 1) | <https://github.com/Heri-valen/ACA1-EspecializacionIA> |
| Rama de este proyecto | <https://github.com/Heri-valen/ACA1-EspecializacionIA/tree/aca1-aprendizaje-automatico> |
| Notebook de Jupyter | [notebook/ACA1_Aprendizaje_Automatico.ipynb](https://github.com/Heri-valen/ACA1-EspecializacionIA/blob/main/ACA1_AprendizajeAutomatico_ML/notebook/ACA1_Aprendizaje_Automatico.ipynb) |
| Interfaz Svelte en vivo (AWS Amplify) | <https://aca1-riesgo-entrega-tardia.amplify.app> |
| Aplicación Streamlit en vivo (Streamlit Cloud) | <https://aca1-riesgo-entrega-tardia.streamlit.app> |
| API de inferencia (AWS ECS Fargate) | <https://ac-0dd14f034dd941998d9bf5ddcbf6f3e5.ecs.us-east-2.on.aws> |

El video en YouTube queda pendiente de publicación; el póster lo marca como
*[PENDIENTE DE PUBLICACIÓN]*.

## Contenido

| Ruta | Qué es |
|---|---|
| `notebook/ACA1_Aprendizaje_Automatico.ipynb` | Notebook de 30 celdas, 21 de código, **todas ejecutadas** con sus salidas y 9 figuras embebidas |
| `construir_notebook.py` | Generador del notebook (se ejecuta y se reexporta) |
| `modelos/` | Preprocesador y los tres modelos reentrenados con el 100 % del corpus, más métricas, validación temporal, ganancia acumulada, coeficientes e importancia por permutación |
| `figuras/` | Las 9 figuras del notebook en PNG |
| `capturas/` | Capturas reales de las dos interfaces |
| `app/` | **Opción 1:** aplicación Streamlit (`app.py`, `requirements.txt`, `.streamlit/config.toml`) |
| `frontend_svelte/`, `backend_api/app_api.py` | **Opción 2:** frontend Svelte 5 (Vite) sobre una API de inferencia en Python |
| `poster/` | Póster infográfico de **1 página A2** (420 × 594 mm) |
| `deploy/` | Imagen Docker multi-etapa, build spec de Amplify y script de despliegue en AWS |
| `README_DESPLIEGUE.md` | Las tres rutas de publicación con sus costos verificados |

## Cómo ejecutar cada parte

### Streamlit (opción 1)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r app/requirements.txt
streamlit run app/app.py
```

### Svelte 5 + API (opción 2)

```bash
source .venv/bin/activate
pip install fastapi uvicorn joblib pandas scikit-learn numpy

# API de inferencia (carga el preprocesador y los tres modelos)
python -m uvicorn app_api:app --app-dir backend_api --host 127.0.0.1 --port 8000

# En otra terminal: frontend
cd frontend_svelte
npm install
npm run build     # compila a dist/; la API lo sirve en http://127.0.0.1:8000
```

Versiones con las que se entrenó: Python 3.14, scikit-learn 1.10.0, pandas 3.1.2,
numpy 2.5.5, streamlit 1.68.0, Node 25, Vite 8.4.2, Svelte 5.61.

## Lo que no está en el repositorio

| Falta | Por qué | Cómo recuperarlo |
|---|---|---|
| `.venv/` | Entorno virtual: se reconstruye en un minuto | `pip install -r app/requirements.txt` |
| `datos/` (120 MB) | 9 CSV del dataset público Brazilian E-Commerce (Olist) | Espejo público, sin autenticación: `https://huggingface.co/datasets/bulutttt/olist-raw-data/resolve/main/<archivo>.csv` |
| `frontend_svelte/node_modules/` | Dependencias de npm | `npm install` dentro de `frontend_svelte/` |

Los modelos sí están incluidos (`modelos/*.joblib`), para que las aplicaciones
funcionen sin reentrenar ni volver a descargar los datos.

## Nota sobre el uso de la IA

Todo el material es de elaboración propia del equipo. Los datos son públicos. Los
precios citados en `README_DESPLIEGUE.md` están verificados contra la AWS
Price List API con fecha de publicación de diciembre de 2026.
