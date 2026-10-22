# Useful Irrationality

![Useful Irrationality. Skills de IA para reformular problemas y revisar decisiones.](assets/github-banner.jpg)

Skills de IA para reformular problemas, revisar decisiones y poner a prueba ideas poco convencionales.

Un proyecto personal de **Juan Suero**, desarrollado a partir de mis notas y reflexiones al leer *Alchemy*, de Rory Sutherland. Convierte algunas ideas de esa lectura en herramientas prácticas para trabajar con tus propias propuestas, procesos y experiencias de uso.

## Qué skill usar

| Skill | Cuándo usarla |
|---|---|
| `reframe-brief` | Aclarar el problema antes de decidir qué construir. |
| `audit-automation` | Examinar qué funciones se pueden perder al automatizar o eliminar un paso. |
| `review-offer` | Revisar alcance, precio, propuesta y riesgo para el comprador. |
| `review-experience` | Revisar pantallas, estados, incorporación y dificultades de uso. |
| `design-experiment` | Preparar una prueba acotada con alternativas y criterios de decisión. |
| `review-decisions` | Revisar métricas, prioridades, incentivos y resultados. |

No hace falta usar las seis a la vez. Mantener una solución o arreglar una avería conocida también puede ser la respuesta correcta.

## Empezar

Lee [START_HERE.md](START_HERE.md). La instalación local de skills tiene una vista previa antes de copiar archivos. La creación e instalación como plugin es una ruta separada en [docs/INSTALL.md](docs/INSTALL.md). Activa una sola copia de cada skill.

Adjunta una propuesta y prueba esta petición en una sesión nueva:

```text
Usa review-offer para revisar esta propuesta. Responde en español.
Distingue hechos de hipótesis, conserva los importes y el alcance,
y señala solo mejoras materiales. No cambies ni envíes nada.
```

Las instrucciones están en inglés, pero puedes pedir el trabajo en español o en otro idioma. El contenido que se edita conserva su idioma salvo que pidas traducirlo. Los ejemplos y sus importes son ficticios. Puedes aportar contexto privado por separado siguiendo [esta plantilla](config/project-context.example.md).

## Evidencia y límites

El paquete incluye 30 casos para evaluar el comportamiento. Siguen pendientes de ejecución con un modelo. Las pruebas estructurales comprueban el empaquetado y las herramientas, no demuestran que las recomendaciones mejoren tus decisiones. Consulta [VALIDATION.md](VALIDATION.md).

Las skills diferencian lo que argumenta el libro, nuestras hipótesis y lo que muestran los datos de tu proyecto. No autorizan envíos, cambios de precios ni modificaciones en sistemas reales.

## Origen y licencia

Proyecto independiente, sin afiliación ni respaldo de Rory Sutherland, sus editoriales u OpenAI. Incluye síntesis breves, aplicaciones y ejemplos propios. No distribuye el libro, su portada ni sus ilustraciones.

El material original del proyecto se ofrece con [licencia MIT](LICENSE). Esa licencia no concede derechos sobre el libro ni sobre otros materiales de terceros. Consulta [NOTICE.md](NOTICE.md) y el [índice de referencias](library/source-index.md).
