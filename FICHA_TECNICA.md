# Ficha técnica · Tandas de acomodo

1. **Qué es y para quién.** App web para acomodar libros por tandas: se dictan los títulos de una pila y la app dice el anaquel, el entrepaño y el N.º de acomodo de cada uno, los lee en voz alta y descarga el Excel de etiquetas. Desde v29 tiene 11 modos de trabajo (acomodar, devolución, estado, fuera de lugar, recuento, huecos, carga, fotos de pendientes, duplicados, altas y guía del entrepaño) que exportan sus cambios para el Registro. La usa el Prof. Eduardo Kantún Martínez en el celular.

2. **Versión vigente y dónde vive.** v29.7 (29/12/2026). Repositorio `tandas-acomodo-biblioteca-viva`, publicada en GitHub Pages. Entregable: `index.html`.

3. **Mapa de archivos.**
   | Archivo | Qué hace | Depende de |
   |---|---|---|
   | `index.html` | Toda la app: datos, identificación del dictado, voz, tandas, historial, informe, etiquetas, respaldo | Nada externo |
   | `generar_app.py` | Regenera el bloque de datos de `index.html`, `portadas/`, `portadas.json` y la caché de `sw.js` desde el Excel del Registro | openpyxl, Pillow |
   | `sw.js` | Uso sin internet: guarda la página (`CACHE`) y las portadas (`CACHE_PORTADAS`) | `portadas.json` |
   | `tests/bateria.py` | Batería automática de dictado sobre todo el acervo | playwright |
   | `tests/casos.md` | Casos aprobados por Eduardo (solo él los modifica) | — |

   Módulos de `index.html`, en orden: encabezado con los dos logotipos (`icons/logo-biblioteca.jpg`, `icons/escudo.png`) · selector «¿Qué vas a hacer hoy?» y panel del modo · datos (`/*DATOS-INICIO*/`…`/*DATOS-FIN*/`) · motor de voz común (`/*VOZ-ACCESIBLE-INICIO*/`…`FIN`, no se edita aquí) · normalización · catálogo e índice · pistas (autor o subserie) · segmentación del dictado · búsqueda · etiquetas · resultado de la tanda · micrófono · lectura en voz alta · historial e informe · apariencia · modos de trabajo v29 (antes de «Arranque»).

4. **Funciones compartidas (reutilizar antes de crear otras).**
   - `palabras(texto)`: normaliza (sin acentos, signos ni ceros a la izquierda; números con letra = cifras).
   - `folioDictado(texto)` / `folioDePieza(p)`: reconocen un folio dicho o escrito («be uve cero cero cero uno», «BV 0001»).
   - `parecidas(p)`, `candidatos(lista)`: parecido de palabras y puntuación de una frase contra el catálogo.
   - `identificarTexto(texto)`: dictado → renglones de la tanda. Cadena: `piezasDe` → `partir` → `unirPedazos` → `reunirTitulos` → `filaDe` → `compactar`.
   - `sobranPalabras(dicho, id)`: detecta dos ejemplares del mismo libro (no se juntan).
   - `buscarLibros(consulta)`: buscador de todo el acervo.
   - `leer` / `guardar`: memoria del celular con manejo de error.
   - `prepararDictado(texto)` (v29): antes de `identificarTexto`, solo en la pantalla: quita muletillas al inicio del renglón («eh», «ahora sí»), toma la corrección hablada («X, no perdón, Y» → Y), separa la cantidad dicha («tres ejemplares de X», «X por tres») y cambia los nombres guardados en «Nombres como yo los digo» por su folio. La batería llama a `identificarTexto` directo, así que no la afecta.
   - `extrasModo(tanda, f, b)`: lo que cada modo agrega al renglón del libro. `pintarPanel()`: panel del modo (recuento, huecos, carga, guía, fotos, duplicados, altas).
   - `cambiosParaRegistro(desde)` / `exportarCambios()`: arman el .zip para el Registro (Excel «Cambios», `cambios.json` y `fotos/`).
   - `armarZip` acepta texto o `Uint8Array` (para las fotos).

5. **Dependencias autorizadas.** Ninguna en la app (v29 usa solo funciones del navegador: IndexedDB para fotos y `BarcodeDetector` para el código de barras, que solo aparece donde el navegador lo tiene). En el generador: openpyxl (Excel) y Pillow (portadas). En las pruebas: playwright.

6. **Datos que guarda (localStorage).**
   | Clave | Contenido |
   |---|---|
   | `bv-tandas-historial` | `{tandas: [{inicio, fin, texto, filas: [{dicho, estado, id, cands, ubicado, copias, nota, abre, saltos}]}], enPantalla}`. `texto` es el dictado completo. `abre` y `saltos` (desde v28) son opcionales. Desde v29: la tanda guarda `modo` y `entrepano`; la fila, `estadoFisico`, `situacion`, `fuera`, `noEsta` y `copias` (cantidad dicha); la memoria, `decisiones` (duplicados), `altas`, `fotos` y `exportadoHasta`. Todo es opcional: las tandas anteriores siguen funcionando sin migrar. |
   | `bv-tandas-ajustes` | Velocidad de lectura, lugar primero, ordenar por estante; desde v29 `modo` y `entrepano` («a-e») |
   | `bv-tandas-alias` | (v29) `[{dicho, folio}]`: nombres como el profesor dice un libro |
   | IndexedDB `bv-tandas-fotos` | (v29) fotos reducidas a 1600 px, clave `BV-####_portada` / `BV-####_legal` / `ALTA-…_portada` |
   | `bv-tandas-apariencia` | Tema y tono |
   | `va-*` | Ajustes del motor de voz |

7. **Casos de fallo cubiertos.**
   - Sin internet: abre y busca (sw.js). El micrófono de la app necesita internet y lo avisa.
   - Memoria llena o bloqueada: avisa que el historial puede perderse.
   - Permiso de micrófono negado: lo avisa y sugiere el micrófono del teclado.
   - Folio inexistente: queda como no encontrado; no se agrega.
   - Respaldo que no se puede crear: lo avisa y sugiere «Descargar .txt».
   - Excel con columnas movidas, quitadas o renombradas: el generador se detiene y dice cuál falta. Las columnas que agrega v29 (tipología, categoría SEP, estado físico, ISBN y la hoja «Pendientes de datos») son opcionales: si faltan, la app funciona sin ese dato.
   - Foto que no se puede guardar (memoria llena): lo avisa. Cámara sin permiso: lo avisa y cierra el lector de código.
   - Recuento a medias: solo compara los libros contados; los no contados se comparan hasta cerrar la tanda del entrepaño («✓ Tanda acomodada»). Nunca baja la cantidad: propone recontar.

8. **Decisiones y por qué.**
   - Cada pausa del micrófono abre un renglón; un título no continúa en el renglón siguiente al partir el dictado, pero `reunirTitulos` junta después los pedazos que juntos forman con claridad un solo título. Motivo: el micrófono del celular corta los títulos largos y cambia palabras; antes de v28, una palabra mal oída partía el 93 % de los títulos (medido con la batería).
   - Una palabra mal oída solo se descarta si está entre palabras del título, o en la orilla si su pedazo no se parece a ningún libro: así no se pierde un libro de una sola palabra dictado al lado.
   - Un pedazo que por sí solo era otro libro solo se absorbe si está palabra por palabra dentro del título resultante y la puntuación es ≥ 0.93. Nunca se juntan si sobran palabras del título (son dos ejemplares).
   - El informe marca para revisar los libros que salieron de un renglón de dictado que dio más de un libro (posibles colados), sin quitarlos.

8b. **Decisiones de v29.**
   - El dictado no cambió: mismo micrófono, mismo cuadro y misma identificación; los modos solo agregan pasos después de identificar.
   - Una sola acción rellena por pantalla («Identificar tanda»); el micrófono pasa a contorno grueso; «Borrar texto» es pequeño, guinda y con «Deshacer» por 10 s.
   - Paleta de los logotipos (tono «Biblioteca (logotipos)», predeterminado; quien tenía turquesa pasa a él una vez). Cada modo tiene su color, ícono y nombre (no solo color).
   - Reacomodo (v29.2, decisión del 18/12/2026): el Anaquel 4 es el de los Libros del Rincón (los del Rincón que ya están ahí y los apartados del tendedero de la Ronda 3; campo `rincon4` que pone `generar_app.py`). Los informativos se reparten parejo en los anaqueles 1 a 3, los literarios en los 5 a 7 (los no Rincón del Anaquel 4 pasan al inicio del 5) y el Anaquel 7, entrepaños 3 y 4, queda fijo. Se cuenta la Cantidad completa: el espacio de los libros en Biblioteca de Aula se respeta. `planReacomodo()` da el mismo resultado que la hoja «Reacomodo 18-12-2026» del Registro (comprobado libro por libro).
   - El código de barras de las etiquetas es el folio: la cámara escribe «BV-####» en el dictado.
   - Por decisión del profesor (18/12/2026) el encabezado lleva los dos logotipos, también el escudo de la escuela.

9. **Restricciones vigentes.**
   - No va en el repositorio ni en la app el nombre de la escuela, su CCT, zona escolar, nombres de personas ni datos de alumnos (solo el nombre de Eduardo).
   - El motor de voz no se edita aquí (se sincroniza desde Organizatones).
   - `tests/casos.md` solo cambia con aprobación de Eduardo.
   - El Excel del Registro y la app deben quedar congruentes: si cambia uno, se regenera o actualiza el otro.

10. **Deuda pendiente.**
    - Media: `recortar(cands)` ya no recorta (devuelve la lista); se puede quitar en la próxima revisión de la segmentación.
    - Baja: el aviso «Dictaste N renglones y salieron M libros» solo descuenta las pausas registradas desde v28.
    - Baja: no existe `AGENTS.md` con reglas oficiales de la app.
    - Media: la batería (`tests/`) aún no prueba las formas de dictado de v29 (cantidad dicha, correcciones, muletillas, alias); se probaron aparte. Agregarlas cuando Eduardo apruebe los casos.
    - Baja: el reconocimiento de títulos en inglés pronunciados en español y las revistas repetidas dependen de «Nombres como yo los digo».

11. **Bitácora.**
    | Fecha | Versión | Qué cambió | Qué se eliminó |
    |---|---|---|---|
    | 12/12/2026 | v28 | Folio dicho o escrito; `reunirTitulos` (palabra mal oída y pausas a mitad de título); informe con lo dictado, posibles colados y tandas repetidas; recordatorio de etiquetas sobrantes al cerrar; botón «Respaldar historial»; generador por encabezado; batería automática | Constantes de posición `REG_*` y `ACO_*` del generador |
    | 16/12/2026 | v28 (solo datos) | Datos regenerados con el Registro del 16/12/2026: 8 altas (BV-2409 a BV-2416) y 37 portadas sustituidas; 1,986 libros | Nada (el código no cambió) |
    | 16/12/2026 (tarde) | v28 (solo datos) | Datos regenerados: 6 altas (BV-2417 a BV-2422), título corregido de BV-1495 y 3 portadas; 1,992 libros | Nada (el código no cambió) |
    | 16/12/2026 (tarde, 2) | v28 (solo datos) | Datos regenerados: 7 altas (BV-2423 a BV-2429, cuadernos del Programa Escuelas de Tiempo Completo); 1,999 libros | Nada (el código no cambió) |
    | 17/12/2026 | v28 (solo datos) | Datos regenerados: 11 altas (BV-2430 a BV-2440, cuadernos del Programa Escuelas de Tiempo Completo y Guías alimentarias 2023) y cantidades de BV-2424 y BV-2429; 2,010 libros | Nada (el código no cambió) |
    | 18/12/2026 | v29 | 11 modos de trabajo con botones redondeados de colores; selector de entrepaño; exportación de cambios para el Registro (.zip con Excel, JSON y fotos); fotos en IndexedDB; lector de código de barras; «Nombres como yo los digo»; cantidad dicha, correcciones y muletillas; órdenes «siguiente entrepaño», «deshacer», «repite», «no está» y estados por voz; encabezado con los dos logotipos y paleta de la biblioteca; guía del entrepaño imprimible | Nada (el dictado y la identificación siguen igual) |
    | 18/12/2026 | v29.1 | Guía del entrepaño: pie de cada portada con el color de etiqueta de su categoría SEP (hoja «Catalogos»), cantidad de ejemplares del acervo y leyenda de colores; encabezado con títulos y ejemplares del acervo; igual en la hoja impresa | Nada |
    | 18/12/2026 | v29.2 | «Ver carga de entrepaños»: Anaquel 4 para Libros del Rincón, reparto parejo por grupos con espacio para los libros de aula y explicación por entrepaño (qué sale, qué entra y a dónde); generador lee «Procedencia» y la hoja «Ronda 3 · Tendedero» | La meta fija de 76 a 88 ejemplares y la propuesta anterior por exceso |


## v29.3 (18/12/2026) — Libros nunca dictados
- `generar_app.py` lee la columna «✓» de «Acomodo por anaquel» (opcional) y la guarda en el campo 18 de ACERVO (`visto`).
- `nuncaDictado(b)`: sin ✓ en el Registro y sin aparecer en ninguna tanda guardada en el celular.
- «Ver huecos» pone primero los que nunca se han dictado, con la etiqueta «Nunca dictado»; la «Guía del entrepaño» dice cuántos hay y los marca en su portada.
- Datos: Registro 2026-12-18_d (1,341 títulos ya dictados marcados con ✓; hoja «Revisión 18-12-2026» con los 675 nunca dictados).


## v29.4 (18/12/2026) — Rincón en el Anaquel 4, entrepaños 1 a 3, por color
- `planReacomodo()`: los Libros del Rincón del Anaquel 4 (`rincon4`) van a 4-1, 4-2 y 4-3 ordenados por `ordenColor` (orden del Clasificador SEP = orden de `COLOR_CATEGORIA`) y luego por su lugar actual; todo lo demás, en su orden actual, se reparte parejo en los otros 24 entrepaños. `ENTREPANOS_FIJOS` = solo 7-4.
- Datos: Registro 2026-12-18_e (hoja «Reacomodo 18-12-2026» rehecha, con columna de color). Plan idéntico al del Registro (0 diferencias en 2,014 libros).


## v29.5 (18/12/2026) — Todos los Libros del Rincón en el Anaquel 4
- `rincon4` (campo 17) = todo libro con procedencia «Libros del Rincón», salvo el Anaquel 7, entrepaño 4 (fijo).
- `planReacomodo()`: el Rincón va a 4-1…4-4 por `ordenColor`, repartido por los ejemplares que estarán en el estante (`cantidad - enAula(b)`); lo demás se reparte en 1-1…3-4 y 5-1…7-3 con `cantidad`. `partirParejo` acepta una función de peso.
- Datos: Registro 2026-12-18_f. Plan idéntico al del Registro (0 diferencias en 2,014 libros).


## v29.6 (24/12/2026) — Librero de madera (Libros del Rincón de 1986)
- Decisión de Eduardo: los Libros del Rincón de 1986 van juntos en el librero de madera que está al costado del Anaquel 7, entrepaño 3 (a la altura de los niños), y no se reacomodan.
- `generar_app.py`: `PATRON_UBICACION` acepta «Librero de madera / Entrepaño N»; ese lugar se guarda como anaquel 8 (`LUGAR_MADERA`). `rincon4` = 0 para el librero.
- `index.html`: `nombreAnaquel`, `anaquelDicho` y `siglaAnaquel` son las únicas funciones que nombran un lugar («Librero de madera», «madera» en la voz y la lista, «LM» en lo corto). Las usan `lugarHTML`, la voz de la tanda, el informe, `nombreEntrepano`, `lugarCorto`, «Fuera de lugar» y `lugarK`. `esFijo(k)`: 7-4 y todo el librero no se reacomodan.
- Se quitaron los textos fijos «Anaquel ${a}» / «A${a}» repetidos en 6 lugares.
- Registro: scripts `paso1_registro.py` y `paso2_reacomodo.py` (fuera del repositorio) cambian la ubicación de los 102 títulos, mueven sus renglones al final de «Acomodo por anaquel» (los demás conservan N.º) y rehacen «Reacomodo 18-12-2026» con este mismo cálculo. Prueba con el Registro 2026-12-19_e: el plan de v29.5 reproducía la hoja con 0 diferencias en 2,014 libros; con v29.6 el Anaquel 4 queda en 81, 84, 82 y 82 ejemplares en el estante.
- Datos: Registro 2026-12-29_a (29/12/2026). Hoja «Reacomodo 18-12-2026» rehecha con este mismo cálculo.


## v29.7 (29/12/2026) — Portadas editadas
- Las portadas del Registro ya vienen recortadas, derechas y en un lienzo de 480 × 640 con fondo blanco; `generar_app.py` las guarda, como siempre, a 420 px máximo.
- Regla: ninguna portada se publica con nombres de personas ni de la escuela a la vista. Se tapan en el Registro, que es la única fuente; el generador no edita imágenes.
- Se eliminaron del historial las versiones anteriores de `portadas/`. Ninguna función nueva ni eliminada.
