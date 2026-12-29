# Traspaso · Tandas de acomodo

**Estado al 29/12/2026: v29.7 publicada.** Datos del Registro 2026-12-29_d, con 2,014 libros. La batería pasa.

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

## Qué se hizo en v29 (18/12/2026)
- Plan aprobado: «Plan de transformación de Tandas de acomodo» (PDF del 18/12/2026), las 10 funciones en una sola entrega.
- Modos: Acomodar tanda, Registrar devolución, Revisar estado, Avisar fuera de lugar, Contar entrepaño, Ver huecos, Ver carga de entrepaños, Fotografiar pendientes, Revisar duplicados, Preparar alta y Guía del entrepaño.
- «📤 Exportar cambios para el Registro» (en Historial e informe y en el panel del modo): el .zip se entrega para pasarlo al Registro con sus reglas.
- `generar_app.py` agrega a cada libro: tipología, categoría SEP, estado físico, situación, lo que le falta (hoja «Pendientes de datos») e ISBN.
- Probado en un celular simulado (390 px): los 11 modos, la exportación, el alias, la cantidad dicha, la corrección hablada, «Deshacer» y la hoja imprimible. Batería: pasa.

- 18/12/2026 (v29.1): la guía del entrepaño pinta el pie de cada portada con el color de su categoría SEP y muestra los ejemplares del acervo; el encabezado dice 2,014 títulos y 2,710 ejemplares.

- 18/12/2026 (v29.2, Registro 2026-12-18_c): el Anaquel 4 queda para Libros del Rincón; 170 apartados del tendedero dicen «Apartado del tendedero · Anaquel 4, entrepaños 2 y 3 (orden por confirmar)»; «Ver carga» propone el reacomodo parejo igual que la hoja «Reacomodo 18-12-2026».

## Lo que sigue (cuando Eduardo lo decida)
- Al regresar de vacaciones: dictar el orden del Anaquel 4 y aplicar el reacomodo a la columna «Ubicación» del Registro (y etiquetas).
- Probar cada modo con un entrepaño real y decir dónde dudó.
- Aprobar casos de prueba de v29 para `tests/` (cantidad dicha, correcciones, alias).
- Pasar al Registro el primer .zip de «Exportar cambios».
- Con el respaldo del historial, volver a pasar sus dictados reales por v28 y ver qué cambia tanda por tanda.
- Revisar con él la sección «REVISAR» del informe para corregir el Registro.
- Caso 7 de `tests/casos.md`: no se puede probar mientras la app Rondas no esté publicada.


## 18/12/2026 · v29.3
Registro vigente: Registro_Acervo_BibliotecaViva_2026-12-18_d.xlsx. Se cruzó el respaldo de Tandas del 18/12/2026 (12:40): ✓ para los 1,341 títulos ya dictados; hoja «Revisión 18-12-2026» con los 675 nunca dictados en grupos A (apartados del tendedero, Anaquel 4), B (fuera del estante según el Registro), C (posiblemente dictados, «por decidir») y D (buscar en su lugar). La app marca «Nunca dictado» en «Ver huecos» y en la guía. Préstamos y Rondas Lectoras siguen pendientes de regenerarse desde la otra cuenta con este Registro.


## 18/12/2026 · v29.4
Registro vigente: Registro_Acervo_BibliotecaViva_2026-12-18_e.xlsx. Reacomodo propuesto: Libros del Rincón del Anaquel 4 (449 ejemplares) en sus entrepaños 1 a 3, por color SEP (≈150 por entrepaño); los demás 24 entrepaños, de 83 a 89 ejemplares; Anaquel 7 entrepaño 4 fijo. Se entregó PDF de etiquetas de color 2 × 4 cm (64 hojas, 3,032 etiquetas). Folios y «Ubicación» sin cambio.


## 18/12/2026 · v29.5
Registro vigente: Registro_Acervo_BibliotecaViva_2026-12-18_f.xlsx. 3.ª indicación del día: TODOS los Libros del Rincón (689 títulos, 842 ejemplares) en el Anaquel 4 completo, por color SEP; solo cuentan los 467 que estarán en el estante (≈117 por entrepaño); los de aula no ocupan lugar este ciclo. Lo demás ≈73 por entrepaño en anaqueles 1-3 y 5-7; Anaquel 7 entrepaño 4 fijo. Etiquetas vigentes: Etiquetas_color_lomo_1.5x4cm_2026-12-18.pdf.


## 21/12/2026 · datos del Registro 2026-12-21_a (v29.5, sin cambios de código)
Registro vigente: Registro_Acervo_BibliotecaViva_2026-12-21_a.xlsx (sustituye a 2026-12-19_b). Entraron las reseñas y datos faltantes del 22/12 (407 cambios en 285 libros). En la app cambian 10 títulos (p. ej. BV-1547 «Pateando lunas», antes «Patinando lunas»; BV-1521 «Frisco, con F de fuego»; BV-0164 «¡Saaalud! Hablemos de influenza») y 36 autores, y «lo que le falta» de 190 libros. También entran los datos del 19/12 (Registro 2026-12-19_b), que no se habían pasado a la app. 2014 libros (2007 con portada). Batería: pasa. Préstamos y Rondas Lectoras: pendientes de regenerarse desde la otra cuenta (esta no tiene acceso a esos repositorios).


## 29/12/2026 · v29.6
Registro vigente: Registro_Acervo_BibliotecaViva_2026-12-29_a.xlsx (reúne 2026-12-19_e, 2026-12-21_a, las devoluciones del 17/12 y el librero de madera; sustituye a todos los anteriores). Librero de madera, entrepaño 3, para los 102 Libros del Rincón de 1986 (140 ejemplares); no se reacomoda y la voz dice «madera, 3». Cambian datos de 382 libros; las portadas quedan igual. Anaquel 4: 81, 84, 82 y 82 ejemplares en el estante. 2,014 libros (2,007 con portada). Batería: pasa. Falta en el estante: Eduardo pasará al librero, el primer día de clases, los 17 que ya dictó y bajará los del entrepaño 2.


## 29/12/2026 · v29.7 (vigente)
Registro vigente: Registro_Acervo_BibliotecaViva_2026-12-29_d.xlsx (sustituye al 2026-12-29_a). Cambian las 2,007 portadas: recortadas, derechas, del mismo tamaño y sin datos personales ni de la escuela. Los datos de los libros y el código de la app quedan igual; solo sube la versión para que los celulares renueven su copia. Las portadas anteriores se retiraron también del historial del repositorio: los identificadores de los cambios anteriores a esta fecha ya no son los mismos. Batería: pasa.
