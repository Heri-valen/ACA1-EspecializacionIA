"""Genera la Figura 1 del ACA 1 de Computación en la Nube: arquitectura en AWS.

Salida: FIGURA_1_arquitectura_ADRES_AWS.png (16,2 cm de ancho en el documento).
"""
import subprocess

FUENTE = "Helvetica, Arial, 'DejaVu Sans', sans-serif"
AZUL = "#1F4E79"
AZUL_CLARO = "#EAF1F8"
GRIS_BORDE = "#B9C2CC"
GRIS_TXT = "#333333"
VERDE = "#2E6B3E"
VERDE_CLARO = "#EAF3EA"
NARANJA = "#E07B00"
ROJO = "#B3261E"

TITULO = ("La radicación entra al repositorio documental, el sistema pre-valida y prioriza,")
TITULO2 = ("redacta el proyecto de acto y la persona responsable decide y firma")

PASOS = [
    ("1. Portal de trámites ADRES",
     "Origen: seis tipos documentales por cada radicación"),
    ("2. Amazon S3",
     "Repositorio documental cifrado (SSE-KMS) · sa-east-1"),
    ("3. Amazon Textract",
     "Extracción de texto y campos (OCR) · us-east-1"),
    ("4. AWS Glue + Amazon Athena",
     "Curaduría del corpus y consulta analítica"),
    ("5. Amazon SageMaker",
     "Modelo de riesgo: predice qué radicaciones serán observadas"),
    ("6. Amazon Bedrock (Claude Haiku 4.5)",
     "Redacción asistida del proyecto de acto"),
    ("7. Amazon QuickSight",
     "Tablero de priorización y monitoría diaria"),
]


def caja(x, y, w, h, titulo, texto, borde, relleno, tam_tit=20, tam_txt=15, radio=10):
    partes = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radio}" '
              f'fill="{relleno}" stroke="{borde}" stroke-width="2.2"/>']
    yc = y + 12
    for linea in titulo.split("\n"):
        yc += tam_tit
        partes.append(f'<text x="{x + w/2}" y="{yc}" text-anchor="middle" '
                      f'font-family="{FUENTE}" font-size="{tam_tit}" font-weight="bold" '
                      f'fill="#111111">{linea}</text>')
        yc += 4
    yc += 6
    for i, linea in enumerate(texto.split("\n")):
        yc += tam_txt
        partes.append(f'<text x="{x + w/2}" y="{yc}" text-anchor="middle" '
                      f'font-family="{FUENTE}" font-size="{tam_txt}" fill="{GRIS_TXT}">{linea}</text>')
        yc += 3
    return "\n".join(partes)


def main():
    W, H = 1400, 1180
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<rect width="100%" height="100%" fill="#FFFFFF"/>',
         f'<text x="40" y="48" font-family="{FUENTE}" font-size="25" font-weight="bold" '
         f'fill="#111111">{TITULO}</text>',
         f'<text x="40" y="82" font-family="{FUENTE}" font-size="25" font-weight="bold" '
         f'fill="#111111">{TITULO2}</text>']

    # --- columna izquierda: flujo principal ---
    x0, w0, h0, gap = 60, 700, 96, 30
    y = 120
    for i, (t, txt) in enumerate(PASOS):
        s.append(caja(x0, y, w0, h0, t, txt, AZUL, AZUL_CLARO))
        if i < len(PASOS) - 1:
            s.append(f'<line x1="{x0 + w0/2}" y1="{y + h0}" x2="{x0 + w0/2}" y2="{y + h0 + gap - 4}" '
                     f'stroke="#8F8F8F" stroke-width="2.4" marker-end="url(#punta)"/>')
        y += h0 + gap

    # --- columna derecha: principio, decisión humana y trazabilidad ---
    dx, dw = 830, 510

    # Principio de decisión
    s.append(caja(dx, 120, dw, 170,
                  "Principio de decisión",
                  "El puntaje de riesgo ordena la cola de revisión.\n"
                  "No aprueba, no rechaza y no notifica: el acto\n"
                  "administrativo lo firma la persona responsable\n"
                  "(art. 42, Ley 1437 de 2011).",
                  "#6B7280", "#F3F4F6", tam_tit=20, tam_txt=15))

    # Nota de la transferencia internacional por el OCR (sale del bloque 3)
    y3 = 120 + 2 * (96 + 30)
    s.append(f'<path d="M {x0 + w0} {y3 + 48} Q 900 {y3 + 48} 905 330" fill="none" '
             f'stroke="{ROJO}" stroke-width="2" stroke-dasharray="6 5"/>')
    s.append(f'<text x="905" y="322" font-family="{FUENTE}" font-size="14" fill="{ROJO}">'
             'Textract no existe en sa-east-1:</text>')
    s.append(f'<text x="905" y="342" font-family="{FUENTE}" font-size="14" fill="{ROJO}">'
             'el OCR obliga a cruzar la frontera</text>')

    # Banda transversal de trazabilidad
    by = 560
    s.append(caja(dx, by, dw, 150,
                  "Trazabilidad transversal",
                  "DynamoDB (bitácora por radicación) · CloudWatch (métricas\n"
                  "y alarmas) · CloudTrail (registro de la API de AWS).\n"
                  "Se registra cada evaluación: entrada, salida, versión\n"
                  "del modelo, fecha, tiempos, costos y alertas.",
                  "#6B7280", "#F3F4F6", tam_tit=20, tam_txt=15))
    s.append(f'<line x1="{dx}" y1="{by + 75}" x2="{x0 + w0}" y2="{by + 75}" '
             'stroke="#9CA3AF" stroke-width="2" stroke-dasharray="7 6"/>')

    # Decisión humana, alineada con el tablero de priorización
    y7 = 120 + 6 * (96 + 30)
    s.append(caja(dx, y7 - 14, dw, 124,
                  "8. Decisión del responsable",
                  "El sistema prioriza y redacta; la persona\n"
                  "responsable firma, notifica y puede rechazar",
                  VERDE, VERDE_CLARO, tam_tit=20, tam_txt=15))
    s.append(f'<line x1="{x0 + w0}" y1="{y7 + 48}" x2="{dx}" y2="{y7 + 48}" stroke="{VERDE}" '
             'stroke-width="2.4" marker-end="url(#punta_verde)"/>')

    # --- pie ---
    s.append(f'<text x="40" y="1000" font-family="{FUENTE}" font-size="15" fill="#555555">'
             'Región primaria: sa-east-1 (São Paulo) por proximidad y disponibilidad de 11 de los 12 servicios. '
             'Excepción: Amazon Textract se ejecuta en us-east-1.</text>')
    s.append(f'<text x="40" y="1028" font-family="{FUENTE}" font-size="15" fill="#555555">'
             'El flujo no decide: el puntaje de riesgo ordena la cola de revisión y la firma del acto administrativo '
             'corresponde a la persona responsable.</text>')
    s.append(f'<text x="40" y="1070" font-family="{FUENTE}" font-size="15" fill="#555555">'
             'Etiquetas de riesgo: PD = punto de decisión · PH = punto de intervención humana · '
             'Las capas de datos, integración y observabilidad dan soporte a todos los pasos del flujo.</text>')

    s.append('<defs><marker id="punta" markerWidth="7" markerHeight="6" refX="6.5" refY="3" '
             'orient="auto"><path d="M0,0 L7,3 L0,6 z" fill="#8F8F8F"/></marker>'
             '<marker id="punta_verde" markerWidth="7" markerHeight="6" refX="6.5" refY="3" '
             'orient="auto"><path d="M0,0 L7,3 L0,6 z" fill="' + VERDE + '"/></marker></defs></svg>')

    with open("figura_1_arquitectura_aws.svg", "w", encoding="utf-8") as f:
        f.write("\n".join(s))
    subprocess.run(["rsvg-convert", "-f", "png", "-w", "2800", "-b", "white",
                    "figura_1_arquitectura_aws.svg", "-o", "FIGURA_1_arquitectura_ADRES_AWS.png"],
                   check=True)
    print("OK -> FIGURA_1_arquitectura_ADRES_AWS.png")


if __name__ == "__main__":
    main()
