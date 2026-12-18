# Traspaso · Tandas de acomodo

**Estado al 17/12/2026: v28 publicada.** Datos del Registro del 17/12/2026 (altas BV-2409 a BV-2440 y portadas nuevas), con 2,010 libros. La batería pasa con estos datos.

## Qué se hizo en v28
- La identificación tolera una palabra mal oída y las pausas a la mitad de un título (`reunirTitulos`).
- Los folios se reconocen dichos o escritos («be uve cero cero cero uno», «BV 0001»).
- El informe trae lo dictado en cada libro, los posibles colados («REVISAR…») y las tandas repetidas.
- Al cerrar una tanda, la app recuerda marcar las etiquetas sobrantes con «✓ Ubicado».
- Nuevo botón «💾 Respaldar historial»: descarga un .json con todas las tandas y su dictado completo.
- `generar_app.py` busca las columnas por encabezado y se detiene si falta alguna.
- `tests/bateria.py`: batería sobre todo el acervo con mínimos. Correrla antes de publicar cualquier cambio en la identificación.

## Resultados de la batería (v27 → v28)
| Forma de dictar | v27 | v28 |
|---|---|---|
| Título exacto | 99.6 % | 99.6 % |
| Pausa a la mitad | 95.5 % | 99.2 % |
| Una palabra mal oída | 6.8 % | 91.0 % |
| Una palabra de menos | 97.5 % | 98.2 % |
| Folio dictado | 0 % | 100 % |
| Dos ejemplares seguidos | 100 % | 100 % |
| Libro + otro cuyo título está dentro | 100 % | 100 % |

## Datos regenerados el 17/12/2026 (Registro 2026-12-17_b)
- Altas BV-2441 a BV-2444 (cuadernos del Programa Escuelas de Tiempo Completo, edición 2009) en Anaquel 7 / Entrepaño 4, N.º 77 a 80, con portada.
- 21 libros de la Ronda 3 devueltos con su reporte vuelven a «En anaquel».
- 2014 libros en la app (2007 con portada). Batería: pasa.

- 17/12/2026 (Registro 2026-12-17_c): BV-2262 con portada de referencia del pueblo mazahua (antes mostraba la de BV-2162) y N.º 81 en 7-4; BV-0080 y BV-2161 «En anaquel». Batería: pasa.

- 18/12/2026 (Registro 2026-12-18_a): en el Excel cambió el nombre de la columna «Público dirigido (grado asignado)» → «Grado del Clasificador SEP» y se completó el nivel de exigencia de 137 folios; la app no usa esas columnas, así que solo cambia la fecha de los datos. 2014 libros (2007 con portada). Batería: pasa.

- 18/12/2026 (Registro 2026-12-18_b): autores nuevos o corregidos con la auditoría de las 499 fotos de reportes: BV-0904, BV-0912, BV-0914 y BV-0926 (antes sin autor), BV-0896 (Jordi Sierra i Fabra, antes Tea Stilton), BV-0844 (Czernecki) y BV-0782 (Béatrice Rodriguez). 2014 libros (2007 con portada). Batería: pasa.

## Lo que sigue (cuando Eduardo lo decida)
- Con el respaldo del historial, volver a pasar sus dictados reales por v28 y ver qué cambia tanda por tanda.
- Revisar con él la sección «REVISAR» del informe para corregir el Registro.
- Caso 7 de `tests/casos.md`: no se puede probar mientras la app Rondas no esté publicada.
