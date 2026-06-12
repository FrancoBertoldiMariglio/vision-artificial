"""
Genera un contact sheet (grid de miniaturas) con las primeras 20 imagenes
del dataset The Dark Face descargadas en datos/raw/.

Salida: figuras/contact_sheet.png
"""
from pathlib import Path

import cv2
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "datos" / "raw"
OUT_DIR = ROOT / "figuras"
OUT_DIR.mkdir(exist_ok=True)

SUPPORTED = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}
THUMB_WIDTH = 400


def load_thumbnail(path: Path, target_width: int = THUMB_WIDTH):
    """Lee una imagen, la convierte a RGB y la redimensiona a target_width
    preservando la relacion de aspecto."""
    img_bgr = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if img_bgr is None:
        raise RuntimeError(f"No se pudo leer la imagen {path}")
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
    h, w = img_rgb.shape[:2]
    scale = target_width / w
    new_size = (target_width, int(h * scale))
    return cv2.resize(img_rgb, new_size, interpolation=cv2.INTER_AREA)


def main():
    images = sorted(p for p in RAW_DIR.rglob("*") if p.suffix.lower() in SUPPORTED)
    if not images:
        raise SystemExit(f"No hay imagenes en {RAW_DIR}")

    samples = images[:20]
    print(f"Encontradas {len(images)} imagenes; usando las primeras {len(samples)}")

    cols = 5
    rows = (len(samples) + cols - 1) // cols
    fig, axes = plt.subplots(rows, cols, figsize=(cols * 3.2, rows * 2.6))
    axes_flat = axes.ravel() if rows > 1 else [axes] if cols == 1 else axes

    for ax, path, idx in zip(axes_flat, samples, range(len(samples))):
        thumb = load_thumbnail(path)
        ax.imshow(thumb)
        ax.set_title(f"[{idx + 1}] {path.name}", fontsize=8)
        ax.axis("off")

    for ax in axes_flat[len(samples):]:
        ax.axis("off")

    plt.tight_layout()
    out_path = OUT_DIR / "contact_sheet.png"
    plt.savefig(out_path, dpi=120, bbox_inches="tight")
    print(f"Contact sheet guardado en {out_path}")


if __name__ == "__main__":
    main()
