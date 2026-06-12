"""
pipeline_helpers.py
====================

Funciones reutilizables para los notebooks de la Actividad 2 (Visión Artificial).
Diseñadas para que cada miembro del equipo procese su par de imágenes (1
principal + 1 por buscar) sin tener que reescribir código común.

Estructura:

    A. Carga y conversión
    B. Métricas (μ, σ, H, conteo de componentes conexas)
    C. Elementos estructurales (cuadrado, disco, cruz, diamante, línea direccional)
    D. Filtros espaciales (paso bajo / paso alto)
    E. Operadores morfológicos (básicos, compuestos, avanzados)
    F. Visualización (pares pre/post, grillas comparativas, histogramas)
    G. Tablas y export

Convenciones
------------
- Las imágenes en escala de grises se manejan como np.ndarray uint8 (0..255).
- Las máscaras binarias se manejan como np.ndarray uint8 con valores {0, 255}.
- Todas las funciones reciben numpy arrays y devuelven numpy arrays.
"""
from __future__ import annotations

from pathlib import Path
from typing import Iterable

import cv2
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# ============================================================
# A. CARGA Y CONVERSIÓN
# ============================================================

def cargar_imagen(path: str | Path) -> tuple[np.ndarray, np.ndarray]:
    """Carga una imagen y devuelve (RGB, escala de grises Y).

    La conversión a gris usa la luminancia perceptual Y de ITU-R BT.601:
        Y = 0.299 R + 0.587 G + 0.114 B
    que asigna mayor peso al canal verde (mayor sensibilidad del ojo humano).
    """
    bgr = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if bgr is None:
        raise FileNotFoundError(f"No se pudo leer {path}")
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    gris = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    return rgb, gris


# ============================================================
# B. MÉTRICAS
# ============================================================

def entropia_shannon(img: np.ndarray) -> float:
    """Entropía de Shannon (en bits) sobre histograma de 256 niveles.

    H = -Σ p_l · log2(p_l), excluyendo p_l = 0.
    El máximo teórico para uint8 es 8 bits (histograma uniforme).
    """
    hist, _ = np.histogram(img, bins=256, range=(0, 256))
    p = hist.astype(np.float64) / hist.sum()
    p_nz = p[p > 0]
    return float(-np.sum(p_nz * np.log2(p_nz)))


def metricas(img: np.ndarray) -> dict:
    """Descriptores estadísticos básicos del histograma de luminancia.

    Devuelve un dict con:
        μ:       media (luminancia promedio 0..255)
        σ:       desviación estándar (≈ contraste RMS)
        H:       entropía de Shannon (bits)
        mediana: mediana
        p01,p99: percentiles 1 y 99 (rango efectivo robusto a outliers)
        rango:   p99 − p01
    """
    p1, p99 = np.percentile(img, [1, 99])
    return {
        "μ": float(img.mean()),
        "σ": float(img.std()),
        "H": entropia_shannon(img),
        "mediana": float(np.median(img)),
        "p01": float(p1),
        "p99": float(p99),
        "rango": float(p99 - p1),
    }


def delta_metricas(pre: dict, post: dict) -> dict:
    """Calcula deltas (post − pre) de las métricas comunes."""
    return {
        "Δμ": post["μ"] - pre["μ"],
        "Δσ": post["σ"] - pre["σ"],
        "ΔH": post["H"] - pre["H"],
        "Δrango": post["rango"] - pre["rango"],
    }


def contar_componentes(mask_binaria: np.ndarray, min_area: int = 5) -> int:
    """Cuenta componentes conexas en una máscara binaria (excluye fondo).

    Útil para validar separación de objetos (ej: células en citología pre/post
    apertura). Filtra componentes menores a `min_area` para evitar ruido.
    """
    n, _, stats, _ = cv2.connectedComponentsWithStats(mask_binaria, connectivity=8)
    # stats[0] es el fondo, lo descartamos. Filtramos por área mínima.
    areas = stats[1:, cv2.CC_STAT_AREA]
    return int(np.sum(areas >= min_area))


# ============================================================
# C. ELEMENTOS ESTRUCTURALES (SE)
# ============================================================

def se_cuadrado(tam: int) -> np.ndarray:
    """SE rectangular tam×tam (todos los píxeles activos)."""
    return cv2.getStructuringElement(cv2.MORPH_RECT, (tam, tam))


def se_cruz(tam: int) -> np.ndarray:
    """SE en forma de cruz / plus (solo eje horizontal y vertical)."""
    return cv2.getStructuringElement(cv2.MORPH_CROSS, (tam, tam))


def se_disco(radio: int) -> np.ndarray:
    """SE en forma de disco (mejor aproximación isotrópica circular)."""
    tam = 2 * radio + 1
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (tam, tam))


def se_linea_direccional(longitud: int, angulo_deg: float) -> np.ndarray:
    """SE en forma de línea con longitud y orientación dadas (en grados).

    Útil para destacar/eliminar estructuras lineales con orientación dominante
    (cables, grietas, líneas de texto). 0° = horizontal, 90° = vertical.
    """
    # Construimos una línea horizontal y la rotamos
    se_h = np.zeros((longitud, longitud), dtype=np.uint8)
    centro = longitud // 2
    se_h[centro, :] = 1
    M = cv2.getRotationMatrix2D((centro, centro), angulo_deg, 1.0)
    se_rot = cv2.warpAffine(se_h, M, (longitud, longitud))
    return (se_rot > 0).astype(np.uint8)


# ============================================================
# D. FILTROS ESPACIALES
# ============================================================

def filtro_box(img: np.ndarray, k: int) -> np.ndarray:
    """Box filter (promedio uniforme) en ventana k×k. Suavizado más simple."""
    return cv2.blur(img, (k, k))


def filtro_gaussiano(img: np.ndarray, k: int, sigma: float = 0) -> np.ndarray:
    """Filtro gaussiano k×k. Si sigma=0, OpenCV lo calcula desde k."""
    return cv2.GaussianBlur(img, (k, k), sigma)


def filtro_mediana(img: np.ndarray, k: int) -> np.ndarray:
    """Filtro de mediana (no lineal). Ideal para ruido sal-y-pimienta."""
    return cv2.medianBlur(img, k)


def filtro_bilateral(img: np.ndarray, d: int = 9, sigma_color: float = 75,
                     sigma_space: float = 75) -> np.ndarray:
    """Filtro bilateral: suaviza preservando bordes fuertes."""
    return cv2.bilateralFilter(img, d, sigma_color, sigma_space)


def laplaciano(img: np.ndarray, ksize: int = 3) -> np.ndarray:
    """Operador Laplaciano (derivada 2° orden, isotrópico). Realza detalles finos."""
    lap = cv2.Laplacian(img, cv2.CV_16S, ksize=ksize)
    return cv2.convertScaleAbs(lap)


def sobel_magnitud(img: np.ndarray, ksize: int = 3) -> np.ndarray:
    """Magnitud del gradiente Sobel: √(Gx² + Gy²). Detecta bordes (continuo)."""
    gx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=ksize)
    gy = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=ksize)
    mag = np.sqrt(gx * gx + gy * gy)
    return np.clip(mag, 0, 255).astype(np.uint8)


def canny(img: np.ndarray, umb_bajo: int = 50, umb_alto: int = 150) -> np.ndarray:
    """Detector de bordes de Canny: pipeline completo (gauss + gradiente +
    non-max suppression + doble umbral + histéresis)."""
    return cv2.Canny(img, umb_bajo, umb_alto)


def unsharp_masking(img: np.ndarray, k_gauss: int = 5, sigma: float = 1.0,
                    factor: float = 1.0) -> np.ndarray:
    """Realce por unsharp masking: I_out = I + factor·(I − suavizado(I))."""
    suavizada = cv2.GaussianBlur(img, (k_gauss, k_gauss), sigma)
    detalle = cv2.subtract(img, suavizada)
    return cv2.addWeighted(img, 1.0, detalle, factor, 0)


# ============================================================
# E. OPERADORES MORFOLÓGICOS
# ============================================================

def erosion(img: np.ndarray, se: np.ndarray, iteraciones: int = 1) -> np.ndarray:
    """Erosión: reduce contornos, elimina detalles pequeños, puede desunir objetos."""
    return cv2.erode(img, se, iterations=iteraciones)


def dilatacion(img: np.ndarray, se: np.ndarray, iteraciones: int = 1) -> np.ndarray:
    """Dilatación: aumenta contornos, rellena huecos pequeños, fusiona objetos cercanos."""
    return cv2.dilate(img, se, iterations=iteraciones)


def apertura(img: np.ndarray, se: np.ndarray) -> np.ndarray:
    """Apertura A ∘ B = (A ⊖ B) ⊕ B. Conserva forma. Elimina motas pequeñas y
    protrusiones; separa objetos finamente unidos."""
    return cv2.morphologyEx(img, cv2.MORPH_OPEN, se)


def clausura(img: np.ndarray, se: np.ndarray) -> np.ndarray:
    """Clausura A • B = (A ⊕ B) ⊖ B. Conserva forma. Rellena huecos pequeños
    y une fragmentos cercanos."""
    return cv2.morphologyEx(img, cv2.MORPH_CLOSE, se)


def gradiente_morfologico(img: np.ndarray, se: np.ndarray) -> np.ndarray:
    """Gradiente morfológico = dilatación(A) − erosión(A). Detecta bordes
    morfológicos sin sensibilidad direccional."""
    return cv2.morphologyEx(img, cv2.MORPH_GRADIENT, se)


def top_hat_blanco(img: np.ndarray, se: np.ndarray) -> np.ndarray:
    """Top Hat blanco = A − apertura(A, B). Resalta detalles CLAROS más pequeños
    que B sobre un fondo localmente más oscuro."""
    return cv2.morphologyEx(img, cv2.MORPH_TOPHAT, se)


def top_hat_negro(img: np.ndarray, se: np.ndarray) -> np.ndarray:
    """Top Hat negro (Black Hat) = clausura(A, B) − A. Resalta detalles OSCUROS
    más pequeños que B sobre un fondo localmente más claro."""
    return cv2.morphologyEx(img, cv2.MORPH_BLACKHAT, se)


def reconstruccion_por_dilatacion(marker: np.ndarray, mask: np.ndarray,
                                   max_iter: int = 256) -> np.ndarray:
    """Reconstrucción morfológica por dilatación geodésica (Vincent 1993).
    Itera dilation(marker) ∧ mask hasta saturación. Preserva sólo componentes
    de `mask` que están conectadas a algún píxel activo de `marker`."""
    assert marker.shape == mask.shape, "marker y mask deben tener la misma forma"
    se = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
    actual = np.minimum(marker, mask)
    for _ in range(max_iter):
        dilatado = cv2.dilate(actual, se)
        nuevo = np.minimum(dilatado, mask)
        if np.array_equal(nuevo, actual):
            break
        actual = nuevo
    return actual


def apertura_por_reconstruccion(img: np.ndarray, se: np.ndarray) -> np.ndarray:
    """Apertura por reconstrucción: erosionar I con SE para obtener marker,
    luego reconstrucción por dilatación con I como mask. Preserva la FORMA
    ORIGINAL de las componentes claras que sobreviven a la erosión
    (a diferencia de la apertura estándar, que las erosiona)."""
    marker = cv2.erode(img, se)
    return reconstruccion_por_dilatacion(marker, img)


def clausura_por_reconstruccion(img: np.ndarray, se: np.ndarray) -> np.ndarray:
    """Clausura por reconstrucción (dual). Preserva la forma original de las
    componentes OSCURAS que sobreviven a la dilatación del complemento."""
    inv = cv2.bitwise_not(img)
    inv_abr = apertura_por_reconstruccion(inv, se)
    return cv2.bitwise_not(inv_abr)


def top_hat_negro_reconstruccion(img: np.ndarray, se: np.ndarray) -> np.ndarray:
    """Black Top Hat por reconstrucción = clausura_por_reconstrucción(I) − I.
    Resalta valles oscuros CONECTADOS, descartando textura aislada. Más
    selectivo que el Black Hat estándar para detectar estructuras alargadas
    como redes fluviales sobre fondos texturados."""
    cbr = clausura_por_reconstruccion(img, se)
    return cv2.subtract(cbr, img)


def top_hat_blanco_reconstruccion(img: np.ndarray, se: np.ndarray) -> np.ndarray:
    """White Top Hat por reconstrucción = I − apertura_por_reconstrucción(I).
    Resalta picos CLAROS CONECTADOS, descartando textura aislada. Dual del
    Black TopHat por reconstrucción para escenas donde la estructura
    objetivo es más clara que el fondo (ríos visibles como agua clara
    sobre selva oscura, vasos en angiografía fluorescente, etc.)."""
    abr = apertura_por_reconstruccion(img, se)
    return cv2.subtract(img, abr)


def top_hat_multi_direccion(img: np.ndarray, longitud: int,
                            angulos_deg: Iterable[float] = (0, 45, 90, 135),
                            tipo: str = "blanco") -> np.ndarray:
    """Top Hat con SE línea aplicado en múltiples orientaciones; devuelve la
    unión por máximo. Útil para estructuras lineales en cualquier dirección
    (vasos retinianos, grietas, ríos)."""
    op = top_hat_blanco if tipo == "blanco" else top_hat_negro
    salidas = [op(img, se_linea_direccional(longitud, a)) for a in angulos_deg]
    return np.max(np.stack(salidas), axis=0).astype(np.uint8)


# ============================================================
# F. VISUALIZACIÓN
# ============================================================

def mostrar_par(pre: np.ndarray, post: np.ndarray,
                titulo_pre: str = "Antes", titulo_post: str = "Después",
                cmap: str = "gray", figsize: tuple = (10, 5)) -> None:
    """Muestra dos imágenes lado a lado para comparación pre/post."""
    fig, axes = plt.subplots(1, 2, figsize=figsize)
    axes[0].imshow(pre, cmap=cmap, vmin=0, vmax=255)
    axes[0].set_title(titulo_pre)
    axes[0].axis("off")
    axes[1].imshow(post, cmap=cmap, vmin=0, vmax=255)
    axes[1].set_title(titulo_post)
    axes[1].axis("off")
    plt.tight_layout()
    plt.show()


def mostrar_grilla(imagenes: list[np.ndarray], titulos: list[str],
                   ncols: int = 3, cmap: str = "gray",
                   figsize: tuple | None = None) -> None:
    """Muestra una grilla de imágenes con sus títulos. Útil para comparar
    variaciones de un parámetro (k, r, forma SE, etc.)."""
    n = len(imagenes)
    nrows = int(np.ceil(n / ncols))
    if figsize is None:
        figsize = (4 * ncols, 4 * nrows)
    fig, axes = plt.subplots(nrows, ncols, figsize=figsize)
    axes = np.atleast_2d(axes).flatten()
    for i, (img, tit) in enumerate(zip(imagenes, titulos)):
        axes[i].imshow(img, cmap=cmap, vmin=0, vmax=255)
        axes[i].set_title(tit, fontsize=10)
        axes[i].axis("off")
    for j in range(n, len(axes)):
        axes[j].axis("off")
    plt.tight_layout()
    plt.show()


def histograma(img: np.ndarray, titulo: str = "Histograma",
               figsize: tuple = (8, 3.5)) -> None:
    """Grafica histograma de luminancia (256 bins)."""
    fig, ax = plt.subplots(figsize=figsize)
    ax.hist(img.ravel(), bins=64, range=(0, 256),
            color="steelblue", edgecolor="black", linewidth=0.3)
    ax.set_xlim(0, 255)
    ax.set_xlabel("Intensidad")
    ax.set_ylabel("Frecuencia")
    ax.set_title(titulo)
    ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


def histograma_par(pre: np.ndarray, post: np.ndarray,
                   titulo_pre: str = "Antes", titulo_post: str = "Después",
                   figsize: tuple = (12, 4)) -> None:
    """Histogramas pre/post superpuestos para comparación rápida."""
    fig, axes = plt.subplots(1, 2, figsize=figsize)
    for ax, img, tit in [(axes[0], pre, titulo_pre), (axes[1], post, titulo_post)]:
        ax.hist(img.ravel(), bins=64, range=(0, 256),
                color="steelblue", edgecolor="black", linewidth=0.3)
        ax.set_xlim(0, 255)
        ax.set_xlabel("Intensidad")
        ax.set_ylabel("Frecuencia")
        ax.set_title(tit)
        ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


# ============================================================
# G. TABLAS Y EXPORT
# ============================================================

def tabla_variantes(resultados: dict[str, np.ndarray], baseline: dict) -> pd.DataFrame:
    """Construye una tabla con las métricas de cada variante + deltas vs baseline.

    Parámetros
    ----------
    resultados : dict
        Cada clave es el nombre de la variante (str descriptivo, ej. "SE disco r=3"),
        cada valor es la imagen procesada (np.ndarray uint8).
    baseline : dict
        Resultado de `metricas(img_original)` para calcular deltas.

    Devuelve
    --------
    pd.DataFrame con columnas: variante, μ, σ, H, Δμ, Δσ, ΔH, Δrango.
    """
    filas = []
    for nombre, img in resultados.items():
        m = metricas(img)
        d = delta_metricas(baseline, m)
        filas.append({"variante": nombre, **{k: round(v, 3) for k, v in m.items()},
                      **{k: round(v, 3) for k, v in d.items()}})
    return pd.DataFrame(filas)


def guardar_figura(fig_path: Path, dpi: int = 140) -> None:
    """Guarda la figura matplotlib actual con bbox_inches='tight'."""
    fig_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(fig_path, dpi=dpi, bbox_inches="tight")
    print(f"Figura guardada: {fig_path}")
