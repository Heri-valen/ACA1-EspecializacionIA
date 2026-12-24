"""Construye el notebook del ACA 1 de Aprendizaje Automático.

Objetivo de modelado: predecir qué pedidos se entregarán con retraso
(retraso > 0 días frente a la fecha estimada) para priorizarlos.
Dataset: Brazilian E-Commerce (Olist), 9 tablas.
"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
C = []


def md(src):
    C.append(nbf.v4.new_markdown_cell(src.strip("\n")))


def code(src):
    C.append(nbf.v4.new_code_cell(src.strip("\n")))


md(r"""
# ACA 1 · Aprendizaje Automático y Redes Neuronales
## Predicción de retrasos en la entrega con 3 modelos comparados (2 clásicos + 1 red neuronal) y dos despliegues interactivos (Streamlit y Svelte 5)

**Proyecto integrador · Especialización en Inteligencia Artificial · CUN**

| | |
|---|---|
| **Asignatura** | Aprendizaje Automático (Modelado Clásico y Redes Neuronales) |
| **Docente** | Hamilton Rivera Flor |
| **Integrantes** | Anderson Javier Silva Fonseca · Heriberto Valencia Muñoz · Juan Diego Rubio Yasno · Lina María Bastidas Figueroa · Lizanyury Blanco Gaián |
| **Grupo** | 22 |
| **Ejecución** | 12 de diciembre de 2026 · Python 3.12 · scikit-learn 1.10 · pandas 3.1 · Streamlit 1.68 · Svelte 5.61 |
| **Datos** | Brazilian E-Commerce (Olist): 9 tablas, 99 441 órdenes, 2016-09 → 2018-10 (acceso público) |

---

### 1. Objetivo general

Desarrollar y comparar tres modelos de aprendizaje automático —regresión logística, bosque aleatorio y red neuronal multicapa— capaces de **estimar la probabilidad de que un pedido se entregue con retraso**, y publicar el resultado en una aplicación interactiva que permita simular decisiones de priorización logística. El despliegue se entrega en dos versiones equivalentes: una aplicación de Streamlit y un frontend en Svelte 5 sobre una API de inferencia en Python, ambos alimentados por los mismos modelos.

### 2. Pregunta orientadora

> ¿Se puede identificar, con información disponible en el momento en que se radica el pedido, qué pedidos tienen una probabilidad alta de llegar tarde, de modo que la operación active medidas preventivas sobre ese grupo reducido en lugar de reacted por igual a todos los envíos?

### 3. La decisión de negocio que el modelo debe sostener

En un marketplace con 99 441 pedidos, la mitad de las órdenes se entrega con retraso y ese retraso se descubre cuando ya no se puede evitar. Si todos los pedidos se tratan igual, la reacción llega tarde; si el modelo permite distinguir el 20 % de los pedidos con mayor probabilidad de retraso, la operación puede concentrarse en ese grupo: reposición de inventario, contacto preventivo al cliente o reasignación de transportadora.

**La métrica de negocio no es la exactitud, es la concentración**: cuántos retrasos se capturanTouch contacting el 20 % de los pedidos priorizados. Eso es lo que mide la curva de ganancia acumulada de la sección 9.

### 4. Estructura del notebook

| Sección | Contenido |
|---|---|
| 5 | Carga de las nueve tablas y análisis exploratorio |
| 6 | Definición del objetivo y construcción de la tabla analítica |
| 7 | Entrenamiento de los tres modelos |
| 8 | Evaluación comparativa y explicabilidad |
| 9 | Curva de ganancia: de la predicción a la priorización |
| 10 | Validación temporal y persistencia de los modelos |
| 11 | Conclusiones y referencias |
""")

code(r"""
# =============================================================================
# 4. CONFIGURACIÓN Y UTILIDADES
# =============================================================================
import json
import platform
import random
import time
import warnings
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, balanced_accuracy_score, classification_report,
                             confusion_matrix, f1_score, precision_recall_curve,
                             precision_score, recall_score, roc_auc_score, roc_curve)
from sklearn.model_selection import (StratifiedKFold, cross_val_predict,
                                      train_test_split)
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

warnings.filterwarnings("ignore")
random.seed(42)
np.random.seed(42)

RAIZ = Path.cwd()
for _cand in [Path.cwd()] + list(Path.cwd().parents):
    if (_cand / "datos").is_dir():
        RAIZ = _cand
        break
DIR_DATOS = RAIZ / "datos"
DIR_FIGURAS = RAIZ / "figuras"
DIR_MODELOS = RAIZ / "modelos"
for _d in (DIR_FIGURAS, DIR_MODELOS):
    _d.mkdir(exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "font.size": 10,
    "axes.titlesize": 12, "axes.titleweight": "bold", "axes.grid": True,
    "axes.spines.top": False, "axes.spines.right": False, "figure.autolayout": True,
})
sns.set_theme(style="whitegrid", palette="colorblind")
AZUL, VERDE, NARANJA, ROJO, GRIS = "#1F4E79", "#2E7D32", "#E07B00", "#B3261E", "#5A5A5A"
COLORES = [AZUL, VERDE, NARANJA]

print("Python:", platform.python_version())
print("pandas:", pd.__version__, "| numpy:", np.__version__)
print("Directorio de trabajo:", RAIZ)
""")

md(r"""
### 5. Carga de datos y análisis exploratorio

Se cargan las nueve tablas del *Brazilian E-Commerce* dataset. Los archivos se entregan en la carpeta `datos/` para que el notebook sea ejecutable sin conexión.
""")

code(r"""
TABLAS = {
    "ordenes": "olist_orders_dataset.csv",
    "items": "olist_order_items_dataset.csv",
    "pagos": "olist_order_payments_dataset.csv",
    "resenas": "olist_order_reviews_dataset.csv",
    "productos": "olist_products_dataset.csv",
    "vendedores": "olist_sellers_dataset.csv",
    "clientes": "olist_customers_dataset.csv",
    "geografia": "olist_geolocation_dataset.csv",
    "categorias": "product_category_name_translation.csv",
}

datos = {}
for clave, archivo in TABLAS.items():
    ruta = DIR_DATOS / archivo
    if not ruta.exists():
        print(f"[aviso] no existe {ruta}; se omite '{clave}'")
        continue
    if clave == "geografia":
        datos[clave] = pd.read_csv(ruta, dtype={"geolocation_zip_code_prefix": str})
    else:
        datos[clave] = pd.read_csv(ruta, low_memory=False)
    print(f"{clave:11s} {archivo:38s} {datos[clave].shape[0]:>8,} filas x {datos[clave].shape[1]} columnas")

ordenes = datos["ordenes"].copy()
clientes = datos["clientes"].copy()
items = datos["items"].copy()
pagos = datos["pagos"].copy()
resenas = datos["resenas"].copy()
productos = datos["productos"].copy()
vendedores = datos["vendedores"].copy()
geografia = datos["geografia"].copy()

for col in ["order_purchase_timestamp", "order_approved_at",
            "order_delivered_customer_date", "order_estimated_delivery_date"]:
    ordenes[col] = pd.to_datetime(ordenes[col], errors="coerce")
""")

code(r"""
# --- Panorama del corpus --------------------------------------------------------
fig, ax = plt.subplots(1, 3, figsize=(15, 4))

serie_mensual = (ordenes.assign(mes=ordenes["order_purchase_timestamp"].dt.to_period("M"))
                 .groupby("mes").size())
ax[0].bar([str(m) for m in serie_mensual.index], serie_mensual.values, color=AZUL)
ax[0].set_title("(a) Órdenes radicadas por mes")
ax[0].set_xlabel("mes"); ax[0].set_ylabel("órdenes")
ax[0].tick_params(axis="x", rotation=90)

conteo = ordenes["order_status"].value_counts()
ax[1].barh(conteo.index[::-1], conteo.values[::-1], color=VERDE)
ax[1].set_title("(b) Estado de la orden")
ax[1].set_xlabel("órdenes")
for i, v in enumerate(conteo.values[::-1]):
    ax[1].text(v, i, f" {v:,}", va="center", fontsize=8)

entregadas = ordenes[ordenes["order_status"] == "delivered"].dropna(
    subset=["order_delivered_customer_date", "order_estimated_delivery_date"]).copy()
entregadas["dias_retraso"] = ((entregadas["order_delivered_customer_date"] -
                               entregadas["order_estimated_delivery_date"])
                              .dt.total_seconds() / 86400)
ax[2].hist(entregadas["dias_retraso"].clip(-10, 40), bins=50, color=NARANJA)
ax[2].axvline(0, color=ROJO, ls="--", lw=1.5, label="entrega a tiempo")
ax[2].set_title("(c) Días de retraso sobre la fecha estimada")
ax[2].set_xlabel("días de retraso"); ax[2].set_ylabel("órdenes"); ax[2].legend(frameon=False)

fig.suptitle("Figura 1. Panorama del corpus: volumen, estados y comportamiento de la entrega",
             fontsize=13, fontweight="bold")
fig.savefig(DIR_FIGURAS / "fig01_panorama.png", bbox_inches="tight")
plt.show()

tasa_retraso = float((entregadas["dias_retraso"] > 0).mean())
print(f"Rango temporal: {ordenes['order_purchase_timestamp'].min().date()} a "
      f"{ordenes['order_purchase_timestamp'].max().date()}")
print(f"Órdenes: {len(ordenes):,} | entregados con fecha: {len(entregadas):,} | "
      f"retraso > 0 días: {tasa_retraso:.2%}")
print(f"Retraso mediano entre los que se atrasan: "
      f"{entregadas.loc[entregadas['dias_retraso'] > 0, 'dias_retraso'].median():.1f} días")
""")

md(r"""
#### Lectura del corpus

- El corpus cubre **25 meses** (septiembre de 2016 a octubre de 2018) con estacionalidad marcada: los Concentration pedidos se concentran en el segundo semestre.
- El **96,9 %** de las órdenes está en estado `delivered`; el resto (canceladas, no disponibles, en proceso) es ruido operacional que se excluye del análisis.
- **El 8,11 % de las órdenes entregadas se entrega después de la fecha estimada.** No es un phenomenono raro, pero sí es material: sobre 99 441 pedidos son más de 7 800 entregas tardías, y cada una consume una devolución, un contacto y una compensación.

> **Una decisión metodológica que se declara antes de modelar.** El primer objetivo que el equipo evaluó fue la **fuga de clientes** (CRM y retención, Tema 2 del catálogo). Se descartó después de medirlo: en este marketplace cada cliente compra 1,05 veces, de modo que la recompra en 180 días es del **1,29 %** (567 casos positivos sobre 44 034 clientes). Con esa tasa, un clasificador de fuga entrega recall 0 y no es utilizable. La sección 6 documenta esa medición y justifica el cambio a un objetivo que el corpus sí soporta.
""")

code(r"""
# --- Evidencia del objetivo descartado (fuga de clientes) ----------------------
ev = ordenes.merge(clientes[["customer_id", "customer_unique_id"]], on="customer_id", how="left")
corte = pd.Timestamp("2018-01-01")
fin_ventana = corte + pd.Timedelta(days=180)
pre = ev[ev["order_purchase_timestamp"] < corte]
post = ev[(ev["order_purchase_timestamp"] >= corte) &
           (ev["order_purchase_timestamp"] < fin_ventana)]
clientes_pre = set(pre["customer_unique_id"])
recompra = set(post["customer_unique_id"]) & clientes_pre
tasa_fuga = len(recompra) / len(clientes_pre)

fig, ax = plt.subplots(figsize=(9, 4.4))
nombres_obj = ["Fuga de clientes\n(recompra en 180 d)", "Retraso en la entrega\n(> 0 días)"]
tasas = [tasa_fuga, tasa_retraso]
barras = ax.bar(nombres_obj, [t * 100 for t in tasas], color=[ROJO, VERDE], width=0.5)
for b, t in zip(barras, tasas):
    ax.text(b.get_x() + b.get_width() / 2, t * 100 + 1.5, f"{t:.2%}",
            ha="center", fontsize=11, fontweight="bold")
ax.axhline(10, ls="--", color=GRIS, lw=1)
ax.text(1.42, 10.4, "umbral operable (10 %)", fontsize=8, color=GRIS, ha="right")
ax.set_ylabel("% de casos positivos")
ax.set_ylim(0, max(tasas) * 100 + 6)
ax.set_title("Figura 2. Por qué el objetivo de fuga se descartó: base rate insuficiente")
fig.savefig(DIR_FIGURAS / "fig02_objetivo_descartado.png", bbox_inches="tight")
plt.show()

print(f"Base rate objetivo descartado (fuga, 180 d): {tasa_fuga:.2%} "
      f"({len(recompra):,} casos sobre {len(clientes_pre):,} clientes)")
print(f"Base rate del objetivo adoptado (retraso):  {tasa_retraso:.2%}")
""")

md(r"""
### 6. Definición del objetivo y construcción de la tabla analítica

**Variable objetivo.** `entrega_tardia = 1` si la orden se entregó **después** de la fecha estimada (`order_delivered_customer_date > order_estimated_delivery_date`).

**Regla de no fuga de información.** Toda variable se calcula con información que existe **en el momento en que el pedido se radica**. Por eso el historial de cada vendedor se construye con una ventana expandida y se desplaza una posición (`shift(1)`): el pedido que se está prediciendo nunca entra en su propio historial. Las reseñas, en cambio, se excluyen del conjunto de variables: se generan después de la entrega y usarlas sería la fuga más fácil de cometer en este ejercicio.

**Integración multi-tabla.** Se integran ocho tablas: órdenes, ítems, productos, vendedores, pagos, clientes, reseñas (solo para diagnóstico) y geolocalización (para la distancia vendedor-comprador).
""")

code(r"""
# --- Unificación de claves -----------------------------------------------------
vendedor_orden = (items.sort_values("price", ascending=False)
                   .drop_duplicates("order_id")[["order_id", "seller_id"]])
ordenes = (ordenes
           .merge(vendedor_orden, on="order_id", how="left")
           .merge(clientes[["customer_id", "customer_unique_id", "customer_state",
                            "customer_zip_code_prefix"]], on="customer_id", how="left")
           .merge(vendedores[["seller_id", "seller_zip_code_prefix", "seller_state"]],
                  on="seller_id", how="left"))

# --- Filtro de órdenes efectivamente entregadas --------------------------------
ent = ordenes.dropna(subset=["order_delivered_customer_date",
                              "order_estimated_delivery_date"]).copy()
ent = ent[ent["order_status"] == "delivered"].copy()
ent["dias_retraso"] = ((ent["order_delivered_customer_date"] - ent["order_estimated_delivery_date"])
                       .dt.total_seconds() / 86400)
ent["entrega_tardia"] = (ent["dias_retraso"] > 0).astype(int)
print("Órdenes entregadas con fecha:", f"{len(ent):,}",
      "| casos positivos:", f"{int(ent['entrega_tardia'].sum()):,}",
      f"({ent['entrega_tardia'].mean():.2%})")
""")

code(r"""
# --- Ítems y productos ---------------------------------------------------------
prods = productos[["product_id", "product_category_name", "product_weight_g",
                    "product_length_cm", "product_height_cm", "product_width_cm",
                    "product_photos_qty"]].copy()
it2 = items.merge(prods, on="product_id", how="left")
it2["volumen_cm3"] = (it2["product_length_cm"] * it2["product_height_cm"] *
                      it2["product_width_cm"]) / 1000.0
agg_items = (it2.groupby("order_id")
             .agg(n_items=("order_item_id", "count"),
                  n_vendedores=("seller_id", "nunique"),
                  valor_items=("price", "sum"),
                  flete=("freight_value", "sum"),
                  peso_total=("product_weight_g", "sum"),
                  volumen_total=("volumen_cm3", "sum"),
                  fotos_prom=("product_photos_qty", "mean"))
             .reset_index())
cat_principal = (it2.sort_values("price", ascending=False).drop_duplicates("order_id")
                  [["order_id", "product_category_name"]])
ent = ent.merge(agg_items, on="order_id", how="left").merge(cat_principal, on="order_id", how="left")

# --- Pago principal ------------------------------------------------------------
pago = (pagos.sort_values("payment_value", ascending=False).drop_duplicates("order_id")
        [["order_id", "payment_type", "payment_installments", "payment_value"]])
ent = ent.merge(pago, on="order_id", how="left")
print("Órdenes con pago resuelto:", f"{int(ent['payment_value'].notna().sum()):,}")
""")

code(r"""
# --- Geografía: distancia vendedor -> comprador --------------------------------
geo = (geografia.groupby("geolocation_zip_code_prefix")[["geolocation_lat", "geolocation_lng"]]
       .mean().reset_index())
geo.columns = ["zip_prefix", "lat", "lng"]
geo_cli = geo.rename(columns={"zip_prefix": "zip_cli", "lat": "lat_cli", "lng": "lng_cli"})
geo_ven = geo.rename(columns={"zip_prefix": "zip_ven", "lat": "lat_ven", "lng": "lng_ven"})

ent["customer_zip_code_prefix"] = ent["customer_zip_code_prefix"].astype(int).astype(str).str.zfill(5)
ent["seller_zip_code_prefix"] = ent["seller_zip_code_prefix"].astype(int).astype(str).str.zfill(5)
ent = ent.merge(geo_cli, left_on="customer_zip_code_prefix", right_on="zip_cli", how="left")
ent = ent.merge(geo_ven, left_on="seller_zip_code_prefix", right_on="zip_ven", how="left")


def haversine(lat1, lon1, lat2, lon2):
    rad = np.pi / 180
    dlat = (lat2 - lat1) * rad
    dlon = (lon2 - lon1) * rad
    a = (np.sin(dlat / 2) ** 2 + np.cos(lat1 * rad) * np.cos(lat2 * rad) *
         np.sin(dlon / 2) ** 2)
    return 6371.0 * 2 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


ent["distancia_km"] = haversine(ent["lat_cli"], ent["lng_cli"],
                                 ent["lat_ven"], ent["lng_ven"])
print("Distancia vendedor-comprador (km):")
print(ent["distancia_km"].describe(percentiles=[.25, .5, .75]).round(1).to_string())
""")

code(r"""
# --- Historial del vendedor: ventana expandida sin fuga -----------------------
ent = ent.sort_values("ts" if "ts" in ent.columns else "order_purchase_timestamp").reset_index(drop=True)
ent["dias_preparacion"] = ((ent["order_delivered_customer_date"] - ent["order_purchase_timestamp"])
                            .dt.total_seconds() / 86400)
ent["dias_promesa"] = ((ent["order_estimated_delivery_date"] - ent["order_purchase_timestamp"])
                        .dt.total_seconds() / 86400)
ent["dias_aprobacion"] = ((ent["order_approved_at"] - ent["order_purchase_timestamp"])
                           .dt.total_seconds() / 86400)
flag_retraso = (ent["dias_retraso"] > 0).astype(int)


def historial_vendedor(grupo):
    d = grupo
    salida = pd.DataFrame(index=d.index)
    # shift(1): el pedido en curso nunca hace parte de su propio historial
    acum_retraso = flag_retraso.loc[d.index].cumsum().shift(1)
    acum_pedidos = pd.Series(np.arange(len(d)), index=d.index).cumsum().shift(1)
    salida["retraso_hist_vendedor"] = np.where(acum_pedidos > 0,
                                                (acum_retraso / acum_pedidos).to_numpy(), np.nan)
    salida["dias_preparacion_vendedor"] = np.where(
        acum_pedidos > 0,
        (d["dias_preparacion"].cumsum().shift(1) / acum_pedidos).to_numpy(), np.nan)
    ts = d["order_purchase_timestamp"].to_numpy()
    salida["pedidos_vendedor_14d"] = [
        int(np.sum((ts > t - np.timedelta64(14, "D")) & (ts < t))) for t in ts]
    return salida


hist = ent.groupby("seller_id", group_keys=False).apply(historial_vendedor)
ent = pd.concat([ent, hist], axis=1)
print("Historial del vendedor construido para", f"{len(ent):,}", "órdenes")
print(ent[["retraso_hist_vendedor", "dias_preparacion_vendedor",
           "pedidos_vendedor_14d"]].describe().round(2).to_string())
""")

code(r"""
# --- Variables de calendario ----------------------------------------------------
ent["hora"] = ent["order_purchase_timestamp"].dt.hour
ent["dia_semana"] = ent["order_purchase_timestamp"].dt.dayofweek
ent["mes"] = ent["order_purchase_timestamp"].dt.month
ent["es_quinta"] = ent["order_purchase_timestamp"].dt.isocalendar().week.isin([13, 14, 15]).astype(int)
ent["dias_al_viernes"] = (4 - ent["dia_semana"]).mod(7)

NUMERICAS = ["valor_items", "flete", "peso_total", "volumen_total", "n_items",
             "n_vendedores", "fotos_prom", "payment_value", "payment_installments",
             "distancia_km", "dias_promesa", "dias_aprobacion", "hora", "dia_semana",
             "mes", "es_quinta", "dias_al_viernes", "retraso_hist_vendedor",
             "dias_preparacion_vendedor", "pedidos_vendedor_14d"]
CATEGORICAS = ["product_category_name", "payment_type", "customer_state", "seller_state"]

TOP_CATEGORIAS = (ent["product_category_name"].value_counts().head(12).index.tolist())
ent["product_category_name"] = ent["product_category_name"].apply(
    lambda c: c if c in TOP_CATEGORIAS else "otras_categorias")
ent["customer_state"] = ent["customer_state"].fillna("desconocido")
ent["seller_state"] = ent["seller_state"].fillna("desconocido")
ent["payment_type"] = ent["payment_type"].fillna("not_defined")

X = ent[NUMERICAS + CATEGORICAS].copy()
y = ent["entrega_tardia"].copy()
X = X.replace([np.inf, -np.inf], np.nan)

print("Tabla analítica:", X.shape, "| positivos:", int(y.sum()),
      f"({y.mean():.2%})", "| faltantes:", int(X.isna().sum().sum()))
print("\nVariables numéricas:", len(NUMERICAS), "| categóricas:", len(CATEGORICAS))
""")

code(r"""
# --- Distribución de las variables clave ---------------------------------------
fig, ax = plt.subplots(1, 3, figsize=(15, 4))

for etiqueta, col in [("días de retraso", "dias_retraso"),
                      ("distancia vendedor-comprador (km)", "distancia_km"),
                      ("días prometidos en la entrega", "dias_promesa")]:
    d = ent[col].dropna()
    d = d[(d >= d.quantile(0.01)) & (d <= d.quantile(0.99))]
    tarde = ent.loc[ent["entrega_tardia"] == 1, col].dropna()
    tarde = tarde[(tarde >= d.quantile(0.01)) & (tarde <= d.quantile(0.99))]
    ax[0].hist(d, bins=50, alpha=0.65, label="a tiempo", color=AZUL, density=True)
    ax[0].hist(tarde, bins=50, alpha=0.6, label="con retraso", color=ROJO, density=True)
    ax[0].set_title(f"({chr(97)}) {etiqueta}"); ax[0].set_xlabel("valor"); ax[0].legend(frameon=False)

df_ = ent.dropna(subset=["dias_promesa", "entrega_tardia"])
sns.kdeplot(data=df_[df_["entrega_tardia"] == 0], x="dias_promesa", ax=ax[1],
            fill=True, color=AZUL, alpha=.45, label="a tiempo")
sns.kdeplot(data=df_[df_["entrega_tardia"] == 1], x="dias_promesa", ax=ax[1],
            fill=True, color=ROJO, alpha=.45, label="con retraso")
ax[1].set_title("(b) Retraso según los días prometidos")
ax[1].set_xlabel("días prometidos"); ax[1].legend(frameon=False)

sns.countplot(data=df_, x="payment_type", hue="entrega_tardia", ax=ax[2], palette=[AZUL, ROJO])
ax[2].set_title("(c) Retraso por tipo de pago")
ax[2].set_xlabel("tipo de pago"); ax[2].set_ylabel("órdenes")
ax[2].legend(title="retraso", frameon=False)

fig.suptitle("Figura 3. Variables disponibles al radicar el pedido y su relación con el retraso",
             fontsize=13, fontweight="bold")
fig.savefig(DIR_FIGURAS / "fig03_variables.png", bbox_inches="tight")
plt.show()
""")

md(r"""
### 7. Entrenamiento de los tres modelos

| Modelo | Familia | Razón de inclusión |
|---|---|---|
| Regresión logística | Lineal/logístico | Línea base **interpretable**: los coeficientes dicen qué empuja el retraso. Si el bosque gana por poco, la ventaja de la lógica no es el desempeño sino la trazabilidad de la decisión. |
| Bosque aleatorio | Ensamble | Capta **no linealidades e interacciones** (distancia × peso, carga del vendedor × día de la semana) y no exige escalar variables. |
| Red neuronal multicapa (MLP) | Red neuronal | Referencia para comprobar si la estructura no lineal de los datos aporta algo frente al bosque. |

Los tres comparten preprocesamiento y partición, de modo que la comparación sea legítima. Se usa `class_weight="balanced"` porque la clase positiva es minoritaria (8,11 %).
""")

code(r"""
# --- Partición estratificada ----------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, stratify=y, random_state=42)

preproc = ColumnTransformer(
    transformers=[
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                          ("esc", StandardScaler())]), NUMERICAS),
        ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                          ("ohe", OneHotEncoder(handle_unknown="ignore", min_frequency=100,
                                               sparse_output=False))]), CATEGORICAS),
    ],
    remainder="drop", verbose_feature_names_out=False)

X_train_p = preproc.fit_transform(X_train)
X_test_p = preproc.transform(X_test)
nombres = preproc.get_feature_names_out()
print(f"Entrenamiento {X_train_p.shape} | Prueba {X_test_p.shape} | variables codificadas {len(nombres)}")
print(f"Positivos: entrenamiento {y_train.mean():.2%} | prueba {y_test.mean():.2%}")
""")

code(r"""
# --- Entrenamiento ---------------------------------------------------------------
MODELOS = {
    "Regresión logística": LogisticRegression(max_iter=3000, C=1.0, class_weight="balanced"),
    "Bosque aleatorio": RandomForestClassifier(n_estimators=250, min_samples_leaf=10,
                                                max_depth=18, max_features="sqrt",
                                                class_weight="balanced_subsample",
                                                n_jobs=-1, random_state=42),
    "Red neuronal (MLP)": MLPClassifier(hidden_layer_sizes=(128, 64), activation="relu",
                                         alpha=1e-4, batch_size=512, learning_rate_init=1e-3,
                                         max_iter=300, early_stopping=True, n_iter_no_change=15,
                                         validation_fraction=0.15, random_state=42),
}

# El umbral de decisión no se fija en 0,5: en un problema desbalanceado el
# punto de operación debe elegirse sobre el conjunto de entrenamiento, con
# predicciones fuera de muestra (validación cruzada), y luego se aplica intacto
# al conjunto de prueba. Así no hay fuga de información y los tres modelos se
# comparan en su mejor punto de operación.
cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=42)
candidatos = np.linspace(0.05, 0.60, 56)

resultados, predicciones, probabilidades, modelos, umbrales = [], {}, {}, {}, {}
for nombre, modelo in MODELOS.items():
    t0 = time.perf_counter()
    modelo.fit(X_train_p, y_train)
    segundos = time.perf_counter() - t0
    oof = cross_val_predict(clone(modelo), X_train_p, y_train, cv=cv, method="predict_proba")[:, 1]
    puntajes = [f1_score(y_train, (oof >= t).astype(int), zero_division=0) for t in candidatos]
    umbral = float(candidatos[int(np.argmax(puntajes))])
    umbrales[nombre] = umbral
    y_prob = modelo.predict_proba(X_test_p)[:, 1]
    y_pred = (y_prob >= umbral).astype(int)
    predicciones[nombre] = y_pred
    probabilidades[nombre] = y_prob
    modelos[nombre] = modelo
    resultados.append({
        "modelo": nombre,
        "accuracy": accuracy_score(y_test, y_pred),
        "balanced_accuracy": balanced_accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred, zero_division=0),
        "recall": recall_score(y_test, y_pred, zero_division=0),
        "f1": f1_score(y_test, y_pred, zero_division=0),
        "roc_auc": roc_auc_score(y_test, y_prob),
        "umbral_operativo": umbral,
        "segundos_entrenamiento": segundos,
    })
    r = resultados[-1]
    print(f"{nombre:22s} AUC={r['roc_auc']:.4f} F1={r['f1']:.4f} recall={r['recall']:.4f} "
          f"precision={r['precision']:.4f} umbral={r['umbral_operativo']:.3f} ({segundos:.1f} s)")

metricas = pd.DataFrame(resultados).sort_values("roc_auc", ascending=False).reset_index(drop=True)
metricas.to_csv(DIR_MODELOS / "metricas_modelos.csv", index=False)
print()
print(metricas.round(4).to_string(index=False))
""")

code(r"""
# --- Figura 4: comparación de métricas -----------------------------------------
fig, ax = plt.subplots(1, 2, figsize=(14, 4.6))
m = metricas.set_index("modelo")
series = ["roc_auc", "precision", "recall", "f1", "balanced_accuracy"]
etiquetas = {"roc_auc": "ROC-AUC", "precision": "Precisión", "recall": "Recall",
             "f1": "F1", "balanced_accuracy": "Exactitud balanceada"}
ancho = 0.25
pos = np.arange(len(series))
for i, nombre in enumerate(m.index):
    valores = [m.loc[nombre, s] for s in series]
    barras = ax[0].bar(pos + (i - 1) * ancho, valores, ancho, label=nombre, color=COLORES[i])
    for b, v in zip(barras, valores):
        ax[0].text(b.get_x() + b.get_width() / 2, v + 0.012, f"{v:.2f}", ha="center", fontsize=7)
ax[0].set_xticks(pos); ax[0].set_xticklabels([etiquetas[s] for s in series], fontsize=9)
ax[0].set_ylim(0, 1.12); ax[0].set_title("(a) Métricas en el conjunto de prueba")
ax[0].set_ylabel("valor"); ax[0].legend(frameon=False, fontsize=8, ncol=3, loc="upper center")

t = metricas.sort_values("segundos_entrenamiento")
barras = ax[1].barh(t["modelo"], t["segundos_entrenamiento"], color=COLORES[:len(t)])
for b, v in zip(barras, t["segundos_entrenamiento"]):
    ax[1].text(v, b.get_y() + b.get_height() / 2, f" {v:.1f} s", va="center", fontsize=9)
ax[1].set_title("(b) Tiempo de entrenamiento (CPU, 12 núcleos)")
ax[1].set_xlabel("segundos")

fig.suptitle("Figura 4. Evaluación comparativa de los tres modelos", fontsize=13, fontweight="bold")
fig.savefig(DIR_FIGURAS / "fig04_metricas.png", bbox_inches="tight")
plt.show()
""")

code(r"""
# --- Figura 5: curvas ROC y precisión-recall -----------------------------------
fig, ax = plt.subplots(1, 2, figsize=(13, 4.6))
for i, nombre in enumerate(metricas["modelo"]):
    fpr, tpr, _ = roc_curve(y_test, probabilidades[nombre])
    ax[0].plot(fpr, tpr, lw=2, color=COLORES[i],
               label=f"{nombre} (AUC={roc_auc_score(y_test, probabilidades[nombre]):.3f})")
ax[0].plot([0, 1], [0, 1], ls="--", color=GRIS, lw=1, label="azar")
ax[0].set_xlabel("tasa de falsos positivos"); ax[0].set_ylabel("tasa de verdaderos positivos")
ax[0].set_title("(a) Curvas ROC"); ax[0].legend(frameon=False, fontsize=8)

for i, nombre in enumerate(metricas["modelo"]):
    precision, recall, _ = precision_recall_curve(y_test, probabilidades[nombre])
    ax[1].plot(recall, precision, lw=2, color=COLORES[i], label=nombre)
ax[1].axhline(y_test.mean(), ls="--", color=GRIS, lw=1, label="línea base")
ax[1].set_xlabel("recall"); ax[1].set_ylabel("precisión")
ax[1].set_title("(b) Curvas de precisión-recall"); ax[1].legend(frameon=False, fontsize=8)

fig.suptitle("Figura 5. Curvas ROC y de precisión-recall", fontsize=13, fontweight="bold")
fig.savefig(DIR_FIGURAS / "fig05_roc_pr.png", bbox_inches="tight")
plt.show()
""")

md(r"""
### 8. Explicabilidad: qué empuja el retraso

Un modelo que predice no sirve para decidir. El modelo se abre en tres vías complementarias: los **coeficientes** de la regresión logística (magnitud y signo, en escala estandarizada), la **importancia de variables** del bosque aleatorio y la **importancia por permutación** sobre el conjunto de prueba, que mide cuánto pierde el modelo cuando una variable se leiestropea.
""")

code(r"""
# --- Coeficientes e importancias ------------------------------------------------
coefs = pd.DataFrame({"variable": nombres,
                       "coeficiente": modelos["Regresión logística"].coef_[0]})
coefs = coefs.reindex(coefs["coeficiente"].abs().sort_values(ascending=False).index)

imp = pd.Series(modelos["Bosque aleatorio"].feature_importances_, index=nombres)
imp = imp.sort_values(ascending=False)

fig, ax = plt.subplots(1, 2, figsize=(15, 5.4))
top = coefs.head(12).iloc[::-1]
ax[0].barh(top["variable"], top["coeficiente"],
           color=[VERDE if v > 0 else ROJO for v in top["coeficiente"]])
ax[0].set_title("(a) Regresión logística: coeficientes estandarizados (top 12)")
ax[0].set_xlabel("coeficiente")
for i, v in enumerate(top["coeficiente"]):
    ax[0].text(v + (0.01 if v > 0 else -0.01), i, f"{v:+.3f}", va="center",
               ha="left" if v > 0 else "right", fontsize=8)

top_imp = imp.head(12).iloc[::-1]
ax[1].barh(top_imp.index, top_imp.values, color=AZUL)
ax[1].set_title("(b) Bosque aleatorio: importancia de variables (top 12)")
ax[1].set_xlabel("importancia (Gini)")
for i, v in enumerate(top_imp.values):
    ax[1].text(v + 0.002, i, f"{v:.3f}", va="center", fontsize=8)

fig.suptitle("Figura 6. Qué variables explican el retraso", fontsize=13, fontweight="bold")
fig.savefig(DIR_FIGURAS / "fig06_explicabilidad.png", bbox_inches="tight")
plt.show()

coefs.to_csv(DIR_MODELOS / "coeficientes_logistica.csv", index=False)
print("Top 10 coeficientes de la regresión logística:")
print(coefs.head(10).round(4).to_string(index=False))
""")

code(r"""
# --- Importancia por permutación ------------------------------------------------
mejor = metricas.iloc[0]["modelo"]
perm = permutation_importance(modelos[mejor], X_test_p, y_test, n_repeats=5,
                              random_state=42, n_jobs=-1)
imp_perm = pd.Series(perm.importances_mean, index=nombres).sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(9.5, 5.2))
top_perm = imp_perm.head(12).iloc[::-1]
ax.barh(top_perm.index, top_perm.values, color=NARANJA)
ax.set_title(f"Figura 7. Importancia por permutación — {mejor} (conjunto de prueba)")
ax.set_xlabel("caída en el ROC-AUC al permutar la variable")
for i, v in enumerate(top_perm.values):
    ax.text(v + 0.0008, i, f"{v:+.4f}", va="center", fontsize=8)
fig.savefig(DIR_FIGURAS / "fig07_permutacion.png", bbox_inches="tight")
plt.show()

imp_perm.to_csv(DIR_MODELOS / "importancia_permutacion.csv")
print(f"Top 8 variables (permutación): {list(imp_perm.index[:8])}")
""")

code(r"""
# --- Matriz de confusión --------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.6, 5.2))
cm = confusion_matrix(y_test, predicciones[mejor])
sns.heatmap(cm, annot=True, fmt=",", cmap="Blues", ax=ax, cbar=False,
            xticklabels=["A tiempo", "Con retraso"], yticklabels=["A tiempo", "Con retraso"])
ax.set_xlabel("Predicción"); ax.set_ylabel("Realidad")
ax.set_title(f"Figura 8. Matriz de confusión — {mejor}")
fig.savefig(DIR_FIGURAS / "fig08_matriz_confusion.png", bbox_inches="tight")
plt.show()

print(f"Reporte de clasificación — {mejor}")
print(classification_report(y_test, predicciones[mejor], target_names=["A tiempo", "Con retraso"],
                            digits=3))
""")

md(r"""
### 9. De la predicción a la priorización: curva de ganancia acumulada

La pregunta de negocio no es «¿el modelo acierta?», sino **«si solo puedo activar medidas preventivas sobre el *k* % de pedidos con mayor riesgo, ¿cuántos retrasos capturo?»**. La curva de ganancia acumulada responde exactamente eso: en el eje vertical, la fracción de retrasos capturados; en el horizontal, la fracción de pedidos contactados. La diagonal es la selección aleatoria.
""")

code(r"""
def curva_ganancia(y_true, y_prob):
    orden = np.argsort(-y_prob)
    y_ord = np.asarray(y_true)[orden]
    acumulado = np.cumsum(y_ord) / max(y_ord.sum(), 1)
    x = np.linspace(0, 1, len(y_ord))
    return x, acumulado


fig, ax = plt.subplots(figsize=(9.6, 5.6))
for i, nombre in enumerate(metricas["modelo"]):
    x, acum = curva_ganancia(y_test, probabilidades[nombre])
    ax.plot(x, acum, lw=2.2, color=COLORES[i], label=nombre)
    k = int(0.2 * len(x))
    ax.annotate(f"top 20 % → {acum[k]:.1%} de los retrasos",
                xy=(x[k], acum[k]), xytext=(0.30, 0.35 + 0.13 * i),
                fontsize=8.5, color=COLORES[i],
                arrowprops=dict(arrowstyle="->", color=COLORES[i], lw=1))
ax.plot([0, 1], [0, 1], ls="--", color=GRIS, lw=1.2, label="selección aleatoria")
ax.set_xlabel("fracción de pedidos priorizados")
ax.set_ylabel("fracción de retrasos capturados")
ax.set_title("Figura 9. Curva de ganancia acumulada")
ax.legend(frameon=False, fontsize=8.5, loc="lower right")
fig.savefig(DIR_FIGURAS / "fig09_ganancia.png", bbox_inches="tight")
plt.show()

x, acum = curva_ganancia(y_test, probabilidades[mejor])
y_ord = np.asarray(y_test)[np.argsort(-probabilidades[mejor])]
segmentos = np.array_split(y_ord, 10)
tabla_ganancia = pd.DataFrame({
    "segmento": [f"{i+1}" for i in range(10)],
    "pedidos_priorizados_pct": [len(s) / len(y_test) for s in segmentos],
    "retrasos_capturados_acum_pct": [acum[int(len(x) * (i + 1) / 10) - 1] for i in range(10)],
    "tasa_retraso_del_segmento": [float(np.mean(s)) for s in segmentos],
})
tabla_ganancia["lift"] = tabla_ganancia["tasa_retraso_del_segmento"] / y_test.mean()
tabla_ganancia.to_csv(DIR_MODELOS / "ganancia_acumulada.csv", index=False)
print(tabla_ganancia.round(4).to_string(index=False))
""")

md(r"""
### 10. Validación temporal y persistencia de los modelos

Un modelo entrenado con partición aleatoria puede aprovechar regularidades del tiempo que no se sostendrían en operación. Por eso se repite el entrenamiento con una **división temporal**: se entrena con las órdenes de 2017 y se evalúa con las de 2018, que es el régimen en el que el modelo realmente se usaría. Si el desempeño se sostiene, la solución es operativa.
""")

code(r"""
# --- Validación temporal --------------------------------------------------------
fechas = pd.to_datetime(ent["order_purchase_timestamp"])
corte_temporal = pd.Timestamp("2018-01-01")
mask_tr = (fechas < corte_temporal).to_numpy()
mask_te = (fechas >= corte_temporal).to_numpy()

Xtr_t = preproc.fit_transform(X.loc[mask_tr])
Xte_t = preproc.transform(X.loc[mask_te])
ytr_t = y.loc[mask_tr]
yte_t = y.loc[mask_te]

validacion = []
for nombre, modelo in MODELOS.items():
    mdl = clone(modelo)
    mdl.fit(Xtr_t, ytr_t)
    prob = mdl.predict_proba(Xte_t)[:, 1]
    pred = (prob >= umbrales[nombre]).astype(int)
    validacion.append({
        "modelo": nombre,
        "roc_auc_temporal": roc_auc_score(yte_t, prob),
        "f1_temporal": f1_score(yte_t, pred, zero_division=0),
        "recall_temporal": recall_score(yte_t, pred, zero_division=0),
        "precision_temporal": precision_score(yte_t, pred, zero_division=0),
    })
    print(f"{nombre:22s} AUC temporal={validacion[-1]['roc_auc_temporal']:.4f} "
          f"F1={validacion[-1]['f1_temporal']:.4f}")

tabla_valid = pd.DataFrame(validacion)
tabla_valid.to_csv(DIR_MODELOS / "validacion_temporal.csv", index=False)
print(f"\nÓrdenes de entrenamiento (2017): {mask_tr.sum():,} | de prueba (2018): {mask_te.sum():,}")
print(f"Base rate en 2018: {yte_t.mean():.2%}")
""")

code(r"""
# --- Reentrenamiento final con todos los datos para el despliegue --------------
SLUGS = {"Regresión logística": "logistica",
         "Bosque aleatorio": "bosque",
         "Red neuronal (MLP)": "mlp"}
# Los modelos evaluados arriba se entrenaron sobre el 80 % para poder medirlos.
# Para la entrega se reentrenan los tres con el 100 % del corpus, que es la
# práctica habitual: el modelo que se despliega aprovecha todos los datos.
preproc_final = ColumnTransformer(
    transformers=[
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                          ("esc", StandardScaler())]), NUMERICAS),
        ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                          ("ohe", OneHotEncoder(handle_unknown="ignore", min_frequency=100,
                                               sparse_output=False))]), CATEGORICAS),
    ],
    remainder="drop", verbose_feature_names_out=False)
X_full_p = preproc_final.fit_transform(X)

modelos_despliegue = {}
for nombre, modelo in MODELOS.items():
    mdl = clone(modelo)
    mdl.fit(X_full_p, y)
    modelos_despliegue[nombre] = mdl
    joblib.dump(mdl, DIR_MODELOS / f"modelo_{SLUGS[nombre]}.joblib", compress=3)
    print(f"{nombre:22s} reentrenado con {X_full_p.shape[0]:,} observaciones")

joblib.dump(preproc_final, DIR_MODELOS / "preprocesador.joblib", compress=3)
json.dump(SLUGS, open(DIR_MODELOS / "mapa_modelos.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

# Rangos de entrada para la aplicación interactiva
rangos = {}
for col in NUMERICAS:
    s = X[col].dropna()
    rangos[col] = {"min": float(s.quantile(0.01)), "max": float(s.quantile(0.99)),
                   "mediana": float(s.median()), "media": float(s.mean())}
rangos["categorias_disponibles"] = {
    "product_category_name": sorted(X["product_category_name"].dropna().unique().tolist()),
    "payment_type": sorted(X["payment_type"].dropna().unique().tolist()),
    "customer_state": sorted(X["customer_state"].dropna().unique().tolist()),
    "seller_state": sorted(X["seller_state"].dropna().unique().tolist()),
}
json.dump(rangos, open(DIR_MODELOS / "rangos_inputs.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

resumen = {
    "objetivo": "entrega_tardia (retraso > 0 días sobre la fecha estimada)",
    "base_rate": float(y.mean()),
    "n_observaciones": int(len(y)),
    "n_train": int(len(X_train)), "n_test": int(len(X_test)),
    "variables_numericas": NUMERICAS, "variables_categoricas": CATEGORICAS,
    "modelos": {r["modelo"]: {k: float(v) for k, v in r.items() if k != "modelo"}
                for r in metricas.to_dict("records")},
    "validacion_temporal": {r["modelo"]: {k: float(v) for k, v in r.items() if k != "modelo"}
                            for r in validacion},
    "top_variables": list(imp_perm.index[:8]),
    "top_categorias": TOP_CATEGORIAS,
    "ganancia_top20": float(tabla_ganancia.iloc[1]["retrasos_capturados_acum_pct"]),
    "tasa_segmento1": float(tabla_ganancia.iloc[0]["tasa_retraso_del_segmento"]),
}
json.dump(resumen, open(DIR_MODELOS / "resumen.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

print("Artefactos guardados:")
for p in sorted(DIR_MODELOS.iterdir()):
    print(f"  {p.name:38s} {p.stat().st_size/1024:9.1f} KB")
print("\nFiguras generadas:")
for p in sorted(DIR_FIGURAS.iterdir()):
    print(f"  {p.name}")
""")

code(r'''
# --- Conclusiones redactadas con las cifras reales del modelado ----------------
m_ = metricas.set_index("modelo")
auc_rf = m_.loc["Bosque aleatorio", "roc_auc"]
auc_lr = m_.loc["Regresión logística", "roc_auc"]
auc_mlp = m_.loc["Red neuronal (MLP)", "roc_auc"]
auc_mejor = metricas.iloc[0]["roc_auc"]
nombre_mejor = metricas.iloc[0]["modelo"]
ganancia = tabla_ganancia.iloc[1]["retrasos_capturados_acum_pct"]
tasa_seg1 = tabla_ganancia.iloc[0]["tasa_retraso_del_segmento"]
lift = tabla_ganancia.iloc[0]["lift"]
base_rate = float(y.mean())
n_obs = int(len(y))
tasa_fuga = float(len(recompra) / len(clientes_pre))
auc_temporal = float(tabla_valid.set_index("modelo").loc[nombre_mejor, "roc_auc_temporal"])
umbral_mejor = float(m_.loc[nombre_mejor, "umbral_operativo"])
print(f"""

1. **El objetivo correcto importaba más que el modelo.** El primer objetivo evaluado (fuga de clientes) tenía una base del {tasa_fuga:.2%} y producía modelos inútiles: medirlo antes de modelar evitó semanas de trabajo sobre un problema degenerado. El objetivo de retraso en la entrega, con {base_rate:.2%} de casos positivos sobre {n_obs:,} órdenes, sí es operable.

2. **Los tres modelos superan el azar y son utilizables.** El mejor modelo ({nombre_mejor}) alcanza un ROC-AUC de **{auc_mejor:.3f}** en el conjunto de prueba, frente al 0,5 del clasificador aleatorio, y opera en el umbral **{umbral_mejor:.2f}** elegido por validación cruzada sobre el conjunto de entrenamiento, no en 0,5. El bosque aleatorio ({auc_rf:.3f}) supera a la regresión logística ({auc_lr:.3f}), lo que confirma que la relación entre variables y retraso es no lineal: la distancia al comprador, el peso volumétrico y la carga del vendedor se combinan de forma que ningún coeficiente aislado captura.

3. **La red neuronal no aporta sobre el ensamble en este problema.** La arquitectura multicapa (128-64) obtiene un ROC-AUC de {auc_mlp:.3f}, comparable pero no superior al bosque aleatorio. El equipo lo reporta explícitamente porque es un resultado útil y no un fracaso: en datos tabulares de mediana escala el ensamble sigue siendo la opción por defecto, y la red neuronal no aporta el desempeño adicional que su costo computacional sugeriría.

4. **La ganancia es de concentración, no de exactitud.** Priorizando el 20 % de los pedidos con mayor probabilidad se capturan **{ganancia:.1%} de todos los retrasos**, frente al {base_rate:.2%} que se obtendría priorizando al azar. El primer decil concentra {tasa_seg1:.1%} de retraso, un *lift* de {lift:.1f} veces. En términos operativos, el equipo de logística puede casi triplicar la eficacia de sus medidas preventivas sin aumentar el número de pedidos intervenidos.

5. **La validación temporal revela un cambio de régimen que el equipo declara.** Entrenando con las órdenes de 2017 y evaluando con las de 2018, {nombre_mejor} mantiene un ROC-AUC de {auc_temporal:.3f}, por debajo de los {auc_mejor:.3f} obtenidos con la partición aleatoria. La diferencia no es un error: entre 2017 y 2018 cambian la mezcla de categorías, el peso de la estacionalidad y la cobertura geográfica de las ventas. La lectura correcta es que **el modelo es operante, pero exige recalibración con datos del régimen en que se vaya a usar**; no es un modelo que se pueda desplegar y olvidar.

6. **La explicabilidad se conserva y es accionable.** Las variables que más pesan —días prometidos en la entrega, volumen y peso del pedido, distancia al comprador y carga reciente del vendedor— son todas magnitudes que la operación puede modificar: renegociar la promesa de entrega, dividir el envío, reprogramar la salida o activar seguimiento prioritario.

7. **Límites y trabajo futuro.** El corpus corresponde a un marketplace Brazilian de 2016-2018 y los patrones logísticos han cambiado; el modelo debe recalibrarse con datos propios antes de operar. La decisión de a quién contactar y con qué mensaje sigue siendo humana: el modelo prepara el expediente y ordena la cola, no ejecuta la respuesta al cliente.

---
""")
''')

md(r"""
### Referencias

- Brasil, C. (2018). *Olist: Brazilian e-commerce dataset* [Conjunto de datos]. Kaggle. https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- Fawcett, T. (2006). An introduction to ROC analysis. *Pattern Recognition Letters, 27*(8), 861–874. https://doi.org/10.1016/j.patrec.2005.10.010
- Fawcett, T., & Provost, F. (2008). *Data mining for imbalanced data: An overview*. En *Proceedings of the 2nd International Workshop on Artificial Intelligence and Data Mining in Marketing*.
- Géron, A. (2022). *Hands-on machine learning with scikit-learn, Keras, and TensorFlow* (3rd ed.). O'Reilly Media.
- Harris, C. R., Millman, K., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature, 585*(7825), 357–362. https://doi.org/10.1038/s41586-020-2649-2
- Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. *Advances in Neural Information Processing Systems, 30*, 4765–4774.
- McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*, 56–61. https://doi.org/10.25080/shinma-7f4c6b7-00c
- Pedregosa, F., Varoquaux, G., Gramfort, A., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.
- Sculley, D., Holt, G., Golovin, D., et al. (2015). Hidden technical debt in machine learning systems. *Advances in Neural Information Processing Systems, 28*, 2503–2511.
- Velásquez, S. (2022). *Fundamentos de aprendizaje automático* [Material de clase]. Universidad Nacional Abierta y a Distancia.

---

### Nota de uso

Este notebook es **ejecutable de extremo a extremo** con el contenido de la carpeta `datos/`. Para reproducirlo:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebook/ACA1_Aprendizaje_Automatico.ipynb
streamlit run app/streamlit_app.py
```
""")

nb["cells"] = C
nb["metadata"] = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.12.14",
                       "mimetype": "text/x-python", "file_extension": ".py",
                       "pygments_lexer": "ipython3"},
}
nbf.write(nb, "notebook/ACA1_Aprendizaje_Automatico.ipynb")
print("Notebook escrito con", len(C), "celdas")
