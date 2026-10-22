# Worked example: a truthful action state
**Fictional input.** A system marks an invoice 'Procesada' immediately after extraction. The client thinks it has also been reviewed. Manual approval is still required; the review control is on another page.

## Example response in Spanish
El problema principal es de interpretación: «Procesada» está haciendo pasar extracción por revisión. No necesitamos otra gráfica para resolver esa diferencia.

En ese estado probaría: «Extracción terminada · Pendiente de revisión». Junto al documento pondría el dato pendiente y las acciones «Confirmar», «Corregir» o «Dejar pendiente». No mostraría «Lista para archivar» hasta que se haya cumplido la condición real que permite archivarla.

Prueba: pedir a varios usuarios que indiquen qué ha pasado y completen una factura representativa. Observar si confunden extracción con verificación y si encuentran la siguiente acción al volver de una interrupción. No basta con que prefieran el diseño nuevo.

## Why this fits
The translation lens is from §6.3–6.4. Co-located actions and exact wording are design proposals. They do not improve extraction accuracy by themselves and must reflect actual state transitions.
