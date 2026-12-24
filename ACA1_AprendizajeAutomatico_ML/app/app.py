"""
ACA 1 - Aprendizaje Automático y Redes Neuronales
Aplicación interactiva de Streamlit: estimación del riesgo de entrega tardía.

El objetivo del modelo es predecir si una orden de comercio electrónico
(Brazilian E-Commerce, dataset público de Olist) se entregará con retraso
respecto de la fecha estimada por el vendedor.

Esta interfaz carga los tres modelos entrenados en el notebook
`notebook/ACA1_Aprendizaje_Automatico.ipynb` y permite simular el
comportamiento del sistema sobre el caso de una orden, sin calcular nada
nuevo: la inferencia se hace en tiempo real sobre el preprocesador guardado.

Ejecución:
    streamlit run app/app.py
"""

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

# --------------------------------------------------------------------------- #
# Rutas
# --------------------------------------------------------------------------- #
RAIZ = Path(__file__).resolve().parent.parent
DIR_MODELOS = RAIZ / "modelos"
DIR_FIGURAS = RAIZ / "figuras"

# --------------------------------------------------------------------------- #
# Configuración de la página
# --------------------------------------------------------------------------- #
st.set_page_config(
    page_title="Riesgo de entrega tardía · ACA 1",
    page_icon="🚚",
    layout="wide",
)

# --------------------------------------------------------------------------- #
# Datos auxiliares: resúmenes, rangos y traducciones de las categorías
# --------------------------------------------------------------------------- #
TRAD_CATEGORIA = {
    "cama_mesa_banho": "Muebles, camas y baño",
    "beleza_saude": "Belleza y salud",
    "esporte_lazer": "Deporte y ocio",
    "informatica_acessorios": "Informática y accesorios",
    "moveis_decoracao": "Muebles y decoración",
    "utilidades_domesticas": "Artículos para el hogar",
    "relogios_presentes": "Relojes y regalos",
    "telefonia": "Telefonía",
    "automotivo": "Automotriz",
    "brinquedos": "Juguetes",
    "cool_stuff": "Nicho «cool_stuff»",
    "ferramentas_jardim": "Herramientas de jardín",
    "otras_categorias": "Otras categorías",
}
TRAD_PAGO = {
    "credit_card": "Tarjeta de crédito",
    "debit_card": "Tarjeta de débito",
    "boleto": "Boleto bancario",
    "voucher": "Voucher",
    "not_defined": "Medio de pago no definido",
}
NOMBRES_ESTADO = {
    "AC": "Acre", "AL": "Alagoas", "AM": "Amazonas", "AP": "Amapá",
    "BA": "Bahía", "CE": "Ceará", "DF": "Distrito Federal", "ES": "Espírito Santo",
    "GO": "Goiás", "MA": "Maranhão", "MG": "Minas Gerais", "MS": "Mato Grosso do Sul",
    "MT": "Mato Grosso", "PA": "Pará", "PB": "Paraíba", "PE": "Pernambuco",
    "PI": "Piauí", "PR": "Paraná", "RJ": "Río de Janeiro", "RN": "Rio Grande do Norte",
    "RO": "Rondônia", "RR": "Roraima", "RS": "Río Grande do Sul", "SC": "Santa Catarina",
    "SE": "Sergipe", "SP": "São Paulo", "TO": "Tocantins", "desconocido": "Sin dato",
}


def _construir_trad_estado_variable():
    """Nombre legible de las variables codificadas en dummies (categoría + valor)."""
    tabla = {}
    for est, texto in NOMBRES_ESTADO.items():
        tabla[f"customer_state_{est}"] = f"Estado del comprador: {texto}"
        tabla[f"seller_state_{est}"] = f"Estado del vendedor: {texto}"
    for valor, texto in TRAD_PAGO.items():
        tabla[f"payment_type_{valor}"] = f"Medio de pago: {texto}"
    for valor, texto in TRAD_CATEGORIA.items():
        tabla[f"product_category_name_{valor}"] = f"Categoría: {texto}"
    return tabla


TRAD_ESTADO_VARIABLE = _construir_trad_estado_variable()

# Nombre legible de cada variable del modelo, para la interfaz
ETIQUETAS = {
    "valor_items": ("Valor total de los productos", "Suma de los precios de los ítems de la orden (R$)."),
    "flete": ("Costo del flete", "Valor cobrado por el envío (R$)."),
    "peso_total": ("Peso total del pedido", "Suma del peso de los productos en gramos."),
    "volumen_total": ("Volumen total del pedido", "Suma del volumen de los productos en cm³."),
    "n_items": ("Número de productos", "Cantidad de líneas de producto en la orden."),
    "n_vendedores": ("Número de vendedores", "Vendedores que participan en la orden."),
    "fotos_prom": ("Fotos por producto", "Promedio de fotografías publicadas en las fichas de producto."),
    "payment_value": ("Valor del pago", "Monto efectivamente pagado por la orden (R$)."),
    "payment_installments": ("Número de cuotas", "Cuotas en que se dividió el pago."),
    "distancia_km": ("Distancia vendedor-comprador", "Distancia en línea recta entre el estado del vendedor y el del comprador (km)."),
    "dias_promesa": ("Días prometidos de entrega", "Días entre la compra y la fecha de entrega estimada por el vendedor. Es la variable de mayor peso."),
    "dias_aprobacion": ("Días hasta la aprobación del pago", "Días entre la compra y la aprobación del pago."),
    "hora": ("Hora de la compra", "Hora local de creación del pedido (0-23)."),
    "dia_semana": ("Día de la semana", "0 = lunes … 6 = domingo."),
    "mes": ("Mes de la compra", "Mes de creación del pedido (1-12)."),
    "es_quinta": ("Semana de quincena", "1 si la compra cae en la semana 13, 14 o 15 del calendario ISO (quincena salaryzo)."),
    "dias_al_viernes": ("Días hasta el viernes", "Días que faltan para el viernes (cierre logístico de la semana)."),
    "retraso_hist_vendedor": ("Proporción histórica de retrasos del vendedor", "Fracción de órdenes previas del mismo vendedor que se entregaron con retraso."),
    "dias_preparacion_vendedor": ("Días medios de preparación del vendedor", "Promedio histórico de días entre la compra y la salida del pedido hacia el transportador."),
    "pedidos_vendedor_14d": ("Pedidos del vendedor en los últimos 14 días", "Volumen reciente de pedidos del mismo vendedor en una ventana de 14 días."),
}
ETIQUETAS_CAT = {
    "product_category_name": ("Categoría del producto", "Categoría principal de la orden (la del producto de mayor precio)."),
    "payment_type": ("Medio de pago", "Medio de pago del pedido principal."),
    "customer_state": ("Estado del comprador", "Estado de Brasil donde se encuentra el comprador."),
    "seller_state": ("Estado del vendedor", "Estado de Brasil donde se encuentra el vendedor."),
}

# Orden de las variables tal como las consume el preprocesador guardado
NUMERICAS = [
    "valor_items", "flete", "peso_total", "volumen_total", "n_items",
    "n_vendedores", "fotos_prom", "payment_value",
    "payment_installments", "distancia_km", "dias_promesa", "dias_aprobacion",
    "hora", "dia_semana", "mes", "es_quinta", "dias_al_viernes",
    "retraso_hist_vendedor", "dias_preparacion_vendedor", "pedidos_vendedor_14d",
]
CATEGORICAS = ["product_category_name", "payment_type", "customer_state", "seller_state"]


# --------------------------------------------------------------------------- #
# Estilo: la paleta y la tipografía siguen el mismo sistema de diseño que la
# interfaz Svelte, de modo que las dos versiones se reconozcan como el mismo
# producto.
# --------------------------------------------------------------------------- #
st.markdown(
    """
    <style>
    /* Tipografía: escala sobre 16 px de base */
    html, body, [class*="css"] { font-family: 'Inter', -apple-system,
        BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; }

    .block-container { padding-top: 2.4rem; padding-bottom: 4rem; max-width: 1400px; }

    /* Encabezado de la aplicación */
    h1 { color: #123a5e; font-weight: 800; letter-spacing: -.02em; font-size: 2.1rem; }
    h2 { color: #123a5e; font-weight: 750; letter-spacing: -.01em; }
    h3 { color: #1c5c8f; font-weight: 700; }

    /* Encabezado gráfico, equivalente al del frontend Svelte */
    .aca1-cabecera {
        background: linear-gradient(135deg, #123a5e 0%, #1c5c8f 100%);
        color: #ffffff; border-radius: 14px; padding: 1.4rem 1.6rem;
        margin-bottom: 1.6rem; border-bottom: 3px solid #2a72ad;
        box-shadow: 0 2px 6px rgba(13,39,64,.18), 0 10px 24px rgba(13,39,64,.12);
    }
    .aca1-cabecera__marca { display: flex; align-items: flex-start; gap: 1rem; }
    .aca1-cabecera__logo {
        display: flex; align-items: center; justify-content: center;
        width: 46px; height: 46px; flex: 0 0 auto; font-size: 22px;
        border-radius: 10px; background: rgba(255,255,255,.14);
        border: 1px solid rgba(255,255,255,.28);
    }
    .aca1-cabecera h1 {
        color: #ffffff; font-size: 1.72rem; font-weight: 800;
        letter-spacing: -.02em; margin: 0 0 .3rem 0;
    }
    .aca1-cabecera p { color: #d5e6f4; font-size: .88rem; margin: 0; max-width: 78ch; }
    .aca1-cabecera__meta {
        color: #ffd9a8 !important; font-weight: 600; font-size: .8rem !important;
        letter-spacing: .03em; margin-top: .35rem !important;
    }

    /* Barra lateral */
    section[data-testid="stSidebar"] { background: #ffffff; }
    section[data-testid="stSidebar"] h2 { font-size: 1.15rem; }

    /* Tarjetas: superficies con sombra suave y borde definido */
    div[data-testid="stVerticalBlockBorderWrapper"] > div {
        border: 1px solid #d7e0e8;
        border-radius: 14px;
        padding: 1.4rem 1.5rem;
        background: #ffffff;
        box-shadow: 0 1px 2px rgba(13,39,64,.06), 0 1px 3px rgba(13,39,64,.08);
    }
    div[data-testid="stVerticalBlockBorderWrapper"]:has(> div > div[data-testid="stImage"])
        > div { background: #ffffff; }

    /* Sliders: control visible y coherente con la paleta */
    div[data-testid="stSlider"] [role="slider"] {
        background: #1c5c8f;
        border: 3px solid #ffffff;
        box-shadow: 0 1px 3px rgba(13,39,64,.28);
    }
    div[data-testid="stSlider"] [data-testid="stTickBarMin"],
    div[data-testid="stSlider"] [data-testid="stTickBarMax"] { font-size: .72rem; color: #7b8b99; }

    /* Etiquetas de los controles */
    label[data-testid="stWidgetLabel"] p { font-size: .86rem; font-weight: 600; color: #17242e; }

    /* Botón principal */
    button[kind="primary"] {
        background: #123a5e; border: none; border-radius: 10px;
        font-weight: 650; padding: .55rem 1.3rem;
        box-shadow: 0 2px 4px rgba(13,39,64,.08), 0 8px 20px rgba(13,39,64,.12);
        transition: background-color .14s ease, transform .14s ease;
    }
    button[kind="primary"]:hover { background: #164b76; }
    button[kind="primary"]:active { transform: translateY(1px); }

    /* Métricas: cifras con jerarquía y borde de estado */
    div[data-testid="stMetric"] {
        background: #ffffff; border: 1px solid #d7e0e8; border-radius: 12px;
        padding: .9rem 1.1rem; box-shadow: 0 1px 3px rgba(13,39,64,.07);
    }
    div[data-testid="stMetricLabel"] p {
        font-size: .68rem; text-transform: uppercase; letter-spacing: .07em;
        color: #7b8b99; font-weight: 700;
    }
    div[data-testid="stMetricValue"] { font-size: 2rem; font-weight: 800; color: #123a5e; }

    /* Tablas: encabezado sobrio y filas alternas */
    div[data-testid="stDataFrame"] { border: 1px solid #d7e0e8; border-radius: 10px; overflow: hidden; }

    /* Pestañas */
    button[data-baseweb="tab"] {
        font-size: .92rem; padding: .6rem .95rem; color: #4a5a68;
        transition: color .14s ease, background-color .14s ease;
    }
    button[data-baseweb="tab"][aria-selected="true"] { color: #123a5e; font-weight: 700; }
    button[data-baseweb="tab"]:hover { background: #f4f7fa; }

    /* Avisos */
    div[data-testid="stAlert"] { border-radius: 10px; border-left-width: 4px; }

    /* Insignia de nivel de riesgo */
    .aca1-insignia {
        display: inline-block; font-size: .8rem; font-weight: 700;
        padding: .18rem .6rem; border-radius: 999px; margin-top: .35rem;
    }
    .aca1-insignia--ok { color: #14603a; background: #e6f4ec; }
    .aca1-insignia--alerta { color: #8a4f00; background: #fdf2e0; }
    .aca1-insignia--peligro { color: #96271b; background: #fcecea; }

    /* Pie */
    .aca1-pie {
        border-top: 1px solid #d7e0e8; padding-top: 1rem; margin-top: 1.5rem;
        font-size: .8rem; color: #7b8b99; line-height: 1.6;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------- #
# Carga de artefactos (se cachea entre sesiones)
# --------------------------------------------------------------------------- #
@st.cache_resource(show_spinner=False)
def cargar_artefactos():
    preprocesador = joblib.load(DIR_MODELOS / "preprocesador.joblib")
    with open(DIR_MODELOS / "mapa_modelos.json", "r", encoding="utf-8") as fh:
        mapa = json.load(fh)
    modelos = {nombre: joblib.load(DIR_MODELOS / f"modelo_{slug}.joblib")
               for nombre, slug in mapa.items()}
    with open(DIR_MODELOS / "resumen.json", "r", encoding="utf-8") as fh:
        resumen = json.load(fh)
    metricas = pd.read_csv(DIR_MODELOS / "metricas_modelos.csv")
    temporal = pd.read_csv(DIR_MODELOS / "validacion_temporal.csv")
    ganancia = pd.read_csv(DIR_MODELOS / "ganancia_acumulada.csv")
    coeficientes = pd.read_csv(DIR_MODELOS / "coeficientes_logistica.csv")
    importancia = pd.read_csv(DIR_MODELOS / "importancia_permutacion.csv", index_col=0)
    importancia.index.name = "variable"
    importancia = importancia.rename(columns={importancia.columns[0]: "importancia"})
    with open(DIR_MODELOS / "rangos_inputs.json", "r", encoding="utf-8") as fh:
        rangos = json.load(fh)
    return (preprocesador, modelos, resumen, metricas, temporal, ganancia,
            coeficientes, importancia, rangos)


def formatear(df, formato, decimales=4):
    """Devuelve una copia del DataFrame con las columnas formateadas para lectura."""
    salida = df.copy()
    for columna, tipo in formato.items():
        if columna not in salida.columns:
            continue
        if tipo == "pct":
            salida[columna] = salida[columna].map(lambda v: f"{v:.2%}")
        elif tipo == "num":
            salida[columna] = salida[columna].map(lambda v: f"{v:.{decimales}f}")
        else:
            salida[columna] = salida[columna].map(str)
    return salida


# --------------------------------------------------------------------------- #
# Encabezado
# --------------------------------------------------------------------------- #
st.markdown(
    """
    <div class="aca1-cabecera">
      <div class="aca1-cabecera__marca">
        <div class="aca1-cabecera__logo">🚚</div>
        <div>
          <h1>Riesgo de entrega tardía en comercio electrónico</h1>
          <p>ACA 1 · Aprendizaje Automático y Redes Neuronales · Comparación de tres modelos
             (regresión logística, bosque aleatorio y red neuronal multicapa) sobre el dataset
             público Brazilian E-Commerce de Olist. Interfaz Streamlit sobre los modelos
             reentrenados por el notebook.</p>
          <p class="aca1-cabecera__meta">CUN · Especialización en Inteligencia Artificial ·
             Docente: Hamilton Rivera Flor</p>
        </div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

preproc, MODELOS, RESUMEN, METRICAS, TEMPORAL, GANANCIA, COEFICIENTES, IMPORTANCIA, RANGOS = cargar_artefactos()

BASE_RATE = float(RESUMEN["base_rate"])
NOMBRE_BASE = "Bosque aleatorio"

# --------------------------------------------------------------------------- #
# Barra lateral: selección de modelo
# --------------------------------------------------------------------------- #
with st.sidebar:
    st.header("Modelo en operación")
    modelo_seleccionado = st.radio(
        "Seleccione el modelo que responde la predicción",
        options=list(MODELOS.keys()),
        index=list(MODELOS.keys()).index(NOMBRE_BASE),
        help="Los tres comparten preprocesamiento y partición. El bosque aleatorio es el "
             "seleccionado por tener el mejor desempeño en el punto de operación elegido "
             "por validación cruzada.",
    )
    umbral = float(RESUMEN["modelos"][modelo_seleccionado]["umbral_operativo"])
    st.markdown(
        f"**Umbral operativo:** {umbral:.2f}  \n"
        f"**Tasa base del fenómeno:** {BASE_RATE:.2%} de las órdenes se entregan con retraso."
    )
    st.divider()
    st.markdown(
        "**Qué significa el resultado**  \n"
        f"• Probabilidad **< {BASE_RATE:.1%}**: por debajo de lo que ocurre sin modelo.  \n"
        f"• Entre **{BASE_RATE:.1%} y 25 %**: riesgo moderado, conviene revisar.  \n"
        "• **> 25 %**: riesgo alto, la orden debería tomar la revisión profunda."
    )
    st.divider()
    st.caption(
        "Modelos reentrenados con el 100 % del corpus para el despliegue. Las métricas "
        "publicadas provienen de la partición 80/20 con umbral calibrado por validación "
        "cruzada fuera de muestra."
    )

# --------------------------------------------------------------------------- #
# Formulario de entrada
# --------------------------------------------------------------------------- #
st.subheader("1. Datos de la orden")
st.caption("Los valores por defecto corresponden a la mediana de la distribución observada en el corpus.")

with st.form("formulario_orden"):
    c1, c2, c3, c4 = st.columns(4)

    def entrada_num(col, clave, tipo="float", step=None, formato=None):
        """Dibuja un control numérico con el rango observado en el corpus."""
        minimo, maximo = RANGOS[clave]["min"], RANGOS[clave]["max"]
        etiqueta, ayuda = ETIQUETAS[clave]
        if tipo == "int":
            valor = col.slider(f"{etiqueta}", int(minimo), int(maximo),
                                int(RANGOS[clave]["mediana"]), 1, help=ayuda)
        else:
            if step is None:
                step = max((maximo - minimo) / 200.0, 0.01)
            valor = col.slider(f"{etiqueta}", float(minimo), float(maximo),
                                float(RANGOS[clave]["mediana"]), step, help=ayuda)
        return valor

    with c1:
        st.markdown("**Operación y logística**")
        valor_items = entrada_num(c1, "valor_items")
        flete = entrada_num(c1, "flete")
        peso_total = entrada_num(c1, "peso_total", "int")
        volumen_total = entrada_num(c1, "volumen_total")
        n_items = entrada_num(c1, "n_items", "int")
        n_vendedores = entrada_num(c1, "n_vendedores", "int")
        fotos_prom = entrada_num(c1, "fotos_prom", "int")
        distancia_km = entrada_num(c1, "distancia_km")

    with c2:
        st.markdown("**Plazos y pago**")
        dias_promesa = entrada_num(c2, "dias_promesa")
        dias_aprobacion = entrada_num(c2, "dias_aprobacion")
        payment_value = entrada_num(c2, "payment_value")
        payment_installments = entrada_num(c2, "payment_installments", "int")
        hora = entrada_num(c2, "hora", "int")
        dia_semana = entrada_num(c2, "dia_semana", "int")
        mes = entrada_num(c2, "mes", "int")

    with c3:
        st.markdown("**Historial del vendedor**")
        retraso_hist = entrada_num(c3, "retraso_hist_vendedor")
        dias_preparacion = entrada_num(c3, "dias_preparacion_vendedor")
        pedidos_14d = entrada_num(c3, "pedidos_vendedor_14d", "int")
        st.markdown("**Calendario**")
        es_quinta = st.selectbox("Semana de quincena", [0, 1],
                                 format_func=lambda v: "Sí (semana 13-15 del calendario ISO)" if v else "No")
        dias_al_viernes = entrada_num(c3, "dias_al_viernes", "int")

    with c4:
        st.markdown("**Geografía y producto**")
        cat_disp = RANGOS["categorias_disponibles"]
        product_category_name = st.selectbox(
            "Categoría del producto", cat_disp["product_category_name"],
            format_func=lambda v: f"{v} · {TRAD_CATEGORIA.get(v, v)}",
            help=ETIQUETAS_CAT["product_category_name"][1])
        payment_type = st.selectbox(
            "Medio de pago", cat_disp["payment_type"],
            format_func=lambda v: f"{v} · {TRAD_PAGO.get(v, v)}",
            help=ETIQUETAS_CAT["payment_type"][1])
        customer_state = st.selectbox(
            "Estado del comprador", cat_disp["customer_state"],
            format_func=lambda v: f"{v} · {NOMBRES_ESTADO.get(v, v)}",
            help=ETIQUETAS_CAT["customer_state"][1])
        seller_state = st.selectbox(
            "Estado del vendedor", cat_disp["seller_state"],
            format_func=lambda v: f"{v} · {NOMBRES_ESTADO.get(v, v)}",
            help=ETIQUETAS_CAT["seller_state"][1])

    enviado = st.form_submit_button("Calcular riesgo de retraso", type="primary")

# --------------------------------------------------------------------------- #
# Predicción
# --------------------------------------------------------------------------- #
if enviado:
    fila = pd.DataFrame([{
        "valor_items": valor_items, "flete": flete, "peso_total": peso_total,
        "volumen_total": volumen_total, "n_items": n_items, "n_vendedores": n_vendedores,
        "fotos_prom": fotos_prom, "payment_value": payment_value,
        "payment_installments": payment_installments, "distancia_km": distancia_km,
        "dias_promesa": dias_promesa, "dias_aprobacion": dias_aprobacion,
        "hora": hora, "dia_semana": dia_semana, "mes": mes,
        "es_quinta": es_quinta, "dias_al_viernes": dias_al_viernes,
        "retraso_hist_vendedor": retraso_hist,
        "dias_preparacion_vendedor": dias_preparacion,
        "pedidos_vendedor_14d": pedidos_14d,
        "product_category_name": product_category_name,
        "payment_type": payment_type,
        "customer_state": customer_state,
        "seller_state": seller_state,
    }])

    matriz = preproc.transform(fila)
    probabilidades = {nombre: float(modelo.predict_proba(matriz)[0, 1])
                      for nombre, modelo in MODELOS.items()}
    prob = probabilidades[modelo_seleccionado]

    st.subheader("2. Resultado de la simulación")
    m1, m2, m3 = st.columns([1.2, 1, 1])

    if prob < BASE_RATE:
        nivel = "🟢 Bajo"
        clase_nivel = "ok"
        accion = ("El riesgo no supera la tasa base del fenómeno: la orden puede seguir el "
                  "flujo ordinario de revisión asistida.")
    elif prob <= 0.25:
        nivel = "🟡 Moderado"
        clase_nivel = "alerta"
        accion = ("Conviene una revisión abreviada antes del despacho: se verifican los campos "
                  "críticos del expediente y se confirma la promesa de entrega con el vendedor.")
    else:
        nivel = "🔴 Alto"
        clase_nivel = "peligro"
        accion = ("La orden debe tomar la revisión profunda antes de radicarse: se valida la "
                  "documentación y se confirma la fecha de entrega con el vendedor.")

    with m1:
        with st.container(border=True):
            st.metric("Probabilidad de entrega tardía", f"{prob:.1%}")
            st.markdown(
                f'<span class="aca1-insignia aca1-insignia--{clase_nivel}">{nivel}</span>',
                unsafe_allow_html=True,
            )
    with m2:
        with st.container(border=True):
            st.metric("Decisión del modelo", "Retraso" if prob >= umbral else "Sin retraso")
            st.caption(f"Umbral operativo: {umbral:.2f}")
    with m3:
        with st.container(border=True):
            st.metric("Comparación con la tasa base", f"{prob - BASE_RATE:+.1%} p.p.")
            st.caption(f"Tasa base: {BASE_RATE:.2%}")

    st.info(accion)

    # La banda de riesgo y el umbral del modelo responden a dos preguntas distintas:
    # el primero ordena el esfuerzo de revisión, el segundo reproduce el punto de
    # operación con el que el modelo fue evaluado. Cuando no coinciden, se dice.
    if prob >= 0.25 and prob < umbral:
        st.warning(
            f"El nivel de riesgo es alto frente a la tasa base, pero la probabilidad "
            f"({prob:.1%}) queda por debajo del umbral operativo del modelo ({umbral:.2f}), "
            "de modo que el modelo no la marca como retraso. La explicación está en el "
            "punto de operación: con una exhaustividad de 42,8 % el modelo prefiere "
            "descartar más casos que revisarlos, y por eso el umbral quedó en 0,49 y no "
            "en 0,50. Si el equipo quiere capturar más retrasos, ese umbral debe "
            "recalibrarse con revisión humana; no se cambia sobre la marcha."
        )

    # Comparación entre los tres modelos
    st.markdown("**Los tres modelos ante la misma orden**")
    tabla_prob = pd.DataFrame({
        "Modelo": list(probabilidades.keys()),
        "Probabilidad de retraso": [f"{v:.2%}" for v in probabilidades.values()],
        "Umbral operativo": [f"{float(RESUMEN['modelos'][m]['umbral_operativo']):.2f}"
                             for m in probabilidades],
        "Decisión": ["Retraso" if probabilidades[m] >= float(RESUMEN["modelos"][m]["umbral_operativo"])
                     else "Sin retraso" for m in probabilidades],
    })
    st.dataframe(tabla_prob, width='stretch', hide_index=True)

    # Interpretación operativa
    st.markdown("**Qué hacer con esta orden**")
    mediana_promesa = RANGOS["dias_promesa"]["mediana"]
    if abs(dias_promesa - mediana_promesa) < 0.5:
        comparacion_promesa = "igual que la mediana del corpus"
    elif dias_promesa > mediana_promesa:
        comparacion_promesa = f"frente a una mediana de {mediana_promesa:.1f} días"
    else:
        comparacion_promesa = f"frente a una mediana de {mediana_promesa:.1f} días"
    st.markdown(
        f"- El modelo **{modelo_seleccionado}** estima **{prob:.1%}** de probabilidad de "
        f"entrega tardía; la línea base del conjunto es {BASE_RATE:.2%}.\n"
        f"- El factor de mayor peso en el modelo es el **plazo prometido de entrega**: en esta "
        f"orden son {dias_promesa:.1f} días, {comparacion_promesa}.\n"
        f"- El historial del vendedor aporta "
        f"{retraso_hist:.1%} de proporción histórica de retrasos, {dias_preparacion:.1f} días "
        f"medios de preparación y {pedidos_14d:.0f} pedidos en los últimos 14 días.\n"
        "- La decisión final de despacho y la comunicación con el prestador siguen siendo "
        "de la persona responsable: el modelo ordena la cola de revisión, no sustituye el juicio."
    )

# --------------------------------------------------------------------------- #
# Pestañas de evidencia
# --------------------------------------------------------------------------- #
st.divider()
st.subheader("3. Evidencia del modelo")

tab1, tab2, tab3, tab4 = st.tabs(
    ["Desempeño comparativo", "Curva ROC y precisión-recall", "Explicabilidad", "Contexto y ganancia"]
)

with tab1:
    st.markdown(
        f"Partición estratificada 80/20 sobre {int(RESUMEN['n_observaciones']):,} órdenes "
        f"({int(RESUMEN['n_train']):,} de entrenamiento y {int(RESUMEN['n_test']):,} de prueba). "
        "El umbral de cada modelo se calibró por validación cruzada fuera de muestra y luego "
        "se aplicó intacto al conjunto de prueba."
    )
    st.dataframe(
        formatear(METRICAS, {
            "modelo": "txt", "accuracy": "num", "balanced_accuracy": "num",
            "precision": "num", "recall": "num", "f1": "num", "roc_auc": "num",
            "umbral_operativo": "num", "segundos_entrenamiento": "num"}).rename(columns={
            "modelo": "Modelo", "accuracy": "Exactitud", "balanced_accuracy": "Exactitud equilibrada",
            "precision": "Precisión", "recall": "Exhaustividad", "f1": "F1",
            "roc_auc": "AUC ROC", "umbral_operativo": "Umbral",
            "segundos_entrenamiento": "Seg. de entrenamiento"}),
        width='stretch', hide_index=True,
    )
    if (DIR_FIGURAS / "fig04_metricas.png").exists():
        st.image(str(DIR_FIGURAS / "fig04_metricas.png"), caption="Figura 4. Comparación de los tres modelos.", width='stretch')

with tab2:
    st.markdown("Curvas ROC y de precisión-recall sobre el conjunto de prueba.")
    if (DIR_FIGURAS / "fig05_roc_pr.png").exists():
        st.image(str(DIR_FIGURAS / "fig05_roc_pr.png"), caption="Figura 5. Curvas ROC y precisión-recall.", width='stretch')
    if (DIR_FIGURAS / "fig08_matriz_confusion.png").exists():
        st.image(str(DIR_FIGURAS / "fig08_matriz_confusion.png"), caption="Figura 8. Matrices de confusión en el punto de operación.", width='stretch')

with tab3:
    st.markdown(
        "Importancia por permutación sobre el conjunto de prueba: cuánto cae el AUC cuando "
        "se desordena una variable y el modelo pierde información."
    )
    if (DIR_FIGURAS / "fig07_permutacion.png").exists():
        st.image(str(DIR_FIGURAS / "fig07_permutacion.png"), caption="Figura 7. Importancia por permutación.", width='stretch')
    st.markdown("**Coeficientes de la regresión logística (modelo interpretable de referencia)**")
    if len(COEFICIENTES):
        coef = COEFICIENTES.copy()
        coef["variable_legible"] = coef["variable"].map(
            lambda v: ETIQUETAS.get(v, (v, ""))[0] if v in ETIQUETAS
            else TRAD_ESTADO_VARIABLE.get(v, v))
        coef["riesgo_relativo"] = np.exp(coef["coeficiente"])
        coef["sentido"] = np.where(coef["coeficiente"] > 0, "Aumenta el riesgo",
                                   "Reduce el riesgo")
        # El orden es por peso absoluto del efecto sobre el logit (mayor impacto primero).
        coef = coef.assign(_impacto=coef["coeficiente"].abs()).sort_values(
            "_impacto", ascending=False)
        coef["coeficiente"] = coef["coeficiente"].map(lambda v: f"{v:+.3f}")
        coef["riesgo_relativo"] = coef["riesgo_relativo"].map(lambda v: f"{v:.3f}")
        st.dataframe(
            coef[["variable_legible", "variable", "coeficiente",
                  "riesgo_relativo", "sentido"]].head(12),
            width='stretch', hide_index=True,
        )
        st.caption(
            "«Riesgo relativo» es el factor por el que se multiplica la probabilidad de "
            "retraso cuando la variable aumenta en una unidad, manteniendo constantes las "
            "demás. Un coeficiente positivo empuja la orden hacia el grupo de riesgo alto."
        )

with tab4:
    st.markdown("**Ganancia acumulada: qué ganancia operativa compra priorizar mejor**")
    st.markdown(
        "Ordenando las órdenes por probabilidad de retraso y revisando primero un "
        "porcentaje del total, este es el porcentaje de retrasos que se captura."
    )
    if (DIR_FIGURAS / "fig09_ganancia.png").exists():
        st.image(str(DIR_FIGURAS / "fig09_ganancia.png"), caption="Figura 9. Ganancia acumulada y lift por decil.", width='stretch')
    st.dataframe(
        formatear(GANANCIA, {
            "segmento": "txt", "pedidos_priorizados_pct": "pct",
            "retrasos_capturados_acum_pct": "pct",
            "tasa_retraso_del_segmento": "pct", "lift": "num"}).rename(columns={
            "segmento": "Decil", "pedidos_priorizados_pct": "Pedidos priorizados",
            "retrasos_capturados_acum_pct": "Retrasos capturados",
            "tasa_retraso_del_segmento": "Tasa de retraso del segmento", "lift": "Lift"}),
        width='stretch', hide_index=True,
    )
    st.markdown("**Validación temporal (entrenamiento 2017 → prueba 2018)**")
    st.caption(
        "El desempeño cae de forma notable al evaluar fuera del período de entrenamiento. "
        "El equipo lo declara como hallazgo: antes de operar el modelo hace falta "
        "recalibrarlo con datos del período de destino."
    )
    st.dataframe(
        formatear(TEMPORAL, {
            "modelo": "txt", "roc_auc_temporal": "num", "f1_temporal": "num",
            "recall_temporal": "num", "precision_temporal": "num"}).rename(columns={
            "modelo": "Modelo", "roc_auc_temporal": "AUC temporal",
            "f1_temporal": "F1 temporal", "recall_temporal": "Exhaustividad temporal",
            "precision_temporal": "Precisión temporal"}),
        width='stretch', hide_index=True,
    )

st.divider()
st.markdown(
    '<div class="aca1-pie">Equipo ACA 1 · Aprendizaje Automático y Redes Neuronales · CUN, '
    "Especialización en Inteligencia Artificial · Los artefactos numéricos que usa esta "
    "interfaz son los que genera el notebook del proyecto; ninguna cifra se calcula de nuevo "
    "aquí. La misma funcionalidad está disponible en la versión de Svelte 5, con los mismos "
    "artefactos.</div>",
    unsafe_allow_html=True,
)
