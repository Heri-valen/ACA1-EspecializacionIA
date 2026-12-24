# Aplicación interactiva — Riesgo de entrega tardía (ACA 1)

Interfaz en Streamlit que carga los tres modelos entrenados en
`notebook/ACA1_Aprendizaje_Automatico.ipynb` y simula, en tiempo real, la
probabilidad de que una orden de comercio electrónico se entregue con retraso.

## Requisitos

- Python 3.12 o superior
- Los artefactos ya entrenados en `modelos/` (no se reentrena al iniciar la app)

## Ejecución

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r app/requirements.txt
streamlit run app/app.py
```

La aplicación queda disponible en `http://localhost:8501`.

## Qué hace

1. **Simulación.** El usuario describe una orden con 20 variables numéricas y 4
   categóricas (rango observado en el corpus). La app aplica el
   `preprocesador.joblib` y consulta los tres modelos.
2. **Comparación.** Muestra la probabilidad de cada modelo con su propio umbral
   operativo, de modo que la comparación sea legítima: cada modelo se evalúa en
   el punto de operación con el que fue calibrado.
3. **Evidencia.** Consume las figuras y tablas que produce el notebook
   (métricas, curvas ROC y precisión-recall, matrices de confusión,
   importancia por permutación, coeficientes de la regresión logística, ganancia
   acumulada y validación temporal). La app no recalcula ninguna cifra: todos
   los números vienen de los artefactos del notebook.

## Estructura de archivos

| Archivo | Contenido |
|---|---|
| `app/app.py` | Código de la interfaz |
| `app/requirements.txt` | Dependencias con versiones verificadas |
| `modelos/preprocesador.joblib` | ColumnTransformer guardado (imputación, escalado y codificación) |
| `modelos/modelo_*.joblib` | Los tres modelos reentrenados con el 100 % del corpus |
| `modelos/*.csv`, `modelos/*.json` | Métricas, validación temporal, ganancia, coeficientes, importancia y rangos |

## Nota sobre el alcance

El modelo ordena la cola de revisión; no sustituye la decisión de la persona
responsable. La validación temporal (entrenamiento 2017 → prueba 2018) muestra
que el desempeño cae fuera del período de entrenamiento, por lo que el equipo
declara como pendiente la recalibración con casos confirmados antes de operar.
