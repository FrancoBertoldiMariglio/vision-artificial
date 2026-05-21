# Actividad 2 — Inventario de operaciones y propuesta de imágenes

> Documento de **discusión grupal** (no entregable). Sirve para acordar con el equipo qué operaciones aplicar, sobre qué imágenes, y qué resultado esperamos antes de bajar nada ni escribir código. Una vez consensuado, las imágenes elegidas pasan a `actividades/actividad-02/datos/raw/` y los pipelines a `actividades/actividad-02/codigo/`.

## 0. Restricciones de la actividad (referencia rápida)

- Máximo **10 imágenes** representativas.
- Pipeline obligatorio: **(1) filtros espaciales (suavizado y/o realce)** + **(2) operaciones morfológicas básicas** (erosión, dilatación, apertura, clausura) + **(3) al menos una operación avanzada** (gradiente morfológico **o** Top Hat).
- Repositorios sugeridos por la guía:
  - Médico → Open-I (https://openi.nlm.nih.gov).
  - Industrial → Science Source (https://www.sciencesource.com).
  - Satelital / ambiental → EOSDA LandViewer, Sentinel Playground, Kaggle.
- Justificar y comparar configuraciones (parámetros, tamaños de ventana, forma del elemento estructural).
- Elegir primero el **reto** (qué problema mejorar), después el dataset, después el pipeline.

---

## A. Inventario completo de operaciones aplicables

Cubre todo Tema 7 (filtros espaciales) y Tema 9 (morfología matemática) más algunos complementos estándar de OpenCV/scikit-image que no están en el temario pero son académicamente legítimos y se pueden justificar.

### A.1 Filtros espaciales paso bajo (suavizado, reducción de ruido)

| ID | Operación | Kernel típico / fórmula | Parámetros | Cuándo conviene |
|----|-----------|--------------------------|------------|-----------------|
| OP-01 | Box filter (promedio simple) | (1/k²)·ones(k,k) | k ∈ {3, 5, 7, 9} | Baseline didáctico. Pierde bordes con kernel grande. |
| OP-02 | Promediado ponderado 3×3 | (1/16)·[[1,2,1],[2,4,2],[1,2,1]] | fijo | Aproximación gaussiana sin σ; está en Tema 7 fig. 3. |
| OP-03 | Filtro gaussiano | G(x,y) = exp(-(x²+y²)/(2σ²)) | k, σ | Preserva bordes mejor que box. Estándar para preprocesamiento. |
| OP-04 | Filtro de mediana (no lineal) | mediana en ventana k×k | k impar | Excelente para ruido sal-y-pimienta; preserva bordes. |
| OP-05 | Filtro bilateral (no lineal) | combina cercanía espacial + similitud de intensidad | σ_espacial, σ_intensidad | Suaviza preservando bordes fuertes. No está en el temario pero es estándar (cv2.bilateralFilter). |

### A.2 Filtros espaciales paso alto (realce, afilado)

| ID | Operación | Kernel / fórmula | Parámetros | Cuándo conviene |
|----|-----------|------------------|------------|-----------------|
| OP-06 | Derivada 1° orden (gradiente unidireccional) | [[1,0,-1],[1,0,-1],[1,0,-1]] o [[1,1,1],[0,0,0],[-1,-1,-1]] | dirección | Bordes en una dirección. Bordes gruesos. |
| OP-07 | Laplaciano (derivada 2° orden) | [[-1,-1,-1],[-1,8,-1],[-1,-1,-1]] o variante 4-vec [[0,-1,0],[-1,4,-1],[0,-1,0]] | variante | Isotrópico, detalles finos, doble respuesta en escalón. |
| OP-08 | Unsharp masking | I_out = I + k·(I − suavizado(I)) | tamaño kernel, k ∈ [0,5; 2] | Aumenta nitidez perceptual. |
| OP-09 | High-boost filtering | generalización de unsharp con k > 1 | k | Resalta detalles sin perder fondo. |

### A.3 Detección de bordes (operadores basados en gradiente)

| ID | Operador | Tamaño | Característica | Cuándo conviene |
|----|----------|--------|----------------|-----------------|
| OP-10 | Roberts | 2×2 diagonal | rápido, sensible a ruido | Imagen limpia, bordes a 45°. |
| OP-11 | Prewitt | 3×3 sin peso central | promedio uniforme | Bordes H y V con ruido moderado. |
| OP-12 | Sobel | 3×3 peso central 2 | más robusto al ruido | Estándar. Combinable como magnitud √(Gx² + Gy²). |
| OP-13 | Scharr | 3×3 coef [3,10,3] | mejor precisión rotacional | Variante refinada de Sobel. No en temario, en OpenCV. |
| OP-14 | Laplaciano del Gaussiano (LoG) | gaussiano + Laplaciano | combina suavizado | Reduce sensibilidad al ruido del Laplaciano puro. |
| OP-15 | Canny | pipeline 5 pasos | gaussiano + gradiente + non-max suppression + doble umbral + histéresis | Mejor calidad de borde. Parámetros: σ, umbral inferior, umbral superior. |

### A.4 Morfología matemática — operadores básicos

| ID | Operador | Fórmula | Efecto | Conserva forma |
|----|----------|---------|--------|----------------|
| OP-16 | Erosión | A ⊖ B | reduce contornos, elimina detalles pequeños, puede desunir objetos | no |
| OP-17 | Dilatación | A ⊕ B | aumenta contornos, fusiona objetos cercanos | no |

### A.5 Morfología matemática — operadores compuestos

| ID | Operador | Fórmula | Efecto | Conserva forma |
|----|----------|---------|--------|----------------|
| OP-18 | Apertura | A ∘ B = (A ⊖ B) ⊕ B | elimina ruido pequeño y protrusiones, separa objetos finamente unidos | sí |
| OP-19 | Clausura | A • B = (A ⊕ B) ⊖ B | rellena huecos pequeños, une fragmentos cercanos | sí |

### A.6 Morfología matemática — operadores avanzados (al menos uno obligatorio)

| ID | Operador | Fórmula | Detecta | Cuándo conviene |
|----|----------|---------|---------|-----------------|
| OP-20 | Gradiente morfológico | dilatación(A) − erosión(A) | bordes morfológicos | Bordes sin direccionalidad explícita; análogo a Sobel pero topológico. |
| OP-21 | Top Hat blanco | A − apertura(A, B) | detalles **claros sobre fondo más oscuro local** menores que B | Microcalcificaciones, marcas claras, defectos brillantes, texto blanco. |
| OP-22 | Top Hat negro (Black Hat) | clausura(A, B) − A | detalles **oscuros sobre fondo más claro local** menores que B | Texto negro sobre papel, grietas oscuras, vasos retinianos, defectos hundidos. |
| OP-23 | Reconstrucción morfológica (geodésica) | apertura/clausura por reconstrucción a partir de marker | preserva exactamente los objetos que sobreviven al marker | Limpieza de máscaras sin distorsionar bordes. No en temario; en scikit-image como `reconstruction`. |

### A.7 Elementos estructurales (parámetro transversal a A.4–A.6)

La **forma** del SE es a menudo más decisiva que la elección del operador. Variar el SE manteniendo el operador fijo es la mejor forma de generar el análisis comparativo que pide la rúbrica.

| ID | Forma | Cuándo conviene |
|----|-------|-----------------|
| SE-01 | Cuadrado k×k | Genérico isotrópico (4-conectividad). |
| SE-02 | Cruz / "plus" | 4-conectividad pura, menos agresivo que cuadrado. |
| SE-03 | Disco r | Mejor aproximación a isotropía circular real. |
| SE-04 | Diamante / rombo | 4-conectividad expansiva. |
| SE-05 | Hexágono | Aprox. circular en grilla discreta. |
| SE-06 | Línea horizontal L | Estructuras horizontales (cables, líneas de texto). |
| SE-07 | Línea vertical L | Estructuras verticales. |
| SE-08 | Línea direccional 45° / 135° | Estructuras diagonales (grietas inclinadas, vasos). |

---

## B. Bancos de imágenes disponibles

### B.1 Open-I (médico — NLM/NIH) — abierto

- URL: https://openi.nlm.nih.gov
- Acceso: libre, sin login. Hay endpoint de búsqueda (`/api/search`).
- Tipos disponibles:
  - Radiografías de tórax (CXR).
  - Mamografías (microcalcificaciones).
  - Fondo de ojo / retina (estructuras lineales: vasos).
  - Histología y microscopía.
  - Dermatología, oftalmología, ecografía, RMN, TC.
- Queries útiles:
  - `mammogram microcalcification` → puntos brillantes pequeños sobre tejido denso (match Top Hat blanco).
  - `retinal fundus` o `ocular fundus` → red vascular oscura sobre fondo anaranjado (match Black Hat con SE línea).
  - `chest x-ray PA` → radiografía torácica frontal (match segmentación pulmonar con apertura+clausura).
  - `histology cells` o `H&E stained` → células pegadas (match apertura para separación).
  - `skin lesion dermoscopy` → bordes irregulares (match gradiente morfológico).

### B.2 Science Source (industrial) — **problema de licencia**

- URL: https://www.sciencesource.com
- **No es realmente open-access**: es un banco de stock comercial; la mayoría de las imágenes son de pago y/o con licencia restringida.
- Recomendación: documentar esta observación en la sección Material y Métodos del paper como una limitación detectada en la guía, y usar alternativas open-access equivalentes para el dominio industrial:
  - **NEU Surface Defect Database** (Northeastern University) — 1.800 imágenes en escala de grises, 6 clases de defectos en plancha de acero laminada en caliente. Libre para investigación.
  - **DAGM 2007** (Heidelberg) — texturas con defectos sintéticos. Libre.
  - **MVTec AD** — 15 categorías industriales con anomalías. Licencia académica.
  - **Kaggle "Concrete Crack Images for Classification"** — 40 mil imágenes 227×227 de superficies de hormigón con/sin grietas.

### B.3 Satelital / ambiental — abierto

- **EOSDA LandViewer** — https://eos.com/landviewer/. Cuenta gratuita; descarga Sentinel-2, Landsat 8/9 en GeoTIFF o PNG.
- **Sentinel Hub Playground** — https://www.sentinel-hub.com/explore/sentinelplayground/. ESA. Acceso libre, exporta JPG.
- **Kaggle (datasets relevantes)**:
  - "Massachusetts Roads Dataset" → imágenes aéreas con carreteras (reto #5 estructuras lineales).
  - "CrackForest Dataset (CFD)" → 118 imágenes de grietas en pavimento, anotadas.
  - "DeepCrack" → 537 imágenes de grietas con ground-truth pixel-wise.
  - "Aerial Image Segmentation" — INRIA — edificios desde aerial.
- Modalidades disponibles satelital:
  - RGB (banda visible) — Sentinel-2 bandas B4, B3, B2.
  - NIR (infrarrojo cercano) — B8. Resalta vegetación.
  - SAR (radar Sentinel-1) — ruido speckle alto, candidato natural para filtro de mediana.
  - Multitemporales del mismo sitio.

---

## C. Mapeo de retos × operaciones × bancos

Para arrancar la discusión, cada celda de la matriz sugiere un emparejamiento natural. Una imagen puede atacar **varios retos**, pero hay que elegir uno como reto principal para no diluir el análisis.

| Reto del enunciado | Operación natural | Banco preferido | Imagen tipo |
|--------------------|-------------------|-----------------|-------------|
| #1 Detalles finos / texto en fondo complejo | Top Hat blanco (claros pequeños) o Black Hat (oscuros pequeños) | Open-I (mamografía), NEU (defectos) | Microcalcificaciones, defectos brillantes |
| #2 Refinar segmentación (residuos / huecos) | Apertura + Clausura | Open-I (CXR pulmones), Sentinel (vegetación) | Máscaras binarias post-segmentación |
| #3 Separar / reconectar objetos | Erosión iterativa (separar) o Dilatación (reconectar) | Open-I (histología), satelital (parcelas) | Células pegadas, granos |
| #4 Realzar bordes y contornos | Sobel + Gradiente morfológico (comparados) | Open-I (lesiones), satelital (edificios) | Lesiones dermatológicas, parcelas urbanas |
| #5 Estructuras lineales (grietas, fibras, cables, carreteras, vasos) | Top Hat / Black Hat con SE línea direccional (4 orientaciones) | Open-I (fondo ojo), Kaggle (grietas), satelital (carreteras) | Vasos retinianos, grietas en pavimento, red vial |

---

## D. Propuesta de 10 imágenes candidatas para discutir

> **ESTADO**: lista cerrada. Selección final = **5 imágenes** (ver `seleccion-final.md` para el detalle definitivo). De las 10 candidatas originales, sobrevivieron 3 con variaciones; se sumaron 2 imágenes fuera del catálogo original.

Cesta sobrepoblada a propósito. La idea era que el equipo eliminara 2–4 y se quedara con 6–8 imágenes finales asegurando cobertura completa de las operaciones obligatorias.

| ID | Estado | Dominio | Banco | Query / criterio concreto | Reto principal | Pipeline candidato | Resultado esperado | Operación avanzada |
|----|--------|---------|-------|---------------------------|----------------|---------------------|---------------------|--------------------|
| C-01 | ❌ DESCARTADA | Médico — mamografía | Open-I | `mammogram microcalcification` | #1 detalles finos | Gaussiano σ=1 → **Top Hat blanco** disco r=3 → umbral | Microcalcificaciones aisladas como puntos blancos sobre fondo negro, eliminando el tejido glandular | **Top Hat blanco** |
| C-02 | ✅ **SELECCIONADA → imagen_02** (con variación: terminó siendo angiografía con fluoresceína FAG, no fondo de ojo color → vasos CLAROS → **Top Hat blanco** en vez de Black Hat) | Médico — fondo de ojo | Open-I | `retinal fundus` (preferir alta resolución, color) | #5 estructuras lineales | Conversión a verde (mejor contraste vascular) → Gaussiano σ=1,5 → **Black Hat línea direccional** 4 orientaciones (0°, 45°, 90°, 135°) → unión por máximo | Red vascular completa realzada — vasos OSCUROS sobre fondo claro retinal | **Black Hat** + SE línea direccional |
| C-03 | ✅ **SELECCIONADA → imagen_01** (pipeline confirmado tal cual) | Médico — radiografía tórax | Open-I | `chest x-ray PA adult` | #2 refinar segmentación | Otsu (umbral global) → **apertura disco r=5** (elimina motas pequeñas) → **clausura disco r=10** (cierra huecos vasculares) | Máscara binaria limpia de los pulmones, sin artefactos pequeños ni agujeros internos | (compuestas básicas) |
| C-04 | ❌ DESCARTADA (la categoría "histología H&E" no se concretó; el reto #3 quedó cubierto por imagen_03 citología, ver fila extra abajo) | Médico — histología | Open-I | `histology H&E stained cells nuclei` | #3 separar objetos | Mediana k=3 → Otsu → **erosión disco r=2** iterativa (2 pasadas) → conteo de componentes conexas | Núcleos celulares separados, listos para conteo automático; comparación pre/post erosión en N° de componentes | (básicas) |
| C-05 | ❌ DESCARTADA | Industrial — defectos acero | NEU Surface Defect DB | clase `scratches` y/o `patches` | #1 detalles finos | Mediana k=5 → **Top Hat blanco** disco r=5 (defectos claros) **y/o Black Hat** disco r=5 (defectos oscuros) → umbral | Defectos resaltados sobre superficie metálica uniforme | **Top Hat blanco/negro** |
| C-06 | ✅ **SELECCIONADA → imagen_04** (con variación: pavimento CrackForest en vez de hormigón estrictamente; pipeline confirmado) | Industrial — grietas en hormigón | Kaggle (CrackForest o DeepCrack) | imagen con grieta visible y ruido de textura | #5 estructuras lineales | Mediana k=5 → **Black Hat línea direccional** múltiples orientaciones → unión por máximo | Trazado completo de la grieta, eliminando la textura granular del pavimento | **Black Hat** + SE línea |
| C-07 | ❌ DESCARTADA (Kaggle Massachusetts Roads requiere autenticación; no se pudo descargar automatizado) | Satelital — red vial | Kaggle Massachusetts Roads | imagen 500×500 con cruce de carreteras | #5 estructuras lineales | Gaussiano → **Sobel direccional + magnitud** **VS** **Top Hat blanco línea L=20** (comparativa cruzada) | Comparación lado a lado: bordes espaciales (Sobel) vs realce morfológico (Top Hat). Pivote del análisis comparativo del paper. | **Top Hat blanco** + SE línea |
| C-08 | ❌ DESCARTADA | Satelital — urbano | EOSDA / Sentinel-2 RGB | recorte de ciudad pequeña con parcelas | #4 realzar bordes | Bilateral → **gradiente morfológico** disco r=2 **VS** Canny (σ=2, umbrales 50/150) | Contornos de manzanas/parcelas urbanas; comparación gradiente morfológico vs Canny | **Gradiente morfológico** |
| C-09 | ❌ DESCARTADA | Satelital — vegetación con ruido speckle | Sentinel-1 SAR o NIR Sentinel-2 | terreno mixto cultivado | #2 refinar segmentación | **Mediana k=5** (ataque al speckle) → umbral NDVI o intensidad → **apertura cuadrado 5×5** → **clausura disco r=3** | Máscara de vegetación con bordes suaves, sin islas espurias | (compuestas básicas) |
| C-10 | ❌ DESCARTADA | Satelital — línea costera | EOSDA | tramo de costa con islas pequeñas | #5 lineal y #2 segmentación | Suavizado → umbral mar/tierra → **clausura SE línea** orientada con la costa → **gradiente morfológico** sobre la máscara | Línea costera continua extraída a partir de fragmentos discontinuos | **Gradiente morfológico** |

### D.0 Imágenes que se sumaron fuera del catálogo original C-01..C-10

Durante la descarga real surgieron dos imágenes que no estaban en la propuesta inicial pero que cierran retos no cubiertos por las 3 sobrevivientes (C-02, C-03, C-06):

| ID final | Origen del descubrimiento | Por qué se sumó | Pipeline definitivo |
|----------|---------------------------|------------------|---------------------|
| **imagen_03** citología (Open-I PMC4728095) | Open-I la clasificaba como "dermatología" pero al inspeccionar visualmente resultó ser citología con tinción Papanicolaou | Cubre el reto **#3 separar objetos** (que C-04 histología iba a cubrir pero no se concretó) y agrega un segundo contexto para apertura | gauss σ=1 → Otsu invertido → **apertura disco r=3** → conteo de componentes conexas → opcional **gradiente morfológico** para borde celular |
| **imagen_05** Amazonas (NASA GIBS) | Kaggle/Sentinel/EOSDA requerían autenticación; NASA GIBS resolvió el problema de "satelital sin login" | Cubre el dominio **satelital** que ningún otro candidato pudo cubrir tras el bloqueo de Kaggle (C-07 a C-10) | mediana k=5 → conversión Y → **Black Hat con SE disco r=5** (los ríos son dendríticos, no rectilíneos; disco gana sobre línea direccional) |

### D.x Resumen de selección final

| # | Imagen final | Origen en catálogo | Reto principal | Operación avanzada |
|---|--------------|---------------------|----------------|--------------------|
| imagen_01 | radiografía de tórax | C-03 directa | #2 segmentación pulmonar | apertura + clausura + gradiente morfológico |
| imagen_02 | angiografía retinal (FAG) | C-02 con variación | #5 vasos + #1 drusen | **Top Hat blanco** (no Black Hat como decía la propuesta) |
| imagen_03 | citología | **fuera de C-01..C-10** | #3 separar objetos | apertura + opcional gradiente |
| imagen_04 | grieta pavimento | C-06 directa | #5 grieta lineal | Black Hat línea direccional (vs Canny) |
| imagen_05 | Amazonas ríos | **fuera de C-01..C-10** | #5 ríos dendríticos | Black Hat disco |

**Cobertura final**: 100 % de retos del enunciado + 100 % de operaciones obligatorias + las 3 operaciones avanzadas del temario. Ver `seleccion-final.md` para los pipelines completos con todas las variaciones a comparar.

### D.1 Cobertura de operaciones obligatorias en las 10 candidatas (histórico)

> ⚠️ Esta tabla mide la cobertura de las **10 candidatas originales**, no de las 5 finalmente seleccionadas. Para la cobertura definitiva ver la sección D.x arriba o el doc `seleccion-final.md`.

| Operación obligatoria | Aparece en |
|------------------------|------------|
| Suavizado | C-01, C-02, C-04, C-05, C-06, C-07, C-09, C-10 |
| Realce de bordes (Sobel/Laplaciano/Canny) | C-07, C-08 |
| Erosión | C-04 |
| Dilatación | (implícita en aperturas y clausuras) |
| Apertura | C-03, C-09 |
| Clausura | C-03, C-09, C-10 |
| **Top Hat blanco (avanzada)** | C-01, C-05, C-07 |
| **Black Hat (avanzada extra)** | C-02, C-05, C-06 |
| **Gradiente morfológico (avanzada)** | C-08, C-10 |

Cobertura completa. Se pueden eliminar hasta **4 imágenes** manteniendo cobertura de todas las operaciones obligatorias y al menos dos avanzadas.

---

## E. Métricas cuantitativas (proponer al equipo para la sección Resultados)

La rúbrica pesa Resultados 3,5/10 (35 %). Lo cualitativo solo no alcanza para sobresaliente; hay que respaldar con números.

| Métrica | Cuándo aplicarla | Software |
|---------|-------------------|----------|
| PSNR / SSIM (vs ground truth o vs original) | suavizado / realce | scikit-image |
| Varianza local | nitidez después de unsharp | numpy |
| Entropía de Shannon | contenido de información | scipy.stats |
| RMS contrast | contraste global pre/post | numpy |
| Conteo de componentes conexas | separación de objetos (C-04) | scipy.ndimage |
| IoU contra ground truth | segmentación (C-03, C-09) si hay máscara | scikit-learn |
| Length / continuity de la estructura | grietas, vasos, carreteras (C-02, C-06, C-07, C-10) | scikit-image morphology |

---

## F. Decisiones que tiene que tomar el equipo

1. **Multi-dominio vs mono-dominio**: ¿incluimos las tres áreas (médico + industrial + satelital) o nos concentramos en una sola para profundizar?
2. **N° de imágenes final**: 10 (máximo) o reducir a 6–8 con mejor cobertura por imagen.
3. **Proporción por dominio** (si va multi): propuesta inicial 4 médicas + 3 industriales + 3 satelitales = 10.
4. **¿Aplicamos el mismo pipeline a todas las imágenes (riguroso, comparativo) o pipelines individualizados por reto (más realista)?**
5. **Operación avanzada principal**: el enunciado pide al menos una; nuestra propuesta es **Top Hat blanco + Black Hat + gradiente morfológico** (las tres). ¿Es overkill o vale la pena por análisis comparativo?
6. **¿Incluimos Science Source en el paper para criticarlo o lo omitimos?** Criticarlo agrega análisis crítico (sirve para la rúbrica de IA) pero ocupa espacio en M&M.

---

## G. Próximos pasos (post-discusión grupal)

1. Bajar las **6–10 imágenes acordadas** a `actividades/actividad-02/datos/raw/` con nombres `imagen_NN_<slug>.png`.
2. Auditar licencias y guardarlas en `datos/raw/LICENCIAS.md`.
3. Crear notebooks por imagen en `actividades/actividad-02/codigo/`:
   - `01_inventario_dataset.ipynb` — carga, conversión a gris, histograma original.
   - `02_<slug_imagen_NN>_pipeline.ipynb` — uno por imagen.
   - `99_metricas_consolidadas.ipynb` — tabla resumen para el paper.
4. Configurar estructura LaTeX IEEEtran en `actividades/actividad-02/latex/` (espejo de Act 1).
