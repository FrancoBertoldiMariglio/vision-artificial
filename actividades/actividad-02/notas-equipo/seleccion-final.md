# Selección final — 5 imágenes para Actividad 2 (v2 - tras decisiones)

## Decisiones aplicadas

- **Crop FAG → fotograma (b)** extraído de la grilla 2×3.
- **Crop CXR → 55 px superiores eliminados** (quita marcas `*SDN LT` del PACS).
- **Recategorización** del archivo `openi_dermatologia_04_PMC4728095.png` → `medico/citologia/openi_citologia_01_PMC4728095.png`. CSV actualizado.
- **Orden por dominio** en el paper: médico → industrial → satelital.

## Lista canónica final

| # | Archivo en `datos/seleccionadas/` | Tamaño | Dominio | Origen |
|---|------------------------------------|--------|---------|--------|
| 01 | `imagen_01_radiografia_torax.png` | 512×365 | médico | Open-I CXR1748 (cropeada) |
| 02 | `imagen_02_angiografia_retinal.png` | 170×170 | médico | Open-I PMC5139560 (fotograma b extraído) |
| 03 | `imagen_03_citologia_celulas.png` | 512×385 | médico | Open-I PMC4728095 (recategorizada) |
| 04 | `imagen_04_grieta_pavimento.jpg` | 480×320 | industrial | GitHub cuilimeng/CrackForest |
| 05 | `imagen_05_amazonas_rios.jpg` | 1200×900 | satelital | NASA GIBS Worldview |

## Pipelines por imagen (orden de presentación en el paper)

### Imagen 01 — Radiografía de tórax pediátrica
- **Reto principal:** #2 refinar segmentación pulmonar.
- **Pipeline:** Otsu invertido (pulmones = aire = oscuros) → **apertura disco r=5** (elimina motas espurias del fondo) → **clausura disco r=10** (cierra huecos vasculares y bronquiales dentro de la silueta pulmonar) → **gradiente morfológico** sobre la máscara final para realzar el contorno.
- **Variaciones a comparar:**
  1. orden apertura→clausura **vs** clausura→apertura (justifica por qué importa el orden).
  2. tamaño SE clausura r=5 vs r=10 vs r=15.
  3. SE cuadrado vs disco vs cruz.

### Imagen 02 — Angiografía con fluoresceína (FAG), fotograma (b)
- **Reto principal:** #5 vasos retinianos lineales ramificados.
- **Reto secundario:** #1 detalles claros (drusen).
- **Cuidado teórico:** vasos son **CLAROS sobre fondo oscuro** → **Top Hat BLANCO** (no Black Hat).
- **Pipeline:** gauss σ=1 → **Top Hat blanco con SE línea direccional** en 4 orientaciones (0°, 45°, 90°, 135°) → unión por máximo → comparar contra **Top Hat blanco con SE disco r=5**.
- **Variaciones a comparar:**
  1. SE disco r=3 vs r=5 vs r=7 (para drusen).
  2. SE línea L=10 vs L=15 vs L=20 (para vasos).
  3. SE disco vs SE línea direccional (qué realza mejor cada tipo de detalle).

### Imagen 03 — Citología (células dispersas tinción azul)
- **Reto principal:** #3 separar / reconectar objetos.
- **Reto secundario:** #4 realzar bordes celulares.
- **Pipeline:** gauss σ=1 → Otsu invertido (células oscuras, fondo claro) → **apertura disco r=3** para separar células débilmente unidas → **conteo de componentes conexas** pre/post → opcional **gradiente morfológico** para resaltar membranas.
- **Variaciones a comparar:**
  1. apertura disco r=2 vs r=3 vs r=5 (efecto del SE en separación).
  2. número de componentes conexas como métrica cuantitativa.
  3. erosión iterativa (1, 2, 3 pasadas) como alternativa a apertura.

### Imagen 04 — Grieta en pavimento (CrackForest)
- **Reto principal:** #5 estructuras lineales y alargadas.
- **Reto secundario:** #4 realzar bordes.
- **Pipeline:** mediana k=5 (elimina grano del pavimento) → **Black Hat con SE línea direccional** en 4 orientaciones → unión por máximo → comparar contra **Canny** (σ=2, umbrales 50/150).
- **Variaciones a comparar:**
  1. SE línea L=10 vs L=20 vs L=30 (longitud).
  2. Black Hat morfológico vs Canny espacial (pivote del análisis comparativo del paper — filtro espacial vs morfológico).
  3. SE línea direccional vs SE disco (por qué la direccionalidad importa).

### Imagen 05 — Amazonas (red fluvial)
- **Reto principal:** #5 estructuras lineales (ríos dendríticos).
- **Reto secundario:** #4 realzar bordes de cuerpos de agua.
- **Pipeline:** mediana k=5 (atenúa nubes y ruido) → conversión a luminancia Y → **Black Hat con SE disco r=5** (ríos son ramificados, NO rectos — disco aproxima isotropía mejor que línea).
- **Variaciones a comparar:**
  1. SE disco r=3 vs r=5 vs r=7.
  2. SE disco vs SE diamante vs SE línea (mostrar por qué la línea direccional NO sirve acá — contraste con imagen 04).
- **Limitación esperada:** cobertura nubosa generará falsos positivos; material para discusión crítica.

## Cobertura final

### Por reto del enunciado

| Reto | Cubierto | Imágenes |
|------|----------|----------|
| #1 Detalles finos sobre fondo complejo | ✓ | 02 (drusen) |
| #2 Refinar segmentación (residuos + huecos) | ✓ | 01 (pulmones) |
| #3 Separar / reconectar objetos | ✓ | 03 (células) |
| #4 Realzar bordes y contornos | ✓ | 04, 03 |
| #5 Estructuras lineales y alargadas | ✓✓✓ | 02, 04, 05 |

### Por operación obligatoria

| Operación | Cubierta | Imágenes |
|-----------|----------|----------|
| Filtro espacial suavizado | ✓ todas | 01–05 |
| Filtro espacial realce / detección de bordes | ✓ | 04 (Canny comparativo), 03 (gradiente), 01 (gradiente) |
| Erosión / Dilatación básicas | ✓ implícita | dentro de Top/Black Hat, apertura, clausura |
| **Apertura** | ✓ doble contexto | 01 (limpiar máscara) y 03 (separar células) |
| **Clausura** | ✓ | 01 (rellenar huecos) |
| Avanzada: Top Hat blanco | ✓ | 02 |
| Avanzada: Black Hat | ✓ | 04, 05 |
| Avanzada: Gradiente morfológico | ✓ | 01, 03 |

**Cobertura: 100 % de retos + 100 % de operaciones obligatorias + las 3 operaciones avanzadas del temario** con 5 imágenes.

## Comparaciones cruzadas (oro para Resultados / Justificación)

| Comparación | Imágenes que la habilitan | Por qué es valiosa |
|-------------|---------------------------|---------------------|
| SE disco vs SE línea direccional | 02, 04, 05 | Las tres tienen estructuras lineales pero solo en 04 la línea direccional gana — porque las grietas SÍ tienen orientación dominante mientras que vasos retinianos y ríos no |
| Apertura en contextos distintos | 01 (limpiar máscara), 03 (separar objetos) | Misma operación matemática, distintos objetivos semánticos |
| Top Hat blanco vs Black Hat | 02 (blanco — vasos claros), 04+05 (negro — grietas/ríos oscuros) | Decisión por contraste local, no por capricho |
| Filtro espacial vs morfológico para bordes | 04: Canny vs Black Hat línea | El pivote del análisis cruzado-paradigma que pide el enunciado |
| Orden de operaciones morfológicas | 01: apertura→clausura vs clausura→apertura | Demuestra que el orden importa |

## Próximo paso técnico

Bloque de notebooks en `actividades/actividad-02/codigo/`:

```
01_inventario_dataset.ipynb            # carga las 5, conversión gris, histograma original
02_imagen_01_radiografia_pipeline.ipynb    # Otsu + Apertura + Clausura + Gradiente
03_imagen_02_angiografia_pipeline.ipynb    # Top Hat blanco SE línea direccional vs disco
04_imagen_03_citologia_pipeline.ipynb      # Apertura para separar células + Gradiente
05_imagen_04_grieta_pipeline.ipynb         # Black Hat línea vs Canny
06_imagen_05_amazonas_pipeline.ipynb       # Black Hat disco + limitaciones de la técnica
99_metricas_consolidadas.ipynb             # tabla resumen + figuras del paper
```
