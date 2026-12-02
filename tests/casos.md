# Casos de prueba · Tandas de acomodo
> Tabla de Eduardo: la IA la lee, no la cambia (marca `[pruebas-aprobadas]` para modificarla).
> «Resultado esperado» lo propuso Claude; Eduardo confirma (✔) o corrige.

| # | Situación | Datos de entrada | Resultado esperado | ✔ |
|---|---|---|---|---|
| 1 | Todas las coincidencias | Escribir «luna» | Aparecen todos los títulos que contienen «luna», no solo 2 o 3 | |
| 2 | Folio dictado | Dictar «be uve cero cero cero uno» | BV-0001 · Juega con nosotros · su anaquel, entrepaño y N.º | |
| 3 | Folio escrito corto | Escribir «452» | BV-0452 | |
| 4 | Folio inexistente | BV-9999 | Aviso claro; no se agrega a la tanda | |
| 5 | Sin acentos | Escribir «sandokan» | Encuentra «Sandokán» (BV-1387) | |
| 6 | Libro dado de baja | BV-0620 | No aparece como disponible | |
| 7 | Ubicación igual a Rondas | 5 folios al azar (fuera de Al sol solito) | Misma ubicación en Tandas y en Rondas | |
| 8 | Al sol solito | BV-0001 | Ubicación según la decisión de Eduardo (A1·E1 o A7·E3) | |
| 9 | Sin internet | Modo avión, abrir la app instalada | Abre y busca normalmente | |
| 10 | Total del acervo | Contar libros cargados | 1,893 al 01/12/2026 (igual al Excel vigente) | |
