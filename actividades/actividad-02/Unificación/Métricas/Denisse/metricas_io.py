"""
Helper centralizado para guardar metricas de los experimentos.

Estrategia de almacenamiento (compatible con Excel, PyCharm, Google Sheets):

- Datos: archivos CSV planos siguiendo RFC 4180 (sin comentarios, sin metadata).
- Metadatos: un README.md en la carpeta `datos/` que describe todos los CSVs y
  un archivo `_metricas_meta.json` con la informacion estructurada (para uso
  programatico).

Ejemplo de uso desde un notebook:

    from metricas_io import guardar_metricas_csv

    guardar_metricas_csv(
        df=df_clahe,
        nombre_experimento='clahe',
        descripcion='Barrido de clipLimit y tileGridSize',
        notebook_origen='04_tecnicas_con_parametros.ipynb',
        ruta_dir=ROOT / 'datos',
    )

Para releer un CSV asi guardado, no se necesitan parametros especiales:

    pd.read_csv('metricas_clahe.csv')
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

# Mapeo de simbolos griegos / abreviaciones del notebook -> nombres descriptivos
# en espanol para los archivos CSV. Si una columna no esta aqui, se conserva el
# nombre original.
MAPPING_COLUMNAS = {
    'μ': 'media',
    'σ': 'desv_estandar',
    'H': 'entropia',
    'Δμ': 'delta_media',
    'Δσ': 'delta_desv_estandar',
    'ΔH': 'delta_entropia',
    'μ_pre': 'media_pre',
    'μ_post': 'media_post',
    'σ_pre': 'desv_estandar_pre',
    'σ_post': 'desv_estandar_post',
    'H_pre': 'entropia_pre',
    'H_post': 'entropia_post',
}

# Diccionario con la descripcion humana de cada columna (para el README).
DESCRIPCION_COLUMNAS = {
    'imagen': 'nombre de la imagen procesada del dataset',
    'variante': 'configuracion de parametros aplicada',
    'configuracion': 'detalle textual de la configuracion',
    'tecnica': 'tecnica de procesamiento aplicada',
    'archivo': 'nombre del archivo de la imagen',
    'indice': 'indice numerico de la imagen en la muestra',
    'elegida': 'True si esta imagen fue elegida para el laboratorio',
    'media': 'luminancia promedio (rango 0-255) post-tecnica',
    'media_pre': 'luminancia promedio antes de aplicar la tecnica',
    'media_post': 'luminancia promedio despues de aplicar la tecnica',
    'delta_media': 'cambio absoluto en luminancia promedio (post - pre)',
    'desv_estandar': 'desviacion estandar (sigma) post-tecnica - aproxima contraste',
    'desv_estandar_pre': 'desviacion estandar antes de aplicar',
    'desv_estandar_post': 'desviacion estandar despues de aplicar',
    'delta_desv_estandar': 'cambio absoluto en desviacion estandar (post - pre)',
    'entropia': 'entropia de Shannon en bits (max 8 para uint8) post-tecnica',
    'entropia_pre': 'entropia de Shannon antes de aplicar',
    'entropia_post': 'entropia de Shannon despues de aplicar',
    'delta_entropia': 'cambio en entropia (positivo = mas informacion en la salida)',
}

DEFAULT_DATASET = 'Seleccion Act 2 — MIA Vision Artificial UNIR'
META_FILENAME = '_metricas_meta.json'
README_FILENAME = 'README.md'

# Subcarpeta donde se guardan TODOS los CSV de metricas. Se crea automaticamente
# dentro del `ruta_dir` que reciben las funciones publicas, para que cualquier
# notebook pueda pasar `ROOT / 'datos'` y la organizacion quede consistente.
SUBCARPETA_METRICAS = 'metricas'


def guardar_metricas_csv(df: pd.DataFrame,
                          nombre_experimento: str,
                          descripcion: str,
                          notebook_origen: str,
                          ruta_dir: Path,
                          dataset: str = DEFAULT_DATASET) -> Path:
    """Guarda un DataFrame de metricas a CSV plano y actualiza README + meta JSON.

    Parametros
    ----------
    df : pd.DataFrame
        DataFrame con las metricas. Las columnas con simbolos griegos se
        renombran automaticamente.
    nombre_experimento : str
        Identificador corto que va en el nombre del archivo. Por ejemplo:
        'clahe', 'gamma', 'piecewise_descartada'.
    descripcion : str
        Una linea explicando el contenido del experimento.
    notebook_origen : str
        Nombre del notebook que genero el archivo (para trazabilidad).
    ruta_dir : Path
        Carpeta donde se guarda el CSV.
    dataset : str
        Identificacion del dataset usado.

    Devuelve
    --------
    Path
        Ruta absoluta del archivo CSV guardado.
    """
    # Si la carpeta recibida no termina en SUBCARPETA_METRICAS, la agregamos
    # para que toda la metadata se concentre en `datos/metricas/`.
    ruta_dir = Path(ruta_dir)
    if ruta_dir.name != SUBCARPETA_METRICAS:
        ruta_dir = ruta_dir / SUBCARPETA_METRICAS
    ruta_dir.mkdir(parents=True, exist_ok=True)

    df_out = df.rename(columns=MAPPING_COLUMNAS).copy()
    fname = f'metricas_{nombre_experimento}.csv'
    fpath = ruta_dir / fname

    # CSV plano, estandar RFC 4180 (compatible con Excel, PyCharm, etc.)
    df_out.to_csv(fpath, index=False, float_format='%.4f')

    # Actualizar metadata centralizada
    columnas_meta = {col: DESCRIPCION_COLUMNAS.get(col, '(sin descripcion)')
                     for col in df_out.columns}
    _actualizar_metadata(
        ruta_dir=ruta_dir,
        archivo=fname,
        info={
            'experimento': nombre_experimento,
            'descripcion': descripcion,
            'notebook_origen': notebook_origen,
            'dataset': dataset,
            'filas': int(len(df_out)),
            'columnas': columnas_meta,
        },
    )

    print(f'CSV guardado: {fpath.name}  ({len(df_out)} filas, {len(df_out.columns)} columnas)')
    return fpath


def _actualizar_metadata(ruta_dir: Path, archivo: str, info: dict) -> None:
    """Actualiza el JSON de metadata y regenera README.md."""
    meta_path = ruta_dir / META_FILENAME

    if meta_path.exists():
        try:
            meta = json.loads(meta_path.read_text(encoding='utf-8'))
        except json.JSONDecodeError:
            meta = {}
    else:
        meta = {}

    meta[archivo] = info

    meta_path.write_text(
        json.dumps(meta, indent=2, ensure_ascii=False),
        encoding='utf-8',
    )

    _regenerar_readme(ruta_dir, meta)


def _regenerar_readme(ruta_dir: Path, meta: dict) -> None:
    """Construye datos/README.md con la metadata de todos los CSVs registrados."""
    lines: list[str] = []
    lines.append('# Datos del laboratorio — Actividad 2 (Vision Artificial)')
    lines.append('')
    lines.append('Esta carpeta contiene los archivos CSV con las metricas de cada experimento.')
    lines.append('')
    lines.append('## Formato')
    lines.append('')
    lines.append('Los CSV son archivos planos siguiendo el estandar **RFC 4180**, sin')
    lines.append('comentarios ni metadatos embebidos. Esto los hace compatibles con:')
    lines.append('')
    lines.append('- Microsoft Excel / Google Sheets / LibreOffice Calc')
    lines.append('- Visualizador de CSV de PyCharm / VS Code')
    lines.append('- `pandas.read_csv()` sin parametros especiales')
    lines.append('- Cualquier libreria que cumpla RFC 4180')
    lines.append('')
    lines.append('La metadata estructurada vive en `_metricas_meta.json` y este README.')
    lines.append('')
    lines.append('## Inventario de archivos')
    lines.append('')
    lines.append('| Archivo | Experimento | Filas | Notebook origen |')
    lines.append('|---|---|---:|---|')

    for fname in sorted(meta.keys()):
        info = meta[fname]
        lines.append(
            f'| `{fname}` | {info["experimento"]} | {info["filas"]} | `{info["notebook_origen"]}` |'
        )

    lines.append('')
    lines.append('## Descripcion detallada de cada experimento')
    lines.append('')

    for fname in sorted(meta.keys()):
        info = meta[fname]
        lines.append(f'### `{fname}`')
        lines.append('')
        lines.append(f'- **Experimento**: {info["experimento"]}')
        lines.append(f'- **Descripcion**: {info["descripcion"]}')
        lines.append(f'- **Notebook origen**: `{info["notebook_origen"]}`')
        lines.append(f'- **Dataset**: {info["dataset"]}')
        lines.append(f'- **Filas**: {info["filas"]}')
        lines.append('- **Columnas**:')
        for col, desc in info['columnas'].items():
            lines.append(f'  - `{col}`: {desc}')
        lines.append('')

    lines.append('## Lectura desde Python')
    lines.append('')
    lines.append('```python')
    lines.append('import pandas as pd')
    lines.append('')
    lines.append('# CSV plano, sin parametros especiales')
    lines.append('df = pd.read_csv("metricas_clahe.csv")')
    lines.append('print(df.head())')
    lines.append('```')
    lines.append('')

    (ruta_dir / README_FILENAME).write_text(
        '\n'.join(lines),
        encoding='utf-8',
    )
