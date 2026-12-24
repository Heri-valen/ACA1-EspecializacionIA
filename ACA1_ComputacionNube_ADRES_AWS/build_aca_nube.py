"""Construye el ACA 1 de Computación en la Nube (ESP326, Grupo 22) — caso ADRES con AWS.

Salida: ACA1_ComputacionNube_ADRES_AWS.docx (máximo 8 páginas de contenido).
"""
import sys

from docx.shared import Cm, Pt

sys.path.insert(0, ".")
import apa_docx as A

DOCX = "ACA1_ComputacionNube_ADRES_AWS.docx"

EQUIPO = [
    "Anderson Javier Silva Fonseca",
    "Heriberto Valencia Muñoz",
    "Juan Diego Rubio Yasno",
    "Lina María Bastidas Figueroa",
    "Lizanyury Blanco Gaián",
]


def portada(doc):
    A.p(doc, "CUN · Especialización en Inteligencia Artificial", negrita=True, tam=12,
        alineacion="center", sangria=False, espacio_antes=40, interlineado=1.5)
    A.p(doc, "ACTIVIDAD DE CONSTRUCCIÓN APLICADA (ACA 1)", negrita=True, tam=16,
        alineacion="center", sangria=False, espacio_antes=6, interlineado=1.5)
    A.p(doc, "Computación en la nube para sistemas inteligentes (ESP326) – Grupo 22",
        tam=12, alineacion="center", sangria=False, espacio_antes=4, interlineado=1.5)
    A.p(doc, "Docente: Héctor Jaime Estrada Toledo · Periodo: ESP35/II/2 · "
             "Apertura: 07/12/2026 · Cierre: 27/12/2026", tam=11,
        alineacion="center", sangria=False, espacio_antes=2, interlineado=1.5)
    A.p(doc, "", espacio_antes=18)
    A.p(doc, "Arquitectura en la nube para la pre-validación documental del registro "
             "de cuentas bancarias de prestadores en la ADRES", negrita=True, tam=14,
        alineacion="center", sangria=False, interlineado=1.5)
    A.p(doc, "", espacio_antes=18)
    A.p(doc, "Integrantes", negrita=True, tam=12, alineacion="center", sangria=False)
    for nombre in EQUIPO:
        A.p(doc, nombre, tam=12, alineacion="center", sangria=False, interlineado=1.5)
    A.p(doc, "", espacio_antes=24)
    A.p(doc, "12 de diciembre de 2026", tam=12, alineacion="center", sangria=False)


def seccion_1(doc):
    A.heading(doc, "1. La organización y el problema", 1)
    A.p(doc,
        "La ADRES es la entidad que administra los recursos del Sistema General de Salud "
        "de su jurisdicción y los paga a los prestadores de servicios de salud que se "
        "contratan con el sistema; pertenece al sector público y sus decisiones "
        "administrativas tienen efectos jurídicos sobre el acceso al pago. El trámite de "
        "registro de cuentas bancarias de prestadores es 100 % virtual: las solicitudes solo "
        "pueden radicarse durante los primeros 20 días calendario de cada mes, y dentro "
        "de los primeros 10 días del mes siguiente la entidad publica las cuentas "
        "registradas y las solicitudes rechazadas con su motivo (ADRES, 2025a, 2025b). El "
        "tiempo estimado del trámite es de 10 a 15 días calendario.")
    A.p(doc,
        "El problema de negocio no es la demora: la demora es el síntoma visible. El "
        "problema de fondo es que la habilitación de un desembolso de recursos públicos se "
        "decide mediante la verificación visual de cuatro a cinco documentos heterogéneos "
        "—RUT, certificación bancaria, certificado de existencia y representación legal, "
        "composición accionaria, formato SARLAFT y documento de identidad—, sin cruce "
        "automático entre ellos ni contra fuentes externas de referencia, y sin un criterio "
        "explícito de riesgo que ordene el esfuerzo de revisión (ADRES, 2025a). Con un "
        "volumen objetivo de 1.500 solicitudes mensuales y 45 minutos de revisión por "
        "solicitud, la operación consume alrededor de 1.125 horas de revisión al mes; el "
        "tiempo del analista se reparte por igual entre casos triviales y casos de riesgo.")
    A.p(doc,
        "Las consecuencias son simultáneas y opuestas. El prestador legítimo espera diez a "
        "quince días sin saber si su expediente tiene un defecto. El sistema queda expuesto "
        "a que el giro se desvíe a una cuenta indebida: la exposición estimada es de $50 "
        "millones por giro, supuesto ilustrativo heredado del Capítulo I del proyecto de IA "
        "para la Transformación Digital y que la entidad debe validar en la fase de datos. "
        "Y el control se diluye, porque la revisión se concentra en el orden de llegada y "
        "no en el orden del riesgo.")
    A.p(doc,
        "La propia entidad ya midió que el cruce automatizado rinde: en su primer ejercicio "
        "de auditoría con inteligencia artificial, el modelo MISAC revisó $4,5 billones en 5 "
        "millones de registros mediante 25 reglas de validación y halló cerca de $300.000 "
        "millones, equivalentes al 7 % del valor auditado (ADRES, 2026a). La lección no es "
        "que el modelo resuelva el problema, sino que el cruce de reglas sobre documentos "
        "es lo que produce hallazgos verificables.")
    A.p(doc,
        "En consecuencia, la situación problema que este trabajo responde es la siguiente: "
        "¿cómo diseñar una arquitectura en la nube que automatice la extracción y el cruce "
        "de la documentación radicada, ordene la cola de revisión por riesgo y redacte el "
        "proyecto de acto, sin que la decisión administrativa se desplace de la persona "
        "responsable? El alcance es deliberadamente pequeño: un solo trámite, una sola "
        "entidad y una sola decisión.")


def seccion_2(doc):
    A.heading(doc, "2. Requerimientos de la solución", 1)
    A.p(doc,
        "Los ocho requerimientos siguientes nacen del problema descrito en la sección "
        "anterior; ninguno se añade por tecnología disponible. Un requerimiento que no "
        "se pueda medir o auditar no entra en la solución.")
    A.titulo_tabla(doc, 1, "Requerimientos de la solución y su origen en el problema")
    filas = [
        ["R1. Extraer el texto y los campos clave de los seis tipos documentales",
         "Funcional",
         "El cuello de botella es la verificación visual de documentos heterogéneos; sin "
         "extracción estructurada no hay cruce posible."],
        ["R2. Cruzar automáticamente los campos entre documentos y contra fuentes externas",
         "Integración",
         "El valor está en el cruce: es lo que produjo el 7 % de hallazgos en MISAC "
         "(ADRES, 2026a)."],
        ["R3. Calcular un puntaje de riesgo por radicación que ordene la cola de revisión",
         "Funcional",
         "Hoy el esfuerzo se reparte por orden de llegada; el riesgo no ordena porque "
         "nadie lo estima."],
        ["R4. Dejar la decisión en la persona responsable y registrar quién firma",
         "Integración",
         "El rechazo del registro es un acto administrativo que debe ser motivado, "
         "notificado y recurrible (Congreso de Colombia, 2011, art. 42)."],
        ["R5. Conservar la trazabilidad de cada evaluación: entrada, salida, versión del "
         "modelo, fecha, tiempos y costos",
         "Seguridad",
         "Sin bitácora no hay defendibilidad del acto administrativo ni forma de auditar "
         "el desempeño del modelo."],
        ["R6. Cifrar los datos en tránsito y en reposo y separar el acceso por rol",
         "Seguridad",
         "Los expedientes contienen datos personales de representantes legales y datos "
         "bancarios de terceros (Superintendencia de Industria y Comercio [SIC], 2024)."],
        ["R7. Publicar un tablero de priorización y monitoría actualizado a diario",
         "Funcional",
         "El tablero es el punto donde la priorización se vuelve operativa y donde se "
         "mide el efecto de la solución."],
        ["R8. Ejecutar el flujo completo sin que la entidad administre servidores, modelos "
         "ni infraestructura",
         "Disponibilidad",
         "La entidad no tiene equipo de datos ni de plataforma; una solución que exija "
         "operar no es una solución sostenible."],
    ]
    A.tabla(doc, ["Requerimiento", "Tipo", "Por qué es necesario en este caso"], filas,
            anchos=[5.4, 2.4, 8.2], tam=8.5,
            alineaciones=["left", "center", "left"])


def seccion_3(doc):
    A.heading(doc, "3. Comparación de dos alternativas", 1)
    A.p(doc,
        "Se comparan únicamente dos formas de construir la solución, porque son las dos "
        "que el equipo puede sustentar ante el docente y ante la entidad. Los cuatro "
        "criterios son los que la actividad exige; no se construye una matriz ponderada "
        "porque esa matriz solo daría precisión aparente a una decisión que es de "
        "capacidad operativa, no de puntuación.")
    A.titulo_tabla(doc, 2, "Comparación de las dos alternativas de implementación")
    filas = [
        ["Costo mensual estimado",
         "USD 366,06 por consumo, con el desglose de la sección 6.",
         "Al menos USD 1.014,70 solo de cómputo 24/7 (dos instancias m5.xlarge para la "
         "aplicación y una g5.xlarge con GPU para el modelo de lenguaje), más "
         "almacenamiento, red y un equipo de plataforma que la entidad no tiene."],
        ["Tiempo de implementación",
         "8 a 10 semanas: configuración de servicios, modelo y tablero.",
         "16 a 20 semanas: construcción del pipeline de OCR, empaquetado de modelos, "
         "contenedores, red, respaldo y hardening antes de la primera operación."],
        ["Conocimiento técnico requerido",
         "Integración de servicios, SQL y calibración de umbrales. No hay que administrar "
         "sistema operativo ni GPU.",
         "Administración de Linux, contenedores, CUDA y MLOps, seguridad de red, parcheo y "
         "disponibilidad 24/7."],
        ["Capacidad de crecimiento",
         "El servicio escala con la demanda y el costo sigue al uso; no hay activos "
         "propios que redimensionar.",
         "Hay que aprovisionar, configurar y escalar por bloques; el costo crece aunque el "
         "uso no, y cada bloque es una decisión de compra."],
    ]
    A.tabla(doc, ["Criterio",
                  "Alternativa A — servicios administrados en AWS (PaaS y SaaS)",
                  "Alternativa B — infraestructura propia sobre EC2 (IaaS)"],
            filas, anchos=[3.2, 6.4, 6.4], tam=8.5,
            alineaciones=["left", "left", "left"])
    A.p(doc,
        "Se elige la Alternativa A. La razón principal no es que la alternativa B sea "
        "mala: es que la entidad no tiene equipo de datos ni de plataforma, y una "
        "solución que exige operar un servicio 24/7 para ahorrar 648,64 dólares mensuales "
        "de infraestructura no es sostenible. A esto se suma que la alternativa B es "
        "2,8 veces más costosa solo en cómputo y desplaza el gasto del presupuesto de "
        "tecnología al de personal, que es el recurso que la entidad no tiene. La decisión "
        "se toma por capacidad operativa y no por preferencia tecnológica, y por eso se "
        "revisa en la sección 7 lo que quedaría pendiente de validar antes de ejecutar "
        "esta arquitectura.")


def seccion_4(doc):
    A.heading(doc, "4. Arquitectura propuesta", 1)
    A.p(doc,
        "La Figura 1 describe el recorrido de los datos desde su origen hasta el resultado "
        "que consulta el usuario, y fija la región donde se ejecuta cada componente. La "
        "decisión de región no es un detalle de implementación: AWS no tiene región en "
        "Colombia, de modo que todo despliegue de esta arquitectura es, por definición "
        "jurídica, una transferencia internacional de datos personales (Amazon Web "
        "Services [AWS], 2026a; Congreso de Colombia, 2012).")
    A.titulo_figura(doc, 1, "Arquitectura propuesta para la pre-validación documental "
                             "en Amazon Web Services")
    par = A.p(doc, "", sangria=False, alineacion="center", espacio_despues=2)
    par.add_run().add_picture("FIGURA_1_arquitectura_ADRES_AWS.png", width=Cm(15.2))
    A.nota(doc,
           "Elaboración propia. La región primaria es sa-east-1 (São Paulo), la "
           "única región de América del Sur, donde están disponibles 11 de los 12 "
           "servicios del flujo; la excepción es Amazon Textract, que no existe en esa "
           "región y obliga a ejecutar el OCR en us-east-1. El paso 8 no es un "
           "componente de software: es la persona responsable, que firma el acto "
           "administrativo. PD: punto de decisión del proceso.")
    A.titulo_tabla(doc, 3, "Componentes de la arquitectura y función que cumple cada uno")
    filas = [
        ["1. Portal de trámites ADRES",
         "Punto de entrada. Recibe la radicación y sus seis archivos y dispara el flujo."],
        ["2. Amazon S3",
         "Repositorio documental cifrado (SSE-KMS) con versionado: conserva el original y "
         "permite reconstruir el estado de una radicación en cualquier momento."],
        ["3. Amazon Textract",
         "Extrae el texto y los campos clave de los documentos escaneados. Se ejecuta en "
         "us-east-1, única región disponible para este servicio."],
        ["4. AWS Glue y Amazon Athena",
         "Curaduría del corpus: catálogo de datos, detección de duplicados, normalización "
         "de campos y consultas analíticas sin administrar clústeres."],
        ["5. Amazon SageMaker AI",
         "Entrena, versiona y publica el modelo de riesgo que predice qué radicaciones "
         "serán observadas y con qué probabilidad."],
        ["6. Amazon Bedrock (Claude Haiku 4.5)",
         "Redacta el proyecto de acto a partir de los campos extraídos y de la "
         "normativa recuperada. No aprueba, no rechaza y no notifica."],
        ["7. Amazon QuickSight",
         "Tablero de priorización: muestra la cola de revisión ordenada por riesgo y la "
         "monitoría diaria de tiempos y costos."],
        ["8. Decisión del responsable (con DynamoDB, CloudWatch y CloudTrail)",
         "La persona responsable revisa, firma, notifica y puede rechazar. Los servicios de "
         "trazabilidad registran cada evaluación para poder auditarla."],
    ]
    A.tabla(doc, ["Componente", "Función que cumple"], filas, anchos=[5.6, 10.4], tam=8.5,
            alineaciones=["left", "left"])


def seccion_5(doc):
    A.heading(doc, "5. Servicios de nube e inteligencia artificial utilizados", 1)
    A.p(doc,
        "La tabla relaciona los servicios concretos que componen la solución. La columna "
        "de modelo de servicio no es decorativa: determina qué parte de la tecnología "
        "sigue en manos de la entidad. En SageMaker, por ejemplo, el modelo entrenado es "
        "un activo versionado de ADRES; en Textract y QuickSight, la entidad consume una "
        "aplicación terminada.")
    A.titulo_tabla(doc, 4, "Servicios de nube e inteligencia artificial, modelo de servicio "
                           "y función en la solución")
    filas = [
        ["Amazon S3", "PaaS",
         "Repositorio documental cifrado y zona de aterrizaje de los seis archivos de cada "
         "radicación."],
        ["Amazon Textract", "SaaS",
         "Extracción de texto y de campos clave (OCR) a partir de los documentos."],
        ["Amazon SageMaker AI", "PaaS",
         "Entrenamiento, versionado y despliegue del modelo de riesgo que ordena la cola de "
         "revisión."],
        ["AWS Glue", "PaaS",
         "Catálogo de datos, curaduría del corpus y normalización de los campos "
         "extraídos."],
        ["Amazon Athena", "PaaS",
         "Consulta analítica sobre el corpus para alimentar el tablero, sin administrar "
         "clústeres."],
        ["Amazon Bedrock", "PaaS",
         "Redacción asistida del proyecto de acto con Claude Haiku 4.5, sin componente de "
         "decisión."],
        ["AWS Lambda", "PaaS",
         "Ejecución de las reglas de negocio y disparadores del flujo por radicación."],
        ["AWS Step Functions", "PaaS",
         "Orquestación del flujo con reintentos y trazabilidad de estados."],
        ["Amazon DynamoDB", "PaaS",
         "Bitácora por radicación: entrada, salida, versión del modelo, fecha, tiempos, "
         "costos y alertas."],
        ["Amazon QuickSight", "SaaS",
         "Tablero de priorización y monitoría diaria para el equipo de validación."],
        ["Amazon CloudWatch", "PaaS",
         "Métricas, registros y alarmas de costo y de degradación del servicio."],
        ["AWS CloudTrail", "PaaS",
         "Registro de la API de AWS para la auditoría de la operación."],
    ]
    A.tabla(doc, ["Servicio", "Modelo de servicio", "Función dentro de la solución"], filas,
            anchos=[3.6, 2.8, 9.6], tam=8.5, alineaciones=["left", "center", "left"])


def seccion_6(doc):
    A.heading(doc, "6. Costos estimados y riesgos", 1)
    A.p(doc,
        "La estimación es conceptual y se construye sobre precios on-demand públicos de "
        "AWS consultados el 12 de diciembre de 2026, no sobre una cotización comercial. "
        "Los precios por servicio se citan en la sección de referencias (AWS, 2026b, 2026c, "
        "2026d, 2026e, 2026f).")
    A.titulo_tabla(doc, 5, "Estimación conceptual del costo mensual de la solución")
    filas = [
        ["Amazon Textract (AnalyzeDocument Forms)", "6.000 páginas/mes",
         "$50,00 por 1.000 páginas", "$300,00"],
        ["Amazon Textract (DetectDocumentText)", "6.000 páginas/mes",
         "$1,50 por 1.000 páginas", "$9,00"],
        ["Amazon SageMaker AI",
         "2 entrenamientos de 2 h + inferencia bajo demanda", "$0,23 por hora", "$1,15"],
        ["Amazon Bedrock (Claude Haiku 4.5)",
         "6 M tokens de entrada y 1,2 M de salida", "$1,00 y $5,00 por 1 M", "$12,00"],
        ["Amazon QuickSight", "6 lectores", "$3,00 por lector/mes", "$18,00"],
        ["Amazon Athena", "1 TB escaneado", "$5,00 por TB", "$5,00"],
        ["Amazon S3", "144 GB almacenados y 20.000 operaciones",
         "$0,023 por GB-mes", "$3,32"],
        ["AWS Glue", "10 DPU-hora", "$0,44 por DPU-hora", "$4,40"],
        ["Amazon DynamoDB", "5 GB y 20.000 unidades de lectura y escritura",
         "$0,25 por GB-mes", "$1,26"],
        ["Amazon CloudWatch", "20 métricas, 10 GB de registros y 5 alarmas",
         "$0,30 por métrica-mes", "$11,50"],
        ["AWS Step Functions", "15.000 transiciones de estado",
         "$0,000025 por transición", "$0,38"],
        ["AWS Lambda", "20.000 invocaciones y 2.500 GB-s",
         "$0,0000002 por invocación", "$0,05"],
        ["Total mensual estimado", "", "", "$366,06"],
    ]
    A.tabla(doc, ["Componente", "Unidad de consumo", "Precio unitario verificado",
                  "Costo mensual"], filas, anchos=[4.4, 4.6, 3.6, 3.4], tam=8.5,
            alineaciones=["left", "left", "left", "center"], negrita_filas=(12,))
    A.nota(doc,
           "Supuestos declarados. (a) Volumen: 1.500 radicaciones al mes, cuatro "
           "documentos por radicación y dos páginas por documento; el volumen es un supuesto "
           "de trabajo heredado del Capítulo I del proyecto de IA para la Transformación "
           "Digital y debe verificarse con la entidad. (b) Solo dos de los cuatro "
           "documentos requieren extracción de campos (certificación bancaria y formato "
           "SARLAFT), porque son los que se cruzan; el resto usa detección de texto, lo que "
           "reduce el costo de OCR de $600,00 a $309,00. (c) Precios on-demand públicos de "
           "AWS consultados el 12 de diciembre de 2026, sin capa gratuita, sin descuentos, "
           "sin Savings Plans ni instancias reservadas; Textract se cotizó en us-east-1 por "
           "no existir en sa-east-1, y los precios de Bedrock verificados en sa-east-1 son "
           "idénticos. (d) Dólares a la TRM de 3.162,35 pesos por dólar del 29 de octubre "
           "de 2026: el total equivale a 1,16 millones de pesos mensuales. (e) No se "
           "incluyen costos de gobierno de la cuenta, soporte premium ni tráfico de salida "
           "de la región.")
    A.p(doc,
        "El costo es pequeño frente al riesgo que la solución mitiga. Con la priorización "
        "por riesgo, 300 radicaciones al mes (20 %) reciben revisión profunda de 45 minutos "
        "y las 1.200 restantes revisión asistida de 8 minutos: 385 horas al mes frente a "
        "1.125 horas actuales, es decir, 740 horas liberadas (65,8 %). Cada hora de revisión "
        "liberada cuesta 0,49 dólares de nube. Y frente al riesgo financiero: la exposición "
        "estimada de $50 millones por giro equivale a 15.808 dólares, 43 veces el costo "
        "mensual completo de la solución; un solo giro evitado cubre el año de "
        "infraestructura. Esta comparación se declara como tal: el supuesto de $50 millones "
        "es ilustrativo y debe ser validado por la entidad.")
    A.titulo_tabla(doc, 6, "Riesgos principales de la solución y acciones de mitigación")
    filas = [
        ["R1. No existe región de AWS en Colombia: todo el despliegue es una transferencia "
         "internacional de datos personales sensibles",
         "Alto",
         "Obtener el concepto jurídico de transferencia internacional de la SIC antes de "
         "cualquier carga;|región primaria sa-east-1 para reducir la distancia; cifrado "
         "con clave gestionada por la entidad; contrato con cláusulas de tratamiento y "
         "cláusula de salida."],
        ["R2. Amazon Textract no existe en sa-east-1: el OCR obliga a cruzar la frontera "
         "con las imágenes de los expedientes",
         "Medio-alto",
         "Evaluar un OCR autoalojado en EC2 como alternativa; en su defecto, reducir al "
         "mínimo lo que sale de la región (solo los dos documentos que requieren campos) y "
         "minimizar los datos transmitidos."],
        ["R3. El modelo de riesgo se entrena con una clase minoritaria (1,5 % de anomalías) "
         "y puede ordenar mal la cola de revisión",
         "Alto",
         "Calibrar los umbrales con revisión humana y no con la puntuación; medir "
         "exhaustividad y F1 sobre el conjunto de prueba; aplicar muestreo del 5 % de las "
         "radicaciones automatizadas; conservar la decisión en la persona responsable."],
        ["R4. El costo variable no está controlado y la dependencia de un único proveedor "
         "es real",
         "Medio",
         "Particionar el corpus por fecha y cachear consultas para que Athena no escanee "
         "el bucket completo; apagado programado de los recursos de entrenamiento; "
         "presupuestos de AWS con alarmas de CloudWatch; exportar el modelo versionado y "
         "los datos en formatos abiertos (Parquet) para permitir la salida."],
    ]
    A.tabla(doc, ["Riesgo", "Impacto", "Acción de mitigación propuesta"], filas,
            anchos=[5.4, 2.0, 8.6], tam=8.5, alineaciones=["left", "center", "left"])


def seccion_7(doc):
    A.heading(doc, "7. Conclusiones y referencias", 1)
    A.p(doc,
        "Primera. La solución propuesta responde al problema identificado. El cuello de "
        "botella no es la cantidad de documentos, sino que la verificación visual no tiene "
        "criterio de orden: la arquitectura automatiza la extracción y el cruce y entrega "
        "una cola de revisión ordenada por riesgo. Ese puntaje debe poder explicarse ante "
        "la entidad y el auditor, no solo operar: es la limitación que documenta la "
        "literatura sobre explicabilidad en detección de fraude (Zafar y Wu, 2026) y la "
        "razón por la que el modelo se versiona con registro de cada evaluación.")
    A.p(doc,
        "Segunda. El valor está en la concentración del esfuerzo, no en la automatización "
        "total. La solución no elimina la revisión humana ni podría: la firma del acto "
        "administrativo es de la persona responsable (Congreso de Colombia, 2011, art. 42). "
        "Lo que hace es liberar 740 horas de revisión al mes (65,8 %) y redirigir ese "
        "tiempo hacia las radicaciones con mayor probabilidad de observación. El "
        "costo de $366,06 mensuales equivale a 0,49 dólares por hora liberada y a 43 "
        "veces menos que la exposición estimada de un giro mal dirigido.")
    A.p(doc,
        "Tercera. El riesgo que decide el proyecto no es técnico, sino jurídico. La "
        "ausencia de una región de AWS en Colombia convierte cualquier despliegue de esta "
        "arquitectura en una transferencia internacional de datos personales sensibles. "
        "Por eso el equipo sitúa la decisión de región, el concepto jurídico de la "
        "Superintendencia de Industria y Comercio (Superintendencia de Industria y "
        "Comercio [SIC], 2024) y "
        "el plan de salida por proveedor como condiciones previas a la operación, no como "
        "tareas finales del proyecto.")
    A.p(doc,
        "Cuarta. La arquitectura con servicios administrados se elige por capacidad "
        "operativa de la entidad, no por preferencia tecnológica. La alternativa de "
        "infraestructura propia es 2,8 veces más costosa en cómputo y exige un equipo que "
        "la entidad no tiene; una solución más barata en la factura pero insostenible en "
        "la operación no es una solución.")
    A.p(doc,
        "Quinta. Queda pendiente de validar antes de implementar: el concepto jurídico de "
        "la transferencia internacional; el volumen real de radicaciones y de páginas, que "
        "es el supuesto que más pesa en el costo; la calibración del modelo de riesgo con "
        "casos confirmados por la entidad; y el criterio formal de corte que determine "
        "a partir de qué puntaje de riesgo una radicación pasa a revisión profunda. La "
        "Guía ética para la implementación de sistemas de inteligencia artificial en "
        "entidades públicas establece que la IA no reemplaza la decisión humana "
        "(Presidencia de la República de Colombia, 2025), y el marco de gestión de "
        "riesgos de IA del NIST (National Institute of Standards and Technology [NIST], "
        "2024) ordena el control, la explicabilidad y la supervisión humana.")

    # --- Video de sustentación -------------------------------------------------
    # La guía exige que el enlace público del video quede dentro del documento
    # antes de la entrega: un video sin enlace accesible equivale a entrega sin
    # sustentación (observación 7 de la guía del ACA 1).
    par = A.p(doc, "")
    A.rico(par, [("Video de sustentación. ", 1, 0),
                 ("Enlace público del video (YouTube): ", 0, 0),
                 ("[ENLACE DE YOUTUBE — PENDIENTE]", 1, 0),
                 (". La sustentación es un video de grupo de cinco minutos con la "
                  "participación de los cinco integrantes.", 0, 0)])

    A.heading(doc, "Referencias", 2, salto=True)
    refs = [
        [("ADRES. (2025a). ", 0),
         ("Resolución 0150344 de 2025", 1),
         (" (13 de noviembre), por medio de la cual se establecen los requisitos, términos "
          "y condiciones para el registro y/o modificación de las cuentas bancarias de "
          "beneficiarios de los recursos que administra la ADRES. "
          "https://www.adres.gov.co/VUD/Documents/Resolucion_0150344_del_13112025.pdf", 0)],
        [("ADRES. (2025b). ", 0),
         ("Registro de cuentas bancarias de instituciones prestadoras de servicios de salud "
          "y prestadores de servicios de salud", 1),
         (" [Trámite]. Ministerio de Salud. https://www.adres.gov.co/tramites/"
          "clinicas-hospitales/registro-cuentas-bancarias", 0)],
        [("ADRES. (2026a). ", 0),
         ("Resolución 0107498 de 2026", 1),
         (", por la cual se adopta el Modelo de Inteligencia SIA para la auditoría de "
          "cuentas médicas (MISAC). https://www.adres.gov.co/noticias/"
          "adres-auditara-recursos-de-presupuestos-maximos-con-ia", 0)],
        [("Amazon Web Services. (2026a). ", 0),
         ("AWS General Reference: Regions and endpoints", 1),
         (". https://docs.aws.amazon.com/general/latest/gr/rande.html", 0)],
        [("Amazon Web Services. (2026b). ", 0), ("Amazon Bedrock pricing", 1),
         (". https://aws.amazon.com/bedrock/pricing/", 0)],
        [("Amazon Web Services. (2026c). ", 0), ("Amazon QuickSight pricing", 1),
         (". https://aws.amazon.com/quick/quicksight/pricing/", 0)],
        [("Amazon Web Services. (2026d). ", 0), ("Amazon SageMaker AI pricing", 1),
         (". https://aws.amazon.com/sagemaker/pricing/", 0)],
        [("Amazon Web Services. (2026e). ", 0), ("Amazon Textract pricing", 1),
         (". https://aws.amazon.com/textract/pricing/", 0)],
        [("Amazon Web Services. (2026f). ", 0), ("Amazon EC2 on-demand pricing", 1),
         (". https://aws.amazon.com/ec2/pricing/on-demand/", 0)],
        [("Congreso de Colombia. (2011). ", 0), ("Ley 1437 de 2011", 1),
         (", por la cual se expide el Código de Procedimiento Administrativo y de lo "
          "Contencioso Administrativo. Diario Oficial 47.958. "
          "http://www.secretariasenado.gov.co/senado/basedoc/ley_1437_2011.html", 0)],
        [("Congreso de Colombia. (2012). ", 0), ("Ley 1581 de 2012", 1),
         (", por la cual se dictan disposiciones generales para la protección de datos "
          "personales. Diario Oficial 48.587. "
          "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981", 0)],
        [("National Institute of Standards and Technology. (2024). ", 0),
         ("Artificial intelligence risk management framework: Generative artificial "
          "intelligence profile", 1),
         (" (NIST AI 600-1). U.S. Department of Commerce. "
          "https://doi.org/10.6028/NIST.AI.600-1", 0)],
        [("Presidencia de la República de Colombia. (2025). ", 0),
         ("Guía ética para la implementación, desarrollo y uso de sistemas de inteligencia "
          "artificial en entidades públicas de Colombia", 1),
         (". Departamento Nacional de Planeación. "
          "https://colaboracion.dnp.gov.co/", 0)],
        [("Superintendencia de Industria y Comercio. (2024). ", 0),
         ("Circular Externa No. 002 de 2024: lineamientos sobre el tratamiento de datos "
          "personales en sistemas de inteligencia artificial", 1),
         (". Ministerio de Comercio, Industria y Turismo. "
          "https://normograma.mintic.gov.co/mintic/compilacion/docs/circular_superindustria_"
          "0002_2024.htm", 0)],
        [("Zafar, U., y Wu, F. (2026). Methodological challenges in explainable AI for fraud "
          "detection: A systematic literature review. ", 0),
         ("Artificial Intelligence Review", 1),
         (". https://doi.org/10.1007/s10462-026-11516-7", 0)],
    ]
    for r in refs:
        par = A.p(doc, "", sangria=False, izquierda=1.27, colgante=1.27,
                 alineacion="left", interlineado=2.0)
        A.rico(par, [(t, False, bool(c)) for t, c in r])


def main():
    doc = A.documento_base()
    portada(doc)
    A.salto_pagina(doc)
    seccion_1(doc)
    seccion_2(doc)
    seccion_3(doc)
    seccion_4(doc)
    seccion_5(doc)
    seccion_6(doc)
    seccion_7(doc)
    doc.save(DOCX)
    print("OK ->", DOCX)


if __name__ == "__main__":
    main()
