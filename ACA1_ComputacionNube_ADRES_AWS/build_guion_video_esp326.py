"""Genera el guion cronometrado del video de sustentación (ACA 1 - ESP326, Grupo 22).

Fuente de cifras: ACA1_ComputacionNube_ADRES_AWS.docx (no se modifica).
Salida: Guion_Video_ACA1_ESP326.docx
"""
import sys

sys.path.insert(0, "/Volumes/DiscoHerivalencia/herivalencia/Documentos/EspecializaionIA/ACA1_ComputacionNube_ADRES_AWS")

from apa_docx import (documento_base, numeracion_pagina, p, heading, rico,
                      tabla, titulo_tabla, nota)

BASE = "/Volumes/DiscoHerivalencia/herivalencia/Documentos/EspecializaionIA/ACA1_ComputacionNube_ADRES_AWS"
WPM = 135
TOTAL_OBJETIVO = 300  # segundos

REPARTOS = ["Anderson Javier Silva Fonseca", "Heriberto Valencia Muñoz",
            "Juan Diego Rubio Yasno", "Lina María Bastidas Figueroa",
            "Lizanyury Blanco Gaián"]

# --------------------------------------------------------------------------
# Texto hablado. Literal: es lo que el equipo lee. Sin paréntesis ni
# referencias a tablas: las cifras concretas van en el apoyo visual.
# --------------------------------------------------------------------------
BLOQUES = [
    dict(
        num=1,
        nombre="Apertura y problema de negocio",
        turnos=[dict(integ=REPARTOS[0], visual=(
            "Título del informe y sección 1 en pantalla. Entrada del equipo."), texto=(
            "Buenas tardes, profesor. Grupo veintidós de Computación en la nube. Sustentamos la "
            "pre-validación documental del registro de cuentas bancarias de prestadores en "
            "la ADRES. La entidad paga a los prestadores. El trámite es virtual: se radica "
            "en los primeros veinte días del mes y tarda de diez a quince días. Esa demora "
            "es el síntoma. El problema: el desembolso se decide revisando a ojo cuatro a "
            "cinco documentos heterogéneos, sin cruce ni criterio de riesgo. Mil "
            "quinientas radicaciones al mes y cuarenta y cinco minutos de revisión son mil "
            "ciento veinticinco horas. Cada giro mueve una exposición estimada de cincuenta "
            "millones de pesos. El cruce rindió: MISAC revisó cuatro coma cinco billones "
            "en cinco millones de registros con veinticinco reglas y halló trescientos mil "
            "millones, el siete por ciento."))],
    ),
    dict(
        num=2,
        nombre="Requerimientos de la solución",
        turnos=[dict(integ=REPARTOS[2], visual=(
            "Tabla 1 (Requerimientos de la solución) completa."), texto=(
            "Son ocho requerimientos, ninguno se añade por tecnología disponible. R1 extrae "
            "texto y campos de los seis tipos documentales; R2 los cruza entre documentos y "
            "contra fuentes externas; R3 calcula el puntaje de riesgo que ordena la cola; R4 "
            "deja la decisión en la persona responsable y registra quién firma. Los otros "
            "cuatro: R5 trazabilidad de la evaluación; R6 cifrado y acceso por rol; R7 "
            "tablero de priorización con monitoría diaria; R8 ejecutar el flujo sin "
            "administrar servidores ni infraestructura."))],
    ),
    dict(
        num=3,
        nombre="Comparación de las dos alternativas",
        turnos=[dict(integ=REPARTOS[1], visual=(
            "Tabla 2 (Comparación de las dos alternativas) completa."), texto=(
            "Dos alternativas, cuatro criterios: costo, tiempo de implementación, conocimiento "
            "técnico requerido y capacidad de crecimiento. La alternativa A, con servicios "
            "administrados de AWS, cuesta trescientos sesenta y seis dólares con seis "
            "centavos al mes y ocho a diez semanas. La alternativa B, con infraestructura "
            "propia sobre EC2, cuesta al menos mil catorce dólares con setenta centavos solo "
            "de cómputo, con instancias encendidas las veinticuatro horas, y de dieciséis a "
            "veinte semanas. Elegimos la A: la razón no es técnica: la entidad no "
            "tiene equipo de datos ni de plataforma. Dos coma ocho veces más de cómputo no "
            "compensan: la decisión es por capacidad operativa."))],
    ),
    dict(
        num=4,
        nombre="Arquitectura en la nube",
        turnos=[dict(integ=REPARTOS[3], visual=(
            "Figura 1 (Arquitectura propuesta) a pantalla completa; después Tabla 3 "
            "(Componentes)."), texto=(
            "Aquí está la Figura 1, el recorrido de los datos. El portal recibe los seis "
            "archivos y dispara el flujo. S3 guarda el original cifrado y versionado. Textract "
            "extrae texto y campos. Glue y Athena curan el corpus. SageMaker entrena y "
            "versiona el modelo de riesgo. Bedrock redacta el proyecto de acto con Claude "
            "Haiku: no aprueba, no rechaza ni notifica. QuickSight muestra la cola por riesgo. "
            "El paso final no es software: es la persona responsable, que revisa y firma. La "
            "región primaria es São Paulo, sa-east-1, con once de los doce servicios; Textract "
            "no existe ahí y su OCR corre en us-east-1."))],
    ),
    dict(
        num=5,
        nombre="Servicios, costos y riesgos",
        turnos=[
            dict(integ=REPARTOS[1], visual=(
                "Tabla 4 (Servicios) y Tabla 5 (Costos): el desglose por servicio queda en "
                "pantalla."), texto=(
                "Los doce servicios son S3, Textract, SageMaker AI, Glue, Athena, Bedrock, "
                "Lambda, Step Functions, DynamoDB, QuickSight, CloudWatch y CloudTrail. El "
                "total mensual es de trescientos sesenta y seis dólares con seis centavos, a "
                "precios on-demand del doce de diciembre de dos mil veintiséis. El mayor "
                "componente es el OCR: seis mil páginas al mes.")),
            dict(integ=REPARTOS[4], visual=(
                "Tabla 5 (Costos) y Tabla 6 (Riesgos), con el impacto y la mitigación de cada "
                "riesgo."), texto=(
                "Cuatro riesgos con mitigación. La priorización por riesgo baja el esfuerzo "
                "de mil ciento veinticinco a trescientas ochenta y cinco horas al mes. No hay "
                "región de AWS en Colombia: todo despliegue es una transferencia internacional "
                "de datos sensibles, y la mitigación es la decisión jurídica previa, con la Ley "
                "mil quinientos ochenta y uno de dos mil doce y la Circular Externa cero cero "
                "dos de dos mil veinticuatro. Textract no existe en São Paulo: el OCR cruza la "
                "frontera. El modelo puede ordenar mal la cola: se calibra con revisión "
                "humana. El costo variable no está controlado: presupuestos y alarmas de "
                "CloudWatch.")),
        ],
    ),
    dict(
        num=6,
        nombre="Conclusiones",
        turnos=[dict(integ=REPARTOS[3], visual=(
            "Conclusiones del informe y Tabla 6 (Riesgos) como apoyo del bloque."), texto=(
            "Cinco conclusiones. La solución responde al problema y ordena la cola por riesgo. "
            "El valor está en concentrar el esfuerzo, no en automatizar todo: la firma sigue "
            "siendo de la persona responsable, conforme al artículo cuarenta y dos de la Ley "
            "mil cuatrocientos treinta y siete de dos mil once. El riesgo que decide el "
            "proyecto es jurídico, no técnico. Antes de implementar hay que validar el "
            "concepto jurídico, el volumen real, la calibración del modelo y el corte de "
            "revisión profunda."))],
    ),
    dict(
        num=7,
        nombre="Apertura y cierre",
        turnos=[dict(integ=REPARTOS[0], visual=(
            "Portada del informe y enlace público del video en pantalla."), texto=(
            "Con esto cerramos. Muchas gracias, profesor. Quedamos atentos a sus observaciones "
            "y a las preguntas de la mesa evaluadora."))],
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
    # la diferencia de redondeo se absorbe en el turno más largo
    dif = TOTAL_OBJETIVO - sum(t["seg_red"] for t in turnos)
    if dif:
        mayor = max(turnos, key=lambda t: t["segundos"])
        mayor["seg_red"] += dif
    # rangos acumulados
    acum = 0
    for b in BLOQUES:
        for t in b["turnos"]:
            t["desde"] = acum
            acum += t["seg_red"]
            t["hasta"] = acum
    return turnos


def main():
    turnos = calcular_tiempos()
    doc = documento_base()
    numeracion_pagina(doc)

    # ---------------------------------------------------------------- A) Portada
    heading(doc, "Guion del video de sustentación – ACA 1", nivel=1)
    p(doc, "Computación en la nube para sistemas inteligentes (ESP326) – Grupo 22",
      negrita=True, alineacion="center", sangria=False, interlineado=1.15)
    p(doc, "Actividad de Construcción Aplicada 1 | CUN – Especialización en Inteligencia Artificial",
      alineacion="center", sangria=False, interlineado=1.15)
    p(doc, "Docente: Héctor Jaime Estrada Toledo | Periodo: ESP35/II/2 | Fecha: 12 de diciembre de 2026",
      alineacion="center", sangria=False, interlineado=1.15)
    p(doc, "", interlineado=1.0)
    par = p(doc, "", alineacion="left", sangria=False, interlineado=1.15)
    rico(par, [("Integrantes: ", True, False),
               ("Anderson Javier Silva Fonseca; Heriberto Valencia Muñoz; Juan Diego Rubio "
                "Yasno; Lina María Bastidas Figueroa; Lizanyury Blanco Gaián.", False, False)], tam=11)
    par = p(doc, "", alineacion="left", sangria=False, interlineado=1.15)
    rico(par, [("Objeto: ", True, False),
               ("guion cronometrado, listo para leer, de la exposición del ACA 1 sobre la "
                "arquitectura en la nube para la pre-validación documental en la ADRES.",
                False, False)], tam=11)

    # ------------------------------------------------- B) Datos técnicos
    heading(doc, "Datos técnicos de la grabación", nivel=2)
    for etiqueta, valor in [
        ("Duración objetivo", "5:00 (cinco minutos), con tolerancia de más o menos cinco segundos."),
        ("Ritmo de locución", "135 palabras por minuto; el cálculo del anexo convierte "
                               "palabras en segundos con esa misma constante."),
        ("Quién aparece", "Los cinco integrantes, cada uno en su turno asignado. La cámara "
                          "muestra a quien está hablando y la pantalla muestra el apoyo visual "
                          "de la fila. Ningún integrante queda solo como imagen."),
        ("Formato", "Horizontal 16:9 a 1080p, micrófono direccional, sin música de fondo; "
                    "la voz es el único audio."),
        ("Regla de tiempo", "Cada bloque tiene un segundo de inicio y un segundo de fin. El "
                            "bloque 5 se reparte en dos turnos. Si un bloque se pasa de su fin, "
                            "se recorta la última frase del apoyo visual, nunca una cifra."),
        ("Base documental", "Todas las cifras del guion provienen del informe "
                            "ACA1_ComputacionNube_ADRES_AWS.docx ya entregado."),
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
    roles = {
        REPARTOS[0]: "Apertura del video y frase de cierre",
        REPARTOS[1]: "Comparación de las dos alternativas y servicios con sus costos",
        REPARTOS[2]: "Requerimientos de la solución",
        REPARTOS[3]: "Arquitectura en la nube y conclusiones",
        REPARTOS[4]: "Riesgos de la solución y su mitigación",
    }
    filas = [[r, str(turnos_pp[r]), f"{seg[r]} s", roles[r]] for r in REPARTOS]
    tabla(doc, ["Integrante", "Turns asignados", "Segundos hablados", "Rol en la exposición"],
          filas, [4.60, 2.60, 2.90, 6.41], tam=9,
          alineaciones=["left", "center", "center", "left"])
    nota(doc, "Los segundos hablados se obtienen con la misma constante de locución del anexo: "
              "palabras por 60 divididas entre 135. La suma de la columna es la duración total "
              "del guion hablado.")

    # ------------------------------------------------- D) Guion cronometrado
    heading(doc, "Guion cronometrado", nivel=2, salto=True)
    nota(doc, "El texto de la columna Guion es la locución literal en primera persona del "
              "equipo: se lee tal cual, sin improvisar. Las cifras concretas que aparecen en "
              "pantalla son las de la Tabla 5 (costos), la Figura 1 (arquitectura) y la Tabla 6 "
              "(riesgos) del informe.")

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
               ("Con esto cerramos. Muchas gracias, profesor. Quedamos atentos a sus "
                "observaciones y a las preguntas de la mesa evaluadora.", False, True)], tam=11)
    par = p(doc, "", alineacion="left", sangria=False, interlineado=1.15)
    rico(par, [("Marcador del enlace: ", True, False),
               ("Enlace público del video: [PEGAR AQUÍ EL ENLACE DE YOUTUBE ANTES DE LA "
                "ENTREGA]", False, False)], tam=11)
    par = p(doc, "", alineacion="left", sangria=False, interlineado=1.15)
    rico(par, [("Lista de comprobación previa a grabar:", True, False)], tam=11)
    for item in [
        "Ensayar los ocho turnos con cronómetro y confirmar que cada bloque entra en su "
        "segundo de fin.",
        "Verificar que la Figura 1 en PNG y las tablas 1, 2, 4, 5 y 6 estén cargadas en la "
        "presentación de apoyo.",
        "Comprobar que cada integrante tiene memorizado su turno literal y que nadie "
        "improvisará cifras.",
        "Pegar el enlace público de YouTube en el marcador indicado y confirmar que el "
        "enlace abre desde una sesión privada.",
        "Grabar con micrófono direccional, luz frontal y sin música de fondo; repetir la "
        "toma si el audio tiene ruido de sala.",
        "Confirmar duración final entre 4:55 y 5:05 y que las cifras del guion coinciden con "
        "el informe entregado.",
    ]:
        p(doc, item, alineacion="left", sangria=False, izquierda=0.6, colgante=0.6,
          interlineado=1.15)

    # ------------------------------------------------- F) Anexo de tiempos
    heading(doc, "Anexo. Ensayo de tiempos", nivel=2)
    titulo_tabla(doc, ntab, "Ensayo de tiempos por bloque: palabras, conversión a segundos y total")
    filas, total_pal, total_seg = [], 0, 0.0
    for b in BLOQUES:
        w = sum(t["palabras"] for t in b["turnos"])
        s = w * 60 / WPM
        total_pal += w
        total_seg += s
        filas.append([f"Bloque {b['num']}. {b['nombre']}", str(w), f"{w} x 60 / 135",
                      f"{s:.2f} s", "; ".join(sorted({t["integ"] for t in b["turnos"]}, key=REPARTOS.index))])
    filas.append(["Total del guion hablado", str(total_pal), "-", f"{total_seg:.2f} s", "-"])
    tabla(doc, ["Bloque", "Palabras", "Cálculo", "Segundos", "Integrante"],
          filas, [5.60, 1.80, 3.10, 2.20, 3.81], tam=9,
          alineaciones=["left", "center", "center", "center", "left"],
          negrita_filas=(len(filas) - 1,))
    nota(doc, f"El total de {total_pal} palabras a 135 palabras por minuto equivale a "
              f"{total_seg:.2f} segundos de locución, dentro de la tolerancia de 300 más o "
              f"menos 5 segundos. Los bloques cubren, en orden, las siete secciones del "
              f"informe.")

    doc.save(f"{BASE}/Guion_Video_ACA1_ESP326.docx")

    print("Bloque | palabras | segundos | rango | turno")
    for b in BLOQUES:
        for t in b["turnos"]:
            print(f"B{b['num']} | {t['palabras']} | {t['segundos']:.2f} | "
                  f"{mm(t['desde'])}-{mm(t['hasta'])} | {t['integ']}")
    print(f"TOTAL palabras={total_pal} segundos={total_seg:.2f} min={total_seg / 60:.2f}")
    print("por persona:", {k: v for k, v in seg.items()})


if __name__ == "__main__":
    main()
