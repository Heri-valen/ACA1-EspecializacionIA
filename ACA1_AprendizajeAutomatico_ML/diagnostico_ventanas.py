"""Explora ventanas temporales para la variable objetivo (diagnóstico previo)."""
import pandas as pd
import numpy as np

D = "datos/"
o = pd.read_csv(D + "olist_orders_dataset.csv")
c = pd.read_csv(D + "olist_customers_dataset.csv")
o["ts"] = pd.to_datetime(o["order_purchase_timestamp"], errors="coerce")
o = o.merge(c[["customer_id", "customer_unique_id"]], on="customer_id", how="left")

print("=== órdenes por mes ===")
m = o.groupby(o["ts"].dt.to_period("M")).size()
for k, v in m.items():
    print(f"  {k}  {v:>7,}")

print("\n=== cohorte de clientes activos antes de cada corte y recompra en 180 días ===")
for corte in ["2017-01-01", "2017-04-01", "2017-07-01", "2017-10-01", "2018-01-01"]:
    corte = pd.Timestamp(corte)
    pre = o[o["ts"] < corte]
    if pre.empty:
        continue
    for ventana in [180, 365]:
        fin = corte + pd.Timedelta(days=ventana)
        post = o[(o["ts"] >= corte) & (o["ts"] < fin)]
        if post.empty:
            print(f"corte {corte.date()} ventana {ventana}d: sin órdenes en la ventana")
            continue
        clientes = set(pre["customer_unique_id"])
        recompran = set(post["customer_unique_id"]) & clientes
        # antigüedad mínima de 90 días respecto del corte
        primera = pre.groupby("customer_unique_id")["ts"].min()
        maduros = set(primera[(corte - primera).dt.days >= 90].index)
        tasa = len(recompran) / len(clientes) if clientes else 0
        tasa_m = len(recompran & maduros) / len(maduros) if maduros else 0
        print(f"corte {corte.date()} | ventana {ventana:3d}d | clientes {len(clientes):>7,} | "
              f"recompra {len(recompran):>6,} ({tasa:6.2%}) | maduros(>=90d) {len(maduros):>7,} "
              f"tasa {tasa_m:6.2%}")
