# Tandas de acomodo · Biblioteca Viva

App web para acomodar libros por tandas: se dictan los títulos y la app dice en qué anaquel y entrepaño va cada uno, los lee en voz alta y descarga el Excel de etiquetas.

- `index.html`: la app completa. Sus datos (el Registro de Acervo) se regeneran con `generar_app.py`.
- `sw.js`: permite abrirla sin internet.
- `tests/bateria.py`: batería automática de dictado sobre todo el acervo (`python tests/bateria.py`). Se corre antes de publicar.
- `FICHA_TECNICA.md` y `TRASPASO.md`: cómo está hecha la app y en qué se quedó el trabajo.

## Historial y respaldo (desde v28)

En «Historial e informe», el botón **«💾 Respaldar historial»** descarga un archivo con todas las tandas y todo lo que se dictó. El informe incluye lo dictado en cada libro y marca para revisar los libros que salieron de un título partido.

## Voz (desde el 30/11/2026)

Hay **dos micrófonos que se turnan**:

1. **Micrófono de la tanda** (botón «🎤 Encender micrófono»): escribe los títulos. Se queda escuchando aunque hagas pausas. Mientras está encendido, todo lo que dices es un título, **salvo estas órdenes dichas solas**:
   «borra el último título», «identifica la tanda», «lee la tanda», «apaga el micrófono», «terminar dictado». Ya no escribe lo que la propia app lee en voz alta.
2. **Control por voz** (micrófono flotante, abajo a la derecha): el **motor común Voz Accesible 2.5**, el mismo de Organizatones, NoteKiebres, Vozcalizador, EVAU y El cajero. Entiende «dicta la tanda», «identifica la tanda», «lee la tanda», «borra el último título», «descarga el Excel», «toca borrar texto» (pide confirmar), «baja la pantalla», «calla», «espera», «ayuda». Al encender el micrófono de la tanda, el control por voz espera; al apagarlo, vuelve a escuchar. Desde la 2.5 (30/11/2026): no obedece negaciones («no borres…»), explica en vez de ejecutar las preguntas «¿cómo puedo…?», y «háblame» lee los avisos en voz alta.

La ventana «Órdenes de voz» se titula «Órdenes de voz de Tandas de acomodo» y solo muestra lo que se puede decir en esta app.

El motor está entre las marcas `/*VOZ-ACCESIBLE-INICIO*/` y `/*VOZ-ACCESIBLE-FIN*/` de `index.html`. No se edita aquí: se actualiza con `voz-accesible/sincronizar.py` del repositorio [Organizatones_para_Preguntones](https://github.com/lalitoelprofefulanito-dot/Organizatones_para_Preguntones). La voz la procesa el navegador (en Chrome, Google).
