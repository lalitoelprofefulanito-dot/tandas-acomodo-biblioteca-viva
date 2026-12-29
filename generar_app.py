#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Regenera «Tandas de acomodo · Biblioteca Viva» desde el Registro de Acervo.

Uso (dentro de la carpeta de la app, donde están index.html y sw.js):

    python generar_app.py Registro_Acervo_BibliotecaViva_2026-11-09.xlsx

Qué hace:
  1. Lee la hoja «Registro» (título, autor, subserie, cantidad, ubicación, situación).
  2. Lee la hoja «Acomodo por anaquel» (orden dentro del entrepaño y «Dónde está hoy»).
  3. Extrae las portadas incrustadas en la columna «Portada» (imagen dentro de la celda)
     y las guarda en portadas/BV-####.jpg (máx. 420 px, JPEG calidad 72).
  4. Sustituye el bloque de datos de index.html (cada libro lleva la marca de su propia portada),
     escribe portadas.json (lista que el celular descarga para usar las portadas sin internet)
     y cambia la versión de caché de sw.js.

Las columnas se buscan por su encabezado, no por su posición: si una columna se mueve, se quita o se
renombra, el script se detiene y dice cuál falta, sin tocar la app.

Requiere: Python 3.9+, openpyxl y Pillow  (pip install openpyxl pillow)
"""
import io
import hashlib
import json
import posixpath
import re
import sys
import unicodedata
import warnings
import zipfile
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET

import openpyxl
from openpyxl.utils import get_column_letter
from PIL import Image

LADO_MAXIMO = 420
CALIDAD_JPEG = 72
MARCA_INICIO = "/*DATOS-INICIO*/"
MARCA_FIN = "/*DATOS-FIN*/"
VERSION_APP = "v29.6"  # cambia cuando cambia el código de index.html, para que los celulares renueven su copia

NS_HOJA = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
NS_REL_DOC = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
NS_REL_PAQ = "{http://schemas.openxmlformats.org/package/2006/relationships}"
NS_RICO = "{http://schemas.microsoft.com/office/spreadsheetml/2017/richdata}"
NS_RICO_REL = "{http://schemas.microsoft.com/office/spreadsheetml/2022/richvaluerel}"

# Encabezados que se buscan (basta con que el encabezado empiece así; sin importar mayúsculas ni acentos).
COLUMNAS_REGISTRO = {"ubicacion": ("Ubicación", "Ubitación"), "id": ("Id",), "titulo": ("Título",), "cantidad": ("Cantidad",),
                     "autor": ("Autor",), "situacion": ("Situación",), "portada": ("Portada",)}
# Columnas que usan los modos de v29. Son opcionales: si falta alguna, la app funciona sin ese dato.
OPCIONALES_REGISTRO = {"procedencia": ("Procedencia",), "tipologia": ("Tipología",), "categoria": ("Categoría SEP",), "estado": ("Estado físico",),
                       "isbn13": ("ISBN-13",), "isbn10": ("ISBN-10",)}
COLUMNAS_PENDIENTES = {"id": ("ID",), "autor": ("Autor",), "editorial": ("Editorial",), "anio": ("Año",), "resena": ("Reseña",)}
COLUMNAS_ACOMODO = {"orden": ("Orden",), "id": ("ID",), "donde": ("Dónde está hoy",)}
PATRON_ID = re.compile(r"BV-\d{4}")
# v29.6 (24/12/2026): «Librero de madera / Entrepaño N» (Libros del Rincón de 1986) es el lugar 8 de la app.
PATRON_UBICACION = re.compile(r"(?:Anaquel\s*(\d+)|Librero de madera)\s*/\s*Entrepaño\s*(\d+)", re.IGNORECASE)
LUGAR_MADERA = 8


def texto(valor):
    return "" if valor is None else str(valor).strip()


def sin_acentos(valor):
    return unicodedata.normalize("NFD", texto(valor)).encode("ascii", "ignore").decode().lower()


def columnas(encabezados, buscadas, hoja):
    """{nombre: índice} según los encabezados; se detiene si falta alguno (no genera una app con datos movidos)."""
    limpios = [sin_acentos(e) for e in encabezados]
    halladas = {}
    for nombre, opciones in buscadas.items():
        indice = next((i for i, e in enumerate(limpios) if any(e.startswith(sin_acentos(o)) for o in opciones)), None)
        if indice is None:
            sys.exit(f"En la hoja «{hoja}» no encuentro la columna «{opciones[0]}». No generé nada.")
        halladas[nombre] = indice
    return halladas


def leer_registro(libro):
    """Devuelve {fila_excel: datos} de los libros vigentes con título."""
    hoja = libro["Registro"]
    encabezados = [texto(c) for c in next(hoja.iter_rows(min_row=1, max_row=1, values_only=True))]
    col = columnas(encabezados, COLUMNAS_REGISTRO, "Registro")
    # «Subserie» se busca por su encabezado: sirve para decir «… de Pasos de luna» después del título.
    reg_subserie = next((i for i, e in enumerate(encabezados) if e.lower().startswith("subserie")), None)
    limpios = [sin_acentos(e) for e in encabezados]
    opc = {k: next((i for i, e in enumerate(limpios) if any(e.startswith(sin_acentos(o)) for o in v)), None)
           for k, v in OPCIONALES_REGISTRO.items()}
    dato = lambda fila, k: re.sub(r"\s+", " ", texto(fila[opc[k]])) if opc[k] is not None and opc[k] < len(fila) else ""
    filas, omitidos = {}, []
    for numero, fila in enumerate(hoja.iter_rows(min_row=2, values_only=True), start=2):
        folio = texto(fila[col['id']])
        if not PATRON_ID.fullmatch(folio):
            continue
        titulo = re.sub(r"\s+", " ", texto(fila[col['titulo']]))
        if not titulo:
            omitidos.append(f"{folio} (sin título)")
            continue
        if texto(fila[col['situacion']]).lower() == "baja":
            omitidos.append(f"{folio} (baja)")
            continue
        lugar = PATRON_UBICACION.search(texto(fila[col['ubicacion']]))
        if not lugar:
            omitidos.append(f"{folio} (ubicación ilegible: «{texto(fila[col['ubicacion']])}»)")
            continue
        try:
            cantidad = int(fila[col['cantidad']] or 1)
        except (TypeError, ValueError):
            cantidad = 1
        subserie = re.sub(r"\s+", " ", texto(fila[reg_subserie])) if reg_subserie is not None else ""
        filas[numero] = {
            "id": folio, "titulo": titulo, "autor": re.sub(r"\s+", " ", texto(fila[col['autor']])),
            "subserie": "" if subserie.lower() == "sin registro" else subserie,
            "cantidad": cantidad, "anaquel": int(lugar.group(1)) if lugar.group(1) else LUGAR_MADERA, "entrepano": int(lugar.group(2)),
            "tipologia": dato(fila, "tipologia"), "categoria": dato(fila, "categoria"), "estado": dato(fila, "estado"),
            "situacion": texto(fila[col['situacion']]), "isbn": dato(fila, "isbn13") or dato(fila, "isbn10"),
            "rincon": "rincón" in dato(fila, "procedencia").lower(),
        }
    return filas, omitidos, reg_subserie is not None, get_column_letter(col["portada"] + 1)


def leer_acomodo(libro):
    """Devuelve {folio: (orden, donde_esta_hoy, palomita ✓)}; ignora filas de título intercaladas."""
    acomodo, col, col_visto = {}, None, None
    for fila in libro["Acomodo por anaquel"].iter_rows(values_only=True):
        if col is None:   # el renglón de encabezados está debajo del título de la hoja
            if any(texto(c) == "ID" for c in fila):
                col = columnas([texto(c) for c in fila], COLUMNAS_ACOMODO, "Acomodo por anaquel")
                # Columna ✓ (opcional): el libro ya se colocó o ya se dictó en Tandas de acomodo
                col_visto = next((i for i, c in enumerate(fila) if texto(c) == "✓"), None)
            continue
        folio = texto(fila[col["id"]]) if len(fila) > max(col.values()) else ""
        if not PATRON_ID.fullmatch(folio):
            continue
        try:
            orden = int(float(texto(fila[col["orden"]])))
        except ValueError:
            orden = 9999
        visto = 1 if col_visto is not None and texto(fila[col_visto]) == "✓" else 0
        acomodo[folio] = (orden, texto(fila[col["donde"]]), visto)
    if col is None:
        sys.exit("En la hoja «Acomodo por anaquel» no encuentro el renglón de encabezados (con «ID»). No generé nada.")
    return acomodo


def leer_pendientes(libro):
    """Devuelve {folio: "autor,año,…"} con lo que le falta a cada libro según «Pendientes de datos» (opcional)."""
    if "Pendientes de datos" not in libro.sheetnames:
        return {}
    faltan, col = {}, None
    for fila in libro["Pendientes de datos"].iter_rows(values_only=True):
        if col is None:
            if any(texto(c) == "ID" for c in fila):
                col = columnas([texto(c) for c in fila], COLUMNAS_PENDIENTES, "Pendientes de datos")
            continue
        folio = texto(fila[col["id"]]) if len(fila) > max(col.values()) else ""
        if PATRON_ID.fullmatch(folio):
            faltan[folio] = ",".join(n for n in ("autor", "editorial", "anio", "resena") if texto(fila[col[n]]) == "Falta").replace("anio", "año").replace("resena", "reseña")
    return faltan


# Decisión del 18/12/2026: el Anaquel 4 es el de los Libros del Rincón. Le pertenecen los Libros del Rincón que ya
# están en ese anaquel y los apartados del tendedero de la Ronda 3 (lista vigente de la hoja, antes de «Libros que salieron»).
ANAQUEL_RINCON = 4
HOJA_TENDEDERO = "Ronda 3 · Tendedero"


def leer_tendedero(libro):
    if HOJA_TENDEDERO not in libro.sheetnames:
        return set()
    folios, col = set(), None
    for fila in libro[HOJA_TENDEDERO].iter_rows(values_only=True):
        textos = [texto(c) for c in fila]
        if textos and textos[0].startswith("Libros que salieron"):
            break
        if col is None:
            if "Folio" in textos:
                col = textos.index("Folio")
            continue
        if col < len(textos) and PATRON_ID.fullmatch(textos[col]):
            folios.add(textos[col])
    return folios


def ruta_de_hoja(paquete, nombre):
    """Ruta interna (xl/worksheets/sheetN.xml) de una hoja a partir de su nombre."""
    relaciones = {r.get("Id"): r.get("Target")
                  for r in ET.fromstring(paquete.read("xl/_rels/workbook.xml.rels"))}
    for hoja in ET.fromstring(paquete.read("xl/workbook.xml")).iter(NS_HOJA + "sheet"):
        if hoja.get("name") == nombre:
            destino = relaciones[hoja.get(NS_REL_DOC + "id")]
            return destino.lstrip("/") if destino.startswith("/") else posixpath.join("xl", destino)
    sys.exit(f"No encuentro la hoja «{nombre}» en el libro.")


def portadas_por_fila(paquete, ruta_hoja, letra):
    """Sigue la cadena de «imagen en celda» y devuelve {fila_excel: ruta de la imagen en el zip}."""
    nombres = set(paquete.namelist())
    necesarios = ["xl/metadata.xml", "xl/richData/rdrichvalue.xml", "xl/richData/richValueRel.xml",
                  "xl/richData/_rels/richValueRel.xml.rels"]
    if not all(n in nombres for n in necesarios):
        return {}
    metadatos = ET.fromstring(paquete.read("xl/metadata.xml"))
    # valueMetadata: bk n-1 → rc v → posición en futureMetadata «XLRICHVALUE» → rvb i
    valores = [bk.find(NS_HOJA + "rc").get("v")
               for bk in metadatos.find(NS_HOJA + "valueMetadata").findall(NS_HOJA + "bk")]
    futuros = []
    for bloque in metadatos.findall(NS_HOJA + "futureMetadata"):
        if bloque.get("name") == "XLRICHVALUE":
            futuros = [bk.find(".//" + NS_RICO + "rvb").get("i") for bk in bloque.findall(NS_HOJA + "bk")]
    # rdrichvalue: rv número i → el primer <v> es el índice de relación
    ricos = [rv.find(NS_RICO + "v").text
             for rv in ET.fromstring(paquete.read("xl/richData/rdrichvalue.xml")).findall(NS_RICO + "rv")]
    relaciones = [rel.get(NS_REL_DOC + "id")
                  for rel in ET.fromstring(paquete.read("xl/richData/richValueRel.xml")).findall(NS_RICO_REL + "rel")]
    destinos = {r.get("Id"): posixpath.normpath(posixpath.join("xl/richData", r.get("Target")))
                for r in ET.fromstring(paquete.read("xl/richData/_rels/richValueRel.xml.rels")).findall(NS_REL_PAQ + "Relationship")}
    resultado = {}
    hoja_xml = paquete.read(ruta_hoja).decode("utf-8")
    for celda in re.finditer(rf'<c r="{letra}(\d+)"([^>]*)>', hoja_xml):
        vm = re.search(r'\bvm="(\d+)"', celda.group(2))
        if not vm:
            continue
        try:
            rico = int(futuros[int(valores[int(vm.group(1)) - 1])])
            ruta = destinos[relaciones[int(ricos[rico])]]
        except (IndexError, KeyError, ValueError, TypeError):
            continue
        if ruta in nombres:
            resultado[int(celda.group(1))] = ruta
    return resultado


def guardar_portada(datos, destino):
    with Image.open(io.BytesIO(datos)) as imagen:
        imagen.seek(0)
        imagen = imagen.convert("RGBA")
        fondo = Image.new("RGB", imagen.size, "white")
        fondo.paste(imagen, mask=imagen.split()[3])
        fondo.thumbnail((LADO_MAXIMO, LADO_MAXIMO), Image.LANCZOS)
        fondo.save(destino, "JPEG", quality=CALIDAD_JPEG, optimize=True)


def fecha_de_datos(ruta_excel):
    en_nombre = re.search(r"(\d{4}-\d{2}-\d{2})", ruta_excel.name)
    return en_nombre.group(1) if en_nombre else date.fromtimestamp(ruta_excel.stat().st_mtime).isoformat()


def main():
    if len(sys.argv) < 2:
        sys.exit("Uso: python generar_app.py Registro_Acervo_BibliotecaViva_AAAA-MM-DD.xlsx [carpeta_de_la_app]")
    ruta_excel = Path(sys.argv[1])
    carpeta = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent
    ruta_index, ruta_sw, carpeta_portadas = carpeta / "index.html", carpeta / "sw.js", carpeta / "portadas"
    if not ruta_excel.is_file():
        sys.exit(f"No encuentro el Excel: {ruta_excel}")
    if not ruta_index.is_file() or not ruta_sw.is_file():
        sys.exit(f"En «{carpeta}» deben estar index.html y sw.js de la app.")
    pagina = ruta_index.read_text(encoding="utf-8")
    if pagina.count(MARCA_INICIO) != 1 or pagina.count(MARCA_FIN) != 1:
        sys.exit("index.html no tiene las marcas del bloque de datos; no lo modifiqué.")

    warnings.simplefilter("ignore")
    libro = openpyxl.load_workbook(ruta_excel, read_only=True, data_only=True)
    registro, omitidos, hay_columna_subserie, letra_portada = leer_registro(libro)
    acomodo = leer_acomodo(libro)
    pendientes = leer_pendientes(libro)
    tendedero = leer_tendedero(libro)
    libro.close()

    carpeta_portadas.mkdir(exist_ok=True)
    con_portada, fallidas = set(), []
    with zipfile.ZipFile(ruta_excel) as paquete:
        imagenes = portadas_por_fila(paquete, ruta_de_hoja(paquete, "Registro"), letra_portada)
        for fila, datos in registro.items():
            if fila not in imagenes:
                continue
            try:
                guardar_portada(paquete.read(imagenes[fila]), carpeta_portadas / f"{datos['id']}.jpg")
                con_portada.add(datos["id"])
            except Exception as error:  # imagen dañada: el libro queda «sin portada»
                fallidas.append(f"{datos['id']} ({error})")
    for sobrante in carpeta_portadas.glob("*.jpg"):
        if sobrante.stem not in con_portada:
            sobrante.unlink()

    # Marca de cada portada (huella de su propio archivo): solo cambia si cambia esa imagen,
    # así el celular vuelve a descargar únicamente las portadas que cambiaron.
    marca = {p.stem: hashlib.sha1(p.read_bytes()).hexdigest()[:10] for p in carpeta_portadas.glob("*.jpg")}
    acervo, sin_acomodo = [], []
    for datos in registro.values():
        orden, donde, visto = acomodo.get(datos["id"], (9999, "", 0))
        if datos["id"] not in acomodo:
            sin_acomodo.append(datos["id"])
        acervo.append([datos["id"], datos["titulo"], datos["autor"], datos["cantidad"], datos["anaquel"],
                       datos["entrepano"], orden, "" if donde.startswith("En anaquel") else donde,
                       marca.get(datos["id"], ""), datos["subserie"],
                       # desde v29: tipología, categoría SEP, estado físico, situación, lo que le falta, ISBN
                       datos["tipologia"], datos["categoria"], datos["estado"], datos["situacion"],
                       pendientes.get(datos["id"], ""), datos["isbn"],
                       # Anaquel 4 de los Libros del Rincón (1 = le pertenece; decisión del 18/12/2026)
                       1 if datos["rincon"] and (datos["anaquel"], datos["entrepano"]) != (7, 4) and datos["anaquel"] != LUGAR_MADERA else 0,   # desde v29.5: todos los Libros del Rincón (menos el Anaquel 7, entrepaño 4, y, desde v29.6, el librero de madera)
                       # desde v29.3: 1 = ya tiene ✓ en «Acomodo por anaquel» (colocado o dictado en una tanda)
                       visto])
    acervo.sort(key=lambda libro_: libro_[0])

    fecha = fecha_de_datos(ruta_excel)
    bloque = (f"{MARCA_INICIO}\nconst FECHA_DATOS = {json.dumps(fecha)};\nconst ACERVO = "
              + json.dumps(acervo, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
              + f";\n{MARCA_FIN}")
    inicio, fin = pagina.index(MARCA_INICIO), pagina.index(MARCA_FIN) + len(MARCA_FIN)
    ruta_index.write_text(pagina[:inicio] + bloque + pagina[fin:], encoding="utf-8")
    # Lista de portadas que el celular descarga en segundo plano para tenerlas sin internet (sw.js la lee).
    lista = [f"portadas/{libro_[0]}.jpg?v={libro_[8]}" for libro_ in acervo if libro_[8]]
    (carpeta / "portadas.json").write_text(json.dumps(lista, separators=(",", ":")), encoding="utf-8")

    sw = ruta_sw.read_text(encoding="utf-8")
    sw_nuevo, cambios = re.subn(r"const CACHE = '[^']*';", f"const CACHE = 'tandas-bv-{fecha}-{len(acervo)}-{VERSION_APP}';", sw)
    if cambios != 1:
        sys.exit("sw.js no tiene la línea «const CACHE = '…';»; index.html sí quedó actualizado.")
    ruta_sw.write_text(sw_nuevo, encoding="utf-8")

    print(f"Libros en la app: {len(acervo)}  ·  con portada: {len(con_portada)}  ·  sin portada: {len(acervo) - len(con_portada)}")
    print(f"Fecha de los datos: {fecha}")
    if hay_columna_subserie:
        print(f"Con subserie: {sum(1 for l in acervo if l[9])}")
    else:
        print("No encontré la columna «Subserie» en la hoja «Registro»: la app no podrá filtrar por subserie.")
    if omitidos:
        print("Omitidos del Registro:", ", ".join(omitidos))
    if sin_acomodo:
        print("Sin renglón en «Acomodo por anaquel» (van al final de su entrepaño):", ", ".join(sin_acomodo))
    if fallidas:
        print("Portadas que no pude convertir:", ", ".join(fallidas))
    sin = sorted(l[0] for l in acervo if not l[8])
    if sin:
        print("Sin portada:", ", ".join(sin))


if __name__ == "__main__":
    main()
