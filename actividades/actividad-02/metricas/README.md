# Datos del laboratorio — Actividad 1 (Vision Artificial)

Esta carpeta contiene los archivos CSV con las metricas de cada experimento.

## Formato

Los CSV son archivos planos siguiendo el estandar **RFC 4180**, sin
comentarios ni metadatos embebidos. Esto los hace compatibles con:

- Microsoft Excel / Google Sheets / LibreOffice Calc
- Visualizador de CSV de PyCharm / VS Code
- `pandas.read_csv()` sin parametros especiales
- Cualquier libreria que cumpla RFC 4180

La metadata estructurada vive en `_metricas_meta.json` y este README.

## Inventario de archivos

| Archivo | Experimento | Filas | Notebook origen |
|---|---|---:|---|
| `metricas_inventario_baseline.csv` | inventario_baseline | 5 | `01_inventario_dataset.ipynb` |
| `metricas_pipeline_franco.csv` | pipeline_franco | 13 | `0X_pipeline_franco.ipynb` |

## Descripcion detallada de cada experimento

### `metricas_inventario_baseline.csv`

- **Experimento**: inventario_baseline
- **Descripcion**: Linea base (mu, sigma, H, mediana, rango efectivo) de las 5 imagenes seleccionadas, ANTES de aplicar ningun pipeline
- **Notebook origen**: `01_inventario_dataset.ipynb`
- **Dataset**: Seleccion Act 2: Open-I + CrackForest + NASA GIBS
- **Filas**: 5
- **Columnas**:
  - `id`: (sin descripcion)
  - `archivo`: nombre del archivo de la imagen
  - `dominio`: (sin descripcion)
  - `reto`: (sin descripcion)
  - `alto`: (sin descripcion)
  - `ancho`: (sin descripcion)
  - `media`: luminancia promedio (rango 0-255) post-tecnica
  - `desv_estandar`: desviacion estandar (sigma) post-tecnica - aproxima contraste
  - `entropia`: entropia de Shannon en bits (max 8 para uint8) post-tecnica
  - `mediana`: (sin descripcion)
  - `min`: (sin descripcion)
  - `max`: (sin descripcion)
  - `p01`: (sin descripcion)
  - `p99`: (sin descripcion)
  - `rango_efectivo`: (sin descripcion)

### `metricas_pipeline_franco.csv`

- **Experimento**: pipeline_franco
- **Descripcion**: Métricas pre/post y deltas de las variantes de img_tuteja y img_C-08 procesadas por Franco
- **Notebook origen**: `0X_pipeline_franco.ipynb`
- **Dataset**: Selección Act 2 — img_tuteja + img_C-08
- **Filas**: 13
- **Columnas**:
  - `autor`: (sin descripcion)
  - `imagen`: nombre de la imagen procesada del dataset
  - `dominio`: (sin descripcion)
  - `reto`: (sin descripcion)
  - `variante`: configuracion de parametros aplicada
  - `es_ganadora`: (sin descripcion)
  - `media`: luminancia promedio (rango 0-255) post-tecnica
  - `desv_estandar`: desviacion estandar (sigma) post-tecnica - aproxima contraste
  - `entropia`: entropia de Shannon en bits (max 8 para uint8) post-tecnica
  - `mediana`: (sin descripcion)
  - `p01`: (sin descripcion)
  - `p99`: (sin descripcion)
  - `rango`: (sin descripcion)
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)
  - `Δrango`: (sin descripcion)

## Lectura desde Python

```python
import pandas as pd

# CSV plano, sin parametros especiales
df = pd.read_csv("metricas_clahe.csv")
print(df.head())
```
