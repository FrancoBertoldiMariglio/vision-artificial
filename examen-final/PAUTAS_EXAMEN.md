# Pautas de examen — Visión Artificial

> Información consolidada a partir de la clase 10 (sesión de repaso, 2026-05-29) y el PDF oficial de ejercicios (`EjerciciosVisiónArtificial.pdf`). Lo marcado con ⚠️ **POR CONFIRMAR** todavía no fue comunicado oficialmente por el coordinador.

## 1. Funcionamiento general

- **Modalidad:** examen presencial / sincrónico, escrito.
- **Duración:** ⚠️ POR CONFIRMAR (sin comunicación oficial; típico UNIR: 90 min).
- **Tipo de evaluación:** problemas prácticos de cálculo, **NO entra código**.
- **Material permitido:**
  - ✅ Calculadora científica (necesaria para logaritmos).
  - ⚠️ POR CONFIRMAR: apuntes / formulario. El profe dijo "como este año el examen cambia un poco, hay que ver si el tema de los apuntes va a cambiar con respecto al año pasado". Cuando se publique el anuncio se actualiza esta sección.
- **Operación más compleja esperada:** logaritmo (decibelios, gamma, gaussianos).

## 2. Peso en la nota final

| Componente | Peso | Detalle |
|---|---|---|
| Examen final (problemas) | ⚠️ POR CONFIRMAR | Parte teórica del curso. |
| Actividades prácticas | ⚠️ POR CONFIRMAR | Trabajos entregables (Act 1, Act 2, Act 3). |

El profe diferenció en clase 10 entre:
- **Parte que sale en la nota**: examen + actividades.
- **Parte "de valor"**: contenidos avanzados (YOLO, SAM, deep learning) que NO entran al examen pero se enseñan por relevancia profesional.

## 3. Estructura del examen

> Confirmado en clase 10: *"el examen van a ser dos problemas"*.

- **Cantidad de ejercicios:** 2 problemas.
- **Naturaleza:** cálculo numérico exacto sobre matrices pequeñas (3×3, 4×4, 5×5) o señales 1D.
- **No hay:** preguntas teóricas largas, desarrollos conceptuales puros, ni pseudocódigo.
- **Sí hay:** justificación breve de cada cálculo (continuidad, signos, interpretación del resultado).

## 4. Temas que entran (calculables)

Estos son los bloques que aparecen en los ejercicios oficiales y que generan problemas calculables:

| Tema | Bloque | Tipo de problema esperado |
|---|---|---|
| 1-3 | Fundamentos + dB | Conversión intensidad ↔ dB, diferencia de niveles, despeje inverso (de dB a cociente) |
| 6 | Transformaciones de intensidad | Lineal `s=ar+b` dado mapeo; gamma `s=cr^γ` con dos pares; lineal a trozos con continuidad |
| 7 | Filtrado espacial | Convolución/correlación 3×3 manual; Laplaciano + realce `f_R=f+αg`; diseño de filtros direccionales; estimación de σ del Gaussiano |
| 8 | Transformada de Fourier | Identificación de espectros 2D, Nyquist-Shannon, aliasing, efecto de rotación 90° |
| 9 | Morfología matemática | Erosión, dilatación, apertura `(I⊖se)⊕se`, cierre, gradientes interno/externo, conteo de objetos con AND lógico |

## 5. Temas que NO entran (conceptual o avanzado)

Estos sí los vio el profe pero **no aparecen como problema en el examen**:

- Tema 10: Segmentación (GVF / Active Contour Models, Watershed, Graph-cut, agregación multiescala).
- Tema 11+: YOLO, SAM (Segment Anything), modelos de deep learning para visión.
- Bibliografía adicional: el profe dijo *"la bibliografía en esta asignatura, a mi parecer, es un poco más opcional"*.

A lo sumo pueden aparecer como **pregunta corta de interpretación** dentro de un problema (ej. "¿qué algoritmo elegirías para X y por qué?").

## 6. Ejercicios esperados — tipología concreta

Los 21 problemas del PDF oficial `EjerciciosVisiónArtificial.pdf` cubren todos los patrones posibles. Tipología resumida:

### A. Sonido / decibelios (Probs 1-3)
- Calcular dB dado `I` y `I₀`.
- Diferencia de niveles en dB dado cociente de intensidades.
- Despejar el cociente de intensidades dado `ΔL`.

### B. Transformación lineal (Prob 4)
- Dado `(r_min, r_max) → (s_min, s_max)`, hallar `a` y `b`.

### C. Transformación gamma (Prob 5)
- Sistema de 2 ecuaciones con 2 incógnitas, despejar `γ` con `ln`, luego `c`.

### D. Lineal a trozos (Prob 6)
- Construir `T(r)` por tramos, verificar continuidad, evaluar en puntos, discutir compresión/expansión por tramo.

### E. Filtros de suavizado (Probs 7, 12, 14)
- Aplicar filtro 3×3 (box, gaussiano) sobre subimagen con padding, calcular píxel central, relacionar con media local, estimar σ.

### F. Realce con Laplaciano (Prob 8)
- Calcular `g(x,y) = h_L * f`, hallar `α` para que `f_R = f + αg` dé un valor objetivo, discutir saturación.

### G. Detección de bordes direccional (Probs 9-11)
- Diseñar filtro 3×3 que resalte transiciones horizontales/verticales/diagonales.
- Distinguir correlación vs convolución (rotar kernel 180°).
- Justificar signo y distribución de coeficientes.

### H. Fourier (Probs 13 + ejercicios nuevos t8)
- Identificar `f_max` y `f_s` desde un espectro.
- Analizar aliasing si `f_s` baja un X%.
- Asociar patrones espaciales a espectros 2D (rayas → línea perpendicular).
- Efecto de rotación 90° de la imagen sobre su espectro.
- Relación entre σ del gaussiano y patrones a eliminar (caso sombreado de tablero).

### I. Morfología binaria (Probs 15-17 + t9 nuevo)
- Calcular erosión y dilatación con elemento estructurante (centrado o descentrado).
- Apertura y cierre — interpretar qué se elimina/rellena.
- Gradientes interno y externo.
- Conteo/separación de objetos por tamaño (apertura grande → dilatación → AND con original).

## 7. Estrategia de estudio recomendada

1. **Resolver los 21 problemas del PDF oficial** a mano, con calculadora. Es el mejor proxy de lo que va a venir.
2. **Memorizar el ayuda-memoria** (`ayuda-memoria/ayuda_memoria.pdf`) — densidad alta de fórmulas y trampas.
3. **Asegurar los logaritmos clave**: `log₁₀ 2 = 0.301`, `log₁₀ 3 = 0.477`, `log₁₀ 5 = 0.699`, `ln 2 = 0.693`.
4. **Distinguir convolución vs correlación** — si el kernel es asimétrico, rotarlo 180° antes de convolucionar.
5. **Practicar el cálculo manual de un filtro 3×3** hasta que salga en <2 min con padding por replicación.
6. **Dibujar 4-5 espectros tipo** (rayas, grilla, natural) y entrenar la asociación visual.

## 8. Trampas frecuentes (anti-fallo)

> Lista corta — la versión extendida está en el ayuda-memoria.

- Olvidar **saturar a [0, 255]** al final → respuesta fuera de rango.
- Aplicar **correlación cuando piden convolución** (o viceversa) sin rotar 180°.
- Errar la **continuidad** en transformaciones a trozos (no encajan los `b` entre tramos).
- Confundir **apertura** (elimina salientes) con **cierre** (rellena huecos).
- Mal posicionar el **origen del elemento estructurante** en morfología cuando está descentrado.
- Olvidar que el espectro de Fourier rota **perpendicular** al patrón espacial.

## 9. Por confirmar — pendientes del coordinador

- [ ] Duración exacta del examen.
- [ ] Si se permite llevar apuntes / formulario impreso.
- [ ] Peso porcentual exacto de examen vs actividades en la nota final.
- [ ] Fecha y modalidad (presencial / online supervisado).

Cuando el profe publique el anuncio oficial, actualizar las secciones marcadas con ⚠️.

---

**Fuentes:**
- `clases/clase-10/transcripcion.txt` (sesión de repaso, 2026-05-29).
- `examen-final/EjerciciosVisiónArtificial.pdf` (problemas oficiales de cátedra, dic 2025).
- `examen-final/Ejercicios-20260601/` (ejercicios complementarios por tema).
