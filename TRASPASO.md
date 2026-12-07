# TRASPASO · en qué se quedó el trabajo (máximo 40 líneas)
> Lo actualiza la IA al terminar cada sesión. La siguiente IA lo lee junto con AGENTS.md antes de empezar.

- 05/12/2026 · Claude: motor de voz Voz Accesible 2.5.1 → 2.5.2 con voz-accesible/sincronizar.py de Organizatones («scroll up» sube; «avanza la pantalla», «siguiente pantalla», «hasta el inicio» desplazan); solo el bloque del motor en index.html y la caché de sw.js. Pruebas: apps.py 45/45 · trampas 69/69.
- Fecha y quién trabajó: 03/12/2026 · Claude
- Qué se pidió: congruencia con el Registro 2026-12-03 (páginas legales de BV-2328 y BV-2329, procedencia de BV-2330, BV-0953 con 2 ejemplares, BV-0146 con 2 ejemplares, BV-0773 devuelto).
- Qué se cambió: solo datos (generar_app.py con Registro_Acervo_BibliotecaViva_2026-12-03_i.xlsx). BV-0146: cantidad 2; BV-0953 y BV-1575: cantidad 1 (corrección de Eduardo, 09:45; BV-0953 está en el aula de 5.° A); BV-0773 sin aviso de préstamo; portada BV-2265 tomada del Registro vigente. Sin cambios de código; VERSION_APP igual.
- Pendiente: probar en el celular dictar una tanda con el micrófono flotante. BV-0953 trae en el Registro la portada de BV-0946 (falta foto de su portada).
- Qué NO tocar: el bloque DATOS a mano (lo escribe generar_app.py).
- Sesión anterior (01/12/2026): voz 2.5.1 (PR #2), AGENTS.md y tests/casos.md oficiales; «Al sol solito» en su anaquel original.
- Pruebas: datos idénticos a la rama principal (1,893 libros) · prueba de humo sin errores · buscador igual a la versión publicada · apps 9/9 y trampas 11/11 de Tandas · ESLint 0 errores.
- 07/12/2026 · Claude: Registro_Acervo_BibliotecaViva_2026-12-07_d.xlsx. Correcciones: BV-0057 título «Mini Primer»; BV-1052 año 1997; BV-1132 y BV-1277 año de 1.ª ed.; BV-1322 editorial y año; BV-1452 ISBN-13. Altas BV-2333 a BV-2337 con ubicación (A1·E1, A7·E1, A5·E4, A5·E1, A1·E1) y BV-2332 con su portada. Solo datos: generar_app.py con ese Excel (1,906 libros). VERSION_APP sin cambio. Pruebas: ESLint 0 errores. Pendiente: probar en el celular dictar BV-2333 a BV-2337 y confirmar que Cars aparece como «Mini Primer».
- 07/12/2026 (09:55) · Claude: BV-1143 «Guillermo Jorge Manuel José» (Pasos de luna, Libros del Rincón) pasa de sin subserie a «Pasos de luna» en el Registro _e (y en Acomodo), para que sea elegible en 2.° grado. Ubicación sin cambio (A5·E2). Datos regenerados con ese Excel; 1,906 libros.
