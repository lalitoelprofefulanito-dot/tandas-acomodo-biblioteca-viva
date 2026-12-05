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
