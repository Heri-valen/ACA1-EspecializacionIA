"""Genera el guion cronometrado del video de sustentación (ACA 1 - Aprendizaje
Automático y Redes Neuronales, grupo 22).

Fuentes de cifras (NO se modifican):
  - notebook/ACA1_Aprendizaje_Automatico.ipynb (ejecutado, 30 celdas)
  - modelos/resumen.json, metricas_modelos.csv, validacion_temporal.csv,
    ganancia_acumulada.csv, importancia_permutacion.csv
  - app/app.py, backend_api/app_api.py, frontend_svelte/src/App.svelte
  - capturas/*.png, figuras/*.png

Salida: Guion_Video_ACA1_Aprendizaje_Automatico.docx
"""
import sys

sys.path.insert(0, "/Volumes/DiscoHerivalencia/herivalencia/Documentos/EspecializaionIA/ACA1_AprendizajeAutomatico_ML")

from apa_docx import (documento_base, numeracion_pagina, p, heading, rico,
                      tabla, titulo_tabla, nota, normalizar_orden)

BASE = "/Volumes/DiscoHerivalencia/herivalencia/Documentos/EspecializaionIA/ACA1_AprendizajeAutomatico_ML"
WPM = 135
TOTAL_OBJETIVO = 269  # segundos; se contrasta con el texto real al final

REPARTOS = ["Anderson Javier Silva Fonseca", "Heriberto Valencia Muñoz",
            "Juan Diego Rubio Yasno", "Lina María Bastidas Figueroa",
            "Lizanyury Blanco Gaián"]

# --------------------------------------------------------------------------
# Texto hablado. Literal: es lo que el equipo lee. Sin paréntesis, sin
# referencias a tablas ni figuras, sin emojis. Las cifras se anuncian y se
# muestran en la columna de apoyo visual.
# --------------------------------------------------------------------------
BLOQUES = [
    dict(
        num=1,
        nombre="Apertura y problema empresarial",
        turnos=[dict(integ=REPARTOS[0], visual=(
            "Portada del notebook y Figura 1 (panorama del corpus) a pantalla "
            "completa: 99.441 órdenes, 96.470 entregadas con fecha, 8,11 % con "
            "retraso."), texto=(
            "Buenas tardes, profesor. Sustentamos el ACA 1 de Aprendizaje "
            "Automático y Redes Neuronales. Queremos predecir la entrega tardía en "
            "un marketplace, para que la operación actúe por riesgo y no por orden "
            "de llegada. Partimos de un corpus de comercio electrónico de Brasil: "
            "99.441 órdenes, 96.470 con fecha de entrega comparable. El 8,11 % se "
            "entregó después de la fecha prometida. Son 7.826 pedidos tardíos. El "
            "operador no puede revisarlos todos uno a uno, y hoy reparte el esfuerzo "
            "por orden de llegada. Ese es el problema."))],
    ),
    dict(
        num=2,
        nombre="Qué construimos: datos, variable objetivo y el cambio de objetivo",
        turnos=[
            dict(integ=REPARTOS[3], visual=(
                "Figura 3 (distribución de variables clave) y, en pantalla aparte, "
                "la forma de la tabla analítica: 96.470 filas, 24 variables."), texto=(
                "Construimos una tabla analítica sobre 96.470 órdenes, integrando las "
                "nueve tablas del catálogo. Quedan 24 variables: 20 numéricas y 4 "
                "categóricas. Dos decisiones evitan fuga de información. Las reseñas "
                "se excluyen, porque se generan después de la entrega. Y el historial "
                "de cada vendedor se calcula con un desplazamiento de una posición, "
                "para que el pedido que estamos prediciendo nunca entre en su propio "
                "historial.")),
            dict(integ=REPARTOS[2], visual=(
                "Figura 2 (objetivo descartado): 1,29 % de fuga frente a 8,11 % de "
                "retraso, sobre la línea de umbral operable del 10 %."), texto=(
                "Antes de modelar evaluamos otro objetivo: la fuga de clientes. La base "
                "era de 1,29 %, con apenas 567 casos positivos sobre 44.034 clientes. Un "
                "clasificador sobre ese objetivo entrega exhaustividad cero y no sirve. "
                "Por eso cambiamos el objetivo a la entrega tardía. Medir primero nos "
                "ahorró semanas de trabajo sobre un problema degenerado.")),
        ],
    ),
    dict(
        num=3,
        nombre="Los tres modelos y el umbral calibrado",
        turnos=[dict(integ=REPARTOS[1], visual=(
            "Figura 4 (comparación de métricas) y, en segundo plano, la Figura 5 "
            "(curvas ROC y precisión-recall)."), texto=(
            "Comparamos tres modelos con el mismo preprocesamiento y la misma "
            "partición, para que la comparación sea legítima. Regresión logística, "
            "como línea base interpretable: sus coeficientes dicen qué empuja el "
            "retraso. Bosque aleatorio, que captura no linealidades e interacciones. "
            "Y una red neuronal multicapa de dos capas ocultas, de 128 y 64 unidades, "
            "como referencia. El preprocesamiento es común: imputación por mediana o "
            "moda, escalado y codificación one-hot. Un detalle importante: el umbral "
            "de decisión no es 0,5. En cada modelo se calibró por validación cruzada "
            "fuera de muestra, sobre el conjunto de entrenamiento, y luego se aplicó "
            "intacto a la prueba."))],
    ),
    dict(
        num=4,
        nombre="Resultados cuantitativos: AUC, F1, exhaustividad y ganancia",
        turnos=[
            dict(integ=REPARTOS[4], visual=(
                "Tabla de métricas del conjunto de prueba (19.294 órdenes) y Figura 4; "
                "cada modelo con su umbral operativo a la derecha."), texto=(
                "En el conjunto de prueba, de 19.294 órdenes, el bosque aleatorio "
                "lidera: AUC de 0,781, F1 de 0,358, exhaustividad de 0,428 y precisión "
                "de 0,308, con umbral 0,49. La red neuronal alcanza AUC de 0,748, F1 de "
                "0,306 y exhaustividad de 0,399, con umbral 0,15. La logística llega a "
                "AUC de 0,698, F1 de 0,244 y exhaustividad de 0,423, con umbral 0,60.")),
            dict(integ=REPARTOS[0], visual=(
                "Figura 9 (curva de ganancia acumulada) y Figura 7 (importancia por "
                "permutación), con el bloque superior izquierdo resaltado."), texto=(
                "La pregunta de negocio no es si el modelo acierta, sino cuántos "
                "retrasos captura. Priorizando el 10 % de los pedidos más riesgosos se "
                "atrapan el 40,0 % de los retrasos, con un lift de 4,00 veces. Al 20 %, "
                "se llega al 57,8 %. Y la variable que más pesa es el tiempo prometido "
                "de entrega.")),
        ],
    ),
    dict(
        num=5,
        nombre="Las dos aplicaciones en vivo: Streamlit y Svelte",
        turnos=[
            dict(integ=REPARTOS[2], visual=(
                "Demostración en vivo de Streamlit (app/app.py): pantalla de entrada, "
                "cálculo del riesgo y pestañas de evidencia."), texto=(
                "La primera interfaz es la de Streamlit. Se levanta con streamlit run "
                "app/app.py y carga el preprocesador y los tres modelos ya entrenados. "
                "Describimos una orden, damos calcular, y la aplicación devuelve la "
                "probabilidad de retraso de cada modelo con su propio umbral, más las "
                "curvas y las tablas de evidencia.")),
            dict(integ=REPARTOS[3], visual=(
                "Demostración en vivo del frontend Svelte 5 compilado con Vite, "
                "consumiendo la API de inferencia en Python."), texto=(
                "La segunda interfaz es propia: Svelte 5 compilado con Vite. No calcula "
                "nada en el navegador. Consulta una API de inferencia en Python, con un "
                "endpoint de predicción y otro de metadatos, que carga el mismo "
                "preprocesador y los tres modelos guardados por el notebook. Mostramos "
                "la orden, la respuesta y las curvas.")),
        ],
    ),
    dict(
        num=6,
        nombre="Hallazgo honesto (validación temporal) y conclusiones",
        turnos=[
            dict(integ=REPARTOS[1], visual=(
                "Comparación de validación temporal: 2017 para entrenar, 2018 para "
                "evaluar; AUC por modelo y la caída de exhaustividad."), texto=(
                "Declaramos un hallazgo honesto: con validación temporal, entrenando en "
                "2017 y evaluando en 2018, el AUC del bosque cae a 0,668, el de la red a "
                "0,639 y el de la logística a 0,634, con una exhaustividad muy baja. No "
                "es un error: cambió el régimen. Antes de operar hay que recalibrar.")),
            dict(integ=REPARTOS[0], visual=(
                "Cierre: figura de ganancia acumulada y, en una esquina, el poster del "
                "proyecto con el enlace de entrega."), texto=(
                "Cerramos. El modelo ordena la cola de revisión; la decisión de "
                "contacto sigue siendo humana. Muchas gracias, profesor. Quedamos "
                "atentos a sus preguntas.")),
        ],
    ),
]


def palabras(t):
    return len(t.split())


def mm(s):
    return f"{s // 60:02d}:{s % 60:02d}"


def calcular_tiempos():
    """Devuelve los turnos con segundos y rango de tiempo, y el total."""
    for b in BLOQUES:
        for t in b["turnos"]:
            t["palabras"] = palabras(t["texto"])
            t["segundos"] = t["palabras"] * 60 / WPM
    turnos = [t for b in BLOQUES for t in b["turnos"]]
    for t in turnos:
        t["seg_red"] = round(t["segundos"])
    # El rango de tiempo de cada turno se deriva de su duración real, de modo que
    # la cronometría del guion y el ensayo de tiempos del anexo no puedan divergir.
    # rangos acumulados
    acum = 0
    for b in BLOQUES:
        for t in b["turnos"]:
            t["desde"] = acum
            acum += t["seg_red"]
            t["hasta"] = acum
    return turnos


ROLES = {
    REPARTOS[0]: "Apertura y problema empresarial; ganancia acumulada; cierre",
    REPARTOS[1]: "Los tres modelos y el umbral calibrado; hallazgo de validación temporal",
    REPARTOS[2]: "Cambio de objetivo tras descartar la fuga de clientes; demostración de Streamlit",
    REPARTOS[3]: "Construcción de la tabla analítica y control de fuga; demostración de Svelte",
    REPARTOS[4]: "Métricas cuantitativas de los tres modelos en el conjunto de prueba",
}


def main():
    turnos = calcular_tiempos()
    doc = documento_base()
    numeracion_pagina(doc)

    # ---------------------------------------------------------------- A) Portada
    heading(doc, "Guion del video de sustentación – ACA 1", nivel=1)
    p(doc, "Aprendizaje Automático y Redes Neuronales – Grupo 22",
      negrita=True, alineacion="center", sangria=False, interlineado=1.15)
    p(doc, "Predicción de retrasos en la entrega con tres modelos comparados y "
           "despliegue en dos aplicaciones",
      alineacion="center", sangria=False, interlineado=1.15)
    p(doc, "Actividad de Construcción Aplicada 1 | CUN – Especialización en "
           "Inteligencia Artificial",
      alineacion="center", sangria=False, interlineado=1.15)
    p(doc, "Asignatura: Aprendizaje Automático | Docente: Hamilton Rivera Flor | "
           "Fecha: 12 de diciembre de 2026",
      alineacion="center", sangria=False, interlineado=1.15)
    par = p(doc, "", alineacion="left", sangria=False, interlineado=1.15)
    rico(par, [("Integrantes: ", True, False),
               ("Anderson Javier Silva Fonseca; Heriberto Valencia Muñoz; Juan Diego "
                "Rubio Yasno; Lina María Bastidas Figueroa; Lizanyury Blanco Gaián.",
                False, False)], tam=11)
    par = p(doc, "", alineacion="left", sangria=False, interlineado=1.15)
    rico(par, [("Objeto: ", True, False),
               ("guion cronometrado, listo para leer, de la exposición del ACA 1 sobre "
                "predicción de entrega tardía con regresión logística, bosque aleatorio "
                "y red neuronal multicapa, y su despliegue en las dos aplicaciones "
                "del proyecto.", False, False)], tam=11)

    # ------------------------------------------------- B) Datos técnicos
    heading(doc, "Datos técnicos de la grabación", nivel=2)
    for etiqueta, valor in [
        ("Duración objetivo", "4:30 (cuatro minutos y treinta segundos), dentro de la ventana de 3 a 5 minutos; el cronómetro "
                              "del guion marca cada turno al segundo."),
        ("Ritmo de locución", "135 palabras por minuto; el cálculo del anexo convierte "
                               "palabras en segundos con esa misma constante."),
        ("Quién aparece en cámara", "Los cinco integrantes, cada uno en su turno "
                                    "asignado. La cámara muestra a quien está hablando y la "
                                    "pantalla muestra el apoyo visual de la fila. Ningún "
                                    "integrante queda solo como imagen."),
        ("Formato", "Horizontal 16:9 a 1080p, micrófono direccional, sin música de "
                    "fondo; la voz es el único audio."),
        ("Regla de tiempos", "Cada bloque tiene un segundo de inicio y un segundo de "
                             "fin, y el bloque 5 se reparte en dos turnos. Si un bloque se "
                             "pasa de su fin, se recorta la última frase del apoyo visual, "
                             "nunca una cifra. Si va corto, se agrega silencio de "
                             "transición, nunca texto nuevo."),
        ("Base documental", "Todas las cifras del guion provienen del notebook "
                            "ACA1_Aprendizaje_Automatico.ipynb ya ejecutado y de los "
                            "artefactos guardados en modelos/."),
    ]:
        par = p(doc, "", alineacion="left", sangria=False, interlineado=1.15)
        rico(par, [(etiqueta + ": ", True, False), (valor, False, False)], tam=11)

    # ------------------------------------------------- C) Reparto de turnos
    heading(doc, "Reparto de turnos", nivel=2)
    titulo_tabla(doc, 1, "Turnos asignados, segundos hablados y rol de cada integrante")
    seg, turnos_pp = {}, {}
    for t in turnos:
        seg[t["integ"]] = seg.get(t["integ"], 0) + t["seg_red"]
        turnos_pp[t["integ"]] = turnos_pp.get(t["integ"], 0) + 1
    filas = [[r, str(turnos_pp[r]), f"{seg[r]} s", ROLES[r]] for r in REPARTOS]
    tabla(doc, ["Integrante", "Turnos", "Segundos hablados", "Rol en la exposición"],
          filas, [4.60, 2.00, 2.90, 7.01], tam=9,
          alineaciones=["left", "center", "center", "left"])
    nota(doc, "Los segundos hablados se obtienen con la misma constante de locución del "
              "anexo: palabras por 60 divididas entre 135. La suma de la columna es la "
              "duración total del guion hablado.")

    # ------------------------------------------------- D) Guion cronometrado
    heading(doc, "Guion cronometrado", nivel=2, salto=True)
    nota(doc, "El texto de la columna Guion es la locución literal en primera persona "
              "del equipo: se lee tal cual, sin improvisar. Las cifras concretas se "
              "anuncian en voz alta y se muestran al mismo tiempo en la columna de "
              "apoyo visual.")

    ntab = 2
    for b in BLOQUES:
        titulo_tabla(doc, ntab, f"Guion del bloque {b['num']}. {b['nombre']}")
        filas = [[f"{mm(t['desde'])} – {mm(t['hasta'])}", t["integ"], t["texto"], t["visual"]]
                 for t in b["turnos"]]
        tabla(doc, ["Tiempo (mm:ss – mm:ss)", "Integrante", "Guion (texto para leer)",
                    "Apoyo visual en pantalla"],
              filas, [2.55, 2.80, 8.26, 2.90], tam=9,
              alineaciones=["center", "left", "left", "left"])
        ntab += 1

    # ------------------------------------------------- E) Cierre y enlace
    heading(doc, "Cierre y enlace", nivel=2)
    par = p(doc, "", alineacion="left", sangria=False, interlineado=1.15)
    rico(par, [("Frase de cierre (lectura de Anderson Javier Silva Fonseca): ", True, False),
               ("Cerramos. El modelo ordena la cola de revisión; la decisión de contacto "
                "sigue siendo humana. Muchas gracias, profesor. Quedamos atentos a sus "
                "preguntas.", False, True)], tam=11)
    par = p(doc, "", alineacion="left", sangria=False, interlineado=1.15)
    rico(par, [("Marcador del enlace: ", True, False),
               ("Enlace público del video: [PEGAR AQUÍ EL ENLACE DE YOUTUBE ANTES DE LA "
                "ENTREGA]", False, False)], tam=11)
    par = p(doc, "", alineacion="left", sangria=False, interlineado=1.15)
    rico(par, [("Lista de comprobación previa a grabar:", True, False)], tam=11)
    for item in [
        "Ensayar los ocho turnos con cronómetro y confirmar que cada bloque entra en su "
        "segundo de fin.",
        "Verificar que las figuras 1, 2, 3, 4, 5, 7 y 9 del notebook estén cargadas en "
        "la presentación de apoyo.",
        "Abrir y dejar listas las dos aplicaciones: Streamlit en el puerto 8501 y la "
        "interfaz Svelte con la API de inferencia en el 8000.",
        "Comprobar que cada integrante tiene memorizado su turno literal y que nadie "
        "improvisará cifras.",
        "Pegar el enlace público de YouTube en el marcador indicado y confirmar que "
        "abre desde una sesión privada.",
        "Grabar con micrófono direccional, luz frontal y sin música de fondo; repetir "
        "la toma si el audio tiene ruido de sala.",
        "Confirmar duración final entre 3:55 y 4:05 y que las cifras del guion coinciden "
        "con el notebook y los artefactos de modelos/.",
    ]:
        p(doc, item, alineacion="left", sangria=False, izquierda=0.6, colgante=0.6,
          interlineado=1.15)

    # ------------------------------------------------- F) Anexo de tiempos
    heading(doc, "Anexo. Ensayo de tiempos", nivel=2)
    titulo_tabla(doc, ntab, "Ensayo de tiempos por bloque: palabras, conversión a "
                             "segundos y total")
    filas, total_pal, total_seg = [], 0, 0.0
    for b in BLOQUES:
        w = sum(t["palabras"] for t in b["turnos"])
        s = w * 60 / WPM
        total_pal += w
        total_seg += s
        filas.append([f"Bloque {b['num']}. {b['nombre']}", str(w), f"{w} x 60 / 135",
                      f"{s:.2f} s", "; ".join(sorted({t["integ"] for t in b["turnos"]},
                                                   key=REPARTOS.index))])
    filas.append(["Total del guion hablado", str(total_pal), "-", f"{total_seg:.2f} s", "-"])
    tabla(doc, ["Bloque", "Palabras", "Cálculo", "Segundos", "Integrante"],
          filas, [5.60, 1.80, 3.10, 2.20, 3.81], tam=9,
          alineaciones=["left", "center", "center", "center", "left"],
          negrita_filas=(len(filas) - 1,))
    nota(doc, f"El total de {total_pal} palabras a 135 palabras por minuto equivale a "
              f"{total_seg:.2f} segundos de locución, dentro de la ventana de 3 a 5 minutos exigida por la "
              f"o menos 5 segundos. Los bloques cubren, en orden, el problema, la "
              f"construcción del dato, el diseño experimental, los resultados, el "
              f"despliegue en las dos aplicaciones y el hallazgo de validación temporal.")

    normalizar_orden(doc)
    doc.save(f"{BASE}/Guion_Video_ACA1_Aprendizaje_Automatico.docx")

    print("Bloque | palabras | segundos | rango | turno")
    for b in BLOQUES:
        for t in b["turnos"]:
            print(f"B{b['num']} | {t['palabras']} | {t['segundos']:.2f} | "
                  f"{mm(t['desde'])}-{mm(t['hasta'])} | {t['integ']}")
    print(f"TOTAL palabras={total_pal} segundos={total_seg:.2f} min={total_seg / 60:.2f}")
    print("por persona:", {k: v for k, v in seg.items()})


if __name__ == "__main__":
    main()
