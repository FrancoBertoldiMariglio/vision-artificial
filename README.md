# Vision Artificial

Material runnable de la materia **Vision Artificial** de la Maestría en IA de UNIR.

Los **metadatos y resúmenes** (minutas de clase, rúbricas de actividades, material teórico de temas) viven en [Notion — Maestría en IA](https://www.notion.so/32788ac892b6813a9022e42862336c21). Este repo aloja solo lo que no se representa bien en Notion: transcripciones crudas, notebooks, código de actividades, y datasets pequeños.

## Estructura

```
clases/        una carpeta por clase con la transcripción .txt y notas
temas/         material por tema: cuestionarios, complementario, experimentos, ejercicios
actividades/   entregables: código, datos, referencias, documento final, conversaciones
```

## Convenciones

- Naming en kebab-case con zero-padding: `clase-01`, `tema-03`, `actividad-01`
- Los datasets grandes (>50MB) están excluidos por `.gitignore` — viven en Drive externo
- Las grabaciones de clase (`*.mp4`) no se versionan — se suben a Notion o Drive
- Las minutas completas de clase viven en Notion; acá solo queda la transcripción cruda
