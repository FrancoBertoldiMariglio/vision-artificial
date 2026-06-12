"""Separa las figuras compuestas (original | resultado | histograma)
en 3 archivos individuales por imagen. Detecta los bordes de cada
panel buscando columnas con suficiente blanco (separadores)."""
from pathlib import Path
import cv2
import numpy as np

OUT = Path("img")

# Mapeo: figura_compuesta → (id_original, id_resultado, id_hist)
SOURCES = {
    "../Figuras/Franco/img1/04_img1_final.png":     ("rio",  3),
    "../Figuras/Franco/img2/04_img2_final.png":     ("mad",  3),  # 3 paneles también
    "../Figuras/Andrés/06_img1_final_imagen_01_radiografia_torax.png": ("tor", 3),
    "../Figuras/Andrés/09_img2_final_imagen_02_satelite_mississippi.png": ("mis", 3),
    "../Figuras/Denisse/06_img1_final_img_C-06.png": ("gri",  3),
    "../Figuras/Denisse/09_img2_final_img_C-01.png": ("mam",  3),
    "../Figuras/Tatiana/06_img1_final_img_01.png":  ("ace",  3),
    "../Figuras/Tatiana/09_img2_final_img_02.png":  ("ang",  3),
}


def split_horizontal_panels(img_path, n_panels):
    """Detecta separadores blancos verticales y devuelve la imagen
    partida en n_panels franjas horizontales."""
    img = cv2.imread(str(img_path))
    if img is None:
        print(f"  No se pudo leer: {img_path}")
        return []
    h, w = img.shape[:2]
    # Detectar columnas casi-blancas (separadores entre paneles)
    col_mean = img.reshape(h, w, -1).mean(axis=2).mean(axis=0)  # mean por columna
    # Detectar separadores: columnas casi totalmente blancas (margen entre paneles)
    is_sep = col_mean > 250  # más estricto: solo el margen blanco real
    # Encontrar bloques de columnas con CONTENIDO (no-sep) → los paneles
    panels = []
    in_panel = False
    start = 0
    for x, sep_flag in enumerate(is_sep):
        if not sep_flag and not in_panel:
            start = x; in_panel = True
        elif sep_flag and in_panel:
            if x - start > 30:
                panels.append((start, x))
            in_panel = False
    if in_panel and w - start > 30:
        panels.append((start, w))
    # Si detectó menos paneles que los esperados, fallback: dividir en n_panels iguales
    if len(panels) != n_panels:
        print(f"  [fallback] dividiendo {w}px en {n_panels} partes iguales")
        step = w // n_panels
        panels = [(i*step, (i+1)*step if i < n_panels-1 else w) for i in range(n_panels)]
    # Devolver crops
    return [img[:, s:e] for s, e in panels[:n_panels]]


def main():
    for src, (id_imagen, n) in SOURCES.items():
        src_path = Path(src)
        if not src_path.exists():
            print(f"NO EXISTE: {src}")
            continue
        panels = split_horizontal_panels(src_path, n)
        if len(panels) != n:
            print(f"WARN {id_imagen}: detectados {len(panels)} paneles, esperaba {n}")
        # Guardar
        suffixes = ["orig", "result", "hist"][:len(panels)]
        for panel, sfx in zip(panels, suffixes):
            out = OUT / f"panel_{id_imagen}_{sfx}.png"
            cv2.imwrite(str(out), panel)
            print(f"  → {out}")

    # Casos especiales: cit (Alberto) y vial (Alberto): tienen formato distinto
    # Reto #3 cit: usar 04_mascara_otsu_invertida + 09_componentes_apertura_overlay
    cit_orig = Path("../Figuras/Alberto/C04_citologia/01_original_rgb.png")
    cit_result = Path("../Figuras/Alberto/C04_citologia/05_apertura_disco_r3.png")
    if cit_orig.exists() and cit_result.exists():
        cv2.imwrite(str(OUT / "panel_cit_orig.png"), cv2.imread(str(cit_orig)))
        cv2.imwrite(str(OUT / "panel_cit_result.png"), cv2.imread(str(cit_result)))
        print(f"  → panel_cit_orig.png, panel_cit_result.png")
        # Histograma: vamos a generarlo desde el resultado binarizado
        import matplotlib.pyplot as plt
        orig = cv2.cvtColor(cv2.imread(str(cit_orig)), cv2.COLOR_BGR2GRAY)
        res = cv2.cvtColor(cv2.imread(str(cit_result)), cv2.COLOR_BGR2GRAY)
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.hist([orig.ravel(), res.ravel()], bins=64, range=(0, 256),
                label=["Original", "Resultado"], color=["gray", "steelblue"], alpha=0.7)
        ax.set_xlabel("Intensidad"); ax.legend(); ax.grid(alpha=0.3)
        ax.set_title("Histogramas pre/post — cit")
        plt.tight_layout()
        plt.savefig(OUT / "panel_cit_hist.png", dpi=100, bbox_inches="tight")
        plt.close()
        print(f"  → panel_cit_hist.png")

    vial_orig = Path("../Figuras/Alberto/C07_red_vial/01_original_rgb.png")
    vial_result = Path("../Figuras/Alberto/C07_red_vial/17_overlay_tophat_verde.png")
    if vial_orig.exists() and vial_result.exists():
        cv2.imwrite(str(OUT / "panel_vial_orig.png"), cv2.imread(str(vial_orig)))
        cv2.imwrite(str(OUT / "panel_vial_result.png"), cv2.imread(str(vial_result)))
        print(f"  → panel_vial_orig.png, panel_vial_result.png")
        import matplotlib.pyplot as plt
        orig = cv2.cvtColor(cv2.imread(str(vial_orig)), cv2.COLOR_BGR2GRAY)
        res = cv2.cvtColor(cv2.imread(str(vial_result)), cv2.COLOR_BGR2GRAY)
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.hist([orig.ravel(), res.ravel()], bins=64, range=(0, 256),
                label=["Original", "Resultado"], color=["gray", "steelblue"], alpha=0.7)
        ax.set_xlabel("Intensidad"); ax.legend(); ax.grid(alpha=0.3)
        ax.set_title("Histogramas pre/post — vial")
        plt.tight_layout()
        plt.savefig(OUT / "panel_vial_hist.png", dpi=100, bbox_inches="tight")
        plt.close()
        print(f"  → panel_vial_hist.png")


if __name__ == "__main__":
    main()
