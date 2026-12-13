#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Batería automática de dictado · Tandas de acomodo

Pasa por la app cada título del acervo dictado de varias maneras (exacto, con una pausa a la mitad,
con una palabra mal oída, con una palabra de menos, varios títulos seguidos, dos ejemplares) y
revisa que la app lo identifique en un solo renglón. Al final compara contra los mínimos de MINIMOS:
si alguna forma de dictar baja de su mínimo, termina con error (no se debe publicar).

Uso, desde la carpeta de la app:
    python tests/bateria.py

Requiere: pip install playwright && python -m playwright install chromium
"""
import http.server
import json
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

CARPETA = Path(__file__).resolve().parent.parent
# Porcentaje mínimo de aciertos por forma de dictar. Medido el 12/12/2026 con 1,978 libros (v28); antes de v28
# la palabra mal oída daba 6.8 % y los folios dictados 0 %.
MINIMOS = {
    "exacto": 99.0,
    "pausa_a_la_mitad": 98.0,
    "palabra_mal_oida": 90.0,
    "palabra_de_menos": 97.0,
    "cinco_con_pausas": 99.0,
    "cinco_de_corrido": 99.0,
    "dos_ejemplares": 100.0,
    "titulo_contenido": 98.0,
    "folios": 100.0,
}

PRUEBA = r"""() => {
  // Como llega del micrófono: sin signos (el apóstrofo sí llega), en minúsculas.
  const voz = t => t.toLowerCase().replace(/[^\p{L}\p{N}\s'’]/gu, ' ').replace(/\s+/g, ' ').trim();
  // Acierto: un solo renglón, y es ese libro (o una duda solo entre registros con el mismo título).
  const es = (filas, b) => filas.length === 1 && (
    (filas[0].estado === 'ok' && filas[0].id === b.id) ||
    (filas[0].estado === 'duda' && filas[0].cands.includes(b.id) && LIBROS.filter(x => x.clave === b.clave).length > 1));
  const r = {}, ejemplos = {};
  const contar = (forma, ok, b, dicho, filas) => {
    r[forma] = r[forma] || [0, 0]; r[forma][1]++; if (ok) r[forma][0]++;
    else if ((ejemplos[forma] = ejemplos[forma] || []).length < 4)
      ejemplos[forma].push({libro: b ? b.id + ' ' + b.titulo : '', dicho, salio: filas.map(f => [f.estado, f.id, f.dicho])});
  };
  const OIDAS = ['bueno', 'casa', 'pero'];
  LIBROS.forEach((b, n) => {
    const t = voz(b.titulo), w = t.split(' ');
    let f = identificarTexto(t); contar('exacto', es(f, b), b, t, f);
    if (w.length >= 4) {
      const m = Math.floor(w.length / 2);
      let d = w.slice(0, m).join(' ') + '\n' + w.slice(m).join(' ');
      f = identificarTexto(d); contar('pausa_a_la_mitad', es(f, b), b, d, f);
      d = w.map((x, k) => k === m ? OIDAS[n % 3] : x).join(' ');
      f = identificarTexto(d); contar('palabra_mal_oida', es(f, b), b, d, f);
      d = w.filter((_, k) => k !== m).join(' ');
      f = identificarTexto(d); contar('palabra_de_menos', es(f, b), b, d, f);
    }
    // Dos ejemplares del mismo libro, uno por renglón: deben salir dos renglones de ese libro.
    if (n % 5 === 0) {
      f = identificarTexto(t + '\n' + t);
      contar('dos_ejemplares', f.length === 2 && f.every(x => x.estado === 'ok' ? x.id === b.id : x.estado === 'duda' && x.cands.includes(b.id)), b, t + ' / ' + t, f);
    }
  });
  // Un libro y enseguida otro cuyo título está dentro del primero («Tequila: del cielo a la tierra» + «La Tierra»):
  // deben salir los dos, no juntarse en uno.
  let pares = 0;
  for (const b of LIBROS) {
    if (pares >= 300) break;
    const c = LIBROS.find(x => x !== b && x.clave !== b.clave && x.clave.split(' ').length >= 2 && (' ' + b.clave + ' ').includes(' ' + x.clave + ' '));
    if (!c) continue;
    pares++;
    const d = voz(b.titulo) + '\n' + voz(c.titulo), f = identificarTexto(d);
    const tiene = y => f.some(x => (x.estado === 'ok' && x.id === y.id) || (x.estado === 'duda' && x.cands.includes(y.id)));
    contar('titulo_contenido', f.length === 2 && tiene(b) && tiene(c), b, d, f);
  }
  let semilla = 7;
  const azar = () => { semilla = (semilla * 9301 + 49297) % 233280; return semilla / 233280; };
  for (let k = 0; k < 300; k++) {
    const g = [...Array(5)].map(() => LIBROS[Math.floor(azar() * LIBROS.length)]);
    [['cinco_con_pausas', '\n'], ['cinco_de_corrido', ' ']].forEach(([forma, sep]) => {
      const d = g.map(b => voz(b.titulo)).join(sep), f = identificarTexto(d);
      g.forEach(b => contar(forma, f.some(x => (x.estado === 'ok' && x.id === b.id) || (x.estado === 'duda' && x.cands.includes(b.id))), b, d, f));
    });
  }
  [['be uve cero cero cero uno', 'BV-0001'], ['BV 0001', 'BV-0001'], ['bv-0001', 'BV-0001'], ['b v 452', 'BV-0452']].forEach(([d, id]) => {
    if (!POR_ID.has(id)) return;
    const f = identificarTexto(d);
    contar('folios', f.length === 1 && f[0].estado === 'ok' && f[0].id === id, POR_ID.get(id), d, f);
  });
  const f = identificarTexto('be uve nueve nueve nueve nueve');
  contar('folios', f.length === 1 && f[0].estado === 'no', null, 'BV-9999', f);
  return {r, ejemplos, libros: LIBROS.length};
}"""


def main():
    class Manejador(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(CARPETA), **k)

        def log_message(self, *a):
            pass

    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Manejador)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    errores = []
    try:
        with sync_playwright() as p:
            navegador = p.chromium.launch()
            pagina = navegador.new_page()
            pagina.on("pageerror", lambda e: errores.append(str(e)))
            pagina.set_default_timeout(0)
            pagina.goto(f"http://127.0.0.1:{servidor.server_port}/index.html")
            pagina.wait_for_function("typeof identificarTexto === 'function'")
            resultado = pagina.evaluate(PRUEBA)
            navegador.close()
    finally:
        servidor.shutdown()
    print(f"Libros en la app: {resultado['libros']}")
    reprobadas = []
    for forma, (bien, total) in resultado["r"].items():
        porcentaje = 100 * bien / total
        minimo = MINIMOS.get(forma, 0)
        marca = "✔" if porcentaje >= minimo else "✗"
        print(f"{marca} {forma:18} {bien:5} de {total:5} = {porcentaje:5.1f} %  (mínimo {minimo} %)")
        if porcentaje < minimo:
            reprobadas.append(forma)
    if "-v" in sys.argv:
        print(json.dumps(resultado["ejemplos"], ensure_ascii=False, indent=1))
    if errores:
        print("Errores de la página:", *errores, sep="\n  ")
    if reprobadas or errores:
        sys.exit("No pasa la batería: " + ", ".join(reprobadas or ["errores en la página"]))
    print("Pasa la batería.")


if __name__ == "__main__":
    main()
