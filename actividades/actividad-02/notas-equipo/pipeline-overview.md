# Pipeline de la Actividad 2 — overview de código

> Resumen rápido para todo el equipo sobre los dos archivos que viven en `codigo/`.

## `pipeline_helpers.py` — caja de herramientas

Módulo Python con **todas las operaciones del temario** ya implementadas y listas para llamar:

- **Carga**: leer imagen + convertir a luminancia Y (BT.601).
- **Métricas**: μ, σ, H, mediana, percentiles, conteo de componentes conexas.
- **Elementos estructurales**: cuadrado, cruz, disco, línea direccional.
- **Filtros espaciales**: gauss, mediana, box, bilateral, Laplaciano, Sobel, Canny, unsharp.
- **Morfología**: erosión, dilatación, apertura, clausura, gradiente morfológico, Top Hat blanco, Black Hat, Top Hat multi-direccional.
- **Visualización**: pares pre/post, grillas comparativas, histogramas.
- **Tablas**: pre/post + deltas en DataFrame listo para exportar.

> El `.py` **no se toca**: cada miembro del equipo lo importa con `import pipeline_helpers as ph` y listo.

## `00_plantilla_pipeline.ipynb` — el formulario a llenar

Notebook **plantilla con placeholders** que cada miembro duplica como `0X_pipeline_<nombre>.ipynb` y completa para su par de imágenes (1 principal + 1 por buscar).

**14 secciones que mapean 1:1 con la rúbrica del paper:**

| # | Sección | Qué hace |
|---|---------|----------|
| 0 | Config personal | Editás autor + 6 campos por imagen (id, ruta, dominio, subdominio, reto, operación) |
| 1 | Setup | Imports + paths automáticos (no editar) |
| 2 | Inventario | Carga + métricas baseline + histogramas |
| 3 | Diseño del pipeline | **TODO**: justificación textual del reto y estrategia |
| 4–6 | Pipeline IMG1 | Aplicación + 3+ variantes + ganadora |
| 7–9 | Pipeline IMG2 | Idem para imagen 2 |
| 10 | Comparativa cruzada | **TODO**: reflexión IMG1 vs IMG2 |
| 11 | Export | CSV + figuras automático |
| 12 | Reflexión crítica | **TODO**: eficacia + limitaciones + futuras líneas (alimenta Conclusiones) |
| 13 | Uso de IA | **TODO**: los 4 puntos del PDF (vale 20% de la nota) |
| 14 | Referencias | **TODO**: APA 7 / IEEE |

## Relación entre ambos

```
00_plantilla_pipeline.ipynb     ← cada miembro edita su copia
        │
        │ import pipeline_helpers as ph
        ▼
pipeline_helpers.py             ← código común, mismo para los 5
```

El notebook tiene la **narrativa** (qué hacés, por qué, qué pasó). El `.py` tiene el **código técnico** (cómo lo hacés). Separación clásica de "intent vs implementation" — el evaluador lee el notebook, no el .py.
