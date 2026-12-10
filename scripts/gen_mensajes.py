# -*- coding: utf-8 -*-
"""gen_mensajes.py — V9 H8.3 (3-dic): la tabla de los mensajes de la VM-C se GENERA de los ficheros de mensajes.

Lo que dice la VM-C no está escrito en su código: está en dos ficheros de mensajes, como los de la VM-Java (H8.2), cada
uno con su inglés (el de por defecto) y su español (`_es`), con los datos como {0}, {1}…:

  toolchain/miVM/src/main/resources/edu/bpgenvm/mensajes/Vm   lo que dicen las DOS VMs con el mismo texto (las
                                                              excepciones que ve el programa, la carga y el enlace):
                                                              el mismo fichero que lee la VM-Java
  bpgenvm-c/mensajes/VmC                                      lo que dice la VM-C sola

y de ahí salen:

  bpgenvm-c/include/bpvm_mensajes_ids.h el enum de C: BPVM_M_<clave> (el punto de la clave, «_»), con su texto en español
  bpgenvm-c/src/bpvm_mensajes_tabla.c   las dos tablas: bpvm_msg_en y bpvm_msg_es

Comprueba que cada clave está en los dos idiomas con los mismos datos, que no se repite entre los dos ficheros y que su
nombre de C no choca con el de otra. Los textos van tal cual (UTF-8), con «??» escrito «?\\?» (con -std=c99, un «??» seguido
de ciertos caracteres es un trígrafo).

V9 H8.4: lo que sólo dice el PC —las claves que empiezan por «cli.» (la línea de órdenes de la VM-C) y «sim.» (la del
micro simulado)— va al final, después de BPVM_M__N_PLACA, y en la tabla dentro de un #if BPVM_MSG_PC: en las placas no
está (bpvm_mensajes.h). Una clave de éstas, en una placa, da "".

V9 #931 (5-dic): y los CÓDIGOS de los errores, de los ficheros de la VM-Java (mensajes/codigos: grupos.properties, el
número de cada grupo = su nombre, y por grupo su <nombre>.properties, la clave = su código), en bpvm_codigo(id), en la
misma tabla. Comprueba que cada código es de su grupo (grupo × 10 000 + número, del 1 al 9 999), que ni una clave ni un
código se repiten y que la clave existe (y no es de las del PC). Y al revés, bpvm_msg_de_codigo(código): la clave de un
código, para el builtin por código (__throwCodigo). Desde el paso 2 (10-dic), las dos búsquedas, en una tabla de pares
—la clave y su código: 6 bytes por código— con un bucle; eran dos switch, unos 29 bytes por código (el de bpvm_codigo,
una tabla densa entre la primera clave con código y la última; el otro, un árbol de comparaciones). Sólo se buscan al
lanzar un error.

    python scripts/gen_mensajes.py            comprueba que lo generado está al día (sale 1 si no)
    python scripts/gen_mensajes.py --escribir  genera los dos ficheros
"""
import io, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = [
    ("Vm",  os.path.join(RAIZ, "toolchain", "miVM", "src", "main", "resources", "edu", "bpgenvm", "mensajes", "Vm")),
    ("VmC", os.path.join(RAIZ, "bpgenvm-c", "mensajes", "VmC")),
]
CODIGOS = os.path.join(RAIZ, "toolchain", "miVM", "src", "main", "resources", "edu", "bpgenvm", "mensajes", "codigos")
IDS   = os.path.join(RAIZ, "bpgenvm-c", "include", "bpvm_mensajes_ids.h")
TABLA = os.path.join(RAIZ, "bpgenvm-c", "src", "bpvm_mensajes_tabla.c")
SOLO_PC = ("cli.", "sim.")   # V9 H8.4: lo que sólo dice el PC (su línea de órdenes): en las placas, fuera de la tabla


def solo_pc(clave):
    return clave.startswith(SOLO_PC)


def lee_properties(ruta):
    """Las claves de un .properties en UTF-8, en su orden, como las lee Java (Properties.load): comentarios con # o !,
    la clave hasta el primer = o : (o espacio) sin escapar, y los escapes \\t \\n \\r \\f \\uXXXX y \\<carácter>; una
    línea que acaba en una barra impar sigue en la siguiente."""
    claves = []
    with io.open(ruta, encoding="utf-8") as f:
        lineas = f.read().split("\n")
    i = 0
    while i < len(lineas):
        linea = lineas[i].rstrip("\r").lstrip(" \t\f")
        i += 1
        if not linea or linea[0] in "#!":
            continue
        while (len(linea) - len(linea.rstrip("\\"))) % 2 == 1 and i <= len(lineas):
            siguiente = lineas[i].rstrip("\r").lstrip(" \t\f") if i < len(lineas) else ""
            linea = linea[:-1] + siguiente
            i += 1
        # la clave: hasta un separador sin escapar
        k, j = [], 0
        while j < len(linea):
            c = linea[j]
            if c == "\\" and j + 1 < len(linea):
                k.append(linea[j:j + 2]); j += 2; continue
            if c in "=: \t\f":
                break
            k.append(c); j += 1
        while j < len(linea) and linea[j] in " \t\f": j += 1
        if j < len(linea) and linea[j] in "=:": j += 1
        while j < len(linea) and linea[j] in " \t\f": j += 1
        claves.append((des_escapa("".join(k)), des_escapa(linea[j:])))
    return claves


def des_escapa(s):
    out, j = [], 0
    while j < len(s):
        c = s[j]
        if c != "\\" or j + 1 >= len(s):
            out.append(c); j += 1; continue
        d = s[j + 1]
        if d == "u":
            out.append(chr(int(s[j + 2:j + 6], 16))); j += 6; continue
        out.append({"t": "\t", "n": "\n", "r": "\r", "f": "\f"}.get(d, d)); j += 2
    return "".join(out)


def datos(texto):
    return sorted(set(int(x) for x in re.findall(r"\{(\d+)\}", texto)))


def literal_c(texto):
    s = texto.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t").replace("\r", "\\r")
    s = s.replace("??", "?\\?")
    return '"' + s + '"'


def nombre_c(clave):
    return "BPVM_M_" + clave.replace(".", "_")


def lee_todo():
    errores, todas, vistos_c = [], [], {}
    for (nombre, base) in FICHEROS:
        en = lee_properties(base + ".properties")
        es = dict(lee_properties(base + "_es.properties"))
        visto = set()
        for (k, v) in en:
            if k in visto:
                errores.append("%s: la clave '%s', dos veces" % (nombre, k)); continue
            visto.add(k)
            if k not in es:
                errores.append("%s: '%s' no está en español" % (nombre, k)); continue
            if datos(v) != datos(es[k]):
                errores.append("%s: '%s' lleva otros datos en inglés (%s) que en español (%s)" % (nombre, k, datos(v), datos(es[k])))
            if not re.match(r"^[A-Za-z][A-Za-z0-9.]*$", k):
                errores.append("%s: la clave '%s' no sirve de nombre de C" % (nombre, k))
            c = nombre_c(k)
            if c in vistos_c:
                errores.append("%s: '%s' da el mismo nombre de C que '%s' de %s (%s)" % (nombre, k, vistos_c[c][1], vistos_c[c][0], c))
            vistos_c[c] = (nombre, k)
            todas.append((nombre, k, v, es[k]))
        for k in es:
            if k not in visto:
                errores.append("%s: '%s' está en español y no en inglés" % (nombre, k))
    # V9 H8.4: las del PC, al final (en su orden): las placas tienen la tabla hasta BPVM_M__N_PLACA
    todas = [f for f in todas if not solo_pc(f[1])] + [f for f in todas if solo_pc(f[1])]
    return todas, errores


def lee_codigos(todas, errores):
    """V9 #931 — los códigos: [(clave, código)], en el orden de los códigos."""
    existen = dict((k, nombre) for (nombre, k, _, _) in todas)
    codigos, de_codigo = {}, {}
    for (g, nombre) in lee_properties(os.path.join(CODIGOS, "grupos.properties")):
        if not re.match(r"^[1-9][0-9]?$", g) or not re.match(r"^[a-z]+$", nombre):
            errores.append("codigos: el grupo '%s=%s' no es un número del 1 al 99 con un nombre en minúsculas"
                           % (g, nombre))
            continue
        ruta = os.path.join(CODIGOS, nombre + ".properties")
        if not os.path.exists(ruta):
            continue   # un grupo sin errores de las VMs
        for (k, v) in lee_properties(ruta):
            donde = "codigos/%s: '%s'" % (nombre, k)
            if not re.match(r"^[0-9]+$", v) or int(v) // 10000 != int(g) or int(v) % 10000 == 0:
                errores.append("%s lleva %s, que no es del grupo %s (%s × 10 000 + un número del 1 al 9 999)"
                               % (donde, v, g, g))
                continue
            if k not in existen:
                errores.append("%s no es una clave de mensajes/Vm ni de mensajes/VmC" % donde)
                continue
            if solo_pc(k):
                errores.append("%s es de las del PC (cli., sim.): no es un error del programa" % donde)
                continue
            if k in codigos:
                errores.append("%s ya tiene el código %d" % (donde, codigos[k]))
                continue
            if int(v) in de_codigo:
                errores.append("%s: el %s ya es de '%s'" % (donde, v, de_codigo[int(v)]))
                continue
            codigos[k] = int(v)
            de_codigo[int(v)] = k
    return sorted(codigos.items(), key=lambda kv: kv[1])


CABECERA = ("/* GENERADO por scripts/gen_mensajes.py (V9 H8.3) de los ficheros de mensajes —mensajes/Vm, "
            "el de las dos VMs, y\n"
            " * bpgenvm-c/mensajes/VmC, el de la VM-C— y de los códigos de los errores (mensajes/codigos, "
            "V9 #931): NO SE TOCA\n"
            " * A MANO. Un texto o un código se cambia en su .properties y se vuelve a generar "
            "(python scripts/gen_mensajes.py\n"
            " * --escribir). */\n")


def genera(todas, codigos):
    h = [CABECERA,
         "#ifndef BPVM_MENSAJES_IDS_H\n#define BPVM_MENSAJES_IDS_H\n\n",
         "/* Una clave de un fichero de mensajes: el índice de su texto en las tablas (bpvm_mensajes_tabla.c). Al lado, su\n"
         " * texto en español; el dato {n} es el n-ésimo de bpvm_msgf. */\n",
         "typedef enum {\n"]
    fichero = None
    pc = False
    for (nombre, k, en, es) in todas:
        sufijo = ""
        if solo_pc(k) and not pc:   # V9 H8.4: desde aquí, sólo el PC
            h.append("    BPVM_M__N_PLACA,   /* las de antes, en todas; las de después, sólo en el PC */\n")
            h.append("    /* -- sólo el PC: la línea de órdenes de la VM-C (cli.*) y la del micro simulado (sim.*) */\n")
            sufijo = " = BPVM_M__N_PLACA"
            pc = True
        elif nombre != fichero and not pc:
            h.append("    /* -- mensajes/%s */\n" % nombre)
        fichero = nombre
        comentario = es.replace("*/", "* /").replace("\n", " ")
        h.append("    %s%s,   /* %s */\n" % (nombre_c(k), sufijo, comentario))
    if not pc:
        h.append("    BPVM_M__N_PLACA,\n")
        h.append("    BPVM_M__N = BPVM_M__N_PLACA\n} bpvm_msg_t;\n\n#endif\n")
    else:
        h.append("    BPVM_M__N\n} bpvm_msg_t;\n\n#endif\n")

    t = [CABECERA, '#include "bpvm_mensajes.h"\n\n']
    for (idioma, col, titulo) in (("en", 2, "inglés"), ("es", 3, "español")):
        t.append("/* En %s. */\n" % titulo)
        t.append("const char* const bpvm_msg_%s[BPVM_M__N_TABLA] = {\n" % idioma)
        pc = False
        for fila in todas:
            if solo_pc(fila[1]) and not pc:
                t.append("#if BPVM_MSG_PC   /* sólo el PC: en las placas, la tabla acaba aquí */\n")
                pc = True
            t.append("    %s,\n" % literal_c(fila[col]))
        if pc:
            t.append("#endif\n")
        t.append("};\n\n")
    # V9 #931: los códigos, por pares —la clave y su número, en dos tablas: 6 bytes por código— y las dos búsquedas, con
    # un bucle (sólo al lanzar un error). Hasta el paso 2 (10-dic), dos switch: unos 29 bytes por código.
    n = len(codigos)
    t.append("/* V9 #931 — los códigos de los errores, por pares: la clave (su índice en las tablas de arriba) y su "
             "código\n * (grupo × 10 000 + número), en el orden de los códigos. Se buscan con un bucle, sólo al lanzar "
             "un error. */\n")
    if n:
        t.append("static const uint16_t bpvm_codigo_clave[%d] = {\n" % n)
        for (k, c) in codigos:
            t.append("    %s,   /* %d */\n" % (nombre_c(k), c))
        t.append("};\n")
        t.append("static const int32_t bpvm_codigo_numero[%d] = {\n" % n)
        for i in range(0, n, 10):
            t.append("    %s,\n" % ", ".join(str(c) for (_, c) in codigos[i:i + 10]))
        t.append("};\n\n")
    t.append("/* El código del error de la clave `id`; 0, si no tiene. */\n")
    t.append("int32_t bpvm_codigo(bpvm_msg_t id) {\n")
    if n:
        t.append("    for (int i = 0; i < %d; i++)\n" % n)
        t.append("        if (bpvm_codigo_clave[i] == (uint16_t) id) return bpvm_codigo_numero[i];\n")
    else:
        t.append("    (void) id;\n")
    t.append("    return 0;\n}\n\n")
    # y al revés, para el builtin por código (__throwCodigo): la clave de cada código
    t.append("/* Al revés: la clave de un código (el builtin 358, __throwCodigo); BPVM_M__N, si no es de la VM. */\n")
    t.append("bpvm_msg_t bpvm_msg_de_codigo(int32_t codigo) {\n")
    if n:
        t.append("    for (int i = 0; i < %d; i++)\n" % n)
        t.append("        if (bpvm_codigo_numero[i] == codigo) return (bpvm_msg_t) bpvm_codigo_clave[i];\n")
    else:
        t.append("    (void) codigo;\n")
    t.append("    return BPVM_M__N;\n}\n")
    return "".join(h), "".join(t)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    escribir = "--escribir" in sys.argv
    todas, errores = lee_todo()
    codigos = lee_codigos(todas, errores)
    if len(todas) > 0xFFFF:   # V9 #931: la tabla de los códigos guarda la clave en 16 bits
        errores.append("%d claves: la tabla de los códigos guarda la clave en 16 bits" % len(todas))
    if errores:
        for e in errores: print("gen_mensajes: " + e)
        return 1
    h, t = genera(todas, codigos)
    distintos = []
    for (ruta, texto) in ((IDS, h), (TABLA, t)):
        actual = io.open(ruta, encoding="utf-8").read() if os.path.exists(ruta) else None
        if actual != texto:
            distintos.append(ruta)
            if escribir:
                with io.open(ruta, "w", encoding="utf-8", newline="\n") as f:
                    f.write(texto)
    n = {}
    for fila in todas: n[fila[0]] = n.get(fila[0], 0) + 1
    resumen = ", ".join("%s %d" % (k, v) for (k, v) in n.items())
    if escribir:
        print("gen_mensajes: %d claves (%s); %s" % (len(todas), resumen,
              "escritos: " + ", ".join(os.path.relpath(r, RAIZ) for r in distintos) if distintos else "ya estaban al día"))
        return 0
    if distintos:
        print("gen_mensajes: NO están al día (python scripts/gen_mensajes.py --escribir): "
              + ", ".join(os.path.relpath(r, RAIZ) for r in distintos))
        return 1
    print("gen_mensajes: al día, %d claves (%s)" % (len(todas), resumen))
    return 0


if __name__ == "__main__":
    sys.exit(main())
