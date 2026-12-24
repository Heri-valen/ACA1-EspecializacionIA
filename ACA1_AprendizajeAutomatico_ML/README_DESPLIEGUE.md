# Despliegue gratuito del ACA 1 · Aprendizaje Automático

Este documento describe cómo publicar en línea, sin costo, las dos interfaces del
proyecto. Los datos de límites y de planes están verificados en las páginas
oficiales de cada proveedor (consultadas en diciembre de 2026); al final se
indica la fuente de cada cifra.

---

## 0. Datos medidos de esta aplicación

Lo que decide qué opción sirve no es la teoría del plan, sino el consumo real
de esta app. Medido en esta máquina y en el contenedor de Docker:

| Métrica | Valor | Cómo se midió |
|---|---|---|
| RAM con los 3 modelos y el preprocesador cargados | **311 MiB** | `docker stats` sobre la imagen construida |
| RAM en el proceso Python (host) | 386 MiB | `ru_maxrss` tras `joblib.load` de los tres modelos |
| Tamaño de la imagen Docker | 557 MB | `docker images` |
| Peso de `modelos/` (13 archivos) | 26,4 MiB | `du` |
| Peso de `capturas/` | 10,5 MiB | `du` |
| Peso de `frontend_svelte/dist` | 0,1 MiB | `du` |

**Consecuencia directa:** el límite de 512 MB de Render Free y de Koyeb Free
alcanza (311 MiB reales), con unos 200 MB de holgura. Y como los modelos están
serializados, la app no necesita el dataset ni reentrenar al arrancar.

---

## 1. Lo que hay que tener antes de empezar

1. Una cuenta de **GitHub** (el repositorio es el punto de partida de todas las
   opciones).
2. El repositorio con esta estructura — la aplicación de Streamlit y la API leen
   `modelos/`, `figuras/` y `capturas/` desde la raíz:

```
ACA1_AprendizajeAutomatico_ML/
├── app/
│   ├── app.py                    ← entrypoint de Streamlit
│   ├── requirements.txt
│   └── .streamlit/config.toml    ← el tema, debe quedar en la RAÍZ del repo
├── backend_api/app_api.py        ← API FastAPI
├── modelos/                      ← los .joblib (26,4 MiB)
├── figuras/  capturas/
├── deploy/
│   ├── Dockerfile                ← imagen del backend + interfaz Svelte
│   └── requirements.txt
├── frontend_svelte/              ← fuente del frontend (con node_modules excluido)
└── render.yaml                   ← blueprint de Render
```

**Sobre Git LFS:** `modelo_bosque.joblib` pesa 27 MB y queda por debajo del
límite de 100 MB por archivo de GitHub, así que se sube sin LFS. Si más adelante
se reentrena con más árboles y el archivo supera 100 MB, hay que activar
`git lfs track "*.joblib"`. En ese caso, Streamlit Community Cloud lo soporta
nativo, pero **Render y Koyeb no resuelven los punteros LFS** en el build: la
solución es bajar el modelo en el arranque del contenedor o servirlo desde
fuera.

---

## 2. Opción A — Streamlit Community Cloud (la más simple)

**Costo:** $0. **Tarjeta:** no. **Para qué sirve:** publica la versión
Streamlit con URL pública `*.streamlit.app`.

Límites verificados ([docs.streamlit.io](https://docs.streamlit.io/deploy/streamlit-community-cloud/status)):

- CPU de 0,078 a 2 núcleos; memoria de 690 MB a 2,7 GB; almacenamiento hasta 50 GB.
- La app **duerme a las 12 horas** sin tráfico y hay que despertarla con un clic.
- Una sola app privada a la vez (las públicas no tienen ese límite).
- Requiere permiso de administrador sobre el repositorio.
- Se aloja en Estados Unidos y corre sobre Debian 11; usa Python 3.12 por defecto.
- Máxima ~100 MB por archivo en la CLI (no aplica aquí: el `.joblib` entra por
  Git).

**Pasos**

```bash
cd ACA1_AprendizajeAutomatico_ML

# El entrypoint puede estar en un subdirectorio, pero el archivo de
# configuración tiene que quedar en la raíz del repositorio.
mkdir -p .streamlit && cp app/.streamlit/config.toml .streamlit/
cp app/requirements.txt requirements.txt

git init && git add -A && git commit -m "ACA 1 Aprendizaje Automatico"
git remote add origin https://github.com/<usuario>/<repo>.git
git push -u origin main
```

Luego, en <https://share.streamlit.io>: *Create app* → elegir repositorio,
rama `main` y **Main file path** `app/app.py` → *Deploy*. En *Advanced
settings* se puede fijar el subdominio y la versión de Python (3.12).

---

## 3. Opción B — Render con Docker (publica la interfaz Svelte y la API)

**Costo:** $0. **Tarjeta:** no necesaria para el plan gratuito (pide una
verificación de $1 reembolsable). **Para qué sirve:** una sola URL que sirve
la interfaz Svelte en la raíz y la API en `/api/*`.

Límites verificados ([render.com/docs/free](https://render.com/docs/free)):

- 750 horas de instancia gratuitas por espacio de trabajo y mes (compartidas).
- 512 MB de RAM y menos de 1 CPU por servicio.
- **La app se apaga a los 15 minutos** sin tráfico y tarda ~1 minuto en
  despertar; la primera visita ve una página de carga.
- 5 GB de ancho de banda y 500 minutos de build al mes.
- Sin disco persistente: los cambios en el sistema de archivos se pierden.
- Puede reiniciarse en cualquier momento.

**Pasos**

Opción B-1, desde el panel: *New → Web Service* → conectar el repositorio →
**Docker** → el Dockerfile ya está en `deploy/Dockerfile` y el contexto es la
raíz del repositorio → plan *Free* → *Health Check Path*: `/api/salud`.

Opción B-2, con el blueprint ya preparado (`render.yaml`): en Render,
*New → Blueprint* → seleccionar el repositorio. El archivo ya define el
servicio, el `dockerfilePath`, el `dockerContext` y la ruta de salud.

Como la interfaz Svelte y la API quedan en el mismo origen, no hay CORS ni dos
dominios que configurar.

---

## 4. Opción C — Cualquier PaaS con Docker

La imagen de `deploy/Dockerfile` es portable. Se construye igual en todas:

```bash
docker build -f deploy/Dockerfile -t aca1-riesgo .
docker run --rm -p 8000:8000 -e PORT=8000 aca1-riesgo
```

| Plataforma | Gratis | Límites relevantes | Tarjeta |
|---|---|---|---|
| **Koyeb** | 1 servicio web | 512 MB / 0,1 vCPU, 2 GB SSD, escala a cero tras 1 h inactivo | **Sí** (preautorización de $29; el alta defaults a Pro) |
| **Fly.io** | $5 de uso al mes | hasta 3 máquinas; máquina mínima $2,19/mes | **Sí** a partir del segundo mes |
| **Railway** | $5 de uso al mes, sin rollover | 1 proyecto, 3 servicios; duerme tras 5–10 min sin tráfico saliente | No en el trial; el plan Free no necesita tarjeta |
| **Google Cloud Run** | 2 millones de peticiones/mes; 180.000 vCPU-s; 360.000 GiB-s; 1 GB de salida | escala a cero; memoria hasta 2 GB por instancia | **Sí** (cuenta de facturación) |

---

## 5. Opción D — Frontend Svelte en un CDN y API aparte (dos piezas)

Si se quiere la máxima velocidad de carga del frontend:

| Frontend (estático) | Gratis | Límites |
|---|---|---|
| **Cloudflare Pages** | Peticiones estáticas **ilimitadas** y sin límite de ancho | 500 builds/mes, 20 min por build, 25 MiB por archivo |
| **Vercel Hobby** | 100 GB de transferencia, 1 M de peticiones CDN, 4 CPU-h | **Solo uso personal, no comercial**; 100 despliegues/día |
| **Netlify** | ~15 GB (300 créditos) | Los sitios se pausan al agotar los créditos |

El frontend ya compila a una SPA estática en `frontend_svelte/dist`. Para
apuntarlo a la API habría que pasarle la URL del backend:

```bash
# en frontend_svelte/.env.production
VITE_API_URL=https://<api-del-backend>
```

y reconstruir (`npm run build`). En `App.svelte` las llamadas a la API usan
rutas relativas (`/api/meta`, `/api/predict`), así que habría que anteponer
ese origen y añadir CORS en `backend_api/app_api.py`.

---

## 6. Opción que NO sirve: Hugging Face Spaces

Conviene descartarlo explícitamente porque el póster de referencia del docente
lo menciona. A diciembre de 2026, **los Gradio Spaces y los Docker Spaces
requieren un plan PRO de $9 al mes o una cuenta de equipo en cuentas
personales gratuitas**; solo los Spaces estáticos son gratuitos, y la opción de
SDK de Streamlit ya no existe. Si el proyecto se sube tal cual a un Space
gratuito, no arranca.

---

## 7. Resumen: qué elegir

| Objetivo | Opción | Costo real | Trampa |
|---|---|---|---|
| URL pública de la **versión Streamlit**, sin complicarse | Streamlit Community Cloud | $0 | Duerme a las 12 h; hay que despertarla con un clic |
| URL pública de la **versión Svelte** + API, una sola dirección | Render con `render.yaml` | $0 | Se apaga a los 15 min; ~1 min de arranque en frío |
| Máximo control y memoria (2 GB por instancia) | Google Cloud Run | $0 dentro del cupón | Pide tarjeta de facturación |
| Portar a cualquier lado | `deploy/Dockerfile` | $0 | Hay que construir y desplegar a mano |

**Para una entrega académica, la combinación razonable es:** Streamlit
Community Cloud para la versión Streamlit (que es la que pide la rúbrica) y
Render para el frontend Svelte con su API. Las dos URLs son públicas, gratuita
y no requieren tarjeta.

---

## 8. Fuentes de los límites citados

- Render free tier: <https://render.com/docs/free> y <https://render.com/pricing>
- Streamlit Community Cloud: <https://docs.streamlit.io/deploy/streamlit-community-cloud/status>
- Estructura de archivos y soporte de Git LFS: <https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization>
- Koyeb, Railway, Fly.io y Hugging Face Spaces: páginas de precios de cada
  proveedor, revisadas en diciembre de 2026 (resumidas en
  <https://somdip.dev/state-of-free-hosting> y <https://flaviocopes.com/hosting-free-tiers/>)
- Google Cloud Run: <https://cloud.google.com/run/pricing> y
  <https://docs.cloud.google.com/free/docs/free-cloud-features>
- Vercel Hobby: <https://vercel.com/docs/limits>
- Cloudflare Pages: <https://developers.cloudflare.com/pages/platform/limits/>
