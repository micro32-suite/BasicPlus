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

V9 #931 (14-dic, la parte 5): y LEE el código de las dos VMs, sin cambiarlo, para que no vuelva a pasar que un error
salga con 0: que toda clave con la que se lanza lleva su código, y que no se lanza un texto sin clave, salvo lo del
programa (revisa_lo_que_se_lanza, con el porqué). En los dos modos; si no, sale 1.

    python scripts/gen_mensajes.py            comprueba que lo generado está al día, y lo que se lanza (sale 1 si no)
    python scripts/gen_mensajes.py --escribir  genera los dos ficheros (y comprueba lo que se lanza)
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


# ---------------------------------------------------------------------------------------------------------------------
# V9 #931, la parte 5 (14-dic; Eduardo: «Si, me parece mas razonable»): que no vuelva a pasar. El generador LEE el
# código de las dos VMs, sin cambiarlo, y comprueba dos cosas:
#
#  1. Que toda clave con la que se lanza un error lleva su código (mensajes/codigos). Las dos VMs lo buscan al lanzar y,
#     si la clave no lo tiene, ponen 0 sin avisar: así salían fueraBuffer (File.read y File.write, en las dos VMs) y la
#     lectura a medias de readFile y readFileBytes (en la VM-C), que el censo de la parte 4 no vio.
#     - En la VM-C, el código de una clave lo da bpvm_codigo(id). Una función (o una macro) que le pasa un parámetro
#       suyo pone el código de la clave que le llega (bpvm_msgf_cod, builtin_throw_id, throw_fallo…), y así hasta que
#       no sale ninguna más: las formas de lanzar se encuentran solas. De cada llamada a una forma, su clave: escrita
#       (BPVM_M_x, o un «?:» de ellas), en una variable (lo que se le asigna en el bloque donde se declara, como el
#       alcance de C) o lo que devuelve una función (sus return). Si no es nada de eso, lo dice: no sabe qué clave
#       llega.
#     - En la VM-Java, una clave de Vm sin código escrita en el código de la VM, fuera de un M.t(…) o un M.m(…) (el
#       texto de un mensaje): allí una clave sólo se escribe así para lanzarla (throwBpErrorClave, un Fallo…).
#  2. Que no se lanza un texto sin clave, salvo lo del programa:
#     - en la VM-C, las formas que lanzan sin código, y las que llevan el código con un 0, sólo dentro de ellas
#       mismas, en el __throwError del programa (BUILTIN_THROW_ERROR) y en el throw de una native con su texto
#       (h_throw_str);
#     - en la VM-Java, throwBpError y throwBpRuntimeError, sólo dentro de ellas mismas, en los throw del programa
#       (THROW_RTE, THROW_ERROR y THROW_CODIGO) y en el seguro de __eventRaise (EVENT_RAISE: nombrado, no tocado, 2b).
# Lo que no ve: una capa de abajo de la VM-C que escribe su texto y no pone el código (su `int32_t* cod`): eso lo ve la
# paridad con la VM-Java cuando una prueba mira el código. Ni una forma de lanzar muy distinta de las de hoy: una
# función nueva que lance un texto sin estar en SIN_CODIGO_C ni llegar a bpvm_codigo, o un código puesto a mano.

FUENTES_C = os.path.join(RAIZ, "bpgenvm-c")
FUENTES_C_FUERA = ("managed_components", "test", "tools", "third_party", "Drivers", "Middlewares", "samples", "scripts",
                   "win", "aot", "mensajes")
FUENTES_JAVA = os.path.join(RAIZ, "toolchain", "miVM", "src", "main", "java")
SIN_CODIGO_C = ("builtin_throw_clase", "bpvm_throw_error_clase", "bpvm_throw_runtime_error", "BPVM_RT_THROW",
                "BPVM_RT_THROW_DE", "BPVM_RT_THROW_TEXTO", "BPVM_RT_THROW_TEXTO_DE", "bpvm_aot_throw_tipo",
                "h_throw_runtime")
CON_CODIGO_C = {"builtin_throw_cod": 4, "builtin_throw_rt_cod": 3, "bpvm_throw_error_cod": 4, "bpvm_aot_throw_cod": 3,
                "BPVM_RT_THROW_TEXTO_COD_DE": 2, "interp_throw_rt": 9}   # el argumento con el código
DEL_PROGRAMA_C = ("BUILTIN_THROW_ERROR", "h_throw_str")                  # su case, o su función
SIN_CLAVE_JAVA = {"throwBpError": None, "throwBpRuntimeError": None}
ENVOLTORIOS_JAVA = ("throwBpErrorClave", "throwBpError", "throwBpRuntimeError")
DEL_PROGRAMA_JAVA = ("THROW_RTE", "THROW_ERROR", "THROW_CODIGO", "EVENT_RAISE")
_CONTROL = {"if", "for", "while", "switch", "catch", "synchronized", "return", "sizeof", "do", "else", "try", "finally",
            "defined", "new"}
_RARO = re.compile(r"//|/\*|\"|'")


def _en_blanco(t):
    """t sin comentarios y con lo de dentro de sus cadenas y caracteres en blanco (las comillas se quedan): las mismas
    posiciones y los mismos saltos de línea. Y sus cadenas: (dónde abre, lo de dentro)."""
    out, cadenas, i, n = [], [], 0, len(t)
    while True:
        m = _RARO.search(t, i)
        if not m:
            out.append(t[i:])
            break
        a, s = m.start(), m.group()
        out.append(t[i:a])
        if s == "//":
            j = t.find("\n", a)
            j = n if j < 0 else j
            out.append(" " * (j - a))
            i = j
        elif s == "/*":
            j = t.find("*/", a + 2)
            j = n if j < 0 else j + 2
            out.append(re.sub(r"[^\n]", " ", t[a:j]))
            i = j
        else:
            j = a + 1
            while j < n and t[j] != s and t[j] != "\n":
                j += 2 if t[j] == "\\" else 1
            j = min(j, n)
            if s == '"':
                cadenas.append((a, t[a + 1:j]))
            out.append(s + " " * (j - a - 1) + (t[j] if j < n else ""))
            i = j + 1
    return "".join(out), cadenas


def _args(b, i):
    """Los argumentos (sin los espacios de los lados) de la llamada cuyo paréntesis abre en b[i]."""
    prof, ini, out = 0, i + 1, []
    for j in range(i, len(b)):
        c = b[j]
        if c in "([{":
            prof += 1
        elif c in ")]}":
            prof -= 1
            if prof == 0:
                out.append(b[ini:j].strip())
                return out
        elif c == "," and prof == 1:
            out.append(b[ini:j].strip())
            ini = j + 1
    return out


def _parametro(p):
    m = re.search(r"([A-Za-z_]\w*)\s*(\[[^\]]*\]\s*)*$", p)
    return m.group(1) if m and m.group(1) != "void" else None


def _cabecera(b, i):
    """Si la llave de b[i] abre el cuerpo de una función (o de un método): (su nombre, sus parámetros)."""
    j = i - 1
    while j >= 0 and b[j].isspace():
        j -= 1
    m = re.search(r"\)\s*throws\s+[\w.,\s]+$", b[max(0, j - 200):j + 1])   # Java: «) throws A, B {»
    if m:
        j = max(0, j - 200) + m.start()
    if j < 0 or b[j] != ")":
        return None
    prof, k = 0, j
    while k >= 0:
        if b[k] == ")":
            prof += 1
        elif b[k] == "(":
            prof -= 1
            if prof == 0:
                break
        k -= 1
    m = re.search(r"([A-Za-z_]\w*)\s*$", b[max(0, k - 80):k]) if k > 0 else None
    if not m or m.group(1) in _CONTROL:
        return None
    antes = b[max(0, k - 80):k][:m.start()].rstrip()
    if antes.endswith("new") or antes.endswith("."):
        return None
    return m.group(1), [_parametro(p) for p in _args(b, k)]


class _Fuente(object):
    """Un fichero de una VM: su texto en blanco, sus cadenas, sus funciones y sus macros con parámetros."""
    def __init__(self, rel, texto):
        self.rel = rel
        self.b, self.cadenas = _en_blanco(texto)
        self.bloques, self.llaves, pila = [], [], []
        for m in re.finditer(r"[{}]", self.b):
            if m.group() == "{":
                pila.append(m.start())
            elif pila:
                ini = pila.pop()
                self.llaves.append((ini, m.start()))
                cab = _cabecera(self.b, ini)
                if cab:
                    self.bloques.append((cab[0], cab[1], ini, m.start()))
        for m in re.finditer(r"^[ \t]*#[ \t]*define[ \t]+(\w+)\(([^)]*)\)", self.b, re.M):
            fin = m.end()
            while True:
                e = self.b.find("\n", fin)
                if e < 0:
                    fin = len(self.b)
                    break
                if self.b[:e].rstrip(" \t\r").endswith("\\"):
                    fin = e + 1
                    continue
                fin = e
                break
            self.bloques.append((m.group(1), [x.strip() for x in m.group(2).split(",")], m.end(), fin))

    def linea(self, pos):
        return self.b.count("\n", 0, pos) + 1

    def encierra(self, pos):
        mejor = None
        for bl in self.bloques:
            if bl[2] < pos < bl[3] and (mejor is None or bl[2] > mejor[2]):
                mejor = bl
        return mejor

    def llamadas(self, nombres, java=False):
        """(nombre, dónde, sus argumentos, su función) de cada llamada a una de `nombres` dentro de una función."""
        pat = re.compile((r"(?<![\w])(" if java else r"(?<![\w.>])(")
                         + "|".join(sorted(map(re.escape, nombres), key=len, reverse=True)) + r")\s*\(")
        for m in pat.finditer(self.b):
            bl = self.encierra(m.start())
            if bl is not None:
                yield m.group(1), m.start(), _args(self.b, m.end() - 1), bl

    def asignaciones(self, bl, pos, x):
        """Lo que se asigna a la variable x (o con lo que se declara) en todo el bloque donde se declara —el más
        interior que rodea a pos y la declara antes de pos—, como el alcance de C: una `k` de otro `case` es otra
        variable, y una asignación de fuera de un bucle llega a lo de dentro. Sin su declaración, en la función."""
        pat = re.compile(r"(?<![\w.>])" + re.escape(x) + r"\s*=(?!=)([^;]*);")
        decl = re.compile(r"(?:^|[{;}(])\s*(?:(?:const|static|volatile|register|unsigned|signed)\s+)*"
                          r"(?!(?:return|else|case|goto|do|sizeof)\b)[A-Za-z_]\w*[\s*]+" + re.escape(x)
                          + r"\s*[=;,\[]", re.M)
        alcance = (bl[2], bl[3])
        for (i, j) in sorted((ll for ll in self.llaves if bl[2] <= ll[0] and ll[1] <= bl[3] and ll[0] < pos < ll[1]),
                             key=lambda ll: ll[1] - ll[0]):
            if decl.search(self.b, i, pos):
                alcance = (i, j)
                break
        return [(s.start(), s.group(1)) for s in pat.finditer(self.b, alcance[0], alcance[1])]

    def caso(self, bl, pos):
        """El último `case X:` de la función antes de pos (el del switch en el que está)."""
        cs = re.findall(r"\bcase\s+([A-Za-z_][\w.]*)\s*:", self.b[bl[2]:pos])
        return cs[-1] if cs else None


def _lee_fuentes(base, extensiones, fuera=()):
    out = {}
    for raiz, dirs, fs in os.walk(base):
        dirs[:] = sorted(d for d in dirs if not d.startswith("build") and not d.startswith(".") and d not in fuera)
        for f in sorted(fs):
            if f.endswith(extensiones):
                ruta = os.path.join(raiz, f)
                rel = os.path.relpath(ruta, RAIZ).replace(os.sep, "/")
                out[rel] = io.open(ruta, encoding="utf-8", errors="replace").read()
    return out


def _sin_cast(x):
    while True:
        y = x.strip()
        m = re.match(r"^\(\s*[A-Za-z_][\w\s\*]*\)\s*(\S.*)$", y, re.S)   # (bpvm_msg_t) id
        if m and not y.endswith(")"):
            y = m.group(1)
        elif y.startswith("(") and y.endswith(")") and _args("(" + y + ")", 0) == [y]:
            y = y[1:-1]
        if y == x.strip():
            return y
        x = y


def revisa_lo_que_se_lanza(todas, codigos, textos_c=None, textos_java=None):
    """La parte 5 de #931 (ver arriba): (los fallos, la línea del resumen). textos_*: {ruta: texto}; sin ellos, los
    del disco (una prueba le pasa los suyos)."""
    if textos_c is None:
        textos_c = _lee_fuentes(FUENTES_C, (".c", ".h"), FUENTES_C_FUERA)
    if textos_java is None:
        textos_java = _lee_fuentes(FUENTES_JAVA, (".java",))
    codigos = dict(codigos)                                 # lee_codigos da los pares (clave, código)
    fc = [_Fuente(r, t) for (r, t) in sorted(textos_c.items())]
    fj = [_Fuente(r, t) for (r, t) in sorted(textos_java.items())]
    de_c = dict((nombre_c(f[1])[len("BPVM_M_"):], f[1]) for f in todas)
    fallos, sitios = [], [0, 0, 0]

    def sin_codigo(f, pos, clave, como):
        fallos.append("%s:%d: '%s' se lanza sin código (%s): dale el suyo en mensajes/codigos"
                      % (f.rel, f.linea(pos), clave, como))

    def no_se(f, pos, que):
        fallos.append("%s:%d: no sé qué clave llega (%s): que llegue escrita, en una variable de la función o en lo que"
                      " devuelve una función" % (f.rel, f.linea(pos), que))

    def mira(f, pos, texto, como):
        ks = re.findall(r"\bBPVM_M_(\w+)", texto)          # con BPVM_M__N, «ninguna» (no es una clave)
        for k in ks:
            if k in de_c and de_c[k] not in codigos:
                sin_codigo(f, pos, de_c[k], como)
        return ks

    def devuelve(g, f, pos):
        defs = [(ff, bl) for ff in fc for bl in ff.bloques if bl[0] == g and isinstance(bl[1], list)]
        if not defs:
            return no_se(f, pos, "lo que devuelve %s, que no encuentro" % g)
        for (ff, bl) in defs:
            for r in re.finditer(r"\breturn\b([^;]*);", ff.b[bl[2]:bl[3]]):
                if not mira(ff, bl[2] + r.start(), r.group(1), "lo que devuelve %s" % g):
                    no_se(ff, bl[2] + r.start(), "%s devuelve «%s»" % (g, r.group(1).strip()))

    # 1. VM-C: las formas (las que pasan un parámetro suyo como la clave de otra), y la clave de cada llamada
    formas = {"bpvm_codigo": 0}
    while True:
        nuevas = {}
        for f in fc:
            for (nombre, pos, a, bl) in f.llamadas(formas):
                x = _sin_cast(a[formas[nombre]]) if formas[nombre] < len(a) else ""
                if x and x in bl[1] and bl[0] not in formas and bl[0] != nombre:
                    nuevas[bl[0]] = bl[1].index(x)
        if not nuevas:
            break
        formas.update(nuevas)
    for f in fc:
        for (nombre, pos, a, bl) in f.llamadas(formas):
            if bl[0] == nombre or formas[nombre] >= len(a):
                continue
            x = _sin_cast(a[formas[nombre]])
            if x in bl[1]:
                continue                                    # un parámetro: lo mira quien llama a esta forma
            sitios[0] += 1
            if mira(f, pos, x, "en %s" % nombre):
                continue
            g = re.match(r"^([A-Za-z_]\w*)\s*\(.*\)$", x, re.S)
            if g:
                devuelve(g.group(1), f, pos)
            elif re.match(r"^[A-Za-z_]\w*$", x):
                asig = f.asignaciones(bl, pos, x)
                if not asig:
                    no_se(f, pos, "«%s», en %s" % (x, nombre))
                for (p, rhs) in asig:
                    if mira(f, p, rhs, "en «%s», que va a %s, línea %d" % (x, nombre, f.linea(pos))):
                        continue
                    g = re.match(r"^\s*([A-Za-z_]\w*)\s*\(.*\)\s*$", rhs, re.S)
                    if g:
                        devuelve(g.group(1), f, p)
                    else:
                        no_se(f, p, "«%s = %s», que va a %s, línea %d" % (x, rhs.strip(), nombre, f.linea(pos)))
            else:
                no_se(f, pos, "«%s», en %s" % (x, nombre))

    # 1. VM-Java: una clave de Vm sin código, escrita fuera del texto de un mensaje
    de_vm = set(f[1] for f in todas if f[0] == "Vm")
    for f in fj:
        for (pos, s) in f.cadenas:
            if s in de_vm and not re.search(r"\.\s*[tm]\s*\(\s*$", f.b[max(0, pos - 40):pos]):
                sitios[1] += 1
                if s not in codigos:
                    sin_codigo(f, pos, s, "escrita para lanzarla")

    # 2. Un texto sin clave, sólo lo del programa
    for (fs, nombres, envoltorios, del_programa, java) in (
            (fc, dict([(n, None) for n in SIN_CODIGO_C] + list(CON_CODIGO_C.items())),
             SIN_CODIGO_C + tuple(CON_CODIGO_C), DEL_PROGRAMA_C, False),
            (fj, SIN_CLAVE_JAVA, ENVOLTORIOS_JAVA, DEL_PROGRAMA_JAVA, True)):
        for f in fs:
            for (nombre, pos, a, bl) in f.llamadas(nombres, java):
                k = nombres[nombre]
                if k is not None and (k >= len(a) or _sin_cast(a[k]) not in ("0", "0u", "0U")):
                    continue                                # lleva su código
                if bl[0] in envoltorios:
                    continue                                # una forma, dentro de otra
                if bl[0] in del_programa or f.caso(bl, pos) in del_programa:
                    sitios[2] += 1
                    continue
                fallos.append("%s:%d: un texto sin clave (%s), fuera de lo del programa: lánzalo con su clave"
                              % (f.rel, f.linea(pos), nombre))
    fallos = [x for (i, x) in enumerate(fallos) if x not in fallos[:i]]
    if fallos:
        return fallos, "lo que se lanza: %d fallo(s) (V9 #931, la parte 5)" % len(fallos)
    return fallos, ("lo que se lanza, con su código: en la VM-C, %d llamadas a %d formas; en la VM-Java, %d claves "
                    "escritas; y sin clave, sólo lo del programa (%d sitios)" % (sitios[0], len(formas), sitios[1],
                                                                                 sitios[2]))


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
    fallos, lanza = revisa_lo_que_se_lanza(todas, codigos)   # V9 #931, la parte 5: en los dos modos
    if escribir:
        print("gen_mensajes: %d claves (%s); %s" % (len(todas), resumen,
              "escritos: " + ", ".join(os.path.relpath(r, RAIZ) for r in distintos) if distintos else "ya estaban al día"))
    elif distintos:
        print("gen_mensajes: NO están al día (python scripts/gen_mensajes.py --escribir): "
              + ", ".join(os.path.relpath(r, RAIZ) for r in distintos))
    else:
        print("gen_mensajes: al día, %d claves (%s)" % (len(todas), resumen))
    for f in fallos:
        print("gen_mensajes: " + f)
    print("gen_mensajes: " + lanza)
    return 1 if fallos or (distintos and not escribir) else 0


if __name__ == "__main__":
    sys.exit(main())
