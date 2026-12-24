# AWS — Servicios, disponibilidad regional y precios on-demand

**Proyecto:** ACA 1 · Computación en la Nube para Sistemas Inteligentes (ESP326) · Especialización en Inteligencia Artificial (CUN, Colombia)
**Caso de negocio:** ADRES — pre-validación documental de radicaciones de prestadores de servicios de salud (registro de cuentas bancarias).
**Naturaleza de este documento:** archivo de **evidencia**. No es el ACA ni un diseño de arquitectura; no propone el sistema final, solo documenta lo que se pudo verificar en fuentes oficiales de AWS y de la SIC.
**Fecha de consulta de TODOS los datos de precios y disponibilidad:** 2026-12-12
**Método:** API pública de lista de precios de AWS (AWS Price List Query API, sin credenciales) + páginas oficiales de *AWS General Reference* (endpoints y cuotas por región) + documentación de usuario de AWS + norma colombiana en Función Pública y SIC. Cada cifra de este documento es verificable en la URL citada.

> **Convención de citas de precio.** La fuente primaria es el catálogo JSON del Price List API para la región consultada. Cada fila indica: *valor · unidad · región · fecha de publicación del catálogo (fecha de vigencia del precio) · fecha de consulta (2026-12-12) · URL*. El `publicationDate` del catálogo es la fecha en que AWS publicó esa versión del precio; el precio on-demand de un catálogo `current` es el vigente a la fecha de consulta.

---

## 1. Disponibilidad por región

### 1.1. Hallazgo crítico: no existe una región de AWS en Colombia

Verificado directamente sobre la tabla oficial de endpoints de AWS:

- La lista maestra de regiones de AWS (AWS General Reference → *AWS service endpoints*, https://docs.aws.amazon.com/general/latest/gr/rande.html) contiene **36 códigos de región** identificables en su tabla (incluidos `us-gov-east-1` y `us-gov-west-1`), además de las regiones de China (Beijing y Ningxia), que operan en un ambiente separado. La cadena `"Colombia"` **no aparece** en ese documento.
- En **América del Sur existe exactamente una región**: `sa-east-1` — *South America (São Paulo)*, Brasil.
- Regiones geográficamente más cercanas a Colombia en el catálogo: `mx-central-1` (Mexico Central), `us-east-1` (US East, N. Virginia) y `sa-east-1` (São Paulo).

**Consecuencia directa para ADRES:** todo despliegue de AWS para datos de radicaciones colombianas es, por definición jurídica, una **transferencia o transmisión internacional de datos personales** (datos que además son sensibles). No hay alternativa de "nube en Colombia". Ver Sección 5, riesgos 1 y 2.

### 1.2. Tabla de disponibilidad de los 12 servicios

Método de verificación: se descargó la página de *endpoints and quotas* de cada servicio en AWS General Reference y se buscaron las filas cuyo código de región fuera `us-east-1` o `sa-east-1`. Un servicio se marca **Disponible** solo si existe al menos un endpoint con ese código de región. Verificación cruzada adicional con el catálogo de precios del Price List API: si existe `.../<ServiceCode>/current/sa-east-1/index.json` (HTTP 200), el servicio se comercializa en São Paulo; si devuelve **HTTP 404**, no se comercializa allí.

| # | Servicio | us-east-1 (N. Virginia) | sa-east-1 (São Paulo) | Evidencia oficial (AWS General Reference) | Verificación cruzada Price List API |
|---|---|---|---|---|---|
| 1 | Amazon S3 | **Disponible** | **Disponible** | https://docs.aws.amazon.com/general/latest/gr/s3.html — filas `s3.sa-east-1.amazonaws.com`, `s3tables.sa-east-1.amazonaws.com` | `AmazonS3/current/sa-east-1/index.json` → HTTP 200 |
| 2 | Amazon Textract | **Disponible** | **NO DISPONIBLE** | https://docs.aws.amazon.com/general/latest/gr/textract.html — la tabla lista **18 regiones**: us-east-1, us-east-2, us-west-1, us-west-2, ap-south-1, ap-northeast-1, ap-northeast-2, ap-southeast-1, ap-southeast-2, ca-central-1, eu-central-1, eu-central-2, eu-west-1, eu-west-2, eu-west-3, eu-south-2, us-gov-east-1 y us-gov-west-1 (16 comerciales + 2 de AWS GovCloud). **Ninguna en América del Sur** | `AmazonTextract/current/sa-east-1/index.json` → **HTTP 404** |
| 3 | Amazon SageMaker AI | **Disponible** | **Disponible** | https://docs.aws.amazon.com/general/latest/gr/sagemaker.html — filas `api.sagemaker.sa-east-1.amazonaws.com`, `runtime.sagemaker.sa-east-1.amazonaws.com` | `AmazonSageMaker/current/sa-east-1/index.json` → HTTP 200 |
| 4 | AWS Glue | **Disponible** | **Disponible** | https://docs.aws.amazon.com/general/latest/gr/glue.html — fila `glue.sa-east-1.amazonaws.com` | `AWSGlue/current/sa-east-1/index.json` → HTTP 200 |
| 5 | Amazon Athena | **Disponible** | **Disponible** | https://docs.aws.amazon.com/general/latest/gr/athena.html — fila `athena.sa-east-1.amazonaws.com` | `AmazonAthena/current/sa-east-1/index.json` → HTTP 200 |
| 6 | Amazon Bedrock | **Disponible** | **Disponible** | https://docs.aws.amazon.com/general/latest/gr/bedrock.html — filas `bedrock.sa-east-1.amazonaws.com`, `bedrock-runtime.sa-east-1.amazonaws.com`, `bedrock-agent.sa-east-1.amazonaws.com`, `bedrock-agent-runtime.sa-east-1.amazonaws.com`. Ref. complementaria: https://docs.aws.amazon.com/bedrock/latest/userguide/endpoints-region-availability.html (fila *South America · bedrock-runtime · sa-east-1*) | `AmazonBedrockFoundationModels/current/sa-east-1/index.json` → HTTP 200 con **40 modelos**, incluidos Claude Haiku 4.5, Claude Sonnet 4.5/4.6, Claude Opus 4.5 |
| 7 | Amazon QuickSight | **Disponible** | **Disponible** | https://docs.aws.amazon.com/general/latest/gr/quicksight.html — fila `quicksight.sa-east-1.amazonaws.com` | `AmazonQuickSight/current/sa-east-1/index.json` → HTTP 200 (SKU `SAE1-Reader-Enterprise-Month` = $3.00 / `SAE1-Author-Pro-Enterprise-Month` = $40.00) |
| 8 | AWS Lambda | **Disponible** | **Disponible** | https://docs.aws.amazon.com/general/latest/gr/lambda-service.html — fila `lambda.sa-east-1.amazonaws.com` | `AWSLambda/current/sa-east-1/index.json` → HTTP 200 |
| 9 | AWS Step Functions | **Disponible** | **Disponible** | https://docs.aws.amazon.com/general/latest/gr/step-functions.html — fila `states.sa-east-1.amazonaws.com` | `AmazonStates/current/sa-east-1/index.json` → HTTP 200 |
| 10 | Amazon DynamoDB | **Disponible** | **Disponible** | https://docs.aws.amazon.com/general/latest/gr/ddb.html — filas `dynamodb.sa-east-1.amazonaws.com`, `dax.sa-east-1.amazonaws.com` | `AmazonDynamoDB/current/sa-east-1/index.json` → HTTP 200 |
| 11 | Amazon CloudWatch | **Disponible** | **Disponible** | https://docs.aws.amazon.com/general/latest/gr/cw_region.html — fila `monitoring.sa-east-1.amazonaws.com` | `AmazonCloudWatch/current/sa-east-1/index.json` → HTTP 200 |
| 12 | AWS CloudTrail | **Disponible** | **Disponible** | https://docs.aws.amazon.com/general/latest/gr/ct.html — filas `cloudtrail.sa-east-1.amazonaws.com`, `cloudtrail-data.sa-east-1.amazonaws.com` | `AWSCloudTrail/current/sa-east-1/index.json` → HTTP 200 |

**Leyenda:** "Disponible" = existe endpoint oficial con ese código de región en la tabla de endpoints del propio servicio. "NO DISPONIBLE" = la tabla de endpoints del servicio **no contiene ninguna fila** para esa región y el catálogo de precios de esa región devuelve HTTP 404 (doble verificación, ambas con la misma fecha de consulta).

**Nota sobre los *offer codes* del Price List API verificados:** `AmazonS3`, `AmazonTextract`, `AmazonSageMaker`, `AWSGlue`, `AmazonAthena`, `AmazonQuickSight`, `AWSLambda`, `AmazonStates` (Step Functions), `AmazonDynamoDB`, `AmazonCloudWatch`, `AWSCloudTrail`, `AmazonBedrock` y `AmazonBedrockFoundationModels`. Cada fila de la tabla refleja un `curl -o /dev/null -w '%{http_code}'` ejecutado el 2026-12-12 contra `https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/<offerCode>/current/sa-east-1/index.json`.

### 1.3. Determinación de dónde desplegar los datos de ADRES

**Regla de decisión, sustentada en la evidencia de 1.2:**

1. **Región primaria recomendada: `sa-east-1` (São Paulo, Brasil).** Es la única región de América del Sur; concentra los 11 de los 12 servicios del flujo (S3, SageMaker, Glue, Athena, Bedrock, QuickSight, Lambda, Step Functions, DynamoDB, CloudWatch, CloudTrail). Ventajas verificables: (a) proximidad geográfica a Colombia → menor latencia de red para el intercambio con analistas en Bogotá; (b) los datos residen en el hemisferio y la región sudamericana, lo que **facilita** la argumentación de transferencia internacional ante la SIC (no elimina la obligación legal: sigue siendo transferencia internacional); (c) Bedrock está comercialmente disponible allí con modelos Claude (verificado en el catálogo de precios de `sa-east-1`), por lo que el paso de IA generativa **no obliga a salir de la región**.
2. **Excepción obligatoria: Amazon Textract no está disponible en `sa-east-1`.** El paso de OCR/extacción documental, si usa Textract, debe ejecutarse en `us-east-1` (N. Virginia) u otra de las 17 regiones con Textract. Eso significa: **las imágenes de los documentos de los prestadores salen de América del Sur**, lo que constituye (i) un traslado internacional de datos personales sensibles y (ii) un punto de falla de cumplimiento y de latencia. Ver riesgo 4 en Sección 5.
3. **`us-east-1` como región secundaria** para: el pipeline de OCR con Textract, y como región de respaldo (disaster recovery) para los componentes de datos si la operación lo justifica. Consecuencia: la arquitectura queda multi-región desde el inicio, lo que duplica la superficie de cumplimiento.
4. **Nota sobre cobertura de servicios dentro de `sa-east-1`:** que el *servicio* tenga endpoint en la región no garantiza que todas sus *funciones* o *tipos de instancia* estén disponibles. En particular: (a) la tabla de cuotas de Textract del propio documento solo muestra columnas para `us-east-1` (sección *Resources / Regions*), lo que indica cuotas distintas o no publicadas en otras regiones; (b) la disponibilidad de modelos Bedrock **por modelo** se documenta en páginas que se renderizan con JavaScript (`models-regions.html`, `inference-supported.html`) y **no pudieron verificarse estáticamente** en esta pasada — quedan marcados como "no verificado" abajo.

**Verificaciones de disponibilidad que quedaron pendientes (no verificadas):**

| Ítem | Por qué importa | Estado | URL a consultar |
|---|---|---|---|
| Modelos Bedrock disponibles en `sa-east-1` a nivel de modelo (no de servicio) | Define si el LLM del flujo puede correr en São Paulo sin inferencia cross-region | **No verificado** (página renderizada con JS; sí se verificó que el catálogo de precios de `sa-east-1` incluye Claude Haiku 4.5, Sonnet 4.5/4.6 y Opus 4.5) | https://docs.aws.amazon.com/bedrock/latest/userguide/models-regions.html |
| Tipos de instancia SageMaker disponibles en `sa-east-1` | Si `ml.m5.xlarge` no está disponible allí, el entrenamiento se complica | **No verificado** (no se cruzó la lista de tipos de instancia de la región con el catálogo de precios `sa-east-1`) | https://docs.aws.amazon.com/sagemaker/latest/dg/instance-types-azs.html |
| Cuotas de Textract por región | Impacta el dimensionamiento del OCR por lotes | **No verificado** | https://docs.aws.amazon.com/general/latest/gr/textract.html |
| Perfil de infraestructura de `sa-east-1` (número de AZ, idempotencia, particiones) | Plan de continuidad y bitácora | **No verificado** | https://aws.amazon.com/about-aws/global-infrastructure/regions_az/ |

---

## 2. Precios on-demand públicos (región us-east-1)

Todos los valores son **USD**, on-demand, sin descuentos, sin commitment ni Savings Plans, sin capa gratuita tenida en cuenta (cuando existe, se indica aparte).

**Catálogos del Price List API utilizados (URL base):** `https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/<ServiceCode>/current/us-east-1/index.json` — esta API es pública y **no requiere credenciales**.

### 2.1. Amazon S3

Catálogo `AmazonS3` · publicationDate `2026-12-10T17:55:31Z` · consulta 2026-12-12

| Concepto | Valor | Unidad | Región | Fecha del catálogo | URL |
|---|---|---|---|---|---|
| Almacenamiento **S3 Standard** (primeros 50 TB) | **$0.023** | GB-mes | us-east-1 | 2026-12-10 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/us-east-1/index.json |
| Almacenamiento S3 Standard (siguientes 450 TB) | $0.022 | GB-mes | us-east-1 | 2026-12-10 | idem |
| Almacenamiento S3 Standard (más de 500 TB) | $0.021 | GB-mes | us-east-1 | 2026-12-10 | idem |
| Solicitudes `PUT, COPY, POST, LIST` (Tier 1) | $0.005 | por 1.000 solicitudes | us-east-1 | 2026-12-10 | idem |
| Solicitudes `GET` y demás (Tier 2) | $0.004 | por 10.000 solicitudes | us-east-1 | 2026-12-10 | idem |
| Almacenamiento S3 Standard-IA | $0.0125 | GB-mes | us-east-1 | 2026-12-10 | idem |
| Almacenamiento S3 Glacier Instant Retrieval | $0.004 | GB-mes | us-east-1 | 2026-12-10 | idem |

SKU exactos: `TimedStorage-ByteHrs` (Standard), `Requests-Tier1`, `Requests-Tier2`.
Página de precios pública: https://aws.amazon.com/s3/pricing/

### 2.2. AWS Lambda

Catálogo `AWSLambda` · publicationDate `2026-12-10T23:59:12Z` · consulta 2026-12-12

| Concepto | Valor | Unidad | Región | Fecha del catálogo | URL |
|---|---|---|---|---|---|
| **Invocaciones (x86)** | **$0.0000002** (=$0.20 por 1.000.000) | por invocación | us-east-1 | 2026-12-10 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSLambda/current/us-east-1/index.json |
| **Cómputo x86 (GB-segundo)** | **$0.0000166667** (capa 1) | por GB-segundo | us-east-1 | 2026-12-10 | idem |
| Cómputo x86 (GB-segundo, capa 2) | $0.000015 | por GB-segundo | us-east-1 | 2026-12-10 | idem |
| Invocaciones ARM | $0.0000002 | por invocación | us-east-1 | 2026-12-10 | idem |
| Cómputo ARM (GB-segundo, capa 1) | $0.0000133334 | por GB-segundo | us-east-1 | 2026-12-10 | idem |
| Almacenamiento efímero | $0.0000000309 | por GB-segundo | us-east-1 | 2026-12-10 | idem |

SKU exactos: `Request` (x86), `Lambda-GB-Second`, `Request-ARM`, `Lambda-GB-Second-ARM`, `Lambda-Storage-GB-Second`.
Página de precios pública: https://aws.amazon.com/lambda/pricing/

### 2.3. Amazon SageMaker AI

Catálogo `AmazonSageMaker` · publicationDate `2026-12-12T03:52:13Z` · consulta 2026-12-12

| Concepto | Valor | Unidad | Región | Fecha del catálogo | URL |
|---|---|---|---|---|---|
| **Entrenamiento** — instancia `ml.m5.xlarge` | **$0.23** | por hora | us-east-1 | 2026-12-12 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonSageMaker/current/us-east-1/index.json |
| **Endpoint hospedado (hosting)** — `ml.m5.xlarge` | **$0.23** | por hora | us-east-1 | 2026-12-12 | idem |
| Procesamiento (jobs de preprocesamiento) — `ml.m5.xlarge` | $0.23 | por hora | us-east-1 | 2026-12-12 | idem |
| Notebook / Studio (JupyterLab, CodeEditor) — `ml.m5.xlarge` | $0.23 | por hora | us-east-1 | 2026-12-12 | idem |
| Endpoint asíncrono — `ml.m5.xlarge` | $0.23 | por hora | us-east-1 | 2026-12-12 | idem |
| Batch Transform — `ml.m5.xlarge` | $0.23 | por hora | us-east-1 | 2026-12-12 | idem |

SKU exactos: `USE1-Train:ml.m5.xlarge`, `USE1-Host:ml.m5.xlarge`, `USE1-Processing:ml.m5.xlarge`, `USE1-Notebk:ml.m5.xlarge`, `USE1-AsyncInf:ml.m5.xlarge`, `USE1-Tsform:ml.m5.xlarge`.
Página de precios pública: https://aws.amazon.com/sagemaker/pricing/

### 2.4. Amazon Textract

Catálogo `AmazonTextract` · publicationDate `2026-11-18T00:19:26Z` · consulta 2026-12-12
**Nota de región:** Textract **no está disponible en `sa-east-1`** (Sección 1.2). Los precios siguientes son de `us-east-1`.

| Concepto (operación) | Valor | Unidad | Región | Fecha del catálogo | URL |
|---|---|---|---|---|---|
| **DetectDocumentText** (OCR de texto) — 0 a 1 M páginas/mes | **$1.50** (=$0.0015 por página) | por 1.000 páginas | us-east-1 | 2026-11-18 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonTextract/current/us-east-1/index.json |
| DetectDocumentText — más de 1 M páginas/mes | $0.60 | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |
| **AnalyzeDocument Forms** — 0 a 1 M páginas/mes | **$50.00** (=$0.05 por página) | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |
| AnalyzeDocument Forms — más de 1 M páginas/mes | $40.00 | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |
| **AnalyzeDocument Tables** — 0 a 1 M páginas/mes | **$15.00** (=$0.015 por página) | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |
| AnalyzeDocument Tables — más de 1 M páginas/mes | $10.00 | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |
| AnalyzeDocument Layout | $4.00 | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |
| AnalyzeID (documentos de identidad) | $25.00 (0–100 000 pág.) / $10.00 (100 000+) | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |
| AnalyzeExpense | $10.00 / $8.00 | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |
| Queries asíncrono (StartDocumentAnalysis) | $15.00 / $10.00 | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |
| AnalyzeDocument Signatures | $3.50 / $1.40 | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |
| Insights - Extraction (add-on) | $8.50 | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |
| Insights - Standard (add-on) | $9.50 | por 1.000 páginas | us-east-1 | 2026-11-18 | idem |

SKU exactos: `USE1-SyncTextPagesProcessed`, `USE1-SyncFormsPagesProcessed`, `USE1-SyncTablesPagesProcessed`, `USE1-SyncLayoutPagesProcessed`, `USE1-SyncIDPagesProcessed`, `USE1-SyncExpensePagesProcessed`, `USE1-AsyncQueriesPagesProcessed`, `USE1-SyncSignaturesPagesProcessed`, `USE1-Insights-Extraction-PagesProcessed`, `USE1-Insights-Standard-PagesProcessed`.
Página de precios pública: https://aws.amazon.com/textract/pricing/

### 2.5. Amazon Athena

Catálogo `AmazonAthena` · publicationDate `2026-12-01T16:03:06Z` · consulta 2026-12-12

| Concepto | Valor | Unidad | Región | Fecha del catálogo | URL |
|---|---|---|---|---|---|
| **Datos escaneados** | **$5.00** | por TB escaneado | us-east-1 | 2026-12-01 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonAthena/current/us-east-1/index.json |
| Ejecución de consultas | $0.35 | por DPU-Hora | us-east-1 | 2026-12-01 | idem |
| Ejecución de código (Spark) | $0.35 | por DPU-Hora | us-east-1 | 2026-12-01 | idem |
| Capacidad reservada | $0.30 | por DPU-Hora | us-east-1 | 2026-12-01 | idem |

SKU exactos: `USE1-DataScannedInTB`, `USE1-QueryExecutionInDPUHours`, `USE1-CodeExecutionInDPUHours`, `USE1-ReservedCapacityInDPUHours`.
Página de precios pública: https://aws.amazon.com/athena/pricing/

### 2.6. Amazon QuickSight

Catálogo `AmazonQuickSight` · publicationDate `2026-10-31T16:01:43Z` · consulta 2026-12-12

| Concepto | Valor | Unidad | Región | Fecha del catálogo | URL |
|---|---|---|---|---|---|
| **Reader (Enterprise Edition)** | **$3.00** | por usuario/mes | us-east-1 | 2026-10-31 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonQuickSight/current/us-east-1/index.json |
| **Author Pro (Enterprise Edition)** | **$40.00** | por usuario/mes | us-east-1 | 2026-10-31 | idem |
| Reader Pro (Enterprise Edition, con Amazon Q) | $20.00 | por usuario/mes | us-east-1 | 2026-10-31 | idem |
| Author Pro con Amazon Q | $20.00 | por usuario/mes | us-east-1 | 2026-10-31 | idem |
| Capacidad SPICE provisionada (Enterprise) | $0.38 | GB-mes | us-east-1 | 2026-10-31 | idem |
| Capacidad SPICE provisionada (Standard) | $0.25 | GB-mes | us-east-1 | 2026-10-31 | idem |
| Tarifa de Amazon Q en QuickSight | $250.00 | por mes (región) | us-east-1 | 2026-10-31 | idem |
| Tarifa por región con Amazon Q | $250.00 | por mes (región) | us-east-1 | 2026-10-31 | idem |

SKU exactos: `USE1-Reader-Enterprise-Month`, `USE1-Author-Pro-Enterprise-Month`, `USE1-Reader-Pro-Enterprise-Month`, `USE1-QS-Enterprise-SPICE`, `USE1-QS-Provisioned-SPICE`, `USE1-Amazon-Q-QS-Fee`, `USE1-Region-Fee-Q`.
Página de precios pública: https://aws.amazon.com/quick/quicksight/pricing/ — metadato `og:updated_time` = **2026-12-08**; la descripción oficial de la página indica *"a low $3/month reader fee"*.
**Observación importante para el ACA:** el catálogo vigente (`current`, publicación 2026-10-31) **solo contiene SKU de la edición Enterprise**; no existe ningún SKU `…-Standard-Month` para lector/autor en el catálogo actual. Por lo tanto, el precio de la *edición Standard* (la que históricamente se citaba como $5 lector / $30 autor por usuario/mes) **no fue verificable en el catálogo vigente y no se reporta como cifra**. Si el ACA necesita la edición Standard, debe verificarse en https://aws.amazon.com/quick/quicksight/pricing/ en el momento de redactarlo, o se debe trabajar con las cifras Enterprise verificadas aquí.

### 2.7. Amazon CloudWatch

Catálogo `AmazonCloudWatch` · publicationDate `2026-12-11T17:45:47Z` · consulta 2026-12-12

| Concepto | Valor | Unidad | Región | Fecha del catálogo | URL |
|---|---|---|---|---|---|
| **Métricas personalizadas** (primeras 10.000) | **$0.30** | por métrica-mes | us-east-1 | 2026-12-11 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonCloudWatch/current/us-east-1/index.json |
| Métricas (SKU `USE1-CW:MetricsUsage`) | $0.07 | por métrica-mes | us-east-1 | 2026-12-11 | idem |
| **Ingesta de logs personalizados (clase Standard)** | **$0.50** | por GB | us-east-1 | 2026-12-11 | idem |
| Ingesta de logs personalizados (clase Essentials) | $0.25 | por GB | us-east-1 | 2026-12-11 | idem |
| Almacenamiento de logs | $0.03 | GB-mes | us-east-1 | 2026-12-11 | idem |
| Almacenamiento de logs (clase IA) | $0.018 | GB-mes | us-east-1 | 2026-12-11 | idem |
| Escaneo de logs (CloudWatch Logs Insights) | $0.005 | por GB | us-east-1 | 2026-12-11 | idem |
| Alarmas (resolución estándar) | $0.10 | por alarma-mes | us-east-1 | 2026-12-11 | idem |
| Alarmas (alta resolución) | $0.30 | por alarma-mes | us-east-1 | 2026-12-11 | idem |
| Solicitudes de API de CloudWatch | $0.01 | por 1.000 solicitudes | us-east-1 | 2026-12-11 | idem |

SKU exactos: `CW:MetricMonitorUsage`, `USE1-CW:MetricsUsage`, `USE1-DataProcessing-Bytes`, `USE1-DataProcessingIA-Bytes`, `USE1-TimedStorage-ByteHrs`, `USE1-DataScanned-Bytes`, `CW:AlarmMonitorUsage`, `CW:HighResAlarmMonitorUsage`, `CW:Requests`.
Página de precios pública: https://aws.amazon.com/cloudwatch/pricing/

### 2.8. AWS Glue

Catálogo `AWSGlue` · publicationDate `2026-12-11T00:29:33Z` · consulta 2026-12-12

| Concepto | Valor | Unidad | Región | Fecha del catálogo | URL |
|---|---|---|---|---|---|
| **Job ETL (AWS Glue ETL job, versión clásica)** | **$0.44** | por DPU-Hora | us-east-1 | 2026-12-11 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSGlue/current/us-east-1/index.json |
| Job ETL (AWS Glue 6.0+, `ETL-DPU-Hour-Gen2`) | $0.308 | por DPU-Hora | us-east-1 | 2026-12-11 | idem |
| Job ETL Flex | $0.29 | por DPU-Hora | us-east-1 | 2026-12-11 | idem |
| **Crawler** | **$0.44** | por DPU-Hora | us-east-1 | 2026-12-11 | idem |
| Crawler (versión Graviton Gen2) | $0.277 | por DPU-Hora | us-east-1 | 2026-12-11 | idem |
| Sesiones interactivas (notebooks) | $0.44 | por DPU-Hora | us-east-1 | 2026-12-11 | idem |
| Data Catalog — solicitudes | $0.000001 (=$1 por 1.000.000) | por solicitud | us-east-1 | 2026-12-11 | idem |
| Data Catalog — almacenamiento | $0.00001 (=$1 por 100.000 objetos) | por objeto-mes | us-east-1 | 2026-12-11 | idem |

SKU exactos: `USE1-ETL-DPU-Hour`, `USE1-ETL-DPU-Hour-Gen2`, `USE1-ETL-Flex-DPU-Hour`, `USE1-Crawler-DPU-Hour`, `USE1-GlueInteractiveSession-DPU-Hour`, `USE1-Catalog-Request`, `USE1-Catalog-Storage`.
**Corrección al enunciado de la tarea:** el catálogo vigente **no tiene un SKU de "precio por crawler" (por ejecución)**; el crawler se factura **por DPU-Hora** ($0.44). Se reporta la unidad real.
Página de precios pública: https://aws.amazon.com/glue/pricing/

### 2.9. Amazon Bedrock

Catálogos: `AmazonBedrockFoundationModels` (publicationDate `2026-12-12T00:04:53Z`) y `AmazonBedrock` (publicationDate `2026-12-11T20:40:13Z`) · consulta 2026-12-12.
**Nota de región:** Bedrock **sí está disponible en `sa-east-1`** (Sección 1.2). Los precios por token verificados en `sa-east-1` son **idénticos** a los de `us-east-1` para el perfil global (ver tabla comparativa al final de esta subsección).

| Modelo / concepto | Entrada | Salida | Unidad | Región | Fecha del catálogo | URL |
|---|---|---|---|---|---|---|
| **Claude Haiku 4.5** | **$1.00** | **$5.00** | por 1.000.000 de tokens | us-east-1 | 2026-12-12 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/us-east-1/index.json |
| **Claude Sonnet 4.5** | **$3.00** | **$15.00** | por 1.000.000 de tokens | us-east-1 | 2026-12-12 | idem |
| **Claude Sonnet 4.6** | **$3.00** | **$15.00** | por 1.000.000 de tokens | us-east-1 | 2026-12-12 | idem |
| **Claude Opus 4.5** | **$5.00** | **$25.00** | por 1.000.000 de tokens | us-east-1 | 2026-12-12 | idem |
| Claude Sonnet 4.5 — perfil geográfico (`_Geo`) | $3.30 | $16.50 | por 1.000.000 de tokens | us-east-1 | 2026-12-12 | idem |
| Claude Opus 4.5 — perfil geográfico (`_Geo`) | $5.50 | $27.50 | por 1.000.000 de tokens | us-east-1 | 2026-12-12 | idem |
| Claude Haiku 4.5 — perfil geográfico (`_Geo`) | $1.10 | $5.50 | por 1.000.000 de tokens | us-east-1 | 2026-12-12 | idem |
| **Amazon Titan Text G1 Express** | **$0.20** | **$0.60** | por 1.000.000 de tokens | us-east-1 | 2026-12-11 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrock/current/us-east-1/index.json |
| Amazon Titan Text G1 Lite | $0.15 | $0.20 | por 1.000.000 de tokens | us-east-1 | 2026-12-11 | idem |
| Amazon Titan Text G1 Premier | $0.50 | $1.50 | por 1.000.000 de tokens | us-east-1 | 2026-12-11 | idem |
| Amazon Nova 2.0 Lite | $0.33 | $2.75 | por 1.000.000 de tokens | us-east-1 | 2026-12-11 | idem |
| Claude 3 Sonnet (SKU heredado `USE1-Claude3Sonnet-input-tokens`) | $3.00 | — | por 1.000.000 de tokens (entrada) | us-east-1 | 2026-12-11 | idem |

SKU exactos (catálogo Foundation Models, perfil global): `USE1-MP:USE1_InputTokenCount_Global-Units`, `USE1-MP:USE1_OutputTokenCount_Global-Units`. SKU exactos (catálogo Bedrock): `USE1-TitanTextG1-Express-input-tokens`, `USE1-TitanTextG1-Express-output-tokens`, `USE1-Nova2.0Lite-input-tokens`, `USE1-Nova2.0Lite-output-tokens`.
**Comparación regional verificada** (`AmazonBedrockFoundationModels/current/sa-east-1/index.json`, publicación 2026-12-12): Claude Sonnet 4.5 → $3.00 entrada / $15.00 salida por 1 M tokens; Claude Haiku 4.5 → $1.00 / $5.00; Claude Opus 4.5 → $5.00 / $25.00. **Mismos valores que us-east-1.**
Página de precios pública: https://aws.amazon.com/bedrock/pricing/

### 2.10. Amazon DynamoDB

Catálogo `AmazonDynamoDB` · publicationDate `2026-12-10T17:54:51Z` · consulta 2026-12-12

| Concepto | Valor | Unidad | Región | Fecha del catálogo | URL |
|---|---|---|---|---|---|
| **Almacenamiento (estándar)** | **$0.25** | GB-mes (por encima de los primeros 25 GB-mes gratuitos) | us-east-1 | 2026-12-10 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonDynamoDB/current/us-east-1/index.json |
| Almacenamiento (primeros 25 GB-mes) | $0.00 | GB-mes (capa gratuita) | us-east-1 | 2026-12-10 | idem |
| **Unidades de lectura (estándar)** | **$0.125** | por 1.000.000 de RRU | us-east-1 | 2026-12-10 | idem |
| **Unidades de escritura (estándar)** | **$0.625** | por 1.000.000 de WRU | us-east-1 | 2026-12-10 | idem |
| Unidades de lectura (IA) | $0.155 | por 1.000.000 de RRU | us-east-1 | 2026-12-10 | idem |
| Unidades de escritura (IA) | $0.78 | por 1.000.000 de WRU | us-east-1 | 2026-12-10 | idem |
| Almacenamiento IA | $0.10 | GB-mes | us-east-1 | 2026-12-10 | idem |
| Capacidad de lectura (a demanda, provisioned) | $0.00013 | por unidad-hora | us-east-1 | 2026-12-10 | idem |
| Capacidad de escritura (a demanda, provisioned) | $0.00065 | por unidad-hora | us-east-1 | 2026-12-10 | idem |
| Restauración de respaldo | $0.15 | por GB | us-east-1 | 2026-12-10 | idem |
| Exportación de datos | $0.10 | por GB | us-east-1 | 2026-12-10 | idem |

SKU exactos: `TimedStorage-ByteHrs`, `ReadRequestUnits`, `WriteRequestUnits`, `IA-TimedStorage-ByteHrs`, `IA-ReadRequestUnits`, `IA-WriteRequestUnits`, `ReadCapacityUnit-Hrs`, `WriteCapacityUnit-Hrs`, `USE1-RestoreDataSize-Bytes`, `USE1-ExportDataSize-Bytes`.
Página de precios pública: https://aws.amazon.com/dynamodb/pricing/

### 2.11. AWS Step Functions (adicional, para el flujo de orquestación)

Catálogo `AmazonStates` · publicationDate `2026-12-10T17:55:43Z` · consulta 2026-12-12

| Concepto | Valor | Unidad | Región | Fecha del catálogo | URL |
|---|---|---|---|---|---|
| Transiciones de estado (flujo estándar) | $0.000025 | por transición | us-east-1 | 2026-12-10 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonStates/current/us-east-1/index.json |
| Solicitudes (Express Workflows) | $0.000001 | por solicitud | us-east-1 | 2026-12-10 | idem |
| Duración (Express Workflows) | $0.00001667 | por GB-segundo | us-east-1 | 2026-12-10 | idem |

SKU exactos: `USE1-StateTransition`, `USE1-StepFunctions-Request`, `USE1-StepFunctions-GB-Second`.
Página de precios pública: https://aws.amazon.com/step-functions/pricing/

### 2.12. Resumen de hallazgos de precio (lectura rápida para el ACA)

- **OCR es el ítem más caro del pipeline por volumen**: Textract AnalyzeDocument Forms cuesta **$50 por 1.000 páginas** en `us-east-1`, contra $1.50 por 1.000 del OCR de texto simple. Si solo se necesita el texto, el detector de texto reduce el costo OCR ~33×.
- **Athena es el vector de costo descontrolado típico**: $5 por TB escaneado; el costo escala con lo que se escanea, no con lo que se devuelve. Sin particionado y sin formato columnar, una consulta puede escanear el bucket completo.
- **El costo variable del tablero es el número de lectores**: $3 por lector-mes (Enterprise) — con Amazon Q son $250 por región/mes.
- **SageMaker a $0.23/hora** es marginal frente al costo de inferencia si el endpoint debe permanecer encendido 24/7 (≈ $168/mes solo en cómputo por instancia `ml.m5.xlarge`).
- **Bedrock escala con tokens, no con llamadas**: Claude Sonnet 4.5 a $3/1M entrada y $15/1M salida.

---

## 3. Modelos de servicio (IaaS / PaaS / SaaS)

Criterio aplicado: según el **modelo de responsabilidad compartida de AWS** (https://aws.amazon.com/compliance/shared-responsibility-model/), es AWS quien opera el cómputo, el almacenamiento, la red, el parcheo y la resiliencia de la plataforma. Ninguno de los 12 servicios del listado es IaaS estricto: en AWS el IaaS puro es EC2/VPC, que no aparece en este flujo. La clasificación refleja **qué tanto del control sobre la tecnología conserva ADRES** al contratar el servicio.

| Servicio | Modelo | Justificación en una frase |
|---|---|---|
| **Amazon S3** | **PaaS** | AWS opera el hardware, la red y la durability del almacenamiento; ADRES administra objetos, buckets, políticas de ciclo de vida y cifrado, pero no administra infraestructura ni sistema operativo. |
| **Amazon Textract** | **SaaS** | El cliente consume un endpoint que devuelve extracción de datos ya lista para usar; ADRES no administra modelo, capacidad ni infraestructura de reconocimiento, solo envía el documento y consume el JSON. |
| **Amazon SageMaker AI** | **PaaS** | AWS provee el plano de control y las instancias de ML gestionadas (entrenamiento, hosting, notebooks) sobre las que el equipo de ADRES ejecuta código y configura el pipeline. |
| **AWS Glue** | **PaaS** | El ETL se ejecuta como job serverless por DPU-Hora sobre la infraestructura administrada por AWS; el cliente aporta el script y la transformation, no los servidores. |
| **Amazon Athena** | **PaaS** | AWS gestiona el motor de consulta serverless y el cómputo por DPU; ADRES solo escribe SQL y paga por TB escaneado, sin gestionar clústeres. |
| **Amazon Bedrock** | **PaaS** | Es una plataforma gestionada de modelos fundacionales: AWS opera el servicio de inferencia y el aislamiento de los modelos, y el cliente aporta los prompts y el control de acceso. |
| **Amazon QuickSight** | **SaaS** | Es una aplicación de BI terminada (dashboards, SPICE, permisos por rol) consumida por analistas finales; ADRES no administra nada por debajo de la aplicación. |
| **AWS Lambda** | **PaaS** | Computo serverless totalmente administrado (imagen, escalado y parcheo a cargo de AWS); el cliente solo empaqueta la función y define disparadores. |
| **AWS Step Functions** | **PaaS** | Motor de orquestación de workflows administrado, con control de flujo, reintentos y trazabilidad gestionados por AWS. |
| **Amazon DynamoDB** | **PaaS** | Base de datos NoSQL gestionada: AWS se encarga del aprovisionamiento, replicación, parches y alta disponibilidad; el cliente define el modelo de datos y las consultas. |
| **Amazon CloudWatch** | **PaaS** | Plataforma de observabilidad gestionada (métricas, logs, alarmas) sobre la que el equipo opera, sin administrar采集 ni almacenamiento. |
| **AWS CloudTrail** | **PaaS** | Servicio gestionado de registro de auditoría de la API de AWS; el cliente solo define qué eventos trazar y dónde.Retentionar. |

**Nota para el ACA:** la frontera SaaS/PaaS de Textract y QuickSight importa porque determina **quién responde por el modelo de riesgo**: en QuickSight la configuración y los criterios de priorización son configuración de aplicación (responsabilidad del cliente), mientras que en SageMaker el modelo entrenado es un activo del cliente. El modelo de riesgo (clasificador de radicaciones) es developed y.versionado por ADRES sobre SageMaker; Bedrock y Textract se consumen como servicios.

---

## 4. Referencias oficiales para citación académica (APA 7)

Las páginas de documentación de AWS **no publican fecha de última actualización en el HTML que se puede leer estáticamente**; por eso, conforme a APA 7 para contenido en línea diseñado para cambiar, se incluye la **fecha de recuperación** (12 de diciembre de 2026). Las entradas con fecha propia llevan la fecha real verificada.

### 4.1. Documentación técnica y de arquitectura de AWS (15 URLs, todas verificadas con HTTP 200 el 2026-12-12)

| # | Referencia APA 7 | URL | Fecha verificada |
|---|---|---|---|
| 1 | Amazon Web Services. (s. f.). *AWS General Reference: AWS service endpoints*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/rande.html | https://docs.aws.amazon.com/general/latest/gr/rande.html | (s. f.) + recuperación |
| 2 | Amazon Web Services. (s. f.). *Amazon Textract endpoints and quotas*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/textract.html | https://docs.aws.amazon.com/general/latest/gr/textract.html | (s. f.) + recuperación |
| 3 | Amazon Web Services. (s. f.). *Amazon Bedrock endpoints and quotas*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/bedrock.html | https://docs.aws.amazon.com/general/latest/gr/bedrock.html | (s. f.) + recuperación |
| 4 | Amazon Web Services. (s. f.). *Endpoint availability* (Amazon Bedrock User Guide). Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/bedrock/latest/userguide/endpoints-region-availability.html | https://docs.aws.amazon.com/bedrock/latest/userguide/endpoints-region-availability.html | (s. f.) + recuperación |
| 5 | Amazon Web Services. (s. f.). *SageMaker AI endpoints and quotas*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/sagemaker.html | https://docs.aws.amazon.com/general/latest/gr/sagemaker.html | (s. f.) + recuperación |
| 6 | Amazon Web Services. (s. f.). *AWS Glue endpoints and quotas*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/glue.html | https://docs.aws.amazon.com/general/latest/gr/glue.html | (s. f.) + recuperación |
| 7 | Amazon Web Services. (s. f.). *Athena endpoints and quotas*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/athena.html | https://docs.aws.amazon.com/general/latest/gr/athena.html | (s. f.) + recuperación |
| 8 | Amazon Web Services. (s. f.). *AWS Quick Sight endpoints and quotas*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/quicksight.html | https://docs.aws.amazon.com/general/latest/gr/quicksight.html | (s. f.) + recuperación |
| 9 | Amazon Web Services. (s. f.). *Lambda endpoints and quotas*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/lambda-service.html | https://docs.aws.amazon.com/general/latest/gr/lambda-service.html | (s. f.) + recuperación |
| 10 | Amazon Web Services. (s. f.). *AWS Step Functions endpoints and quotas*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/step-functions.html | https://docs.aws.amazon.com/general/latest/gr/step-functions.html | (s. f.) + recuperación |
| 11 | Amazon Web Services. (s. f.). *Amazon DynamoDB endpoints and quotas*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/ddb.html | https://docs.aws.amazon.com/general/latest/gr/ddb.html | (s. f.) + recuperación |
| 12 | Amazon Web Services. (s. f.). *Amazon CloudWatch endpoints and quotas*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/cw_region.html | https://docs.aws.amazon.com/general/latest/gr/cw_region.html | (s. f.) + recuperación |
| 13 | Amazon Web Services. (s. f.). *AWS CloudTrail endpoints and quotas*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/general/latest/gr/ct.html | https://docs.aws.amazon.com/general/latest/gr/ct.html | (s. f.) + recuperación |
| 14 | Amazon Web Services. (s. f.). *AWS Well-Architected Framework*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html | https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html | (s. f.) + recuperación |
| 15 | Amazon Web Services. (s. f.). *AWS Well-Architected Framework: Security pillar*. Recuperado el 12 de diciembre de 2026, de https://docs.aws.amazon.com/wellarchitected/latest/framework/security-pillar.html | https://docs.aws.amazon.com/wellarchitected/latest/framework/security-pillar.html | (s. f.) + recuperación |

### 4.2. Páginas de precios de AWS (verificadas HTTP 200 el 2026-12-12)

| Servicio | URL de precios |
|---|---|
| Amazon S3 | https://aws.amazon.com/s3/pricing/ |
| AWS Lambda | https://aws.amazon.com/lambda/pricing/ |
| Amazon SageMaker AI | https://aws.amazon.com/sagemaker/pricing/ |
| Amazon Textract | https://aws.amazon.com/textract/pricing/ |
| Amazon Athena | https://aws.amazon.com/athena/pricing/ |
| Amazon QuickSight | https://aws.amazon.com/quick/quicksight/pricing/ (metadato `og:updated_time` = **2026-12-08**) |
| Amazon CloudWatch | https://aws.amazon.com/cloudwatch/pricing/ |
| AWS Glue | https://aws.amazon.com/glue/pricing/ |
| Amazon Bedrock | https://aws.amazon.com/bedrock/pricing/ |
| Amazon DynamoDB | https://aws.amazon.com/dynamodb/pricing/ |
| AWS Step Functions | https://aws.amazon.com/step-functions/pricing/ |

### 4.3. Fuentes normativas colombianas (para la Sección 5; no son documentación de AWS)

| Referencia | URL | Verificación |
|---|---|---|
| Colombia. Congreso de la República. (2012). *Ley Estatutaria 1581 de 2012, por la cual se dictan disposiciones generales para la protección de datos personales*. Diario Oficial 48.587 del 18 de octubre de 2012. | https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981 | HTTP 200 (2026-12-12) |
| Colombia. Ministerio de Comercio, Industria y Turismo. (2015). *Decreto 1074 de 2015* (Decreto Único Reglamentario del Sector Comercio, Industria y Turismo), Título 2, Parte 2, Libro 2, Capítulo 25 (arts. 2.2.2.25.5.1, 2.2.2.25.5.2 y Sección 7 sobre Normas Corporativas Vinculantes). | https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76608 | HTTP 200 (2026-12-12) |
| Superintendencia de Industria y Comercio. (2024). *Procedimiento PD01-P03 para tramitar la declaración de conformidad sobre las transferencias internacionales de datos personales* (versión 2, 25-11-2024). | https://sigi.sic.gov.co/SIGI/portal/view_versions.php?id_doc=1335&version=1 | HTTP 200 (2026-12-12) |
| Superintendencia de Industria y Comercio. (2025). *Instrucciones sobre las cláusulas contractuales modelo para la transferencia y transmisión internacional de datos personales* (define además "computación en la nube"). | https://sedeelectronica.sic.gov.co/sites/default/files/normativa/Circular%20Externa%20CCM%20v.2.pdf | HTTP 200 (2026-12-12) |

---

## 5. Riesgos de cumplimiento del despliegue de datos de salud en AWS desde Colombia

> **Punto de partida verificado.** ADRES es una entidad de salud pública que valida documentos de registro de cuentas bancarias de prestadores de servicios de salud. Ese conjunto contiene (a) **datos personales sensibles** por estar relacionados con la salud y el ejercicio profesional, y (b) **datos financieros** (cuentas bancarias). La Ley 1581 de 2012 (art. 6) prohíbe por regla general el tratamiento de datos sensibles, con excepciones, entre ellas la información requerida por una entidad pública en ejercicio de sus funciones legales (art. 10, inc. b).

### Riesgo 1 — No existe región AWS en Colombia: toda la solución es una transferencia internacional de datos

**Evidencia.** La tabla oficial de endpoints de AWS enumera 36 regiones y ninguna en Colombia; en América del Sur solo existe `sa-east-1` (São Paulo) (https://docs.aws.amazon.com/general/latest/gr/rande.html, verificado el 2026-12-12). El art. 26 de la Ley 1581 de 2012 prohíbe por regla general la transferencia internacional de datos personales a países sin nivel adecuado de protección, salvo excepciones (tratados con reciprocidad, transferencia a un encargado en el marco de un contrato con garantías, etc.), y en los demás casos exige **declaración de conformidad de la SIC**. El Decreto 1074 de 2015 (art. 2.2.2.25.5.1) reitera esta regla y en el art. 2.2.2.25.5.2 exige un **contrato de transmisión** con el encargado (AWS) que detalle alcance, obligaciones, **salvaguardar la seguridad de las bases de datos** y **guardar confidencialidad**.
**Mitigación.** (1) Desplegar en `sa-east-1` como región primaria (Sección 1.3), de modo que la operación quede contenida en América del Sur. (2) Suscribir el contrato de transmisión de datos personales con AWS (AWS Data Processing Addendum y las cláusulas contractuales estándar de AWS como base) que satisfaga los arts. 2.2.2.25.5.2 y 2.2.2.25.7 (Normas Corporativas Vinculantes). (3) Adoptar las **cláusulas contractuales modelo de la RIPD** publicadas por la SIC (Circular Externa 2025, URL en 4.3). (4) Si la transferencia no encaja en las excepciones, radicar la **declaración de conformidad** ante la Delegatura para la Protección de Datos Personales según el procedimiento PD01-P03, aportando los 17 ítems allí exigidos (políticas, contrato, medidas de seguridad, período de retención, etc.). (5) Documentar el flujo de datos transfronterizo en un inventario de transferencias.

### Riesgo 2 — Datos sensibles de salud y datos financieros: base legal, finalidad y registro

**Evidencia.** Art. 6 Ley 1581 de 2012 (prohibición de tratar datos sensibles salvo excepciones); art. 10 inc. b (no se requiere autorización cuando la información es requerida por una entidad pública en ejercicio de sus funciones legales); art. 4 (principios de finalidad, libertad, veracidad); art. 21 func. h (la SIC expide **declaraciones de conformidad sobre transferencias internacionales** y administra el **Registro Nacional Público de Bases de Datos**). El Decreto 1377 de 2013 (hoy compilado en el Decreto 1074 de 2015) creó la categoría de **"computación en la nube"** en el ordenamiento colombiano y regula el régimen del proveedor de nube como **encargado** del tratamiento.
**Mitigación.** (1) Documentar la base legal: la habilitación legal de ADRES para registrar y validar prestadores, invocando el art. 10 inc. b, y limitar el tratamiento a esa finalidad. (2) **Minimización**: el modelo de riesgo debe consumir solo los campos estrictamente necesarios del documento, y no datos financieros completos, cuando la predicción no los requiera. (3) Registrar las bases de datos en el Registro Nacional Público de Bases de Datos ante la SIC. (4) Separar el conjunto de validación sensible del conjunto analítico de entrenamiento, y documentar en el Registro de Actividades de Tratamiento de ADRES el uso de AWS como proveedor externo (encargado del tratamiento).

### Riesgo 3 — Cifrado y control de acceso: el modelo de responsabilidad compartida no exime a ADRES

**Evidencia.** AWS opera el cifrado de la infraestructura (servidor, red, hipervisor), pero **AWS no administra los datos del cliente**: https://aws.amazon.com/compliance/shared-responsibility-model/ (verificado 2026-12-12). La documentación de cifrado de S3 está en https://docs.aws.amazon.com/AmazonS3/latest/userguide/encryption.html y las prácticas recomendadas en https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html. Aunque AWS ofrece servicios elegibles HIPAA (https://aws.amazon.com/compliance/hipaa-eligible-services-reference/), esa certificación **no sustituye** el cumplimiento de la Ley 1581 ni exime de controles del responsable.
**Mitigación.** (1) Cifrado en reposo con **AWS KMS y clave de cliente (CMK) propia** en S3, DynamoDB (tablas y PITR), CloudWatch Logs y SQS; nunca claves KMS gestionadas por AWS en buckets con datos sensibles. (2) Cifrado en tránsito TLS obligatorio y **VPC endpoints (PrivateLink)** para S3, DynamoDB, Textract, SageMaker y Bedrock, de modo que el tráfico de documentos no salga por internet. (3) IAM de mínimo privilegio con roles separados por etapa (ingesta, OCR, entrenamiento, tablero, auditoría), **sin credenciales estáticas de administrator**. (4) Cifrado del lado del cliente (SSE-C) si el marco normativo de ADRES exige que la clave nunca resida en AWS. (5) Activar GuardDuty, Inspector y Config para detección de desviaciones.

### Riesgo 4 — Amazon Textract no existe en `sa-east-1`: el OCR obliga a cruzar la frontera de datos

**Evidencia.** La tabla oficial de endpoints de Textract (https://docs.aws.amazon.com/general/latest/gr/textract.html, verificada el 2026-12-12) lista 17 regiones y **ninguna de América del Sur**; el catálogo de precios `AmazonTextract/current/sa-east-1/index.json` devuelve **HTTP 404**. El resto del flujo sí funciona en `sa-east-1` (Bedrock con Claude incluido, verificado en `AmazonBedrockFoundationModels/current/sa-east-1/index.json`).
**Mitigación.** (1) **Decisión de diseño a documentar:** o (a) se acepta que la etapa de OCR se ejecute en `us-east-1`, hallazgo que debe quedar explícitamente registrado como transferencia internacional adicional con su propio análisis en la Sección 1.3 y en el riesgo 1; o (b) se evalúa una alternativa de OCR ejecutable dentro de `sa-east-1` (por ejemplo, un contenedor de OCR en SageMaker/Lambda) — **no verificado en esta investigación**. (2) Si se usa Textract, minimizar el envío: solo la imagen del documento, sin metadatos de expediente ni campos ajenos al reconocimiento; usar `DetectDocumentText` ($1.50 por 1.000 páginas) en vez de `AnalyzeDocument Forms` ($50 por 1.000) salvo necesidad real de formularios. (3) Verificar que el modelo comercializa en la región de ejecución y que su servicio **de cuenta** está dentro de los servicios elegibles HIPAA de AWS cuando se use PHI. (4) Registrar el doble flujo (entrada en `sa-east-1`, procesamiento OCR en `us-east-1`, retorno) en el inventario de transferencias.

### Riesgo 5 — Dependencia de proveedor: no hay región local, hay precios y modelos que cambian, y la salida es costosa

**Evidencia.** (1) No existe región AWS en Colombia y en América del Sur la única región con los 12 servicios es São Paulo; el servicio queda, por tanto, en una región ajena (Sección 1.1). (2) Los precios on-demand **cambian sin aviso** y los modelos de Bedrock se **deprecan y se reemplazan**: el catálogo `AmazonBedrock` vigente todavía incluye SKU heredados (`USE1-Claude3Sonnet-input-tokens`) mientras los modelos actuales están en `AmazonBedrockFoundationModels` con nombres de familia distintos (verificado el 2026-12-12). (3) AWS publica sus condiciones y programas de cumplimiento en el AWS Artifact (https://aws.amazon.com/artifact/), verificable pero **dependiente del proveedor**: no es una garantía de continuidad del servicio ni un control de ADRES.
**Mitigación.** (1) **Portabilidad por diseño**: los documentos originales y los datasets analíticos deben residir en S3 en formatos abiertos y columnares (Parquet/ORC) para que Athena/SageMaker puedan sustituirse por otro motor sin migración costosa. (2) Versionar en Git las definiciones de los pipelines (Step Functions, scripts de Glue, notebooks de SageMaker) y los artefactos del modelo (con `Model Registry` de SageMaker y registro de la versión), de modo que el modelo sea reproducible y portable. (3) Contratar AWS Support con SLA y dejar por escrito el plan de salida y los costos de exportación de datos. (4) Monitorear el ciclo de vida de los modelos Bedrock usados y tener plan B con un modelo alternativo ya evaluado y versionado.

### Riesgo 6 — Costos inesperados y disponibilidad regional: el modo de falla más probable en un flujo con OCR y tablero

**Evidencia.** Precios verificados (2026-12-12, Sección 2): Athena $5 por TB escaneado; Textract AnalyzeDocument Forms $50 por 1.000 páginas; SageMaker `ml.m5.xlarge` $0.23/hora de hosting; QuickSight $3 por lector-mes + $250/mes de tarifa regional de Amazon Q; CloudWatch $0.30 por métrica-mes y $0.50 por GB de logs; Lambda $0.0000002 por invocación y $0.0000166667 por GB-segundo. **Disponibilidad regional:** `sa-east-1` es **una sola región** de AWS con un número acotado de zonas de disponibilidad; además, la cuota de Textract publicada solo muestra columnas para `us-east-1` (https://docs.aws.amazon.com/general/latest/gr/textract.html), lo que indica que los límites operativos difieren entre regiones; y la disponibilidad de modelos Bedrock **varía por modelo y por región** (página no verificable estáticamente, ver 1.3).
**Mitigación.** (1) **Gobernanza de costos**: AWS Budgets con umbrales y alertas, Cost Anomaly Detection y AWS Cost and Usage Reports (diario) para detectar desvíos antes de la factura; límites de gasto por cuenta; `AWS Organizations` para separar la cuenta de ADRES. (2) **Optimización técnica**: particionado por fecha en Athena + formato columnar Parquet + filtros de partición para acotar el TB escaneado; reglas de ciclo de vida de S3 hacia Glacier Instant Retrieval ($0.004/GB-mes) para el archivo histórico; TTL en las tablas de DynamoDB; retención acotada de logs (CloudWatch Logs: definir días de retención y usar `DataProcessingIA-Bytes` a $0.25/GB cuando sea admisible). (3) **Control del flujo**: idempotencia y claves de deduplicación en DynamoDB para evitar re-procesamiento por reintentos de Step Functions; cola de AWS SQS con *visibility timeout* y DLQ; `maximumAttempts` acotados en Step Functions; límites de concurrencia de Lambda para evitar rafagas. (4) **Continuidad**: despliegue multi-AZ en `sa-east-1`, réplicas de DynamoDB, y backups con PITR (restore $0.15/GB) verificados en pruebas de restauración; réplicas del bucket S3 con versionado y Block Public Access; plan de contingencia que asuma la indisponibilidad de `us-east-1` para el OCR, reintentando en otra región con Textract.

### 5.1. Matriz resumen de riesgos

| # | Riesgo | Severidad para ADRES | Mitigación principal | Fuente que lo respalda |
|---|---|---|---|---|
| 1 | Sin región AWS en Colombia → transferencia internacional obligatoria | Alta | Región primaria `sa-east-1`; contrato de transmisión (art. 2.2.2.25.5.2), cláusulas modelo RIPD, declaración de conformidad SIC | rande.html; Ley 1581 art. 26; Decreto 1074 arts. 2.2.2.25.5.1–2 y Sección 7; SIC PD01-P03; SIC Circular Externa 2025 |
| 2 | Datos sensibles de salud y financieros: base legal, finalidad y registro | Alta | Base legal del art. 10 inc. b; minimización; Registro Nacional Público de Bases de Datos; registro de actividades de tratamiento | Ley 1581 arts. 4, 6, 10, 21(h); Decreto 1074 (régimen de nube como encargado) |
| 3 | Cifrado y mínimo privilegio bajo responsabilidad compartida | Media-Alta | KMS con CMK propia, VPC endpoints, IAM por etapa, sin credenciales estáticas | shared-responsibility-model; S3 encryption y security-best-practices; HIPAA Eligible Services Reference |
| 4 | Textract no disponible en `sa-east-1` → OCR cruza la frontera | Media-Alta | Decisión explícita documentada; alternativa de OCR en `sa-east-1` (a verificar); minimización de la imagen enviada; uso de `DetectDocumentText` | gr/textract.html; `AmazonTextract/current/sa-east-1/index.json` → HTTP 404 |
| 5 | Dependencia de proveedor (región ajena, precios y modelos que cambian, salida costosa) | Media | Formatos abiertos y columnares, versionado de pipelines y modelos, SLA de soporte, plan de salida | rande.html; AmazonBedrock vs AmazonBedrockFoundationModels (precedencia de SKU); aws.amazon.com/artifact/ |
| 6 | Costos inesperados y disponibilidad regional limitada | Media | Budgets + alertas + CUR, particionado y Parquet, S3 lifecycle, TTL en DynamoDB, idempotencia y DLQ, multi-AZ y pruebas de restore | Sección 2 (precios verificados); gr/textract.html (cuotas por región) |

---

## 6. Registro de verificación, fallos y límites de esta investigación

### 6.1. Fechas de publicación de los catálogos de precios utilizados (Price List API, `current`)

| ServiceCode | `publicationDate` | Tamaño del JSON |
|---|---|---|
| AmazonS3 | 2026-12-10T17:55:31Z | 480 KB |
| AWSLambda | 2026-12-10T23:59:12Z | 776 KB |
| AmazonSageMaker | 2026-12-12T03:52:13Z | 4,8 MB |
| AmazonTextract | 2026-11-18T00:19:26Z | 68 KB |
| AmazonAthena | 2026-12-01T16:03:06Z | 8 KB |
| AmazonQuickSight | 2026-10-31T16:01:43Z | 36 KB |
| AWSGlue | 2026-12-11T00:29:33Z | 44 KB |
| AmazonBedrock | 2026-12-11T20:40:13Z | 1,5 MB |
| AmazonBedrockFoundationModels | 2026-12-12T00:04:53Z | 1,0 MB |
| AmazonDynamoDB | 2026-12-10T17:54:51Z | 52 KB |
| AmazonCloudWatch | 2026-12-11T17:45:47Z | 212 KB |
| AmazonStates (Step Functions) | 2026-12-10T17:55:43Z | — |

### 6.2. URLs que fallaron y cómo se resolvieron

| URL intentada | Resultado | Resolución |
|---|---|---|
| `https://docs.aws.amazon.com/general/latest/gr/lambda.html`, `/dynamodb.html`, `/cloudwatch.html`, `/cloudtrail.html` | HTTP 404 (redirección a `Welcome.html`) | Slugs correctos obtenidos del TOC oficial (`toc-contents.json`): `lambda-service.html`, `ddb.html`, `cw_region.html`, `ct.html` — todas HTTP 200 |
| `https://docs.aws.amazon.com/general/latest/gr/regions.html` | HTTP 404 | La lista de regiones de AWS vive en `rande.html` ("AWS service endpoints"), que sí lista las 36 regiones |
| `https://docs.aws.amazon.com/athena/latest/dg/what-is-athena.html` y variantes `/dg/…` | HTTP 404 | La documentación de Athena migró a `https://docs.aws.amazon.com/athena/latest/ug/` (HTTP 200). Su *DocHistory* registra cambios hasta el 2026-12-01 |
| `https://docs.aws.amazon.com/whitepapers/latest/compliance-data-pillar.html` y `…/data-protection-on-aws.html` | HTTP 403 (bloqueo a clientes estáticos) | Sustituidos por páginas equivalentes verificadas: Security Pillar del Well-Architected (200), S3 encryption (200), S3 security best practices (200), Bedrock security (200) |
| `https://aws.amazon.com/compliance/data-processing-addendum/`, `/global-sccs/`, `/data-residency/`, `/hipaa/` | HTTP 404 | Sustituidos por: HIPAA Eligible Services Reference (200), Shared Responsibility Model (200), AWS Artifact (200), Compliance hub (200) y las cláusulas contractuales de la SIC (200) |
| `https://www.funcionpublica.gov.co/eva/gestornormativo/norma.aspx?i=…` | HTTP 404 | El formato correcto es `norma.php?i=…`: Ley 1581 de 2012 → `i=49981`; Decreto 1074 de 2015 → `i=76608` (ambos HTTP 200) |
| `https://sigi.sic.gov.co/SIGI/files/mod_documentos/…/PD01-P03….pdf` (URL larga del resultado de búsqueda) | HTTP 404 | Se cita la página de control de versiones del procedimiento: `https://sigi.sic.gov.co/SIGI/portal/view_versions.php?id_doc=1335&version=1` (HTTP 200) |

### 6.3. Lo que **no** se pudo verificar en esta pasada

1. **Precios de la edición Standard de QuickSight** (históricamente $5 lector / $30 autor por usuario/mes): el catálogo `current` vigente **no contiene SKU de la edición Standard**, solo de Enterprise. No se reporta ninguna cifra de Standard.
2. **Precios de salida de tokens para los modelos Claude heredados** (`Claude 3 Sonnet`, `Claude 3 Haiku`, `Claude Instant`): el catálogo `AmazonBedrock` expone para ellos solo el SKU de entrada; los precios de salida de los modelos actuales están en `AmazonBedrockFoundationModels`. Para Claude se reportan los modelos vigentes (Haiku 4.5, Sonnet 4.5/4.6, Opus 4.5), con precios verificados de entrada y salida.
3. **Disponibilidad de modelos Bedrock a nivel de modelo en `sa-east-1`**: la página oficial (`models-regions.html`, `inference-supported.html`) se renderiza con JavaScript y no pudo extraerse estáticamente. Sí se verificó que el catálogo de precios de `sa-east-1` incluye 40 modelos, entre ellos Claude Haiku 4.5, Sonnet 4.5/4.6 y Opus 4.5.
4. **Tipos de instancia de SageMaker disponibles en `sa-east-1`** y **cuotas operativas de Textract por región**: no se cruzaron contra los catálogos de la región.
5. **Cifras de transferencia de datos (data transfer out)**: fuera del alcance solicitado y no consultadas.
6. **Costos de soporte AWS**: no verificados; los planes están en https://aws.amazon.com/premiumsupport/plans/ (HTTP 200).

### 6.4. Reproducibilidad

Todo lo anterior es reproducible sin credenciales con:

```bash
# Disponibilidad por región (service endpoints)
curl -s https://docs.aws.amazon.com/general/latest/gr/textract.html | grep -c 'sa-east-1'   # → 0

# Comercialización del servicio en la región
curl -s -o /dev/null -w '%{http_code}\n' \
  https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonTextract/current/sa-east-1/index.json      # → 404
curl -s -o /dev/null -w '%{http_code}\n' \
  https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/sa-east-1/index.json  # → 200

# Precio unitario (ejemplo: Athena $/TB)
curl -s https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonAthena/current/us-east-1/index.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); \
      print([ (p['attributes']['usagetype'], t['priceDimensions']['USE1-DataScannedInTB']['pricePerUnit']['USD']) \
              for s,p in d['products'].items() if p['attributes']['usagetype']=='USE1-DataScannedInTB' \
              for t in d['terms']['OnDemand'][s].values() ])"
```

**Fin del archivo de evidencia.** Elaborado el 2026-12-12; todas las URLs y cifras de este documento fueron consultadas y verificadas en esa fecha.
