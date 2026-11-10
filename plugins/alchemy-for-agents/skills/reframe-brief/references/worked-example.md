# Worked example: the request is not yet a diagnosis
**Fictional scenario.** All six staff in a small practice receive a shared notification email. The owner asks for an AI agent that automatically answers everything. They report repeated checking and missed ownership, but provide no measured processing delay.

## Example response in Spanish
La petición es automatizar respuestas. El problema confirmado es menos específico: se repiten las comprobaciones y no está claro quién se ocupa de cada aviso. No sabemos todavía si el principal obstáculo es falta de capacidad, reparto del trabajo o incertidumbre sobre el estado.

Antes de construir el agente, recorrería tres avisos recientes desde su llegada hasta su cierre. Miraría dónde esperan, quién decide qué hacer y en qué momento el resto sabe que alguien se ha hecho cargo.

Posible reformulación: «Cada aviso debe tener un responsable y un estado comprensible, sin duplicar revisiones ni responder sin autorización». La respuesta automática sigue siendo una opción si el recorrido muestra que redactar respuestas es el problema dominante.

Prueba inicial: hacer visible responsable y siguiente acción en una cola pequeña, manteniendo los controles actuales. Observar si disminuyen las comprobaciones duplicadas y si se atienden correctamente los avisos. Si no mejora, no concluir que el cliente 'necesita más confianza'; revisar la explicación.

## Why this fits
It preserves the stated request as an option, includes ordinary explanations and observes the full workflow. The hypothesis draws on §1.1 and §5.1; the test is a toolkit application, not a result from the book.
