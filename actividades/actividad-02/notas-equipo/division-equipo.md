# División del trabajo — Actividad 2 (10 imágenes, 5 personas)

## Resumen

- **10 imágenes en total** (límite máximo de la guía).
- **5 ya seleccionadas y descargadas** en OneDrive (imagen_01 a imagen_05).
- **5 por buscar**: cada miembro del equipo busca, descarga y procesa una imagen extra siguiendo el criterio conceptual de la fila C-XX que le tocó al azar.
- **Distribución equilibrada**: cada persona procesa **2 imágenes** (1 principal + 1 por buscar).

---

## A. Mapeo de retos × operaciones × bancos (referencia conceptual)

Esta matriz explica **por qué** cada fila de la tabla B propone los emparejamientos que propone. Una imagen puede atacar varios retos, pero hay que elegir uno como reto principal para no diluir el análisis.

| Reto del enunciado | Operación natural | Banco preferido | Imagen tipo |
|--------------------|-------------------|-----------------|-------------|
| #1 Detalles finos / texto en fondo complejo | Top Hat blanco (claros pequeños) o Black Hat (oscuros pequeños) | Open-I (mamografía), NEU (defectos) | Microcalcificaciones, defectos brillantes |
| #2 Refinar segmentación (residuos / huecos) | Apertura + Clausura | Open-I (CXR pulmones), Sentinel (vegetación) | Máscaras binarias post-segmentación |
| #3 Separar / reconectar objetos | Erosión iterativa (separar) o Dilatación (reconectar) | Open-I (histología / citología), satelital (parcelas) | Células pegadas, granos |
| #4 Realzar bordes y contornos | Sobel + Gradiente morfológico (comparados) | Open-I (lesiones), satelital (edificios) | Lesiones dermatológicas, parcelas urbanas |
| #5 Estructuras lineales (grietas, fibras, cables, carreteras, vasos) | Top Hat / Black Hat con SE línea direccional (4 orientaciones) | Open-I (fondo ojo), Kaggle (grietas), satelital (carreteras) | Vasos retinianos, grietas en pavimento, red vial |

---

## B. Distribución de las 10 imágenes (5 seleccionadas + 5 por buscar)

| ID | Persona | Estado | Dominio | Banco | Query / criterio concreto | Reto principal | Pipeline candidato | Resultado esperado | Operación avanzada |
|----|---------|--------|---------|-------|---------------------------|----------------|---------------------|---------------------|--------------------|
| C-01 | **Denisse** | 🔎 por buscar | Médico — mamografía | Open-I | `mammogram microcalcification` | #1 detalles finos | Gaussiano σ=1 → **Top Hat blanco** disco r=3 → umbral | Microcalcificaciones aisladas como puntos blancos sobre fondo negro, eliminando el tejido glandular | **Top Hat blanco** |
| C-02 | **Tatiana** | ✅ seleccionada → `imagen_02_angiografia_retinal.png` (variación: terminó siendo angiografía con fluoresceína FAG → vasos CLAROS → Top Hat blanco en vez de Black Hat) | Médico — fondo de ojo | Open-I | `retinal fundus` (preferir alta resolución, color) | #5 estructuras lineales | Conversión a verde (mejor contraste vascular) → Gaussiano σ=1,5 → **Black Hat línea direccional** 4 orientaciones (0°, 45°, 90°, 135°) → unión por máximo | Red vascular completa realzada — vasos OSCUROS sobre fondo claro retinal | **Black Hat** + SE línea direccional |
| C-03 | **Andres** | ✅ seleccionada → `imagen_01_radiografia_torax.png` (pipeline confirmado tal cual) | Médico — radiografía tórax | Open-I | `chest x-ray PA adult` | #2 refinar segmentación | Otsu (umbral global) → **apertura disco r=5** (elimina motas pequeñas) → **clausura disco r=10** (cierra huecos vasculares) | Máscara binaria limpia de los pulmones, sin artefactos pequeños ni agujeros internos | apertura + clausura + gradiente morfológico |
| C-04 | **Alberto** | ✅ seleccionada → `imagen_03_citologia_celulas.png` (variación: citología Papanicolaou en vez de histología H&E; mismo reto y pipeline) | Médico — histología / citología | Open-I | `histology H&E stained cells nuclei` o `Papanicolaou cytology` | #3 separar objetos | Mediana k=3 → Otsu → **apertura disco r=3** o **erosión iterativa** (2 pasadas) → conteo de componentes conexas | Núcleos celulares separados, listos para conteo automático; comparación pre/post en N° de componentes | apertura + opcional gradiente morfológico |
| C-05 | **Tatiana** | 🔎 por buscar | Industrial — defectos acero | NEU Surface Defect DB | clase `scratches` y/o `patches` | #1 detalles finos | Mediana k=5 → **Top Hat blanco** disco r=5 (defectos claros) **y/o Black Hat** disco r=5 (defectos oscuros) → umbral | Defectos resaltados sobre superficie metálica uniforme | **Top Hat blanco/negro** |
| C-06 | **Denisse** | ✅ seleccionada → `imagen_04_grieta_pavimento.jpg` (variación: pavimento CrackForest en vez de hormigón estrictamente) | Industrial — grietas en hormigón / pavimento | Kaggle (CrackForest o DeepCrack) | imagen con grieta visible y ruido de textura | #5 estructuras lineales | Mediana k=5 → **Black Hat línea direccional** múltiples orientaciones → unión por máximo → comparar contra Canny | Trazado completo de la grieta, eliminando la textura granular del pavimento | **Black Hat** + SE línea direccional |
| C-07 | **Alberto** | 🔎 por buscar | Satelital — red vial | Kaggle Massachusetts Roads | imagen 500×500 con cruce de carreteras | #5 estructuras lineales | Gaussiano → **Sobel direccional + magnitud** **VS** **Top Hat blanco línea L=20** (comparativa cruzada) | Comparación lado a lado: bordes espaciales (Sobel) vs realce morfológico (Top Hat) | **Top Hat blanco** + SE línea |
| C-08 | **Franco** | 🔎 por buscar | Satelital — urbano | EOSDA / Sentinel-2 RGB | recorte de ciudad pequeña con parcelas | #4 realzar bordes | Bilateral → **gradiente morfológico** disco r=2 **VS** Canny (σ=2, umbrales 50/150) | Contornos de manzanas / parcelas urbanas; comparación gradiente morfológico vs Canny | **Gradiente morfológico** |
| C-09 | **Andres** | 🔎 por buscar | Satelital — vegetación con ruido speckle | Sentinel-1 SAR o NIR Sentinel-2 | terreno mixto cultivado | #2 refinar segmentación | **Mediana k=5** (ataque al speckle) → umbral NDVI o intensidad → **apertura cuadrado 5×5** → **clausura disco r=3** | Máscara de vegetación con bordes suaves, sin islas espurias | apertura + clausura |
| C-10 | **Franco** | ✅ seleccionada → `imagen_05_amazonas_rios.jpg` (variación: ríos dendríticos del Amazonas → SE disco r=5 en vez de SE línea direccional) | Satelital — línea costera / red fluvial | NASA GIBS MODIS (variante de EOSDA) | escena satelital con cuerpos de agua y vegetación | #5 lineal + #2 segmentación | Suavizado (mediana k=5) → conversión Y → **Black Hat con SE disco** r=5 → opcional gradiente morfológico | Red hidrográfica realzada sobre selva, mostrando ríos como estructura ramificada | **Black Hat** + SE disco |

---

## Resumen por persona (2 imágenes c/u)

| Persona | Principal (ya descargada) | Por buscar (1 imagen extra) |
|---------|---------------------------|------------------------------|
| **Andres** | C-03 imagen_01 radiografía tórax | C-09 vegetación con speckle (Sentinel-1 SAR o NIR) |
| **Tatiana** | C-02 imagen_02 angiografía retinal (FAG) | C-05 defectos en acero (NEU Surface Defect DB) |
| **Alberto** | C-04 imagen_03 citología Papanicolaou | C-07 red vial (Kaggle Massachusetts Roads) |
| **Denisse** | C-06 imagen_04 grieta en pavimento (CrackForest) | C-01 mamografía con microcalcificaciones (Open-I) |
| **Franco** | C-10 imagen_05 ríos Amazonas (NASA GIBS) | C-08 satelital urbano (EOSDA / Sentinel-2 RGB) |