# Ficha técnica · Tandas de acomodo

1. **Qué es y para quién.** App web para acomodar libros por tandas: se dictan los títulos de una pila y la app dice el anaquel, el entrepaño y el N.º de acomodo de cada uno, los lee en voz alta y descarga el Excel de etiquetas. La usa el Prof. Eduardo Kantún Martínez en el celular.

2. **Versión vigente y dónde vive.** v28 (12/12/2026). Repositorio `tandas-acomodo-biblioteca-viva`, publicada en GitHub Pages. Entregable: `index.html`.

3. **Mapa de archivos.**
   | Archivo | Qué hace | Depende de |
   |---|---|---|
   | `index.html` | Toda la app: datos, identificación del dictado, voz, tandas, historial, informe, etiquetas, respaldo | Nada externo |
   | `generar_app.py` | Regenera el bloque de datos de `index.html`, `portadas/`, `portadas.json` y la caché de `sw.js` desde el Excel del Registro | openpyxl, Pillow |
   | `sw.js` | Uso sin internet: guarda la página (`CACHE`) y las portadas (`CACHE_PORTADAS`) | `portadas.json` |
   | `tests/bateria.py` | Batería automática de dictado sobre todo el acervo | playwright |
   | `tests/casos.md` | Casos aprobados por Eduardo (solo él los modifica) | — |

   Módulos de `index.html`, en orden: datos (`/*DATOS-INICIO*/`…`/*DATOS-FIN*/`) · motor de voz común (`/*VOZ-ACCESIBLE-INICIO*/`…`FIN`, no se edita aquí) · normalización · catálogo e índice · pistas (autor o subserie) · segmentación del dictado · búsqueda · etiquetas · resultado de la tanda · micrófono · lectura en voz alta · historial e informe · apariencia.

4. **Funciones compartidas (reutilizar antes de crear otras).**
   - `palabras(texto)`: normaliza (sin acentos, signos ni ceros a la izquierda; números con letra = cifras).
   - `folioDictado(texto)` / `folioDePieza(p)`: reconocen un folio dicho o escrito («be uve cero cero cero uno», «BV 0001»).
   - `parecidas(p)`, `candidatos(lista)`: parecido de palabras y puntuación de una frase contra el catálogo.
   - `identificarTexto(texto)`: dictado → renglones de la tanda. Cadena: `piezasDe` → `partir` → `unirPedazos` → `reunirTitulos` → `filaDe` → `compactar`.
   - `sobranPalabras(dicho, id)`: detecta dos ejemplares del mismo libro (no se juntan).
   - `buscarLibros(consulta)`: buscador de todo el acervo.
   - `leer` / `guardar`: memoria del celular con manejo de error.

5. **Dependencias autorizadas.** Ninguna en la app. En el generador: openpyxl (Excel) y Pillow (portadas). En las pruebas: playwright.

6. **Datos que guarda (localStorage).**
   | Clave | Contenido |
   |---|---|
   | `bv-tandas-historial` | `{tandas: [{inicio, fin, texto, filas: [{dicho, estado, id, cands, ubicado, copias, nota, abre, saltos}]}], enPantalla}`. `texto` es el dictado completo. `abre` y `saltos` (desde v28) son opcionales: las tandas anteriores siguen funcionando sin migrar. |
   | `bv-tandas-ajustes` | Velocidad de lectura, lugar primero, ordenar por estante |
   | `bv-tandas-apariencia` | Tema y tono |
   | `va-*` | Ajustes del motor de voz |

7. **Casos de fallo cubiertos.**
   - Sin internet: abre y busca (sw.js). El micrófono de la app necesita internet y lo avisa.
   - Memoria llena o bloqueada: avisa que el historial puede perderse.
   - Permiso de micrófono negado: lo avisa y sugiere el micrófono del teclado.
   - Folio inexistente: queda como no encontrado; no se agrega.
   - Respaldo que no se puede crear: lo avisa y sugiere «Descargar .txt».
   - Excel con columnas movidas, quitadas o renombradas: el generador se detiene y dice cuál falta.

8. **Decisiones y por qué.**
   - Cada pausa del micrófono abre un renglón; un título no continúa en el renglón siguiente al partir el dictado, pero `reunirTitulos` junta después los pedazos que juntos forman con claridad un solo título. Motivo: el micrófono del celular corta los títulos largos y cambia palabras; antes de v28, una palabra mal oída partía el 93 % de los títulos (medido con la batería).
   - Una palabra mal oída solo se descarta si está entre palabras del título, o en la orilla si su pedazo no se parece a ningún libro: así no se pierde un libro de una sola palabra dictado al lado.
   - Un pedazo que por sí solo era otro libro solo se absorbe si está palabra por palabra dentro del título resultante y la puntuación es ≥ 0.93. Nunca se juntan si sobran palabras del título (son dos ejemplares).
   - El informe marca para revisar los libros que salieron de un renglón de dictado que dio más de un libro (posibles colados), sin quitarlos.

9. **Restricciones vigentes.**
   - No va en el repositorio ni en la app el nombre de la escuela, su CCT, zona escolar, nombres de personas ni datos de alumnos (solo el nombre de Eduardo).
   - El motor de voz no se edita aquí (se sincroniza desde Organizatones).
   - `tests/casos.md` solo cambia con aprobación de Eduardo.
   - El Excel del Registro y la app deben quedar congruentes: si cambia uno, se regenera o actualiza el otro.

10. **Deuda pendiente.**
    - Media: `recortar(cands)` ya no recorta (devuelve la lista); se puede quitar en la próxima revisión de la segmentación.
    - Baja: el aviso «Dictaste N renglones y salieron M libros» solo descuenta las pausas registradas desde v28.
    - Baja: no existe `AGENTS.md` con reglas oficiales de la app.

11. **Bitácora.**
    | Fecha | Versión | Qué cambió | Qué se eliminó |
    |---|---|---|---|
    | 12/12/2026 | v28 | Folio dicho o escrito; `reunirTitulos` (palabra mal oída y pausas a mitad de título); informe con lo dictado, posibles colados y tandas repetidas; recordatorio de etiquetas sobrantes al cerrar; botón «Respaldar historial»; generador por encabezado; batería automática | Constantes de posición `REG_*` y `ACO_*` del generador |
    | 16/12/2026 | v28 (solo datos) | Datos regenerados con el Registro del 16/12/2026: 8 altas (BV-2409 a BV-2416) y 37 portadas sustituidas; 1,986 libros | Nada (el código no cambió) |
    | 16/12/2026 (tarde) | v28 (solo datos) | Datos regenerados: 6 altas (BV-2417 a BV-2422), título corregido de BV-1495 y 3 portadas; 1,992 libros | Nada (el código no cambió) |
    | 16/12/2026 (tarde, 2) | v28 (solo datos) | Datos regenerados: 7 altas (BV-2423 a BV-2429, cuadernos del Programa Escuelas de Tiempo Completo); 1,999 libros | Nada (el código no cambió) |
    | 17/12/2026 | v28 (solo datos) | Datos regenerados: 11 altas (BV-2430 a BV-2440, cuadernos del Programa Escuelas de Tiempo Completo y Guías alimentarias 2023) y cantidades de BV-2424 y BV-2429; 2,010 libros | Nada (el código no cambió) |
