# Despliegue del ACA 1 · Aprendizaje Automático (Grupo 22)

Este documento describe cómo publicar en línea el proyecto: **un backend de
inferencia (API FastAPI) y dos frontends** (interfaz Svelte 5 y aplicación
Streamlit). Los límites de los planes y los precios están verificados en las
páginas oficiales de cada proveedor (consultadas el 23 de diciembre de 2026);
al final se indica la fuente de cada cifra.

**Repositorio publicado:** <https://github.com/Heri-valen/ACA1-EspecializacionIA>
(publico, rama `main`). La rama `aca1-aprendizaje-automatico` contiene solo este
proyecto, con el proyecto en la raíz, que es lo que consumen los despliegues.

**Despliegue en AWS ya realizado** (23 de diciembre de 2026, cuenta
`156576765268`, región `us-east-2`):

| Componente | Dónde | Estado |
|---|---|---|
| API de inferencia | <https://ac-0dd14f034dd941998d9bf5ddcbf6f3e5.ecs.us-east-2.on.aws> | **ACTIVA** (ECS Express Mode sobre Fargate) |
| Imagen del contenedor | `156576765268.dkr.ecr.us-east-2.amazonaws.com/aca1-riesgo:latest` | Publicada (linux/amd64) |
| Frontend Svelte | <https://aca1-riesgo-entrega-tardia.amplify.app> | **ACTIVO** (app `aca1-riesgo-entrega-tardia`, entornos `preview` y `production`) |
| Aplicación Streamlit | <https://aca1-riesgo-entrega-tardia.streamlit.app> | **ACTIVA** (Streamlit Community Cloud, Python 3.12.16) |

Comprobaciones hechas sobre la URL pública: `/api/salud` responde con los tres
modelos, la SPA responde 200 con su título, los assets y las figuras cargan, y
`/api/predict` devuelve **las mismas probabilidades** que la ejecución local
(0,5189820709155529 logística · 0,2992334363632427 bosque · 0,014432236514624042
MLP).

Comprobaciones hechas sobre el sitio en Amplify: responde 200 con el título
*Riesgo de entrega tardía · ACA 1*, el bundle publicado apunta a la URL de la
API de ECS, `/figuras/…` carga (200, `image/png`) y la llamada a la API desde
el origen `aca1-riesgo-entrega-tardia.amplify.app` no falla por CORS: el
backend responde `access-control-allow-origin: *` tanto en el `GET` a
`/api/meta` como en el preflight `OPTIONS` a `/api/predict`.

Comprobaciones hechas sobre la app en Streamlit Cloud: el log de arranque
registra el clon de la rama `aca1-aprendizaje-automatico`, la resolución de 45
paquetes con las versiones fijadas en `requirements.txt` y el arranque de
Uvicorn en el puerto 8501 sin errores; la interfaz renderiza completa
(umbral 0,49 · tasa base 8,11 % · 96.470 órdenes) y la simulación se ejecutó
en vivo desde la app publicada: **26,0 %** de probabilidad de entrega tardía,
decisión «Sin retraso» y **+17,9 p.p.** frente a la tasa base.

---

## 0. Datos medidos de esta aplicación

Lo que decide qué opción sirve no es la teoría del plan, sino el consumo real de
esta app. Medido con la imagen de Docker construida en este repositorio:

| Métrica | Valor | Cómo se midió |
|---|---|---|
| RAM de la API con los 3 modelos y el preprocesador cargados | **328,6 MiB** | `docker stats` sobre el contenedor `aca1_v` |
| RAM de la app Streamlit | **54,3 MiB** | `docker stats` sobre el contenedor `aca1_s` |
| Tamaño de la imagen Docker (multi-etapa) | **859 MB** | `docker images aca1-aws` |
| Peso de `modelos/` (13 archivos) | 26,4 MiB | `du` |
| Peso de `capturas/` | 10,5 MiB | `du` |
| Peso de `frontend_svelte/dist` (incluye las figuras) | 1,2 MiB | `du` |

**Consecuencia directa:** el límite de 512 MB de Render Free y de Koyeb Free
alcanza (328,6 MiB reales). Y como los modelos están serializados, la app no
necesita el dataset ni reentrena al arrancar.

La imagen es **multi-etapa**: la primera etapa (`node:22-alpine`) compila el
frontend con Vite y la segunda (`python:3.12-slim`) es el runtime. Así no hace
falta versionar `dist/` en el repositorio.

---

## 1. Lo que hay que tener antes de empezar

1. Una cuenta de **GitHub** con el repositorio publicado (ya está).
2. Para la ruta de AWS: una cuenta de **AWS** con la facturación activada y el
   plan gratuito o de pago elegido.
3. La estructura del repositorio, que es la que ven los servicios:

```
ACA1-EspecializacionIA/                   ← raíz de la rama aca1-aprendizaje-automatico
├── app/app.py                        ← entrypoint de Streamlit
├── backend_api/app_api.py            ← API FastAPI
├── modelos/                          ← los .joblib (26,4 MiB)
├── figuras/  capturas/
├── frontend_svelte/                  ← fuente del frontend
│   └── amplify.jsonc                 ← configuración de build de Amplify (Gen 3)
├── deploy/
│   ├── Dockerfile                    ← imagen del backend + interfaz Svelte
│   ├── amplify.yml                   ← build spec de la consola clásica
│   ├── desplegar_aws.sh              ← script de despliegue en AWS
│   └── requirements.txt
├── amplify.yml                       ← build spec de la consola clásica
├── .streamlit/config.toml            ← tema de Streamlit (Streamlit Cloud)
└── requirements.txt                  ← dependencias de Streamlit (Streamlit Cloud)
```

> En la rama `main` del repositorio conviven los dos ACA 1 (este y el del
> Grupo 22). Esta rama `aca1-aprendizaje-automatico` contiene **solo** el
> proyecto de Aprendizaje Automático, con el proyecto en la raíz, que es lo que
> espera Amplify (Root directory `frontend_svelte`) y Streamlit Community
> Cloud (`app/app.py`).

**Sobre Git LFS:** `modelo_bosque.joblib` pesa 26 MB y queda por debajo del
límite de 100 MB por archivo de GitHub, así que se sube sin LFS. Si más adelante
se reentrena con más árboles y el archivo supera 100 MB, hay que activar
`git lfs track "*.joblib"`. En ese caso, Streamlit Community Cloud lo soporta
nativo, pero **Render y Koyeb no resuelven los punteros LFS** en el build: la
solución es bajar el modelo en el arranque del contenedor o servirlo desde
fuera.

---

## 2. La ruta elegida: AWS (Amplify + ECS Express Mode + Streamlit)

### 2.1 Un cambio importante: App Runner ya no está disponible

La primera opción que se evalúa es **AWS App Runner**, que es
exactamente lo que hace la consola con un clic. Pero AWS cerró el servicio a
clientes nuevos:

> "AWS App Runner is no longer open to new customers. Existing customers can
> continue to use the service as normal… If you're not an existing customer, AWS
> recommends Amazon ECS Express Mode."
> — [docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html](https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html)

**ECS Express Mode** es el sustituto oficial: conserva la simplicidad de App
Runner (un servicio web gestionado con una URL pública) y, según la misma
documentación, **no tiene cargo adicional**:

> "There is no additional charge for using Amazon ECS Express Mode. You pay only
> for the underlying AWS resources created to run your application."

Con una sola llamada a la API, ECS Express Mode provisiona un servicio ECS sobre
Fargate, un Application Load Balancer, autoescalado y la red, y entrega una URL
pública.

### 2.2 Las tres piezas y dónde vive cada una

| Pieza | Servicio | Costo |
|---|---|---|
| Frontend Svelte 5 | **AWS Amplify Hosting** (sitio estático + CDN) | USD 0 (plan Basic) |
| Backend (API FastAPI) | **Amazon ECS Express Mode** sobre Fargate | ~USD 34,44/mes (ver 2.3) |
| Frontend Streamlit | **Streamlit Community Cloud** | USD 0 |

El frontend Svelte y el backend quedan en dominios distintos, así que el
frontend recibe la URL de la API por variable de entorno:

```
VITE_API_URL=https://<url-del-servicio-ecs>
```

`frontend_svelte/src/App.svelte` ya lo contempla: las dos llamadas son
`fetch(\`${API_BASE}/api/meta\`)` y `fetch(\`${API_BASE}/api/predict\`)`, con
`const API_BASE = import.meta.env.VITE_API_URL ?? ''`. Con la variable vacía
todo queda en el mismo origen (útil para Render); con la variable puesta, el
frontend consulta la API desde otro origen. La API ya responde con CORS
(`allow_origins=["*"]`).

Las figuras del póster y del informe se sirven como estáticos del propio
frontend (`frontend_svelte/public/figuras/`), de modo que en Amplify se cargan
desde la CDN sin depender del backend.

### 2.3 Costo real del backend (verificado en la Price List API)

Precios on-demand de **`us-east-2` (Ohio)**, extraídos de los archivos CSV
oficiales de la AWS Price List (`OfferCode` AmazonECS y AWSELB, versión
20261210175500, publicación 2026-12-10). En `us-east-1` los valores son
idénticos:

| Recurso | SKU | Unidad | Precio |
|---|---|---|---|
| Fargate Linux — vCPU | `UGSJ89BUWB7SMJ6A` | vCPU-hora | **USD 0,040480** |
| Fargate Linux — memoria | `HH5EE3ZFWSFKGKWM` | GB-hora | **USD 0,004445** |
| Fargate Linux — disco efímero | `WMTNJTQ9TGJXSFMD` | GB-hora | USD 0,000111 |
| Application Load Balancer | `HCVPZW9WEWSJKJWJ` | hora | **USD 0,0225** |
| ALB — unidad de capacidad (LCU) | `S3YDM2U7G69S4W5C` | LCU-hora | USD 0,008 |

Costo mensual de una tarea de 0,5 vCPU y 1 GB corriendo 24/7 (730 h/mes):

```
Fargate vCPU      0,5 × 0,040480 × 730 = USD 14,78
Fargate memoria   1,0 × 0,004445 × 730 = USD  3,24
Load Balancer                0,0225 × 730 = USD 16,43
                                          ─────────
                          total ≈          USD 34,44 / mes
```

A ese tráfico las LCU y el disco efímero son marginales. Se eligieron 1 GB de
memoria porque los 328,6 MiB medidos, más la reserva del sistema, no caben
cómodos en 512 MB.

**¿Esto es gratis?** No del todo, y conviene decirlo claro:

- El **Free Tier** actual (clientes nuevos) da **USD 100 al registrarse** y
  hasta **USD 100 adicionales** por completar actividades del panel "Explore
  AWS": hasta **USD 200 en créditos**, que **caducan a los 6 meses** de crear la
  cuenta.
- El **plan gratuito** ("Free plan") no genera cargos hasta que se agotan los
  créditos o pasan los 6 meses, lo que ocurra primero. Si expira, **AWS suspende
  la cuenta** y da 90 días para pasarse al plan de pago.
- Fargate y el Application Load Balancer **no figuran como servicios
  "always free"** en la documentación del Free Tier consultada: el costo se
  paga con los créditos.

En la práctica: el backend en AWS consume ~USD 34,44/mes, es decir, los USD 200
de créditos cubren unos **5,8 meses** de servicio.

### 2.4 Pasos del despliegue en AWS

**Paso 1 — credenciales en la CLI.** Con AWS CLI v2 instalado:

```bash
aws login --region us-east-2       # abre el navegador y autoriza la sesión
aws sts get-caller-identity        # confirma la cuenta
```

**Paso 2 — backend en ECS Express Mode.** Todo el flujo está en un script
idempotente (crea lo que falte, no rompe lo que ya existe):

```bash
./deploy/desplegar_aws.sh
```

El script: crea el repositorio ECR `aca1-riesgo` → inicia sesión de Docker en
ECR → construye la imagen → la publica → crea los dos roles IAM que exige ECS
Express Mode (`ecsTaskExecutionRole`, con la política gestionada
`AmazonECSTaskExecutionRolePolicy`, y `ecsInfrastructureRoleForExpressServices`,
con `AmazonECSInfrastructureRoleforExpressGatewayServices`) → crea el servicio
con `aws ecs create-express-gateway-service` → imprime la URL pública.

El servicio queda así: puerto 8000, `PORT=8000`, *health check* en `/api/salud`,
mínimo 1 tarea y máximo 2, 0,5 vCPU y 1 GB de memoria.

> **Arquitectura de la imagen:** el script compila con
> `--platform linux/amd64` a propósito. Fargate en `us-east-2` corre X86_64, y
> si la imagen se compila para arm64 (lo que hace Docker Desktop por defecto
> en un Mac con Apple Silicon) la tarea arranca y muere con
> `exec /usr/bin/sh: exec format error`. El diagnóstico está en los logs del
> grupo `/aws/ecs/default/aca1-riesgo-0d74`.

> El pipeline automático por GitHub Actions queda en
> `.github/workflows/deploy-ecs-express.yml` (construye, publica en ECR y
> actualiza el servicio), pero requiere configurar el rol de OIDC de GitHub en
> AWS. Para una entrega académica, el script local es más directo.

**Paso 3 — frontend Svelte en Amplify Hosting.** La consola actual de Amplify
(Gen 3) se configura por *Build settings*, no con el build spec clásico:

> **Estado: hecho.** La app `aca1-riesgo-entrega-tardia` está creada en
> `us-east-2` (entornos `preview` y `production`) y publicada en
> **<https://aca1-riesgo-entrega-tardia.amplify.app>**. La variable
> `VITE_API_URL` quedó definida en los dos entornos y el sitio responde 200,
> carga `/figuras/…` y consulta la API de ECS sin errores de CORS.

1. En <https://console.aws.amazon.com/amplifygen3/create> se elige la región
   (la misma que el backend: `us-east-2`) y se conecta el repositorio
   `Heri-valen/ACA1-EspecializacionIA` (la cuenta de GitHub debe estar
   autorizada en Amplify), rama `aca1-aprendizaje-automatico`.
2. En *Build settings → Build configuration*:

   | Campo | Valor |
   |---|---|
   | **Root directory** | `frontend_svelte` |
   | **Install command** | `npm ci` |
   | **Build command** | `npm run build` |
   | **Output directory** | `dist` |

   Esos mismos valores están escritos en `frontend_svelte/amplify.jsonc`, que es
   el archivo que Amplify lee desde la raíz de la app. Su contenido:

```jsonc
{
  "name": "aca1-riesgo-entrega-tardia",
  "deploy": {
    "install": "npm ci",
    "build": "npm run build",
    "output_directory": "dist"
  },
  "spa_fallback": "/index.html"
}
```

   El *Root directory* tiene que ser `frontend_svelte` (no `./`), porque
   `amplify.jsonc` se lee desde la raíz de la app y el `package.json` está
   ahí. Vite escribe el sitio en `dist`, que es el directorio de salida que
   Amplify detecta por defecto para proyectos Vite.

3. En *Environment variables* añadir `VITE_API_URL` con la URL del servicio ECS
   del paso 2 y volver a desplegar. Si se hace antes de tener la URL del
   backend, el sitio se publica igual y la variable se añade después (la app
   carga los metadatos al abrirse).

Los tres pasos se pueden hacer también por CLI, que es como se hizo el
despliegue de este proyecto:

```bash
# 1. App + configuración (desde frontend_svelte/, donde está amplify.jsonc)
aws amplifygen3 create --name aca1-riesgo-entrega-tardia --region us-east-2 --yes

# 2. Variable de entorno en los dos entornos
aws amplifygen3 var set VITE_API_URL https://<servicio-ecs>.on.aws \
  --env production --env preview --region us-east-2

# 3. Build local y subida de los artefactos ya compilados
npm run build
aws amplifygen3 deploy --prebuilt dist -e production --region us-east-2
```

> **Pendiente de un clic en GitHub.** Para que Amplify construya solo cada vez
> que se haga `git push` (despliegue continuo), hay que instalar la app
> *AWS Amplify* en la cuenta de GitHub `Heri-valen`
> (<https://github.com/apps/aws-amplify/installations/new>, repositorio
> `ACA1-EspecializacionIA`) y luego conectar el repositorio con
> `aws amplifygen3 app edit --git https://github.com/Heri-valen/ACA1-EspecializacionIA --git-branch aca1-aprendizaje-automatico`.
> Hasta ese momento el sitio publicado se actualiza con `deploy --prebuilt`.

> **Si se usa la consola clásica de Amplify Hosting** (no la Gen 3), esa sí
> usa el build spec `amplify.yml` que está en la raíz del repositorio, con
> `baseDirectory: frontend_svelte/dist`. Son dos consolas distintas: el
> `amplify.yml` no aplica a la Gen 3 y el `amplify.jsonc` no aplica a la
> clásica.

Límites verificados del plan **Basic** de Amplify
([docs.aws.amazon.com/amplify/latest/userguide/pricing.html](https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html)),
que es el plan gratuito por defecto: **USD 0/mes**, 5 vCPU-horas de cómputo
(incluye los builds), 400 GB-horas de memoria, 1 millón de peticiones CDN,
100 GB de transferencia, hasta 25 apps y 2 entornos por app. El build de este
frontend tarda **menos de un minuto**, así que entra de sobra en las 5
vCPU-horas.

**Paso 4 — aplicación Streamlit.** En <https://share.streamlit.io>: *Create app* →
repositorio `Heri-valen/ACA1-EspecializacionIA`, rama
`aca1-aprendizaje-automatico`, *Main file path* `app/app.py`. En *Advanced
settings* se fija el subdominio y Python 3.12. Límites
verificados
([docs.streamlit.io](https://docs.streamlit.io/deploy/streamlit-community-cloud/status)):
CPU de 0,078 a 2 núcleos, memoria de 690 MB a 2,7 GB, almacenamiento hasta
50 GB, **duerme a las 12 horas** sin tráfico (hay que despertarla con un clic),
requiere permiso de administrador sobre el repositorio, se aloja en Estados
Unidos sobre Debian 11 y acepta Git LFS.

> **Estado: hecho.** La app está publicada en
> **<https://aca1-riesgo-entrega-tardia.streamlit.app>** (subdominio
> `aca1-riesgo-entrega-tardia`, Python 3.12.16, pública y *searchable*). El log
> de arranque confirma que clonó la rama `aca1-aprendizaje-automatico`,
> resolvió 45 paquetes con las versiones fijadas en `requirements.txt`
> (scikit-learn 1.10.0, numpy 2.5.5, pandas 3.1.2, streamlit 1.68.0,
> scipy 1.18.1, seaborn 0.13.2, matplotlib 3.11.2, joblib 1.6.0) y levantó
> Uvicorn en el puerto 8501 sin errores.
>
> En el plan gratuito **no existe** la opción «Always on»: la consola de
> Streamlit Cloud solo ofrece *General* (subdominio y versión de Python),
> *Sharing* (visibilidad) y *Secrets*. Por eso la app se duerme a las 12 horas
> sin tráfico y hay que despertarla con un clic. Para una sustentación,
> abrirla unos minutos antes.

---

## 3. Alternativa sin costo ni tarjetas: Render + Streamlit Cloud

Si lo que se quiere es **cero gasto y cero tarjetas**, la misma imagen sirve en
Render, que publica a la vez la interfaz Svelte (en la raíz) y la API (en
`/api/*`):

| Plataforma | Gratis | Límites relevantes | Tarjeta |
|---|---|---|---|
| **Render Free** | 750 h de instancia/mes por espacio de trabajo | 512 MB RAM, <1 CPU, **se apaga a los 15 min** sin tráfico (~1 min de arranque en frío), 5 GB de ancho de banda, 500 min de build/mes, sin disco persistente | No en el plan gratuito (verificación de $1 reembolsable) |
| **Streamlit Community Cloud** | Sí, sin tarjeta | Duerme a las 12 h | No |

El blueprint `render.yaml` ya está preparado: en Render, *New → Blueprint* →
seleccionar el repositorio. El archivo define el servicio, el `dockerfilePath`,
el `dockerContext` y la ruta de salud (`/api/salud`). Como la interfaz Svelte y
la API quedan en el mismo origen, no hay CORS ni dos dominios.

---

## 4. Cualquier otro PaaS con Docker

La imagen de `deploy/Dockerfile` es portable. Se construye igual en todas:

```bash
docker build -f deploy/Dockerfile -t aca1-riesgo .
docker run --rm -p 8000:8000 -e PORT=8000 aca1-riesgo
```

| Plataforma | Gratis | Límites relevantes | Tarjeta |
|---|---|---|---|
| **Koyeb** | 1 servicio web | 512 MB / 0,1 vCPU, 2 GB SSD, escala a cero tras 1 h inactivo | **Sí** (preautorización de $29) |
| **Fly.io** | $5 de uso al mes | hasta 3 máquinas; máquina mínima $2,19/mes | **Sí** a partir del segundo mes |
| **Railway** | $5 de uso al mes, sin rollover | 1 proyecto, 3 servicios; duerme tras 5–10 min sin tráfico saliente | No en el trial |
| **Google Cloud Run** | 2 millones de peticiones/mes; 180.000 vCPU-s; 360.000 GiB-s; 1 GB de salida | escala a cero; memoria hasta 2 GB por instancia | **Sí** (cuenta de facturación) |
| **Cloudflare Pages** (solo el front) | Peticiones estáticas **ilimitadas** | 500 builds/mes, 20 min por build, 25 MiB por archivo | No |

---

## 5. Opción que NO sirve: Hugging Face Spaces

Conviene descartarlo explícitamente porque el póster de referencia del docente
lo menciona. A diciembre de 2026, **los Gradio Spaces y los Docker Spaces
requieren un plan PRO de $9 al mes o una cuenta de equipo en cuentas
personales gratuitas**; solo los Spaces estáticos son gratuitos, y la opción de
SDK de Streamlit ya no existe. Si el proyecto se sube tal cual a un Space
gratuito, no arranca.

---

## 6. Resumen: qué elegir

| Objetivo | Opción | Costo real | Trampa |
|---|---|---|---|
| Ruta pedida, con todo en AWS | Amplify Hosting + ECS Express Mode + Streamlit Cloud | Frontends USD 0; **backend ~USD 34,44/mes** (cubierto por los créditos ~5,8 meses) | App Runner ya no existe para cuentas nuevas; el plan gratuito de AWS se suspende a los 6 meses |
| URL pública de las dos versiones, sin tarjetas ni costos | Render (Svelte + API) + Streamlit Community Cloud | **USD 0** | Render se apaga a los 15 min; Streamlit duerme a las 12 h |
| Portar a cualquier lado | `deploy/Dockerfile` | $0 | Hay que construir y desplegar a mano |
| Solo la versión Streamlit | Streamlit Community Cloud | USD 0 | Duerme a las 12 h |

**Lo que significa "gratis" en cada caso, sin adornos:**

- **Amplify Hosting: sí es gratis** (plan Basic, USD 0/mes).
- **Streamlit Community Cloud: sí es gratis** (USD 0, sin tarjeta).
- **El backend en ECS Express Mode: no es gratis.** ECS Express Mode no cobra
  adicional, pero debajo hay Fargate y un Application Load Balancer que se
  pagan: USD 34,44/mes a 24/7. Los créditos del Free Tier lo cubren unos
  5,8 meses; después, o al cambiar a plan de pago, se cobra cada mes.
- **Render: sí es gratis** y sin límite de créditos, a cambio de que el
  servicio se apague a los 15 minutos sin tráfico.

---

## 7. Fuentes de los límites y precios citados

- App Runner cerrado a clientes nuevos y recomendación de ECS Express Mode:
  <https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html>
- ECS Express Mode (creación, roles IAM, "sin cargo adicional"):
  <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-getting-started.html>
  y <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/infrastructure_IAM_role.html>
- AWS Free Tier (créditos, plan gratuito, suspensión de la cuenta):
  <https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier.html>
  y <https://aws.amazon.com/free/free-tier-faqs/>
- Amplify — planes Basic/Pro/Pro Plus y asignaciones mensual:
  <https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html>
- Amplify Hosting — build spec:
  <https://docs.aws.amazon.com/amplify/latest/userguide/build-spec.html>
- Fargate y Application Load Balancer — precios on-demand `us-east-1`:
  AWS Price List API (`https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonECS/current/us-east-1/index.csv`
  y `.../AWSELB/current/us-east-1/index.csv`, versión 20261210175500).
- Render free tier: <https://render.com/docs/free>
- Streamlit Community Cloud: <https://docs.streamlit.io/deploy/streamlit-community-cloud/status>
- Estructura de archivos y soporte de Git LFS:
  <https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization>
- Koyeb, Railway, Fly.io y Hugging Face Spaces: páginas de precios de cada
  proveedor, revisadas en diciembre de 2026 (resumidas en
  <https://somdip.dev/state-of-free-hosting> y <https://flaviocopes.com/hosting-free-tiers/>)
- Google Cloud Run: <https://cloud.google.com/run/pricing> y
  <https://docs.cloud.google.com/free/docs/free-cloud-features>
- Cloudflare Pages: <https://developers.cloudflare.com/pages/platform/limits/>
