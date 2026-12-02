# Tandas de acomodo · Biblioteca Viva — ficha para cualquier IA
> Ficha oficial, aprobada por Eduardo el 01/12/2026. Solo Eduardo autoriza cambiar sus reglas.

Propósito: dictar una tanda de libros y saber en qué anaquel, entrepaño y N.º de acomodo va cada uno.
Usuario: el Promotor de Lectura. Archivos: `index.html` (app con el bloque de datos), `generar_app.py`, `portadas/`, `sw.js`.

## Reglas de la app (no cambiar sin permiso de Eduardo)
R1. La búsqueda funciona como una celda de Excel con lista desplegable: se puede escribir y muestra TODAS las coincidencias, sin limitar a 2 o 3.
R2. El bloque entre `/*DATOS-INICIO*/` y `/*DATOS-FIN*/` solo lo escribe `generar_app.py` desde el Excel «Registro del acervo»; no se edita a mano.
R3. Tandas y Rondas Lectoras deben dar la MISMA ubicación para cada folio. Los libros de «Al sol solito» van en su anaquel original (decisión de Eduardo, 01/12/2026).
R4. Toda alta en el acervo se refleja aquí y en Rondas el mismo día.
R5. Si cambia el código, se sube `VERSION_APP` para que los celulares renueven su copia.
R6. Letra grande y legible, sin colores pastel ni gris claro.

## Cómo verificar un cambio
- Guardián 4D en verde.
- Casos de `tests/casos.md` con resultado real pegado.
- Dictar una tanda de 3 libros en el celular y comprobar ubicaciones contra el Excel.

## Nunca
- Editar `tests/casos.md` sin la marca `[pruebas-aprobadas]`.
- Cambios de más de 400 líneas en un paso; un cambio por petición. Excepción: Eduardo puede aprobar un cambio grande (p. ej. una actualización del motor de voz) con la marca `[cambio-grande-aprobado]` en el título al integrarlo; la IA nunca escribe esa marca.
- Inventar ubicaciones: si un folio no tiene ubicación, se dice «sin ubicación».

## Trabajo con varias IA
Leer esta ficha y `TRASPASO.md` antes de empezar; actualizar `TRASPASO.md` al terminar.
