"""Prototipo: verifica viabilidad del objetivo 'retraso en la entrega' y de las features."""
import time

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, recall_score, precision_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

D = "datos/"
o = pd.read_csv(D + "olist_orders_dataset.csv")
c = pd.read_csv(D + "olist_customers_dataset.csv")
it = pd.read_csv(D + "olist_order_items_dataset.csv")
pr = pd.read_csv(D + "olist_products_dataset.csv")
pg = pd.read_csv(D + "olist_order_payments_dataset.csv")
se = pd.read_csv(D + "olist_sellers_dataset.csv")

o["ts"] = pd.to_datetime(o["order_purchase_timestamp"], errors="coerce")
o["entrega"] = pd.to_datetime(o["order_delivered_customer_date"], errors="coerce")
o["estimada"] = pd.to_datetime(o["order_estimated_delivery_date"], errors="coerce")
o["order_approved_at"] = pd.to_datetime(o["order_approved_at"], errors="coerce")
o = o.merge(c[["customer_id", "customer_unique_id", "customer_state", "customer_zip_code_prefix"]],
            on="customer_id", how="left")
# El vendedor principal de cada orden es el de mayor valor en sus ítems.
vendedor_orden = (it.sort_values("price", ascending=False)
                   .drop_duplicates("order_id")[["order_id", "seller_id"]])
o = o.merge(vendedor_orden, on="order_id", how="left")
o = o.merge(se[["seller_id", "seller_zip_code_prefix", "seller_state"]], on="seller_id", how="left")

print("órdenes:", len(o))
ent = o.dropna(subset=["entrega", "estimada"]).copy()
ent["dias_retraso"] = (ent["entrega"] - ent["estimada"]).dt.total_seconds() / 86400
ent = ent[ent["order_status"] == "delivered"].copy()
ent["tardio"] = (ent["dias_retraso"] > 0).astype(int)
print("órdenes entregadas con fecha:", len(ent), "| tasa de retraso:", f"{ent['tardio'].mean():.2%}")

# --- ítems y productos ---
prods = pr[["product_id", "product_category_name", "product_weight_g", "product_length_cm",
             "product_height_cm", "product_width_cm", "product_photos_qty"]]
it2 = it.merge(prods, on="product_id", how="left")
it2["volumen"] = (it2["product_length_cm"] * it2["product_height_cm"] * it2["product_width_cm"]) / 1000.0
agg = it2.groupby("order_id").agg(
    n_items=("order_item_id", "count"), valor_items=("price", "sum"),
    flete=("freight_value", "sum"), peso_total=("product_weight_g", "sum"),
    volumen_total=("volumen", "sum"), fotos_prom=("product_photos_qty", "mean"),
    n_vendedores=("seller_id", "nunique")).reset_index()
cat = (it2.sort_values("price", ascending=False).drop_duplicates("order_id")
       [["order_id", "product_category_name"]])
ent = ent.merge(agg, on="order_id", how="left").merge(cat, on="order_id", how="left")

# --- pago ---
pg2 = pg.sort_values("payment_value", ascending=False).drop_duplicates("order_id")
ent = ent.merge(pg2[["order_id", "payment_type", "payment_installments", "payment_value"]],
                on="order_id", how="left")

# --- volumen acumulado del vendedor (presión de carga) ---
ventas = it.groupby("seller_id")["order_id"].nunique()
ent["n_ventas_vendedor"] = ent["seller_id"].map(ventas)
ent["carga_vendedor"] = ent["seller_id"].map(ventas) / ventas.mean()

# --- señal temporal ---
ent["dias_promesa"] = (ent["estimada"] - ent["ts"]).dt.total_seconds()/86400
ent["dias_aprobacion"] = (ent["order_approved_at"] - ent["ts"]).dt.total_seconds()/86400
ent["hora"] = ent["ts"].dt.hour
ent["dia_semana"] = ent["ts"].dt.dayofweek
ent["mes"] = ent["ts"].dt.month
ent["es_quinta"] = ent["ts"].dt.isocalendar().week.isin([13, 14, 15]).astype(int)
ent["dias_al_viernes"] = (4 - ent["dia_semana"]).mod(7)

NUM = ["valor_items", "flete", "peso_total", "volumen_total", "n_items", "fotos_prom",
       "payment_value", "payment_installments", "n_vendedores", "n_ventas_vendedor",
       "carga_vendedor", "hora", "dia_semana", "mes", "es_quinta", "dias_al_viernes", "dias_promesa", "dias_aprobacion",
       "distancia_km", "retraso_hist_vendedor", "dias_preparacion_vendedor",
       "pedidos_vendedor_14d"]
CAT = ["product_category_name", "payment_type", "customer_state", "seller_state"]

# --- geografía: distancia vendedor -> comprador --------------------------------
geo = pd.read_csv(D + "olist_geolocation_dataset.csv", dtype={"geolocation_zip_code_prefix": str})
geo["geolocation_zip_code_prefix"] = geo["geolocation_zip_code_prefix"].str.strip()
geo = (geo.groupby("geolocation_zip_code_prefix")[["geolocation_lat", "geolocation_lng"]]
       .mean().reset_index())
geo.columns = ["zip_prefix", "lat", "lng"]
ent["customer_zip_code_prefix"] = ent["customer_zip_code_prefix"].astype(int).astype(str).str.zfill(5)
ent["seller_zip_code_prefix"] = ent["seller_zip_code_prefix"].astype(int).astype(str).str.zfill(5)
geo_cli = geo.rename(columns={"zip_prefix": "zip_cli", "lat": "lat_cli", "lng": "lng_cli"})
geo_ven = geo.rename(columns={"zip_prefix": "zip_ven", "lat": "lat_ven", "lng": "lng_ven"})
ent = ent.merge(geo_cli, left_on="customer_zip_code_prefix", right_on="zip_cli", how="left")
ent = ent.merge(geo_ven, left_on="seller_zip_code_prefix", right_on="zip_ven", how="left")


def haversine(lat1, lon1, lat2, lon2):
    rad = np.pi / 180
    dlat = (lat2 - lat1) * rad
    dlon = (lon2 - lon1) * rad
    a = (np.sin(dlat / 2) ** 2 + np.cos(lat1 * rad) * np.cos(lat2 * rad) * np.sin(dlon / 2) ** 2)
    return 6371.0 * 2 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


ent["distancia_km"] = haversine(ent["lat_cli"], ent["lng_cli"], ent["lat_ven"], ent["lng_ven"])

# --- historial del vendedor calculado solo con pedidos anteriores --------------
ent = ent.sort_values("ts").reset_index(drop=True)
ent["dias_preparacion"] = (ent["entrega"] - ent["ts"]).dt.total_seconds() / 86400
retraso_flag = (ent["dias_retraso"] > 0).astype(int)


def historial_vendedor(grupo):
    d = grupo.copy()
    salida = pd.DataFrame(index=d.index)
    # expansion: historial acumulado shifted para no usar el propio pedido
    acum_retraso = retraso_flag.loc[d.index].cumsum().shift(1)
    acum_pedidos = pd.Series(np.arange(len(d)), index=d.index).cumsum().shift(1)
    salida["retraso_hist_vendedor"] = np.where(acum_pedidos > 0,
                                               (acum_retraso / acum_pedidos).to_numpy(), np.nan)
    prep = np.where(acum_pedidos > 0,
                     (d["dias_preparacion"].cumsum().shift(1) / acum_pedidos).to_numpy(), np.nan)
    salida["dias_preparacion_vendedor"] = prep
    # carga del vendedor en los 14 días previos
    ts = d["ts"].to_numpy()
    salida["pedidos_vendedor_14d"] = [
        int(np.sum((ts > t - np.timedelta64(14, "D")) & (ts < t))) for t in ts
    ]
    return salida


hist = ent.groupby("seller_id", group_keys=False).apply(historial_vendedor)
ent = pd.concat([ent, hist], axis=1)
print("features con historia:", ent[["distancia_km", "retraso_hist_vendedor",
                                     "dias_preparacion_vendedor", "pedidos_vendedor_14d"]].describe().round(2).to_string())

X = ent[NUM + CAT]
y = ent["tardio"]
X = X.replace([np.inf, -np.inf], np.nan)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
pre = ColumnTransformer([
    ("num", Pipeline([("i", SimpleImputer(strategy="median")), ("s", StandardScaler())]), NUM),
    ("cat", Pipeline([("i", SimpleImputer(strategy="most_frequent")),
                      ("o", OneHotEncoder(handle_unknown="ignore", min_frequency=100,
                                         sparse_output=False))]), CAT),
])
pre.fit(Xtr)
for nombre, m in [("LR", LogisticRegression(max_iter=3000, class_weight="balanced")),
                  ("RF", RandomForestClassifier(n_estimators=300, min_samples_leaf=10,
                                               class_weight="balanced_subsample",
                                               n_jobs=-1, random_state=42))]:
    t0 = time.perf_counter()
    m.fit(pre.transform(Xtr), ytr)
    p = m.predict_proba(pre.transform(Xte))[:, 1]
    pred = (p >= 0.5).astype(int)
    print(f"{nombre}: AUC={roc_auc_score(yte, p):.4f} F1={f1_score(yte, pred):.4f} "
          f"recall={recall_score(yte, pred):.4f} prec={precision_score(yte, pred):.4f} "
          f"({time.perf_counter()-t0:.1f}s)")
    orden = np.argsort(-p)
    top = int(0.2 * len(yte))
    print(f"     top 20% por probabilidad: {yte.to_numpy()[orden[:top]].mean():.3%} "
          f"de retraso vs {yte.mean():.3%} base")
