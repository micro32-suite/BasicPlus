# -*- coding: utf-8 -*-
"""packs_abi.py — V7/H6 G5.b0 (#575): los nativos de los packs, en la ABI que habla la VM.

POR QUE EXISTE. La VM rechaza un `.mdn` cuya ABI no sea EXACTAMENTE la suya
(`mdn_loader.c`: `h->abi_version != MDN_ABI_VERSION`), y las `native` externas de
un pack nativo (SQLite.bp: `import v1 from pack "XXXX"`) no tienen otro
cuerpo que uno que LANZA «falta el codigo nativo del pack». O sea que subir la ABI
sin regenerar los `.mdn` de los packs deja SQLite sin funcionar en TODAS las
placas con imagen nueva. (Hasta el 8-oct también Gui2, la sonda del pack de la GUI;
desde #623 es un programa de prueba, samples/guipack/, y su `.mdn` lo compila el IDE
al ejecutar, en la ABI del día.) Pasó el 20-ago (#504: ABI 4 contra 6) y otra vez el 26-sep
(la 9 de P2b.1.d), aunque el LEEME de SQLite lo decía: nada lo miraba. Esto lo mira.

QUE COMPRUEBA
  1. Las dos puntas dicen la misma ABI: `MDN_ABI_VERSION` en bpgenvm-c/src/mdn_format.h
     (la VM) y en toolchain/lexer-java/.../MdnPack.java (quien escribe el `.mdn`).
  2. Cada `.mdn` VERSIONADO (los ingredientes de `bpstdlib/**/nativo/`: de ahí se
     rehace cada pack) está en esa ABI.
  3. Cada `.pack` que se puede grabar —`packs/`, los `out/` de los proyectos de pack
     y los versionados— lleva sus nativos en esa ABI. Se leen por el ÍNDICE
     del pack (cabecera de 128 B, entradas de 48 B, big-endian: bpvm_pack.h), no
     buscando la marca a ciegas.
  4. V9 #1025 (Eduardo, 19-dic: «quitar los .mdn del pack»): el nativo va DENTRO de su
     `.mod` (su sección native, recorrida como la recorre el cargador de la VM), y un pack
     no lleva `.mdn` sueltos (la placa aún los lee: los packs de antes). Y un `.mod` con
     funciones native de pack (`import vN from pack`: sin su nativo, lanzan «falta el
     codigo nativo del pack») lleva el de cada familia de los motores (`npk`) del pack:
     si no, en esas placas no funciona, que es el fallo de #504 y #575 por otro camino.

    python compat/packs_abi.py              la comprobación (0 = al día, 1 = no, 2 = no se pudo leer)
    python compat/packs_abi.py --listar P   las entradas del pack P (tipo, nombre, bytes; la ABI de un mdn y los
                                            nativos de cada mod)

REMEDIO cuando falla: reconstruir el pack con el AOT (`bp build` de su .bpbuild, o
Construir en el IDE: compila los nativos y los funde en su .mod) — la receta de SQLite,
en bpstdlib/sqlite/LEEME.md.
"""
import glob
import os
import re
import struct
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
MDN_FORMAT = os.path.join(RAIZ, 'bpgenvm-c', 'src', 'mdn_format.h')
MDN_PACK = os.path.join(RAIZ, 'toolchain', 'lexer-java', 'src', 'main', 'java', 'basicplus', 'frontend', 'MdnPack.java')

PACK_MAGIC = 0x4250414B        # 'BPAK'
PACK_VERFMT = 1
PACK_HEADER = 128
ENTRY_HSIZE = 48

# V9 #1025 — la cabecera de un .mod con sección native (ModFormat.headerSizeDe): MOD7, MOD8 y MOD9
MOD_CABECERA = {0x4D4F4437: 36, 0x4D4F4438: 44, 0x4D4F4439: 44}
# el sufijo de un motor (`sqlite.npk.ARMV8`) y la arquitectura de sus nativos (mdn_format.h: MDN_ARCH_*)
ARCH_DE_FAMILIA = {'ARMV8': 40, 'RISCV': 243, 'RV32IMC': 243}
# el cuerpo de una native de pack sin su nativo (Parser.java y JcParser.java): así se sabe que el .mod las tiene
AVISO_NATIVE_DE_PACK = b'falta el codigo nativo del pack'


def rel(p):
    return os.path.relpath(p, RAIZ).replace(os.sep, '/')


def abi_de(fichero, patron):
    txt = open(fichero, encoding='utf-8', errors='replace').read()
    m = re.search(patron, txt, re.M)
    return int(m.group(1)) if m else None


_MDN_VERSION = []


def mdn_version_max():
    """Hasta qué versión de cabecera carga la VM (mdn_loader.c: de 1 a MDN_VERSION), leída de mdn_format.h como la
    ABI. V7/H5 P2b.3: con un 1-2 fijo, la v3 (la marca DIRECTA) salía «ABI None» y la red daba rojo por la razón
    equivocada."""
    if not _MDN_VERSION:
        _MDN_VERSION.append(abi_de(MDN_FORMAT, r'^#define\s+MDN_VERSION\s+(\d+)') or 2)
    return _MDN_VERSION[0]


def abi_mdn(b):
    """La ABI de un .mdn (cabecera little-endian: magic, versión, abi), o None si no lo es."""
    if len(b) < 8 or b[:4] != b'MDN\x00':
        return None
    ver, abi = struct.unpack('<HH', b[4:8])
    return abi if 1 <= ver <= mdn_version_max() else None


def bloques_mod(b):
    """V9 #1025 — los nativos fundidos en un .mod: [(arch, abi)], uno por bloque de su sección native, recorrida como
    la recorre el cargador de la VM-C (loader.c): el primero, en el múltiplo de 4 del fichero; cada uno mide lo que dice
    su cabecera (mdn_format.h), redondeado a 4. [] si no lleva sección; ValueError si no se deja recorrer."""
    cabecera = MOD_CABECERA.get(struct.unpack('>I', b[0:4])[0]) if len(b) >= 4 else None
    if cabecera is None or len(b) < cabecera:
        return []                                   # MOD6 o anterior: no hay sección native
    _data, _main, imp, exp, _code, lib, iface, nat = struct.unpack('>8I', b[4:36])
    ini = cabecera + lib + imp + exp + iface
    if ini + nat > len(b):
        raise ValueError('su sección native se sale del .mod')
    out, pos, fin = [], (ini + 3) & ~3, ini + nat
    while pos + 20 <= fin:
        if b[pos:pos + 4] != b'MDN\x00':
            raise ValueError('un bloque de su sección native no empieza por MDN (en el byte %d)' % pos)
        ver, abi, codigo, simbolos, arch = struct.unpack('<HHIII', b[pos + 4:pos + 20])
        tam = (24 if ver >= 2 else 20) + simbolos * 36 + codigo
        if pos + tam > fin:
            raise ValueError('un bloque de su sección native se sale de ella')
        out.append((arch, abi if 1 <= ver <= mdn_version_max() else None))
        pos += (tam + 3) & ~3
    return out


def entradas(b):
    """Las entradas de un .pack, recorriendo su índice: [(tipo, nombre, bytes)]. ValueError si no es un pack."""
    if len(b) < PACK_HEADER or struct.unpack('>I', b[0:4])[0] != PACK_MAGIC:
        raise ValueError('no es un pack (magic)')
    if struct.unpack('>H', b[4:6])[0] != PACK_VERFMT:
        raise ValueError('formato de pack desconocido')
    total = min(struct.unpack('>I', b[8:12])[0], len(b))
    out, off = [], PACK_HEADER
    while off + 4 <= total:
        tipo = b[off:off + 4]
        if tipo == b'\xff\xff\xff\xff':
            break                                   # el hueco borrado: fin de entradas
        if off + ENTRY_HSIZE > total:
            raise ValueError('entrada truncada en %d' % off)
        nombre = b[off + 4:off + 36].split(b'\x00', 1)[0].decode('utf-8', 'replace')
        largo = struct.unpack('>I', b[off + 36:off + 40])[0]
        datos = off + ENTRY_HSIZE
        if largo > total - datos:
            raise ValueError('la entrada %s se sale del pack' % nombre)
        out.append((tipo.split(b'\x00', 1)[0].decode('ascii', 'replace'), nombre, b[datos:datos + largo]))
        off = datos + ((largo + 3) & ~3)
    return out


def versionados(patron, sub=''):
    # sub: un submódulo ('bpgenvm-c'), que el ls-files de la raíz no recorre.
    raiz = os.path.join(RAIZ, sub) if sub else RAIZ
    try:
        r = subprocess.run(['git', '-C', raiz, 'ls-files', patron], capture_output=True, text=True)
        if r.returncode == 0:
            return [os.path.join(raiz, l) for l in r.stdout.splitlines() if l.strip()]
    except OSError:
        pass
    return []


def listar(p):
    for tipo, nombre, datos in entradas(open(p, 'rb').read()):
        a = abi_mdn(datos) if tipo == 'mdn' else None
        nat = bloques_mod(datos) if tipo == 'mod' else []
        print('  %-4s %-32s %8d B%s%s' % (tipo, nombre, len(datos), ('   ABI %d' % a) if a is not None else '',
              ('   nativos: ' + ', '.join('arch %d ABI %s' % x for x in nat)) if nat else ''))


def main(argv):
    # En UTF-8, como el resto de compat.sh: con la consola en cp1252 el «✗» reventaba el print y
    # la red daba rojo POR LA RAZÓN EQUIVOCADA (visto al sabotearla).
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except (AttributeError, ValueError):
        pass
    if len(argv) > 2 and argv[1] == '--listar':
        listar(argv[2])
        return 0
    vm = abi_de(MDN_FORMAT, r'^#define\s+MDN_ABI_VERSION\s+(\d+)')
    pc = abi_de(MDN_PACK, r'MDN_ABI_VERSION\s*=\s*(\d+)\s*;')
    if vm is None or pc is None:
        print('  ✗ no se pudo leer MDN_ABI_VERSION (VM %s, MdnPack %s)' % (vm, pc))
        return 2
    malos, vistos = [], 0
    if vm != pc:
        malos.append('las dos puntas no dicen lo mismo: la VM habla la ABI %d y MdnPack escribe la %d' % (vm, pc))

    # 2 — los .mdn versionados. Desde #1025 ya no hay ingredientes de pack: quedan los de las pruebas de la VM-C
    #     (bpgenvm-c/test/fixtures/mdn/, porque la placa sigue leyendo los .mdn sueltos de los packs de antes).
    sueltos = []
    for sub in ('', 'bpgenvm-c'):
        sueltos += versionados('*.mdn.*', sub) + versionados('*.mdn', sub)
    for f in sorted(set(sueltos)):
        vistos += 1
        a = abi_mdn(open(f, 'rb').read())
        if a != vm:
            malos.append('%s: ABI %s, la VM habla la %d — rehazlo con el bloque de su arch de la sección native '
                         'del SQLite.mod que hace bp build (#1025)' % (rel(f), a, vm))

    # 3 — los packs que se pueden grabar.
    packs = glob.glob(os.path.join(RAIZ, 'packs', '*.pack'))
    packs += glob.glob(os.path.join(RAIZ, 'bpstdlib', '**', 'out', '*.pack'), recursive=True)
    packs += glob.glob(os.path.join(RAIZ, 'bpgenvm-c', 'tools', '**', 'out', '*.pack'), recursive=True)
    packs += versionados('*.pack')
    for p in sorted(set(os.path.abspath(x) for x in packs)):
        try:
            es = entradas(open(p, 'rb').read())
        except ValueError as e:
            malos.append('%s: no se puede leer (%s)' % (rel(p), e))
            continue
        # 4 — las familias de sus motores, por el sufijo de cada `npk`: un .mod con natives de pack necesita las suyas
        familias = sorted({nombre.rsplit('.', 1)[1] for tipo, nombre, _ in es if tipo == 'npk' and '.' in nombre})
        for tipo, nombre, datos in es:
            if tipo == 'mdn':
                malos.append('%s: lleva un .mdn suelto (%s); desde V9 (#1025) el nativo va dentro de su .mod — '
                             'reconstruye el pack con el AOT (bp build)' % (rel(p), nombre))
                continue
            if tipo != 'mod':
                continue
            try:
                nat = bloques_mod(datos)
            except ValueError as e:
                malos.append('%s: %s.mod — %s' % (rel(p), nombre, e))
                continue
            for arch, abi in nat:
                vistos += 1
                if abi != vm:
                    malos.append('%s: el nativo de %s.mod (arch %d) va en la ABI %s y la VM habla la %d — '
                                 'reconstruye el pack' % (rel(p), nombre, arch, abi, vm))
            if AVISO_NATIVE_DE_PACK not in datos:
                continue
            hay = [arch for arch, _ in nat]
            pide = [ARCH_DE_FAMILIA.get(f) for f in familias]
            for f, arch in zip(familias, pide):
                if arch is None:
                    malos.append('%s: no sé la arquitectura de la familia %s (ARCH_DE_FAMILIA)' % (rel(p), f))
                elif hay.count(arch) < pide.count(arch):
                    malos.append('%s: %s.mod tiene funciones native del pack y no lleva el nativo de %s (lleva: %s) '
                                 '— sin él, en esas placas no funciona: reconstruye el pack con el AOT (bp build)'
                                 % (rel(p), nombre, f, hay or 'ninguno'))

    for m in malos:
        print('  ✗ ' + m)
    print('  packs-abi: %d nativo(s) mirado(s), %d problema(s); la VM habla la ABI %d' % (vistos, len(malos), vm))
    return 1 if malos else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
