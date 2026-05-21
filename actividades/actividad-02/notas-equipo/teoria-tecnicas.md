# Teoría de técnicas — referencia para elegir el pipeline

Documento de consulta para discusión grupal. Agrupa **por objetivo** (qué queremos conseguir) y dentro de cada objetivo lista las técnicas con principio, parámetros, cuándo conviene, cuándo NO conviene y mapping a los retos del enunciado.

## 0. Marco mental — los cuatro problemas que resuelven todas estas técnicas

Toda imagen real tiene cuatro problemas posibles, en distintas combinaciones:

| Problema | Síntoma visual | Familia que ataca |
|----------|----------------|-------------------|
| **Ruido** (granular, sal-y-pimienta, speckle) | puntos espurios, "moteado" | Suavizado (paso bajo) |
| **Desenfoque / falta de nitidez** | bordes difusos, detalles perdidos | Realce (paso alto, unsharp) |
| **Bajo contraste** | histograma estrecho, gris uniforme | Histograma (Tema 6) **+** Top Hat (rescata locales) |
| **Estructura morfológica errónea** (objetos pegados, fragmentados, máscaras con huecos o residuos) | morfología del binarizado o del realce no se corresponde con el objeto real | Morfología matemática |

Las 5 *operaciones obligatorias* del enunciado (espaciales-suavizado, espaciales-realce, morfológicas básicas, compuestas y avanzadas) cubren los 4 problemas. Elegir un reto = elegir cuál problema es el dominante.

---

## A. Familia: Suavizado (paso bajo) — atacan **ruido**

**Principio físico:** atenuar las variaciones bruscas de intensidad píxel-a-píxel. Equivalente frecuencial: dejar pasar frecuencias bajas, cortar las altas (donde vive el ruido).

**Regla matemática común:** todos los coeficientes del kernel son **positivos** y **suman 1** (preservan el nivel medio = componente DC).

| Técnica | Cómo funciona | Parámetros | Cuándo conviene | Cuándo NO |
|---------|----------------|------------|------------------|-----------|
| **Box filter (media uniforme)** | promedio simple en ventana k×k | tamaño k impar (3, 5, 7…) | baseline didáctico, ruido gaussiano leve | bordes importantes (los desenfoca uniformemente) |
| **Gaussiano** | promedio ponderado con G(x,y;σ) = exp(−(x²+y²)/2σ²) | tamaño k, σ | estándar, isotrópico, preserva mejor los bordes que el box | ruido sal-y-pimienta (no lo elimina, lo "esparce") |
| **Mediana** (no lineal) | reemplaza cada píxel por la mediana de su vecindad | tamaño k impar | **ruido sal-y-pimienta**, conserva bordes mejor que cualquier lineal | imágenes con ruido gaussiano (subóptimo) |
| **Bilateral** (no lineal) | promedio ponderado por cercanía espacial **y** similitud de intensidad | σ_espacial, σ_intensidad | suavizar dentro de regiones sin difuminar los bordes entre regiones | barato no es; computacionalmente caro |

**Trade-off central:** *tamaño del kernel*
- kernel chico (3×3) → poco suavizado, preserva detalle, deja ruido residual
- kernel grande (9×9) → elimina más ruido pero **desenfoca contornos**

**Cómo justificar en M&M (oro para la rúbrica):**
- "Se probó kernel k = {3, 5, 7, 9} sobre la imagen X. k = 5 ofreció el mejor compromiso medido por SSIM contra la imagen ground truth: 0.92 vs 0.85 con k = 9."

---

## B. Familia: Realce / afilado (paso alto) — atacan **desenfoque** y **detalles débiles**

**Principio físico:** magnificar las variaciones bruscas. Equivalente matemático: aproximar la derivada de la señal (la derivada es máxima donde hay cambios). Equivalente frecuencial: dejar pasar frecuencias altas.

**Regla matemática común:** coeficientes **positivos y negativos**, **suman 0** (cancelan la componente DC).

| Técnica | Cómo funciona | Parámetros | Cuándo conviene |
|---------|----------------|------------|-----------------|
| **Derivada 1° orden direccional** | kernels tipo [[1,0,−1]; …] o [[1,1,1]; [0,0,0]; [−1,−1,−1]] | dirección (H/V/diag) | bordes **gruesos**, respuesta acusada en escalones (rampas) |
| **Laplaciano (2° orden)** | [[−1,−1,−1]; [−1,8,−1]; [−1,−1,−1]] o variante 4-vec | variante 4 u 8 vecinos | detalles **finos**, isotrópico (todas las direcciones), doble respuesta en escalones |
| **Unsharp masking** | resultado = I + k·(I − suavizado(I)) | k (factor de realce), kernel suavizado | aumentar nitidez perceptual **sin** crear bordes falsos |
| **High-boost** | generalización con k > 1 | k | realce fuerte preservando el fondo |

**Insight clave:** la 1ª derivada produce bordes anchos en perfiles tipo rampa; la 2ª derivada (Laplaciano) los produce finos y con **doble respuesta** (un pico positivo y otro negativo a cada lado). Esta diferencia se traduce en que:
- 1° derivada → **localizar** bordes (sirve para encontrar dónde están).
- 2° derivada → **realzar** detalles finos como puntos o líneas delgadas.

**Trade-off central:** realzar = amplificar también el ruido. Por eso casi siempre se hace **suavizado ANTES** (LoG = Laplaciano del Gaussiano = combina los dos pasos).

---

## C. Familia: Detección de bordes (caso especial de realce) — generan **mapa de contornos**

Es un *subconjunto* de la familia B, pensado para sacar UNA salida que sea "una máscara binaria con los bordes". Todos los operadores se basan en aproximar el gradiente (∇I).

| Operador | Tamaño | Característica distintiva | Cuándo conviene |
|----------|--------|----------------------------|------------------|
| **Roberts** | 2×2 | rápido; detecta diagonales 45°/135° | imagen muy limpia, búsqueda de bordes diagonales |
| **Prewitt** | 3×3 sin peso central | uniforme, separa H/V | bordes con ruido moderado |
| **Sobel** | 3×3, peso 2 en el centro | **más robusto al ruido** que Prewitt | estándar de facto para gradiente discreto |
| **Scharr** | 3×3, coef [3,10,3] | mejor precisión rotacional | cuando se necesita orientación precisa |
| **LoG (Laplaciano del Gaussiano)** | gaussiano + Laplaciano | reduce sensibilidad al ruido del Laplaciano puro | bordes finos pero con ruido moderado |
| **Canny** | pipeline 5 pasos | **mejor calidad final**: gaussiano + gradiente + non-max suppression + doble umbral + tracking por histéresis | bordes ya "listos para usar", binarios, finos, conectados |

**Insight clave:** Sobel y Prewitt devuelven una *magnitud de gradiente* (imagen continua de grises). Canny devuelve una *máscara binaria de bordes*. No son intercambiables — son resultados distintos. Si querés "ver los bordes resaltados" sin binarizar, usá Sobel. Si querés "una traza de bordes lista para ser una entrada de procesamiento posterior", usá Canny.

---

## D. Familia: Morfología básica (erosión + dilatación) — atacan **morfología** de regiones binarias o de escala de grises

**Principio:** definir una "regla de vecindad" mediante un **elemento estructural (SE)** — una pequeña forma (cuadrado, cruz, disco, línea…) que recorre la imagen y "decide" qué hacer con cada píxel.

| Operador | Notación | Qué hace | Conserva forma |
|----------|----------|----------|----------------|
| **Erosión** | A ⊖ B | reduce contornos, elimina detalles pequeños, puede **desunir objetos pegados** | NO |
| **Dilatación** | A ⊕ B | aumenta contornos, **rellena huecos pequeños**, fusiona objetos cercanos | NO |

**Insight crítico:** erosión ≠ inversa de dilatación. Aunque "se desbalanceen", la composición NO restaura la imagen original (eso lo veremos en la familia E con apertura/clausura).

**El SE es lo más importante (aún más que la operación):** la *forma* del SE define a qué responde la operación.
- SE cuadrado → respuesta isotrópica (todas las direcciones).
- SE línea horizontal → responde solo a estructuras horizontales.
- SE disco → mejor isotropía circular real.
- SE diamante → 4-conectividad.

**Trade-off central:** tamaño del SE.
- SE chico (3×3) → cambios sutiles.
- SE grande (15×15) → cambios dramáticos pero pueden borrar estructuras legítimas.

---

## E. Familia: Morfología compuesta (apertura + clausura) — **preservan forma**, limpian

**Apertura = erosión + dilatación**, A ∘ B = (A ⊖ B) ⊕ B
**Clausura = dilatación + erosión**, A • B = (A ⊕ B) ⊖ B

Ambas combinan los operadores básicos pero **conservan la forma global del objeto** (mientras que erosión o dilatación solas no lo hacen).

| Operador | Efecto neto | Cuándo usar |
|----------|-------------|-------------|
| **Apertura (A ∘ B)** | elimina **detalles pequeños y protrusiones claras** (puntos brillantes pequeños sobre fondo más oscuro local); separa objetos finamente unidos por puentes | máscara binaria con motas espurias; objetos pegados que hay que distinguir |
| **Clausura (A • B)** | rellena **huecos pequeños oscuros** dentro de un objeto y une fragmentos cercanos | máscara binaria con agujeros internos; objetos fragmentados que hay que reconectar |

**Memnotecnia:**
- **Apertura** abre espacios → **separa**.
- **Clausura** cierra agujeros → **une**.

**Trick del Tema 9 (pregunta 8 del test):** si querés quedarte con las estructuras *grandes* y eliminar las *pequeñas*, hacé una **apertura**: la erosión primero borra las chicas, después la dilatación recupera el tamaño de las que sobrevivieron. La clausura haría lo opuesto (consolidar lo que ya está agrupado).

---

## F. Familia: Morfología avanzada — **resaltan** detalles específicos

Esta es la familia que el enunciado pide explícitamente (mínimo 1). Son combinaciones que extraen *justo lo que la apertura o la clausura eliminan*.

| Operador | Fórmula | Qué resalta | Mejor caso de uso |
|----------|---------|-------------|--------------------|
| **Gradiente morfológico** | dilatación(A) − erosión(A) | bordes morfológicos | bordes sin direccionalidad explícita; alternativa a Sobel |
| **Top Hat blanco** | A − apertura(A, B) | detalles **claros pequeños** sobre fondo más oscuro local, más chicos que B | microcalcificaciones, marcas claras, texto blanco, defectos brillantes |
| **Top Hat negro (Black Hat)** | clausura(A, B) − A | detalles **oscuros pequeños** sobre fondo más claro local, más chicos que B | texto negro sobre papel, **vasos retinianos**, **grietas oscuras**, defectos hundidos |

**El secreto de Top Hat / Black Hat:** son operaciones de *diferencia*. La apertura "borra" detalles claros pequeños → restando obtenés justo esos detalles. Mismo razonamiento dual para Black Hat con clausura.

**Por qué son las más útiles para los retos del enunciado:**
- **Reto #1 detalles finos sobre fondo complejo** → Top Hat blanco si el detalle es claro, Black Hat si es oscuro. Restan exactamente el fondo de iluminación variable.
- **Reto #5 estructuras lineales** → Top Hat o Black Hat **con SE línea direccional**. El SE matchea la forma a destacar; la diferencia con la apertura/clausura "limpia" todo lo no-lineal.

---

## G. Matriz de decisión: reto del enunciado × familia de técnicas

| Reto del enunciado | Familia primaria | Operación específica | Operación avanzada candidata |
|--------------------|------------------|----------------------|-------------------------------|
| **#1 Detalles finos / texto en fondo complejo** | F. avanzada | **Top Hat blanco** (claros) o **Black Hat** (oscuros) | ✓ |
| **#2 Refinar segmentación (residuos, huecos)** | E. compuesta | **Apertura** (elimina motas) **+ Clausura** (rellena huecos) | (gradiente morfológico opcional para validar borde) |
| **#3 Distinguir / reconectar objetos** | D. básica + E. compuesta | **Erosión** iterativa (separar) o **Dilatación** (reconectar); **apertura** para separar respetando forma | — |
| **#4 Realzar bordes y contornos** | B. realce + C. detección + F. avanzada | **Sobel** o **Canny** **+** **Gradiente morfológico** | ✓ (gradiente morfológico) |
| **#5 Estructuras lineales (grietas, fibras, cables, carreteras)** | F. avanzada con SE direccional | **Top Hat / Black Hat con SE línea** en 4 orientaciones (0°, 45°, 90°, 135°) → unión por máximo | ✓ |

---

## H. Heurísticas para diseñar el pipeline (orden de operaciones)

1. **Suavizar antes de afilar.** Si no, amplificás ruido. Pipeline típico de realce: `gauss(σ=1) → Laplaciano` (= LoG).
2. **Reducir ruido antes de segmentar.** Si binarizás con ruido presente, después tenés que limpiar con morfología cara. Mejor: `mediana(k=5) → umbral`.
3. **Apertura antes que clausura** *casi siempre*. Primero eliminás motas espurias, después rellenás huecos. Si invertís: la clausura rellena huecos *incluyendo* las motas, que después la apertura no puede sacar limpiamente.
4. **Tamaño del SE ≈ tamaño de la estructura a eliminar o resaltar.** SE más chico que el detalle → no lo afecta. SE más grande → lo destruye o lo extrae enterito. Para Top Hat de marca de 5 px de ancho → SE de radio 5–7.
5. **SE direccional cuando hay una orientación dominante.** Cables horizontales → SE línea horizontal. Si hay 4 orientaciones (red de grietas) → 4 aplicaciones con SE rotado + unión por máximo.
6. **Comparar configuraciones es lo que la rúbrica premia.** No alcanza con "elegí k=5 porque sí". Sí alcanza con "probé k = 3, 5, 7, 9 y medí SSIM y σ-residual; k = 5 minimiza ruido sin perder bordes".

---

## I. Trade-offs canónicos para mencionar en M&M y Resultados

| Trade-off | Si lo aumentás | Si lo disminuís |
|-----------|----------------|------------------|
| Tamaño kernel suavizado | menos ruido, más desenfoque | más detalle, más ruido |
| σ del gaussiano | banda más estrecha, más suavizado isotrópico | menos suavizado, comportamiento más impulsivo |
| Tamaño del SE morfológico | cambios más dramáticos, destruye más detalle | cambios sutiles, deja artefactos pequeños |
| k de unsharp masking | más nitidez, halos visibles en bordes fuertes | menos realce, imagen perceptualmente blanda |
| Umbral inferior de Canny | más bordes (incluido ruido) | menos bordes (más limpios pero discontinuos) |

---

## J. Cuándo NO usar cada familia (errores típicos a evitar)

- **NO uses gaussiano para ruido sal-y-pimienta** → usá mediana. El gaussiano lo esparce en lugar de eliminarlo.
- **NO uses Canny sin haber suavizado primero** → ya lo hace internamente, pero subóptimamente.
- **NO uses Laplaciano sobre imagen con ruido** → la 2ª derivada amplifica ruido en cuadrado. Aplicá gaussiano primero (LoG).
- **NO uses erosión "para limpiar motas" sin dilatación después** → la imagen queda más chica y deformada. Eso es lo que hace la apertura, que combina ambos.
- **NO uses Top Hat blanco para detectar elementos oscuros** → usá Black Hat. Es el error más común. Si el detalle es oscuro sobre fondo claro, Top Hat blanco da una imagen casi negra inútil.
- **NO mezcles el espacio de la imagen y el espacio de la máscara** en morfología: pensá si estás operando sobre la imagen original en grises o sobre una binarización previa. Las dos cosas son válidas pero tienen interpretaciones distintas.

---

## K. Cheat-sheet final (1 minuto)

```
RUIDO   → mediana (sal-y-pimienta) o gaussiano (granular)
DESENFOQUE → unsharp masking o Laplaciano
BAJO CONTRASTE → histograma (Tema 6) o Top Hat para fondo variable
MÁSCARA SUCIA (motas) → apertura
MÁSCARA AGUJEREADA → clausura
OBJETOS PEGADOS → erosión iterativa o apertura
DETALLES FINOS CLAROS → Top Hat blanco
DETALLES FINOS OSCUROS → Black Hat
GRIETAS / VASOS / CABLES → Top Hat o Black Hat con SE LÍNEA en 4 orientaciones
BORDES → Sobel (continuo) o Canny (binario) o Gradiente morfológico
```

## Referencias temario

- Tema 7 (Operaciones espaciales): apartados 7.2 (paso bajo/paso alto), 7.3 (detección de bordes).
- Tema 9 (Morfología matemática): apartados 9.3 (SE), 9.4 (erosión/dilatación), 9.5 (apertura/clausura), 9.6 (gradiente morfológico), 9.7 (Top Hat).
- González & Woods (2008). *Digital image processing*. Pearson — referencia bibliográfica común a ambos temas.
