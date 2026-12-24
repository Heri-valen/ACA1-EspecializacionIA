"""Utilidades para construir el informe en formato APA 7 con python-docx."""
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FUENTE = "Times New Roman"


# --------------------------------------------------------------------------
# Formato base
# --------------------------------------------------------------------------
def documento_base():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.59), Cm(27.94)
    sec.left_margin = sec.right_margin = Cm(2.54)
    sec.top_margin = sec.bottom_margin = Cm(2.54)
    sec.header_distance = Cm(1.27)
    sec.footer_distance = Cm(1.27)

    normal = doc.styles["Normal"]
    normal.font.name = FUENTE
    normal.font.size = Pt(12)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FUENTE)
    pf = normal.paragraph_format
    pf.line_spacing = 2.0
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.first_line_indent = Cm(1.27)
    pf.widow_control = True

    for nombre, size, italic, centrado, antes, despues in [
        ("Heading 1", 12, False, True, 6, 0),
        ("Heading 2", 12, False, False, 6, 0),
        ("Heading 3", 12, True, False, 0, 0),
    ]:
        st = doc.styles[nombre]
        st.font.name = FUENTE
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.italic = italic
        st.font.color.rgb = RGBColor(0, 0, 0)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), FUENTE)
        f = st.paragraph_format
        f.line_spacing = 2.0
        f.space_before = Pt(antes)
        f.space_after = Pt(despues)
        f.first_line_indent = Cm(0)
        f.keep_with_next = True
        f.alignment = WD_ALIGN_PARAGRAPH.CENTER if centrado else WD_ALIGN_PARAGRAPH.LEFT
    return doc


def campo(par, instruccion):
    """Inserta un campo de Word (por ejemplo PAGE) en un parrafo."""
    r = par.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = instruccion
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    txt = OxmlElement("w:t")
    txt.text = "1"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    r._r.append(fld_begin)
    r._r.append(instr)
    r._r.append(fld_sep)
    r._r.append(txt)
    r._r.append(fld_end)


def numeracion_pagina(doc):
    """Numero de pagina arriba a la derecha en todas las secciones."""
    for sec in doc.sections:
        h = sec.header
        p = h.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p.paragraph_format.first_line_indent = Cm(0)
        campo(p, " PAGE ")


def p(doc, texto="", negrita=False, cursiva=False, tam=12, alineacion="just",
      sangria=True, espacio_despues=0, espacio_antes=0, interlineado=2.0,
      izquierda=0, colgante=0, mantener=False, salto=False):
    par = doc.add_paragraph()
    par.paragraph_format.first_line_indent = Cm(1.27 if sangria else 0)
    par.paragraph_format.space_after = Pt(espacio_despues)
    par.paragraph_format.space_before = Pt(espacio_antes)
    par.paragraph_format.line_spacing = interlineado
    par.paragraph_format.keep_with_next = mantener
    if salto:
        par.paragraph_format.page_break_before = True
    if izquierda:
        par.paragraph_format.left_indent = Cm(izquierda)
    if colgante:
        par.paragraph_format.first_line_indent = Cm(-colgante)
    par.alignment = {
        "just": WD_ALIGN_PARAGRAPH.JUSTIFY,
        "left": WD_ALIGN_PARAGRAPH.LEFT,
        "center": WD_ALIGN_PARAGRAPH.CENTER,
        "right": WD_ALIGN_PARAGRAPH.RIGHT,
    }[alineacion]
    if texto:
        run = par.add_run(texto)
        run.bold = negrita
        run.italic = cursiva
        run.font.size = Pt(tam)
        run.font.name = FUENTE
    return par


def heading(doc, texto, nivel=1, salto=False):
    h = doc.add_heading(texto, level=nivel)
    if salto:
        h.paragraph_format.page_break_before = True
    return h


def rico(par, fragmentos, tam=12):
    """Agrega runs con formato: lista de (texto, negrita, cursiva)."""
    for texto, negrita, cursiva in fragmentos:
        run = par.add_run(texto)
        run.bold = negrita
        run.italic = cursiva
        run.font.size = Pt(tam)
        run.font.name = FUENTE
    return par


# --------------------------------------------------------------------------
# Tablas estilo APA
# --------------------------------------------------------------------------
def _borde(cell, lado, sz=8, color="000000", val="single"):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = tcPr.find(qn("w:tcBorders"))
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tcPr.append(borders)
    el = OxmlElement(f"w:{lado}")
    el.set(qn("w:val"), val)
    el.set(qn("w:sz"), str(sz))
    el.set(qn("w:space"), "0")
    el.set(qn("w:color"), color)
    borders.append(el)


def _quitar_bordes(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{lado}")
        el.set(qn("w:val"), "none")
        el.set(qn("w:sz"), "0")
        borders.append(el)
    tblPr.append(borders)


def _sombra(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def _margenes_celda(table, izq=0.06, der=0.06, arr=0.01, abj=0.01):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for lado, val in (("top", arr), ("left", izq), ("bottom", abj), ("right", der)):
        el = OxmlElement(f"w:{lado}")
        el.set(qn("w:w"), str(int(val * 567)))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.append(mar)


def fijar_grid(table, anchos, celdas=True):
    """Fija el ancho de las columnas en tblGrid y, opcionalmente, en cada celda."""
    tbl = table._tbl
    grid = tbl.find(qn("w:tblGrid"))
    if grid is not None:
        cols = grid.findall(qn("w:gridCol"))
        for gc, w in zip(cols, anchos):
            gc.set(qn("w:w"), str(int(round(w * 567))))
    if not celdas:
        return
    for row in table.rows:
        for j, celda in enumerate(row.cells):
            if j < len(anchos):
                celda.width = Cm(anchos[j])


def _repetir_encabezado(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def _no_partir_filas(table):
    for row in table.rows:
        trPr = row._tr.get_or_add_trPr()
        el = OxmlElement("w:cantSplit")
        el.set(qn("w:val"), "true")
        trPr.append(el)


def tabla(doc, encabezado, filas, anchos, tam=9, alineaciones=None,
          negrita_filas=(), primera_col_negrita=False, alto_min=None):
    """Crea una tabla APA: linea superior, bajo el encabezado y al final.

    encabezado: lista de textos (admite None para celda combinada previa)
    filas: lista de listas de textos
    anchos: lista de anchos en cm
    """
    ncols = len(anchos)
    t = doc.add_table(rows=1 + len(filas), cols=ncols)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    t.allow_autofit = False
    _quitar_bordes(t)
    _margenes_celda(t)

    for j, w in enumerate(anchos):
        for row in t.rows:
            row.cells[j].width = Cm(w)

    alineaciones = alineaciones or ["left"] * ncols
    for j, texto in enumerate(encabezado):
        celda = t.rows[0].cells[j]
        celda.width = Cm(anchos[j])
        par = celda.paragraphs[0]
        par.paragraph_format.first_line_indent = Cm(0)
        par.paragraph_format.line_spacing = 1.0
        par.paragraph_format.space_after = Pt(1)
        par.paragraph_format.space_before = Pt(1)
        par.alignment = WD_ALIGN_PARAGRAPH.LEFT if alineaciones[j] == "left" else WD_ALIGN_PARAGRAPH.CENTER
        run = par.add_run(texto)
        run.bold = True
        run.font.size = Pt(tam)
        run.font.name = FUENTE
        _borde(celda, "top", 8)
        if not filas:
            _borde(celda, "bottom", 8)
    _repetir_encabezado(t.rows[0])

    for i, fila in enumerate(filas):
        row = t.rows[i + 1]
        es_negrita = i in negrita_filas or (primera_col_negrita and False)
        for j, texto in enumerate(fila):
            celda = row.cells[j]
            celda.width = Cm(anchos[j])
            par = celda.paragraphs[0]
            par.paragraph_format.first_line_indent = Cm(0)
            par.paragraph_format.line_spacing = 1.0
            par.paragraph_format.space_after = Pt(1)
            par.paragraph_format.space_before = Pt(1)
            par.alignment = WD_ALIGN_PARAGRAPH.LEFT if alineaciones[j] == "left" else WD_ALIGN_PARAGRAPH.CENTER
            run = par.add_run(texto)
            run.font.size = Pt(tam)
            run.font.name = FUENTE
            run.bold = es_negrita
            _borde(celda, "bottom", 8)
    # linea bajo el encabezado
    for celda in t.rows[0].cells:
        _borde(celda, "bottom", 8)
    _no_partir_filas(t)
    fijar_grid(t, anchos)
    return t


def titulo_tabla(doc, numero, titulo):
    """'Tabla N' en negrita y el titulo en cursiva, ambos sobre la tabla."""
    par = doc.add_paragraph()
    par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.space_before = Pt(0)
    par.paragraph_format.space_after = Pt(0)
    par.paragraph_format.line_spacing = 1.0
    par.paragraph_format.keep_with_next = True
    run = par.add_run(f"Tabla {numero}")
    run.bold = True
    run.font.size = Pt(11)
    run.font.name = FUENTE
    par2 = doc.add_paragraph()
    par2.paragraph_format.first_line_indent = Cm(0)
    par2.paragraph_format.space_before = Pt(0)
    par2.paragraph_format.space_after = Pt(2)
    par2.paragraph_format.line_spacing = 1.0
    par2.paragraph_format.keep_with_next = True
    run = par2.add_run(titulo)
    run.italic = True
    run.font.size = Pt(11)
    run.font.name = FUENTE


def nota(doc, texto, tam=9):
    par = doc.add_paragraph()
    par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.space_before = Pt(2)
    par.paragraph_format.space_after = Pt(2)
    par.paragraph_format.line_spacing = 1.0
    par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = par.add_run("Nota. ")
    run.italic = True
    run.font.size = Pt(tam)
    run.font.name = FUENTE
    run2 = par.add_run(texto)
    run2.font.size = Pt(tam)
    run2.font.name = FUENTE
    return par


def titulo_figura(doc, numero, titulo):
    par = doc.add_paragraph()
    par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.space_before = Pt(0)
    par.paragraph_format.space_after = Pt(0)
    par.paragraph_format.line_spacing = 1.0
    par.paragraph_format.keep_with_next = True
    run = par.add_run(f"Figura {numero}")
    run.bold = True
    run.font.size = Pt(12)
    run.font.name = FUENTE
    par2 = doc.add_paragraph()
    par2.paragraph_format.first_line_indent = Cm(0)
    par2.paragraph_format.space_before = Pt(0)
    par2.paragraph_format.space_after = Pt(6)
    par2.paragraph_format.line_spacing = 1.0
    par2.paragraph_format.keep_with_next = True
    run = par2.add_run(titulo)
    run.italic = True
    run.font.size = Pt(11)
    run.font.name = FUENTE


def salto_pagina(doc):
    from docx.enum.text import WD_BREAK
    par = doc.add_paragraph()
    par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.space_after = Pt(0)
    par.add_run().add_break(WD_BREAK.PAGE)


def indice_linea(doc, texto, pagina, nivel=0, tam=11):
    par = doc.add_paragraph()
    par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.left_indent = Cm(0.6 * nivel)
    par.paragraph_format.line_spacing = 1.15
    par.paragraph_format.space_after = Pt(2)
    par.paragraph_format.tab_stops.add_tab_stop(Cm(16.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    run = par.add_run(texto)
    run.font.size = Pt(tam)
    run.font.name = FUENTE
    run.bold = nivel == 0
    par.add_run("\t")
    run2 = par.add_run(str(pagina))
    run2.font.size = Pt(tam)
    run2.font.name = FUENTE
    run2.bold = nivel == 0


# --------------------------------------------------------------------------
# Normalizacion del orden de los hijos XML (Word es estricto con el esquema)
# --------------------------------------------------------------------------
ORDEN = {
    "tblPr": ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize",
              "tblStyleColBandSize", "tblW", "jc", "tblCellSpacing", "tblInd", "tblBorders",
              "shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption", "tblDescription"],
    "trPr": ["cnfStyle", "divId", "gridBefore", "gridAfter", "wBefore", "wAfter", "cantSplit",
             "trHeight", "tblHeader", "tblCellSpacing", "jc", "hidden"],
    "tcPr": ["cnfStyle", "tcW", "gridSpan", "hMerge", "vMerge", "tcBorders", "shd", "noWrap",
             "tcMar", "textDirection", "tcFitText", "vAlign", "hideMark"],
}


def normalizar_orden(doc):
    """Reordena los hijos de tblPr, trPr y tcPr segun el esquema de OOXML."""
    from docx.oxml.ns import qn
    for tag, orden in ORDEN.items():
        for elemento in doc.element.body.iter(qn(f"w:{tag}")):
            hijos = list(elemento)
            def clave(item):
                local = item.tag.split("}")[-1]
                return orden.index(local) if local in orden else len(orden)
            for hijo in sorted(hijos, key=clave):
                elemento.remove(hijo)
                elemento.append(hijo)
