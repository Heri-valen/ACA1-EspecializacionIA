# ACA 1 — Aprendizaje Automático y Redes Neuronales

**Predicción de la entrega tardía en comercio electrónico**, con tres modelos de
machine learning comparados entre sí y dos despliegues interactivos.

Corporación Unificada Nacional de Educación Superior — CUN · Especialización en
Inteligencia Artificial · Docente: Hamilton Rivera Flor · **Grupo 22**.

---

## Qué contiene este entregable

| Componente | Ruta | Estado |
|---|---|---|
| Notebook reproducible | `notebook/ACA1_Aprendizaje_Automatico.ipynb` | 30 celdas ejecutadas, con salidas y figuras embebidas |
| Aplicación **Streamlit** | `app/app.py`, `app/requirements.txt` | Ejecutada; capturas en `capturas/` |
| Frontend **Svelte 5** + API | `frontend_svelte/`, `backend_api/app_api.py` | Compilado y ejecutado; capturas en `capturas/` |
| Póster infográfico | `poster/ACA1_Poster_Aprendizaje_Automatico.pdf` | 1 página A2 (420 × 594 mm) |
| Guion del video | `Guion_Video_ACA1_Aprendizaje_Automatico.docx` / `.pdf` | Cronometrado, 4:00 |

Las dos interfaces consumen **los mismos artefactos** que produce el notebook
(`modelos/preprocesador.joblib` y los tres `modelo_*.joblib`). Ninguna recalcula
cifras: por eso póster, notebook y aplicaciones cuentan la misma historia.

---

## El problema y la decisión de método

El objetivo inicial era la **fuga de clientes** (Tema 2 del catálogo). Al medir la
tasa base antes de modelar, el equipo encontró que solo el **1,29 %** de los
clientes repite: el problema es degenerado y ningún modelo produce decisiones
útiles (Figura 2 del notebook).

El objetivo final es la **entrega tardía** (Tema 3 — ERP y SCM): el **8,11 %** de
las 96.470 órdenes del corpus se entregó con retraso. Esa tasa sí permite un
modelo útil y una ganancia operativa medible.

| | Modelo | AUC ROC | F1 | Exhaustividad | Umbral |
|---|---|---|---|---|---|
| ★ | Bosque aleatorio | 0,781 | 0,358 | 0,428 | 0,49 |
| | Red neuronal (MLP) | 0,748 | 0,306 | 0,399 | 0,15 |
| | Regresión logística | 0,698 | 0,244 | 0,423 | 0,60 |

- **El umbral no es 0,5**: se calibró por validación cruzada fuera de muestra
  sobre el conjunto de entrenamiento y se aplicó intacto al conjunto de prueba.
- **La ganancia importa más que el AUC**: revisando primero el 10 % de las
  órdenes se captura el 40,0 % de los retrasos (lift 4,00×).
- **Validación temporal** (entrenamiento 2017 → prueba 2018): el AUC cae a 0,668
  (bosque), 0,639 (MLP) y 0,634 (logística). El equipo lo declara como hallazgo
  pendiente de recalibración antes de cualquier uso operativo.

---

## Opción 1 — Aplicación Streamlit

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r app/requirements.txt
streamlit run app/app.py
```

Queda disponible en `http://localhost:8501`. Carga el preprocesador y los tres
modelos en memoria y simula la decisión en tiempo real. El tema visual se
define en `app/.streamlit/config.toml` y el estilo fino (tarjetas, métricas,
deslizadores, tablas y avisos) en el bloque `<style>` de `app/app.py`.

## Opción 2 — Frontend Svelte 5 sobre API de inferencia

Dos procesos: la API de Python que carga los modelos y el frontend compilado.

```bash
# 1) API de inferencia (carga preprocesador y modelos)
.venv/bin/python -m uvicorn app_api:app --app-dir backend_api --host 127.0.0.1 --port 8000

# 2) Frontend Svelte 5 (Vite)
cd frontend_svelte
npm install
npm run build        # compila a frontend_svelte/dist
npm run dev          # desarrollo con proxy a la API (http://localhost:5173)
```

En producción la API sirve directamente la interfaz compilada: con
`npm run build` ejecutado, basta con levantar `app_api:app` y abrir
`http://127.0.0.1:8000`.

| Endpoint | Método | Devuelve |
|---|---|---|
| `/api/meta` | GET | Rangos, categorías, métricas, umbrales, validación temporal, ganancia, coeficientes |
| `/api/predict` | POST | Probabilidad de retraso y decisión de los tres modelos para una orden |
| `/api/salud` | GET | Estado del servicio y modelos cargados |

La interfaz Svelte usa runes de Svelte 5 (`$state`, `$derived`) y components
propios; no depende de ningún framework de interfaz adicional.

---

## Sistema de diseño (compartido por las dos interfaces)

Ambas versiones se construyen sobre la misma paleta, de modo que se
reconozcan como el mismo producto:

| Elemento | Definición |
|---|---|
| Marca | `#123a5e` (azul 800) a `#1c5c8f` (azul 600), con `#d97606` como acento |
| Semánticos | Éxito `#1e7a46`, alerta `#b26a00`, peligro `#c0392b` |
| Tipografía | Inter con respaldo de sistema; base 16 px y escala de 4 px |
| Espaciado | Rejilla de 4 px (`--e1` a `--e12`) |
| Radios | 6 / 10 / 14 / 20 px y píldora para insignias |

Decisiones de interfaz en la versión Svelte:

- **Tema claro y oscuro** conmutable, con la preferencia recordada en
  `localStorage` y respeto por la preferencia del sistema.
- **Deslizadores** con pista pintada según el valor y anillo de foco visible.
- **Modelo como tarjeta de opción** con descripción y marca de «Recomendado»,
  en lugar de una lista de radios suelta.
- **Pestañas** con roles ARIA (`tablist`, `tab`, `tabpanel`) y navegación por
  teclado.
- **Estados de carga** con esqueleto animado y **estado de error** con aviso
  rol `alert`.
- **Contraste medido**: la cabecera de tabla, las insignias y el botón principal
  superan 8:1 en ambos temas (WCAG AA pide 4,5:1).
- **`prefers-reduced-motion`** respetado: las transiciones se desactivan.

Verificado en navegador: sin imágenes sin texto alternativo, sin controles sin
etiqueta, sin desbordamiento horizontal en móvil (390 px) y con los
puntos de referencia semánticos (`header`, `main`, `aside`) presentes.

---

## Estructura del proyecto

```
ACA1-EspecializacionIA/                    ← raíz de la rama aca1-aprendizaje-automatico
├── notebook/ACA1_Aprendizaje_Automatico.ipynb   # notebook ejecutado
├── construir_notebook.py                         # generador del notebook
├── modelos/                                      # joblib, csv y json del notebook
├── figuras/                                      # 9 figuras del notebook
├── capturas/                                     # capturas reales de las dos interfaces
├── app/                                          # opción 1: Streamlit
├── frontend_svelte/                              # opción 2: frontend Svelte 5 (Vite)
├── backend_api/app_api.py                        # opción 2: API de inferencia
├── poster/                                       # póster infográfico (HTML + PDF A2)
├── deploy/                                       # Dockerfile, build spec y script de AWS
├── datos/                                        # dataset Olist (9 CSV, 250 MB)
└── .venv/
```

## Datos

Dataset público **Brazilian E-Commerce (Olist)**: nueve tablas, 250 MB, descargadas
del espejo público de Hugging Face (`bulutttt/olist-raw-data`). No requiere
autenticación.

## Enlaces públicos

| Qué | Dónde |
|---|---|
| Repositorio del equipo (los dos ACA 1) | <https://github.com/Heri-valen/ACA1-EspecializacionIA> |
| Rama de este proyecto | <https://github.com/Heri-valen/ACA1-EspecializacionIA/tree/aca1-aprendizaje-automatico> |
| Notebook de Jupyter | <https://github.com/Heri-valen/ACA1-EspecializacionIA/blob/main/ACA1_AprendizajeAutomatico_ML/notebook/ACA1_Aprendizaje_Automatico.ipynb> |
| Interfaz Svelte en vivo (AWS Amplify) | <https://aca1-riesgo-entrega-tardia.amplify.app> |
| Aplicación Streamlit en vivo (Streamlit Cloud) | <https://aca1-riesgo-entrega-tardia.streamlit.app> |
| API de inferencia (AWS ECS Fargate) | <https://ac-0dd14f034dd941998d9bf5ddcbf6f3e5.ecs.us-east-2.on.aws> |

El repositorio, el notebook, las dos aplicaciones y la API ya están publicados;
el video en YouTube queda como **[PENDIENTE DE PUBLICACIÓN]** hasta que se
publique.

## Despliegue

`README_DESPLIEGUE.md` documenta las tres rutas, con los costos verificados en
las páginas oficiales de cada proveedor:

- **AWS (desplegado):** frontend Svelte en Amplify Hosting (plan Basic, USD 0)
  + API en ECS Express Mode sobre Fargate (~USD 34,44/mes, cubiertos por los
  créditos del Free Tier) + Streamlit en Streamlit Community Cloud (USD 0).
- **Sin costo y sin tarjeta:** Render Free para la API y la interfaz Svelte,
  Streamlit Community Cloud para la versión Streamlit.
- **Portable:** la imagen de `deploy/Dockerfile` (multi-etapa) sirve en
  cualquier PaaS con Docker.
