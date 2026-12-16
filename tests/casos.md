# Casos de prueba · Tandas de acomodo
> Tabla de Eduardo: la IA la lee, no la cambia (marca `[pruebas-aprobadas]` para modificarla).
> Casos aprobados por Eduardo el 01/12/2026. Actualizados el 12/12/2026 a pedido de Eduardo.
> Prueba del 12/12/2026 (noche): versión v28, datos del Registro del 11/12/2026. ✔ = pasa · ✗ = no pasa · — = no se pudo probar.

| # | Situación | Datos de entrada | Resultado esperado | ✔ |
|---|---|---|---|---|
| 1 | Todas las coincidencias | Escribir «luna» | Aparecen todos los títulos que contienen «luna» (11 al 12/12/2026), no solo 2 o 3 | ✔ |
| 2 | Folio dictado | Dictar «be uve cero cero cero uno» | BV-0001 · Juega con nosotros · su anaquel, entrepaño y N.º | ✔ |
| 3 | Folio escrito corto | Escribir «452» | BV-0452 en primer lugar | ✔ |
| 4 | Folio inexistente | BV-9999 | Aviso claro; no se agrega a la tanda | ✔ |
| 5 | Sin acentos | Escribir «sandokan» | Encuentra «Sandokán» (BV-1387) | ✔ |
| 6 | Libro dado de baja | BV-0620 | No aparece como disponible | ✔ |
| 7 | Ubicación igual a Rondas | 5 folios al azar (fuera de Al sol solito) | Misma ubicación en Tandas y en Rondas | — |
| 8 | Al sol solito | BV-0001 | Su anaquel original (A1 · E1), igual que en Rondas | ✔ |
| 9 | Sin internet | Modo avión, abrir la app instalada | Abre y busca normalmente | ✔ |
| 10 | Total del acervo | Contar libros cargados | 1,999 al 16/12/2026, tarde (igual al Excel vigente: 2,005 folios menos 6 sin título o de baja) | ✔ |

**Notas de la prueba del 12/12/2026**
- Caso 2 ✔ desde v28. En v27 no pasaba: «be uve» quedaba como no encontrado y «cero cero cero uno» se identificaba como BV-1280. Ahora el folio se reconoce dicho o escrito de cualquier forma («BV 0001», «bv-0001», «b v 0001»), también en el buscador.
- Caso 7 —: la app Rondas ya no está en GitHub (se conserva solo en la laptop de Eduardo), así que no se pudo comparar. El caso 8 se probó contra el Registro.
