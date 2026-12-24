# ACA 1 · Entregables del equipo

Corporación Unificada Nacional de Educación Superior — CUN
Especialización en Inteligencia Artificial

Este paquete contiene los dos ACA 1 del equipo, cada uno de una asignatura
distinta:

| Carpeta | Asignatura | Grupo | Producto principal |
|---|---|---|---|
| `ACA1_ComputacionNube_ADRES_AWS/` | Computación en la nube para sistemas inteligentes (ESP326) | **22** | Documento Word de 8 páginas de contenido + PDF, figura de arquitectura, guion del video de 5 min |
| `ACA1_AprendizajeAutomatico_ML/` | Aprendizaje Automático y Redes Neuronales | **22** | Notebook ejecutada, póster infográfico A2, dos aplicaciones interactivas y guion del video de 4:30 |

Integrantes: Anderson Javier Silva Fonseca · Heriberto Valencia Muñoz ·
Juan Diego Rubio Yasno · Lina María Bastidas Figueroa · Lizanyury Blanco Gaián.

---

## 1. ACA 1 · Computación en la nube (ESP326)

**Problema:** la ADRES habilita las cuentas bancarias de prestadores de servicios
de salud verificando visualmente cuatro a cinco documentos heterogéneos. La
revisión no tiene criterio de orden y la entidad no tiene equipo de datos ni de
plataforma.

**Solución:** arquitectura en AWS de servicios administrados (PaaS y SaaS) que
extrae, cruce y ordena las radicaciones por riesgo. **USD 366,06 al mes**
(0,49 USD por hora de revisión liberada), con la excepción documentada de que
Amazon Textract no existe en `sa-east-1` y obliga a ejecutar el OCR en
`us-east-1`.

**Contenido de la carpeta:**

| Archivo | Qué es |
|---|---|
| `ACA1_ComputacionNube_ADRES_AWS.docx` / `.pdf` | Informe de 11 páginas: portada + **8 de contenido** + referencias. 6 tablas, Figura 1, 15 referencias APA 7 |
| `FIGURA_1_arquitectura_ADRES_AWS.png` | Arquitectura de 8 componentes, editable desde `figura_1_arquitectura_aws.svg` |
| `Guion_Video_ACA1_ESP326.docx` / `.pdf` | Guion cronometrado de 5:00 (676 palabras a 135 ppm) con reparto de turnos entre los 5 integrantes |
| `build_aca_nube.py`, `generar_figura_arquitectura.py`, `apa_docx.py` | Código que regenera el documento y la figura |
| `investigacion/aws_servicios_precios.md` | Informe de investigación: 65 URL y 99 filas de precios, con su fuente |
| `investigacion/marco-normativo-IA-ADRES.md` | Marco normativo aplicable (Ley 1581 de 2012, Circular Externa 002 de 2024 de la SIC, Guía ética DNP 2025), con sus fuentes verificadas |

> **Antes de entregar:** el documento tiene el marcador
> `[ENLACE DE YOUTUBE — PENDIENTE]` en el apartado «Video de sustentación». Hay
> que pegarlo una vez publicado el video.

---

## 2. ACA 1 · Aprendizaje Automático y Redes Neuronales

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

**Enlaces públicos:**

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

**Contenido de la carpeta:**

| Ruta | Qué es |
|---|---|
| `notebook/ACA1_Aprendizaje_Automatico.ipynb` | Notebook de 30 celdas, 21 de código, **todas ejecutadas** con sus salidas y 9 figuras embebidas |
| `construir_notebook.py` | Generador del notebook (se ejecuta y se reexporta) |
| `modelos/` | Preprocesador y los tres modelos reentrenados con el 100 % del corpus, más métricas, validación temporal, ganancia acumulada, coeficientes e importancia por permutación |
| `figuras/` | Las 9 figuras del notebook en PNG |
| `app/app.py`, `app/requirements.txt`, `app/.streamlit/config.toml` | **Opción 1:** aplicación Streamlit con su tema visual |
| `frontend_svelte/`, `backend_api/app_api.py` | **Opción 2:** frontend Svelte 5 (Vite) sobre una API de inferencia en Python |
| `capturas/` | Capturas reales de las dos interfaces |
| `poster/ACA1_Poster_Aprendizaje_Automatico.pdf` | Póster infográfico de **1 página A2** (420 × 594 mm) |
| `deploy/` | Imagen Docker multi-etapa, build spec de AWS Amplify, script de despliegue en AWS (ECS Express Mode) y `README_DESPLIEGUE.md` con los costos verificados |
| `Guion_Video_ACA1_Aprendizaje_Automatico.docx` / `.pdf` | Guion cronometrado de 4:30 (606 palabras a 135 ppm) |
| `datos/` | **No incluido** (ver más abajo) |

---

## 3. Cómo ejecutar cada parte

### Streamlit (opción 1)

```bash
cd ACA1_AprendizajeAutomatico_ML
python3 -m venv .venv
source .venv/bin/activate
pip install -r app/requirements.txt
streamlit run app/app.py
```

Queda en `http://localhost:8501`.

### Svelte 5 + API (opción 2)

```bash
cd ACA1_AprendizajeAutomatico_ML
python3 -m venv .venv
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

### Regenerar el documento del ACA 1 de nube

```bash
cd ACA1_ComputacionNube_ADRES_AWS
python3 build_aca_nube.py          # requiere python-docx
soffice --headless --convert-to pdf --outdir . ACA1_ComputacionNube_ADRES_AWS.docx
```

---

## 4. Lo que NO va en el paquete y cómo recuperarlo

| Falta | Por qué | Cómo recuperarlo |
|---|---|---|
| `.venv/` (1,6 GB) | Entorno virtual: se reconstruye en un minuto | `pip install -r app/requirements.txt` |
| `datos/` (120 MB) | Son 9 CSV del dataset público Brazilian E-Commerce (Olist) | Espejo público, sin autenticación: `https://huggingface.co/datasets/bulutttt/olist-raw-data/resolve/main/<archivo>.csv` |
| `frontend_svelte/node_modules/` (41 MB) | Dependencias de npm | `npm install` dentro de `frontend_svelte/` |

**Los modelos sí van incluidos** (`modelos/*.joblib`), para que las aplicaciones
funcionen sin tener que reentrenar ni volver a descargar los datos.

---

## 5. Enlaces públicos y pendientes de publicación

El código está publicado en un repositorio público:

**<https://github.com/Heri-valen/ACA1-EspecializacionIA>**

Esos dos enlaces (notebook y repositorio) ya van reales en el póster. Quedan
pendientes de pegarse cuando se publiquen:

| Qué | Dónde | Estado |
|---|---|---|
| Video de sustentación en YouTube | los dos ACA (marcador en el documento de nube, casilla en el póster) | Pendiente |
| Aplicación Streamlit publicada | casilla del póster | Pendiente |

La guía `ACA1_AprendizajeAutomatico_ML/README_DESPLIEGUE.md` explica las tres
rutas de publicación con sus costos verificados: AWS (Amplify + ECS Express
Mode), Render + Streamlit Community Cloud (sin costo) y cualquier otro PaaS
con Docker.

---

## 6. Nota sobre el uso de la IA

Todo el material es de elaboración propia del equipo. Los datos son públicos y
las cifras del informe de nube están verificadas contra la Price List API de
Amazon Web Services con fecha de publicación de diciembre de 2026. Los precios
que se citan son on-demand públicos, sin capa gratuita, sin descuentos y sin
Savings Plans; Textract se cotizó en `us-east-1` porque no existe en
`sa-east-1`, y los precios de Bedrock verificados en `sa-east-1` son idénticos.
