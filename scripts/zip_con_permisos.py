#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""zip_con_permisos.py — escribe el ZIP de la suite con los permisos de Unix (V9 #921, el 6).

El ZIP es uno para Windows y para Linux (Eduardo, 11-dic). En Linux, `bp`, `bpide` y los binarios de `bin/` tienen que
salir ejecutables, y eso lo dice el ZIP: los permisos de Unix de cada entrada, que `unzip` y los gestores de archivos de
los escritorios ponen al descomprimir. Hasta la 8.5 lo escribía `jar` (en el bash de Git no hay `zip`), que no los
guarda: en Linux, `./bp` daba «Permission denied».

    python -I -X utf8 scripts/zip_con_permisos.py <carpeta> <zip> <ejecutable>...

Los ejecutables, con su ruta dentro de la carpeta (`bp`, `bin/bpvm-sim`): 755; los demás ficheros, 644; las carpetas,
755. Los nombres, con `/`, y todos dentro de la carpeta (`<carpeta>/bp`). El guardián: si falta un ejecutable de la
lista, o un fichero empieza como un ejecutable de Unix (`#!` o ELF) y no está en ella, el ZIP no se escribe. Qué se
ejecuta lo decide la lista, no el script: olvidarse de uno no puede ser silencioso.
"""
import os
import sys
import time
import zipfile

UNIX = 3                 # el «hecho en» de una entrada: con Unix, `unzip` pone sus permisos
FICHERO = 0o100000       # S_IFREG
CARPETA = 0o040000       # S_IFDIR
DOS_CARPETA = 0x10       # el atributo de carpeta de MS-DOS, para las herramientas de Windows


def fecha(ruta):
    """La de la última modificación (el ZIP guarda la hora local; antes de 1980 no sabe)."""
    t = time.localtime(os.stat(ruta).st_mtime)
    return max(tuple(t[:6]), (1980, 1, 1, 0, 0, 0))


def parece_ejecutable(ruta):
    with open(ruta, "rb") as f:
        cabeza = f.read(4)
    return cabeza[:2] == b"#!" or cabeza == b"\x7fELF"


def entradas_de(carpeta):
    """[(ruta dentro de la carpeta, ruta en el disco, es carpeta)], en orden: la carpeta y, debajo, lo suyo."""
    lista = []
    for actual, carpetas, ficheros in os.walk(carpeta):
        carpetas.sort()
        rel = os.path.relpath(actual, carpeta).replace(os.sep, "/")
        rel = "" if rel == "." else rel + "/"
        lista.append((rel, actual, True))
        for n in sorted(ficheros):
            lista.append((rel + n, os.path.join(actual, n), False))
    return lista


def main(argv):
    if len(argv) < 3:
        print("uso: zip_con_permisos.py <carpeta> <zip> <ejecutable>...", file=sys.stderr)
        return 2
    carpeta, salida, ejecutables = argv[0], argv[1], set(argv[2:])
    if not os.path.isdir(carpeta):
        print("zip_con_permisos: no existe la carpeta %s" % carpeta, file=sys.stderr)
        return 1
    base = os.path.basename(os.path.normpath(carpeta))
    entradas = entradas_de(carpeta)

    faltan = sorted(e for e in ejecutables if not os.path.isfile(os.path.join(carpeta, e)))
    sueltos = sorted(rel for rel, ruta, es_carpeta in entradas
                     if not es_carpeta and rel not in ejecutables and parece_ejecutable(ruta))
    if faltan or sueltos:
        for e in faltan:
            print("  FALTA el ejecutable %s" % e, file=sys.stderr)
        for e in sueltos:
            print("  %s empieza como un ejecutable de Unix (#! o ELF) y no está en la lista" % e, file=sys.stderr)
        print("  La lista, en scripts/montar-zip.sh: que este script NO decida qué se ejecuta es aposta.",
              file=sys.stderr)
        return 1

    with zipfile.ZipFile(salida, "w") as z:
        for rel, ruta, es_carpeta in entradas:
            info = zipfile.ZipInfo(base + "/" + rel, fecha(ruta))
            info.create_system = UNIX
            if es_carpeta:
                info.external_attr = ((CARPETA | 0o755) << 16) | DOS_CARPETA
                z.writestr(info, b"")
            else:
                modo = 0o755 if rel in ejecutables else 0o644
                info.external_attr = (FICHERO | modo) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                with open(ruta, "rb") as f:
                    z.writestr(info, f.read())
    print("  %s: %d entradas; ejecutables en Linux: %s" % (salida, len(entradas), " ".join(sorted(ejecutables))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
