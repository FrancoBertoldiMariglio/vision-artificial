# Análisis de Transcripción — Clase 2: Visión Artificial (Maestría en IA - UNIR)

**Materia:** Visión Artificial
**Clase:** 2
**Tema cubierto:** Tema 3 — Muestreo y Cuantificación de Señales

---

## SECCIÓN 1: 🎯 Puntos Clave & Avisos

### 1.1 — ⚠️ Avisos Administrativos y Logísticos

> ⚠️ **[Asistencia]**: Se han incorporado nuevos alumnos a la asignatura. El profesor detectó 61-63 participantes conectados, notablemente más que en la clase anterior.

> ⚠️ **[Documentación]**: La documentación de los temas 1 y 2 ya fue subida. La documentación del tema 3 será subida después de esta clase.

> ⚠️ **[Clase anterior]**: En la clase 1 se cubrieron los temas 1 (introductorio) y 2 (introductorio pero con contenido potencialmente evaluable en examen).

> ⚠️ **[Próxima clase]**: La semana siguiente es festivo en España, por lo que NO habrá clase. La siguiente sesión será dos semanas después, donde se continuará con el siguiente tema.

> ⚠️ **[Examen]**: El profesor indicó que realizará varias sesiones de preparación de examen con ejercicios prácticos, ya que en cuatrimestres anteriores esta estrategia incrementó significativamente el porcentaje de aprobados. Mencionó que los ejercicios tipo del examen son similares a los resueltos en clase.

> ⚠️ **[Estructura de la asignatura]**: La asignatura tiene una zona teórica donde se explican los conceptos, y luego sesiones de ejercicios prácticos. En principio hay una sesión de ejercicios programada, pero el profesor suele agregar varias más para mejorar el rendimiento en el examen.

> ⚠️ **[Dudas]**: El profesor recuerda que cualquier duda puede plantearse por el foro sin problema.

---

### 1.2 — 📌 Conceptos Técnicos Clave

> **Concepto**: Muestreo (Sampling)
> **Definición/Explicación**: El muestreo es el proceso de tomar muestras discretas de una señal analógica (continua) a intervalos regulares de tiempo. Se captura el valor de la señal cada cierto periodo T (periodo de muestreo). La frecuencia de muestreo f(s) = 1/T indica cada cuánto tiempo se toma una muestra de la señal.
> **Ejemplo mencionado**: El profesor dibujó una señal continua y mostró cómo al tomar muestras en intervalos regulares se obtienen puntos discretos que representan la señal original. Comparó frecuencias de muestreo bajas (pocos puntos, poca información) vs. altas (muchos puntos, más información pero mayor costo computacional).

> **Concepto**: Cuantificación (Quantization)
> **Definición/Explicación**: La cuantificación es el proceso de discretizar una señal continua en el dominio del tiempo o del espacio en un conjunto finito de valores discretos. Se refiere a cuántos niveles de valores distintos se utilizan para representar la amplitud de la señal (eje Y). Con n bits de cuantificación se tienen 2^n niveles posibles. Por ejemplo: 1 bit → 2 valores, 2 bits → 4 valores, 3 bits → 8 valores, 4 bits → 16 valores.
> **Ejemplo mencionado**: El profesor usó un programa de producción musical (DAW) para demostrar visualmente y auditivamente la cuantificación. Grabó una señal sinusoidal pura con alta cuantificación (señal suave y limpia) y luego aplicó un efecto "Redux" (bit crusher) reduciendo los bits a 2 (4 niveles), mostrando cómo la señal se deforma en escalones y el sonido pierde calidad drásticamente.

> **Concepto**: Aliasing
> **Definición/Explicación**: El aliasing ocurre cuando la frecuencia de muestreo es insuficiente para representar correctamente la señal. Con pocos puntos de muestreo, una misma serie de muestras podría corresponder a múltiples señales diferentes, generando ambigüedad. El profesor lo ilustró: "para unos mismos puntos podríamos tener muchas señales distintas, que esto es lo que se llama el aliasing".
> **Ejemplo mencionado**: El profesor dibujó puntos discretos y mostró que distintas curvas podrían pasar por esos mismos puntos, generando representaciones erróneas de la señal original.

> **Concepto**: Teorema de Nyquist (Criterio de muestreo)
> **Definición/Explicación**: Para resolver todo el contenido frecuencial de una señal sin aliasing, la frecuencia de muestreo debe ser **mayor que el doble de la frecuencia máxima** presente en la señal: f_s > 2 · f_max. Este es el criterio fundamental para evitar aliasing.
> **Ejemplo mencionado**: Dado una señal con componentes en 100π, 200π y 500π radianes:
> - Se convierten a hercios dividiendo entre 2π → 50 Hz, 100 Hz, 250 Hz
> - f_max = 250 Hz
> - f_s mínima = 2 × 250 = 500 Hz
> - Si muestreamos a 400 Hz → **SÍ hay aliasing**
> - Si muestreamos a 600 Hz → **NO hay aliasing**

> **Concepto**: Conversión radianes a hercios
> **Definición/Explicación**: Cuando las frecuencias están expresadas en radianes (indicadas por la presencia del símbolo π), se convierten a hercios dividiendo entre 2π. Fórmula: f (Hz) = ω / 2π. "Siempre que haya pi, siempre que esté el símbolo de pi, implica que esto está en radianes."
> **Ejemplo mencionado**: 500π rad/s → 500π / 2π = 250 Hz

> **Concepto**: Filtro paso bajo (preprocesamiento anti-aliasing)
> **Definición/Explicación**: Antes del muestreo, se puede aplicar un filtro paso bajo que corta todas las frecuencias por encima de la frecuencia máxima deseada, eliminando contenido frecuencial que podría causar aliasing. Luego, se asegura que la frecuencia de muestreo sea mayor que el doble de esa frecuencia máxima.

> **Concepto**: Conversor analógico-digital (ADC)
> **Definición/Explicación**: El flujo completo de digitalización es: señal analógica → muestreo (sampling) → cuantificación → procesamiento digital. Opcionalmente, se puede reconvertir a señal analógica. La ventaja de la señal digital es que es más eficiente, ocupa menos espacio y las operaciones son más rápidas. La desventaja es la pérdida de información.

> **Concepto**: Tasa de bits (Bit rate)
> **Definición/Explicación**: Se define como la cantidad de bits transmitidos o procesados por unidad de tiempo, medida en bits por segundo. Tasa de bits = tasa de muestreo × bits de cuantificación.

> **Concepto**: Niveles de intensidad en imágenes
> **Definición/Explicación**: En imágenes normales, cada píxel puede tener valores de 0 a 255 (2^8 = 256 niveles). En imágenes binarias (blanco y negro): 0 = negro, 255 = blanco. Se pueden usar menos bits (por ejemplo, 2^3 = 8 niveles) perdiendo riqueza tonal.

---

### 1.3 — 💡 Recomendaciones del Profesor

> 💡 **Preparación del examen**: El profesor marca con "momento bombillita" 💡 los contenidos que probablemente aparezcan en el examen. En esta clase señaló:
> - Ejercicios de cálculo de frecuencia de muestreo mínima para evitar aliasing (similares al ejemplo de la señal con componentes sinusoidales)
> - Conversión de radianes a hercios
> - Determinar si una configuración de muestreo produce aliasing o no

> 💡 **Sesiones de ejercicios**: El profesor realizará varias sesiones de preparación de examen con ejercicios prácticos (más de la que está programada oficialmente), porque ha comprobado empíricamente que esto mejora el porcentaje de aprobados.

> 💡 **Tema 3 semana siguiente**: La siguiente clase cubrirá un ejemplo de cuantificación (también marcado como "momento bombillita" = potencial pregunta de examen) y se finalizará el tema 3 con algo de teoría restante.

> 💡 **Foro de dudas**: El profesor recomienda usar el foro para cualquier duda entre clases.

---

### 1.4 — 🔗 Referencias y Recursos Mencionados

- **Vehículos autónomos (Tesla)**: Mencionado como caso práctico de la importancia del muestreo y cuantificación en sensores (cámaras, radares, LIDAR)
- **Programa de producción musical (DAW)**: El profesor utilizó un software de creación musical para demostrar visualmente y auditivamente los efectos de la cuantificación. Usó el efecto "Redux" (bit crusher) para reducir los bits de cuantificación en una señal sinusoidal
- **Tecnología 4G**: Frecuencia de muestreo para captura de voz entre 8 kHz y 16 kHz; bits de cuantificación entre 8 y 16 bits por muestra
- **Audio de alta calidad**: Frecuencia de muestreo de 44.1 kHz (estándar CD); bits de cuantificación de 16 a 24 bits
- **Formato MP3**: Mencionado como ejemplo de compresión con pérdida de calidad a cambio de menor tamaño de archivo
- **Anécdota del coche autónomo**: El profesor contó que en su universidad de origen (departamento de electrónica) había un grupo de investigación con un coche autónomo, y hacían pruebas mostrando imágenes de señales de stop para engañar al sistema de visión artificial — ilustrando vulnerabilidades en los sistemas basados en sensores visuales

---

## SECCIÓN 2: ❓ Preguntas de Alumnos y Respuestas

> **Pregunta** (Alumno: Luis):
> Luis levantó la mano pero indicó que se equivocó al hacerlo. No formuló pregunta.
>
> **Respuesta del Profesor:**
> Le indicó que si quería podía hacer la pregunta de todas formas.

---

> **Pregunta** (Alumno: Anónimo — Speaker B, primera intervención):
> "Mi pregunta iba enfocada sobre el muestreo, porque yo no sé mucho acerca de este tipo de frecuencias, cómo se obtienen, cómo se consigue. Si nosotros necesitamos esas 500 hercios para la muestra, para el muestreo, ¿cómo haríamos para conseguirlos? ¿Qué métodos hay? ¿O simplemente es un cálculo matemático que tenemos que hacer para que se incremente la muestra original?"
>
> **Respuesta del Profesor:**
> La frecuencia de muestreo es un parámetro que nosotros podemos elegir en el sistema analógico-digital que tengamos, dentro de ciertos límites. El proceso es: primero se estudia la señal para determinar su frecuencia máxima, y luego se configura el parámetro de frecuencia de muestreo del sistema para que sea al menos el doble de dicha frecuencia máxima. Ejemplo: si la frecuencia máxima es 3 kHz, se debe muestrear como mínimo a 6 kHz.

---

> **Pregunta** (Alumno: Fernando):
> "Yo entiendo que cuando nos pone el ejercicio tenemos 100, 200 y 500 radianes. Entonces este es el muestreo que vamos a analizar, ¿verdad?" [...] "Pero al momento de convertirlo a hercios, siempre cogemos la señal mayor, ¿verdad?" [...] "Entonces siempre vamos a tener aliasing porque vamos a estar dividiendo el muestreo a 250. Esa es mi duda."
>
> **Respuesta del Profesor:**
> Aclaró que esos valores (100π, 200π, 500π) son las componentes frecuenciales de la señal, no el muestreo. El proceso es: (1) identificar todas las componentes frecuenciales, (2) determinar cuál es la frecuencia máxima (en este caso 500π rad/s = 250 Hz), (3) la frecuencia de muestreo debe ser mayor que el doble de esa frecuencia máxima (>500 Hz). No siempre hay aliasing — depende de la frecuencia de muestreo que se elija. Si se muestrea a más de 500 Hz, no hay aliasing. Además, muestrear a alta frecuencia no genera problemas para las otras componentes frecuenciales de menor valor, ya que simplemente se están extrayendo puntos de la señal analógica, no añadiendo señales nuevas.

---

> **Pregunta** (Alumno: Anónimo — por chat):
> Comentario sobre la frecuencia de 44.1 kHz del audio (estándar CD).
>
> **Respuesta del Profesor:**
> Confirmó que efectivamente para aplicaciones de audio se puede llegar a 44.1 kHz, e incluso más alta para grabaciones de estudio de altísima calidad.

---

> **Pregunta/Comentario** (Alumno: Alberto — por chat):
> Comentó que aumentar la frecuencia de muestreo daría más puntos de información sobre la señal.
>
> **Respuesta del Profesor:**
> Confirmó que sí, al aumentar la frecuencia de muestreo se obtienen más muestras y por tanto una imagen más clara de la señal. Sin embargo, señaló la desventaja: si la frecuencia es demasiado alta, "llega un momento en el que casi es igual de complejo trabajar con la señal analógica que la digital". El objetivo es encontrar un punto intermedio.

---

> **Pregunta/Comentario** (Alumno: Carlos — por chat):
> Comentó que los niveles de cuantificación funcionan como binario.
>
> **Respuesta del Profesor:**
> Confirmó: "Efectivamente, como dice Carlos, estamos trabajando como si fuera en binario." Con n bits se tienen 2^n niveles posibles.
