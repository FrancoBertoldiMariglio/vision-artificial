"""Regenera los histogramas pre/post para cada imagen usando los
paneles orig + result ya generados."""
from pathlib import Path
import cv2
import matplotlib.pyplot as plt
import numpy as np

OUT = Path("img")

IDS = ["mam", "ang", "tor", "cit", "ace", "gri", "mis", "rio", "vial", "mad"]

for id_ in IDS:
    orig_path = OUT / f"panel_{id_}_orig.png"
    res_path = OUT / f"panel_{id_}_result.png"
    if not orig_path.exists() or not res_path.exists():
        print(f"  Skip {id_}: faltan panels")
        continue
    orig = cv2.imread(str(orig_path))
    res = cv2.imread(str(res_path))
    if orig is None or res is None:
        continue
    # Convertir a grises para histograma
    orig_g = cv2.cvtColor(orig, cv2.COLOR_BGR2GRAY)
    res_g = cv2.cvtColor(res, cv2.COLOR_BGR2GRAY)

    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.hist([orig_g.ravel(), res_g.ravel()], bins=64, range=(0, 256),
            label=["Original", "Resultado"], color=["#888888", "#3a7cb8"],
            alpha=0.75, edgecolor="black", linewidth=0.3)
    ax.set_xlim(0, 255)
    ax.set_xlabel("Intensidad", fontsize=10)
    ax.set_ylabel("Frecuencia", fontsize=10)
    ax.legend(fontsize=9, loc="upper right")
    ax.grid(alpha=0.3)
    ax.tick_params(labelsize=8)
    plt.tight_layout()
    plt.savefig(OUT / f"panel_{id_}_hist.png", dpi=110, bbox_inches="tight")
    plt.close()
    print(f"  ✓ panel_{id_}_hist.png")
