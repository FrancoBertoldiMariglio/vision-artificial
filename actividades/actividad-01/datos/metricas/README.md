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
| `metricas_bitplane.csv` | bitplane | 12 | `10_bitplane_slicing.ipynb` |
| `metricas_clahe.csv` | clahe | 24 | `05_clahe.ipynb` |
| `metricas_eq_global.csv` | eq_global | 4 | `04_eq_global.ipynb` |
| `metricas_gamma.csv` | gamma | 20 | `06_gamma.ipynb` |
| `metricas_ganadores_finales.csv` | ganadores_finales | 4 | `13_seleccion_ganadores.ipynb` |
| `metricas_intensity_slicing.csv` | intensity_slicing | 12 | `09_intensity_slicing.ipynb` |
| `metricas_logaritmica.csv` | logaritmica | 12 | `08_logaritmica.ipynb` |
| `metricas_negativo.csv` | negativo | 4 | `03_negativo.ipynb` |
| `metricas_piecewise_descartada.csv` | piecewise_descartada | 4 | `07_piecewise_descartada.ipynb` |
| `metricas_promediado_antiruido.csv` | promediado_antiruido | 12 | `12_promediado_antiruido.ipynb` |
| `metricas_resumen_clahe_vs_gamma_vs_eqglobal.csv` | resumen_clahe_vs_gamma_vs_eqglobal | 16 | `04_tecnicas_con_parametros.ipynb` |
| `metricas_resumen_tecnicas_sin_parametros.csv` | resumen_tecnicas_sin_parametros | 8 | `03_tecnicas_sin_parametros.ipynb` |
| `metricas_seleccion_20muestras.csv` | seleccion_20muestras | 20 | `01_analisis_seleccion.ipynb` |
| `metricas_suma_constante.csv` | suma_constante | 12 | `11_suma_constante.ipynb` |

## Descripcion detallada de cada experimento

### `metricas_bitplane.csv`

- **Experimento**: bitplane
- **Descripcion**: Bit-plane slicing: reconstruccion de la imagen usando subconjuntos de los 8 planos de bits
- **Notebook origen**: `10_bitplane_slicing.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 12
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `variante`: configuracion de parametros aplicada
  - `media`: luminancia promedio (rango 0-255) post-tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar`: desviacion estandar (sigma) post-tecnica - aproxima contraste
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia`: entropia de Shannon en bits (max 8 para uint8) post-tecnica
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)

### `metricas_clahe.csv`

- **Experimento**: clahe
- **Descripcion**: CLAHE con barrido de clipLimit y tileGridSize aplicado a las 4 imagenes
- **Notebook origen**: `05_clahe.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 24
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `variante`: configuracion de parametros aplicada
  - `media`: luminancia promedio (rango 0-255) post-tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar`: desviacion estandar (sigma) post-tecnica - aproxima contraste
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia`: entropia de Shannon en bits (max 8 para uint8) post-tecnica
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)

### `metricas_eq_global.csv`

- **Experimento**: eq_global
- **Descripcion**: Ecualizacion global de histograma (cv2.equalizeHist) aplicada a las 4 imagenes seleccionadas
- **Notebook origen**: `04_eq_global.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 4
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `media_pre`: luminancia promedio antes de aplicar la tecnica
  - `media_post`: luminancia promedio despues de aplicar la tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar_pre`: desviacion estandar antes de aplicar
  - `desv_estandar_post`: desviacion estandar despues de aplicar
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia_pre`: entropia de Shannon antes de aplicar
  - `entropia_post`: entropia de Shannon despues de aplicar
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)
  - `tecnica`: tecnica de procesamiento aplicada

### `metricas_gamma.csv`

- **Experimento**: gamma
- **Descripcion**: Correccion gamma con barrido de exponente (gamma=0.2, 0.3, 0.4, 0.5, 0.7) aplicado a las 4 imagenes
- **Notebook origen**: `06_gamma.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 20
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `variante`: configuracion de parametros aplicada
  - `media`: luminancia promedio (rango 0-255) post-tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar`: desviacion estandar (sigma) post-tecnica - aproxima contraste
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia`: entropia de Shannon en bits (max 8 para uint8) post-tecnica
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)

### `metricas_ganadores_finales.csv`

- **Experimento**: ganadores_finales
- **Descripcion**: Metricas pre/post para la tecnica ganadora seleccionada por cada una de las 4 imagenes
- **Notebook origen**: `13_seleccion_ganadores.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 4
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `tecnica_ganadora`: (sin descripcion)
  - `media_pre`: luminancia promedio antes de aplicar la tecnica
  - `media_post`: luminancia promedio despues de aplicar la tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar_pre`: desviacion estandar antes de aplicar
  - `desv_estandar_post`: desviacion estandar despues de aplicar
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia_pre`: entropia de Shannon antes de aplicar
  - `entropia_post`: entropia de Shannon despues de aplicar
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)

### `metricas_intensity_slicing.csv`

- **Experimento**: intensity_slicing
- **Descripcion**: Realce selectivo por rango de intensidad: dentro de [A,B] -> 255; fuera -> identidad o 0 segun modo
- **Notebook origen**: `09_intensity_slicing.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 12
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `variante`: configuracion de parametros aplicada
  - `media`: luminancia promedio (rango 0-255) post-tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar`: desviacion estandar (sigma) post-tecnica - aproxima contraste
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia`: entropia de Shannon en bits (max 8 para uint8) post-tecnica
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)

### `metricas_logaritmica.csv`

- **Experimento**: logaritmica
- **Descripcion**: Transformacion logaritmica T(r)=c*log(1+r) con barrido del parametro c
- **Notebook origen**: `08_logaritmica.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 12
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `variante`: configuracion de parametros aplicada
  - `media`: luminancia promedio (rango 0-255) post-tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar`: desviacion estandar (sigma) post-tecnica - aproxima contraste
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia`: entropia de Shannon en bits (max 8 para uint8) post-tecnica
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)

### `metricas_negativo.csv`

- **Experimento**: negativo
- **Descripcion**: Tecnica determinista T(r) = 255 - r aplicada a las 4 imagenes seleccionadas
- **Notebook origen**: `03_negativo.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 4
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `media_pre`: luminancia promedio antes de aplicar la tecnica
  - `media_post`: luminancia promedio despues de aplicar la tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar_pre`: desviacion estandar antes de aplicar
  - `desv_estandar_post`: desviacion estandar despues de aplicar
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia_pre`: entropia de Shannon antes de aplicar
  - `entropia_post`: entropia de Shannon despues de aplicar
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)
  - `tecnica`: tecnica de procesamiento aplicada

### `metricas_piecewise_descartada.csv`

- **Experimento**: piecewise_descartada
- **Descripcion**: Piecewise por multiplicador (m1=6.0, m2=3.5, breakpoint=128). Tecnica DESCARTADA del conjunto final por inactividad del segundo tramo, saturacion destructiva, ausencia de adaptabilidad espacial y equivalencia con gamma sin sus ventajas.
- **Notebook origen**: `07_piecewise_descartada.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 4
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `configuracion`: detalle textual de la configuracion
  - `media_pre`: luminancia promedio antes de aplicar la tecnica
  - `media_post`: luminancia promedio despues de aplicar la tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar_pre`: desviacion estandar antes de aplicar
  - `desv_estandar_post`: desviacion estandar despues de aplicar
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia_pre`: entropia de Shannon antes de aplicar
  - `entropia_post`: entropia de Shannon despues de aplicar
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)

### `metricas_promediado_antiruido.csv`

- **Experimento**: promediado_antiruido
- **Descripcion**: Promediado de M capturas con ruido gaussiano sintetico (sigma=15.0). El ruido decrece con sqrt(M).
- **Notebook origen**: `12_promediado_antiruido.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 12
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `variante`: configuracion de parametros aplicada
  - `media`: luminancia promedio (rango 0-255) post-tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar`: desviacion estandar (sigma) post-tecnica - aproxima contraste
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia`: entropia de Shannon en bits (max 8 para uint8) post-tecnica
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)

### `metricas_resumen_clahe_vs_gamma_vs_eqglobal.csv`

- **Experimento**: resumen_clahe_vs_gamma_vs_eqglobal
- **Descripcion**: Comparacion final entre CLAHE-best, Gamma-best y Eq.global por imagen
- **Notebook origen**: `04_tecnicas_con_parametros.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 16
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `variante`: configuracion de parametros aplicada
  - `media`: luminancia promedio (rango 0-255) post-tecnica
  - `desv_estandar`: desviacion estandar (sigma) post-tecnica - aproxima contraste
  - `entropia`: entropia de Shannon en bits (max 8 para uint8) post-tecnica

### `metricas_resumen_tecnicas_sin_parametros.csv`

- **Experimento**: resumen_tecnicas_sin_parametros
- **Descripcion**: Comparacion conjunta de negativo y ecualizacion global sobre las 4 imagenes
- **Notebook origen**: `03_tecnicas_sin_parametros.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 8
- **Columnas**:
  - `tecnica`: tecnica de procesamiento aplicada
  - `imagen`: nombre de la imagen procesada del dataset
  - `media_pre`: luminancia promedio antes de aplicar la tecnica
  - `media_post`: luminancia promedio despues de aplicar la tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar_pre`: desviacion estandar antes de aplicar
  - `desv_estandar_post`: desviacion estandar despues de aplicar
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia_pre`: entropia de Shannon antes de aplicar
  - `entropia_post`: entropia de Shannon despues de aplicar
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)

### `metricas_seleccion_20muestras.csv`

- **Experimento**: seleccion_20muestras
- **Descripcion**: Metricas mu, sigma y H de las 20 imagenes sub-muestreadas del Sample Testing Set + flag de elegida para el laboratorio
- **Notebook origen**: `01_analisis_seleccion.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 20
- **Columnas**:
  - `archivo`: nombre del archivo de la imagen
  - `media`: luminancia promedio (rango 0-255) post-tecnica
  - `std`: (sin descripcion)
  - `entropia`: entropia de Shannon en bits (max 8 para uint8) post-tecnica
  - `elegida`: True si esta imagen fue elegida para el laboratorio

### `metricas_suma_constante.csv`

- **Experimento**: suma_constante
- **Descripcion**: Operacion T(r)=r+k con barrido de constantes k. Caso degenerado de realce sin informacion adicional.
- **Notebook origen**: `11_suma_constante.ipynb`
- **Dataset**: The Dark Face (Yang et al., 2020)
- **Filas**: 12
- **Columnas**:
  - `imagen`: nombre de la imagen procesada del dataset
  - `variante`: configuracion de parametros aplicada
  - `media`: luminancia promedio (rango 0-255) post-tecnica
  - `delta_media`: cambio absoluto en luminancia promedio (post - pre)
  - `desv_estandar`: desviacion estandar (sigma) post-tecnica - aproxima contraste
  - `delta_desv_estandar`: cambio absoluto en desviacion estandar (post - pre)
  - `entropia`: entropia de Shannon en bits (max 8 para uint8) post-tecnica
  - `delta_entropia`: cambio en entropia (positivo = mas informacion en la salida)

## Lectura desde Python

```python
import pandas as pd

# CSV plano, sin parametros especiales
df = pd.read_csv("metricas_clahe.csv")
print(df.head())
```
