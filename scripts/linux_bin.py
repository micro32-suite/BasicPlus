#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""linux_bin.py — la VM-C y el micro simulado de Linux, para el ZIP (V9 #921, el 6; y con la ventana, el 5).

El ZIP es uno para Windows y para Linux (Eduardo, 11-dic): en `bin/`, los de Windows (`bpvm-sim.exe`,
`bpgenvm-c.exe` y `SDL2.dll`) y los de Linux (`bpvm-sim`, `bpgenvm-c` y `libSDL2-2.0.so.0`, de x86-64). Éstos se
compilan en una Ubuntu 22.04 de WSL: un binario de Linux pide la glibc con la que se compiló (o una posterior), y la
de la 22.04, la 2.35, es la de Ubuntu 22.04, Debian 12 y las Linux de estos años. Compilados en la Ubuntu 26.04 de
WSL pedían la 2.43, y en casi ninguna otra arrancaban.

    python -I -X utf8 scripts/linux_bin.py                    los compila y los deja en bpgenvm-c/build/linux/
    python -I -X utf8 scripts/linux_bin.py --comprobar        ¿están, de x86-64, de la glibc 2.35, con ventana y de hoy?
    python -I -X utf8 scripts/linux_bin.py --copiar <carpeta> lo mismo y, si están bien, los copia allí (la bin/)
    python -I -X utf8 scripts/linux_bin.py --probar-zip <zip> el ZIP en esa Linux: unzip, permisos, bp run, bp test

Lo que se compila: las fuentes de bpgenvm-c como están (lo de git, con lo que aún no se ha commiteado: `git stash
create`), LVGL y la SDL2 (las dos, en `bpgenvm-c/third_party`, fuera de git: su README.md dice de dónde), lo nativo
de SQLite de BasicPlus y, de `bpgenvm-c/build/sql`, lo de SQLite que no está en git (`sqlite3.c`, `sqlite3.h` y
`aot_SQLite.c`, los mismos del micro simulado de Windows; el puente, `aot_SQLite.c`, lo rehace `make aot-sqlite`, una
vez por versión, antes: docs/PUBLICAR.md). Como en Windows, con la ventana (el 5 de #921): `make LVGL=1` (la VM-C) y
`make LVGL=1 SQLITE=1 sim`. La SDL2, la 2.30.9 de Windows, compilada aquí de sus fuentes (`SDL2-2.30.9.tar.gz`, con
su suma); su biblioteca, `libSDL2-2.0.so.0`, va junto a los binarios, que la buscan a su lado (`$ORIGIN`), como el
`SDL2.dll`. Su vídeo, el de X11: sin sus cabeceras, la SDL se compila sin él y la ventana no se abriría nunca (se
mira). En `fuente.txt`, de qué salieron: con --comprobar, `montar-zip.sh` no los mete si las fuentes ya no son ésas.

La Linux, la de `LINUX_WSL` (si no, Ubuntu-22.04), con build-essential, las cabeceras de X11 (para la SDL), unzip y
Java (los dos últimos, para --probar-zip):
    wsl --install -d Ubuntu-22.04
    sudo apt update && sudo apt install -y build-essential libx11-dev libxext-dev libxcursor-dev libxi-dev \
        libxrandr-dev libxfixes-dev libxrender-dev libxss-dev unzip openjdk-8-jre-headless
"""
import hashlib
import io
import os
import re
import shutil
import subprocess
import sys
import tarfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VMC = os.path.join(RAIZ, "bpgenvm-c")
SAL = os.path.join(VMC, "build", "linux")
SQL = os.path.join(VMC, "build", "sql")
LVGL = os.path.join(VMC, "third_party", "lvgl")
DISTRO = os.environ.get("LINUX_WSL", "Ubuntu-22.04")
GLIBC_MAX = (2, 35)
BINARIOS = ("bpgenvm-c", "bpvm-sim")
SQLITE_SRC = "bpstdlib/sqlite/nativo/src"           # de BasicPlus: el Makefile lo busca en ../bpstdlib
SQL_SIN_GIT = ("sqlite3.c", "sqlite3.h", "aot_SQLite.c")
# La SDL2 de la ventana: la misma versión que la de Windows, de sus fuentes (su README.md: de dónde y esta suma).
SDL_DIR = "SDL2-2.30.9"
SDL_TGZ = SDL_DIR + ".tar.gz"
SDL_SHA256 = "24b574f71c87a763f50704bbb630cbe38298d544a1f890f099a4696b1d6beba4"
SDL_LIB = "libSDL2-2.0.so.0"
X11_DEV = "libx11-dev libxext-dev libxcursor-dev libxi-dev libxrandr-dev libxfixes-dev libxrender-dev libxss-dev"
INSTALAR = "sudo apt update && sudo apt install -y build-essential %s unzip openjdk-8-jre-headless" % X11_DEV

# Lo que corre en la Linux de WSL. $1: la carpeta de salida (bpgenvm-c/build/linux, vista desde allí). Se compila en una
# carpeta de la Linux (la de Windows, por /mnt, es lenta), y de cero cada vez: nada de un sabor anterior. La SDL, con
# su configure (no hacen falta cmake ni pkg-config), y si sale sin el vídeo de X11, para: la ventana no se abriría
# nunca. Su biblioteca, sin los símbolos de depurar (con ellos, 8,8 MB; el SDL2.dll, 2,3).
COMPILAR = r'''set -eu
W="$1"
for p in make gcc strip; do
    command -v "$p" >/dev/null || { echo "  falta $p: @INSTALAR@"; exit 1; }
done
[ -f /usr/include/X11/Xlib.h ] || { echo "  faltan las cabeceras de X11 (para la ventana): @INSTALAR@"; exit 1; }
[ -n "${HOME:-}" ] && [ "$HOME" != "/" ] || { echo "  sin HOME"; exit 1; }
B="$HOME/m32-linux"
rm -rf "$B"
mkdir -p "$B/sdl"
tar -xf "$W/fuentes.tar" -C "$B"
echo "  la SDL2, de sus fuentes..."
tar -xzf "$B/bpgenvm-c/third_party/@SDL_TGZ@" -C "$B/sdl"
cd "$B/sdl/@SDL_DIR@"
./configure --prefix="$B/sdl/inst" > "$W/sdl_configure.log" 2>&1 || { tail -20 "$W/sdl_configure.log"; exit 1; }
grep -q "^Video drivers *:.* x11" "$W/sdl_configure.log" || {
    echo "  la SDL sale sin el vídeo de X11: @INSTALAR@"; exit 1; }
make -j"$(nproc)" > "$W/sdl_make.log" 2>&1 || { tail -20 "$W/sdl_make.log"; exit 1; }
make install > "$W/sdl_install.log" 2>&1 || { tail -20 "$W/sdl_install.log"; exit 1; }
cd "$B/bpgenvm-c"
echo "  make LVGL=1 (la VM-C)..."
make -j"$(nproc)" LVGL=1 SDL2_DIR="$B/sdl/inst" > "$W/make.log" 2>&1 || { tail -20 "$W/make.log"; exit 1; }
echo "  make LVGL=1 SQLITE=1 sim (el micro simulado)..."
make -j"$(nproc)" LVGL=1 SQLITE=1 SDL2_DIR="$B/sdl/inst" sim > "$W/make_sim.log" 2>&1 || {
    tail -20 "$W/make_sim.log"; exit 1; }
strip --strip-unneeded "build/@SDL_LIB@"
cp build/bpgenvm-c build/bpvm-sim "build/@SDL_LIB@" "$W/"
'''

# Lo que haría quien lo usa en Linux. $1: el ZIP (visto desde allí). Lo que escriben bp y las VMs (~/.basicplus), en la
# carpeta temporal: java toma su user.home del sistema, no de HOME. Y una GUI sin pantalla (sin DISPLAY, como por SSH):
# las dos VMs siguen sin ventana, con su aviso (el 5 de #921); la VM-C, cargando la SDL de bin/.
PROBAR = r'''set -u
Z="$1"
for p in unzip java; do
    command -v "$p" >/dev/null || { echo "  falta $p: @INSTALAR@"; exit 1; }
done
T="$(mktemp -d)"
trap 'rm -rf "$T"' EXIT
unzip -q "$Z" -d "$T/zip" || { echo "  unzip no pudo con el ZIP"; exit 1; }
I="$(find "$T/zip" -mindepth 1 -maxdepth 1 -type d)"
mal=0
for f in bp bpide bin/bpvm-sim bin/bpgenvm-c; do
    [ -x "$I/$f" ] || { echo "  $f, sin permiso de ejecucion"; mal=1; }
done
[ "$mal" -eq 0 ] || exit 1
mkdir -p "$T/home" "$T/fuera"
export HOME="$T/home"
export JAVA_TOOL_OPTIONS="-Duser.home=$T/home"
cp "$I/samples/blink.bp" "$I/samples/GuiDemo.bp" "$T/fuera/"
for vm in "" "--c"; do
    ( cd "$T/fuera" && "$I/bp" run $vm blink.bp ) > "$T/log" 2>&1
    if [ $? -ne 0 ] || ! grep -q "Blink terminado" "$T/log"; then
        echo "  bp run $vm no ejecuta samples/blink.bp desde fuera de la instalacion:"; tail -5 "$T/log"; exit 1
    fi
    ( cd "$T/fuera" && env -u DISPLAY -u WAYLAND_DISPLAY "$I/bp" run $vm GuiDemo.bp ) > "$T/log" 2>&1
    if [ $? -ne 0 ] || ! grep -q "BasicPlus GUI" "$T/log" || ! grep -q "DISPLAY" "$T/log"; then
        echo "  bp run $vm samples/GuiDemo.bp, sin pantalla, no sigue sin ventana con su aviso:"
        tail -5 "$T/log"; exit 1
    fi
done
( cd "$I/samples/pruebas" && "$I/bp" test ) > "$T/log" 2>&1 || { echo "  bp test no pasa:"; tail -15 "$T/log"; exit 1; }
. /etc/os-release
GLIBC="$(ldd --version | head -1 | awk '{print $NF}')"
echo "  en $PRETTY_NAME (glibc $GLIBC): unzip con los permisos, bp run con las dos VMs (y una GUI sin pantalla) y"
echo "  bp test, OK"
'''


def git(repo, *args):
    """La salida de una orden de git; sin convertir los finales de línea (con core.autocrlf, `archive` daba CRLF)."""
    return subprocess.run(["git", "-c", "core.autocrlf=false", "-C", repo] + list(args),
                          capture_output=True, check=True).stdout


def foto(repo):
    """Las fuentes de un repositorio como están: lo de git, con lo que aún no se ha commiteado (su commit o HEAD)."""
    return git(repo, "stash", "create").decode().strip() or "HEAD"


def suma(ruta):
    with open(ruta, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def ficheros_lvgl():
    """[(ruta dentro de lvgl/, ruta en el disco)] de lo que compila el Makefile: las cabeceras de la raíz y src/."""
    lista = [(n, os.path.join(LVGL, n)) for n in sorted(os.listdir(LVGL))
             if n.endswith(".h") and os.path.isfile(os.path.join(LVGL, n))]
    for raiz, carpetas, ficheros in os.walk(os.path.join(LVGL, "src")):
        carpetas.sort()
        for f in sorted(ficheros):
            ruta = os.path.join(raiz, f)
            lista.append((os.path.relpath(ruta, LVGL).replace("\\", "/"), ruta))
    return lista


def huella_lvgl():
    """La suma de LVGL (no está en git): de cada fichero, su ruta y su contenido."""
    h = hashlib.sha256()
    for rel, ruta in ficheros_lvgl():
        h.update(rel.encode() + b"\0")
        with open(ruta, "rb") as f:
            h.update(f.read())
    return h.hexdigest()


def fuente(foto_vmc, foto_raiz):
    """De qué salen: el árbol de bpgenvm-c, el de lo nativo de SQLite, y la suma de lo que no está en git (lo de SQLite,
    LVGL y la SDL2)."""
    lineas = ["bpgenvm-c " + git(VMC, "rev-parse", foto_vmc + "^{tree}").decode().strip(),
              SQLITE_SRC + " " + git(RAIZ, "rev-parse", foto_raiz + ":" + SQLITE_SRC).decode().strip()]
    for n in SQL_SIN_GIT:
        ruta = os.path.join(SQL, n)
        lineas.append("build/sql/%s %s" % (n, suma(ruta) if os.path.isfile(ruta) else "(falta)"))
    tgz = os.path.join(VMC, "third_party", SDL_TGZ)
    lineas.append("third_party/%s %s" % (SDL_TGZ, suma(tgz) if os.path.isfile(tgz) else "(falta)"))
    lineas.append("third_party/lvgl %s" % (huella_lvgl() if os.path.isdir(LVGL) else "(falta)"))
    return "\n".join(lineas) + "\n"


def ruta_wsl(p):
    unidad, resto = os.path.splitdrive(os.path.abspath(p))
    return "/mnt/" + unidad[0].lower() + resto.replace("\\", "/")


def en_wsl(nombre, guion, *args):
    """Escribe el guion en bpgenvm-c/build/linux y lo corre en la Linux de WSL, con su salida tal cual; su código."""
    try:
        lista = subprocess.run(["wsl.exe", "-l", "-q"], capture_output=True).stdout.decode("utf-16-le", "replace")
    except FileNotFoundError:
        print("  no hay WSL en este Windows: lo de Linux se compila y se prueba en una Ubuntu 22.04 de WSL")
        return 1
    if DISTRO not in [d.strip().lstrip("﻿") for d in lista.splitlines()]:
        print("  no está la Linux %s en WSL: wsl --install -d %s (o LINUX_WSL=<la que sea>)" % (DISTRO, DISTRO))
        return 1
    os.makedirs(SAL, exist_ok=True)
    fichero = os.path.join(SAL, nombre)
    for marca, valor in (("@INSTALAR@", INSTALAR), ("@SDL_TGZ@", SDL_TGZ), ("@SDL_DIR@", SDL_DIR),
                         ("@SDL_LIB@", SDL_LIB)):
        guion = guion.replace(marca, valor)
    with open(fichero, "w", encoding="utf-8", newline="\n") as f:
        f.write(guion)
    return subprocess.run(["wsl.exe", "-d", DISTRO, "--", "sh", ruta_wsl(fichero)] + list(args)).returncode


def copiar(salida, datos):
    with tarfile.open(fileobj=io.BytesIO(datos)) as t:
        for m in t.getmembers():
            salida.addfile(m, t.extractfile(m) if m.isfile() else None)


def compilar():
    faltan = [n for n in SQL_SIN_GIT if not os.path.isfile(os.path.join(SQL, n))]
    if faltan:
        print("  faltan en bpgenvm-c/build/sql: %s (en bpgenvm-c: make aot-sqlite, y make SQLITE=1 sim)"
              % " ".join(faltan))
        return 1
    tgz = os.path.join(VMC, "third_party", SDL_TGZ)
    if not os.path.isfile(tgz):
        print("  falta bpgenvm-c/third_party/%s, las fuentes de la SDL2 (de dónde, en su README.md)" % SDL_TGZ)
        return 1
    if suma(tgz) != SDL_SHA256:
        print("  bpgenvm-c/third_party/%s no es el que se bajó (su SHA-256, en su README.md)" % SDL_TGZ)
        return 1
    if not os.path.isfile(os.path.join(LVGL, "lvgl.h")):
        print("  falta LVGL en bpgenvm-c/third_party/lvgl (de dónde, en su README.md)")
        return 1
    os.makedirs(SAL, exist_ok=True)
    for n in os.listdir(SAL):
        if os.path.isfile(os.path.join(SAL, n)):
            os.remove(os.path.join(SAL, n))
    foto_vmc, foto_raiz = foto(VMC), foto(RAIZ)
    with tarfile.open(os.path.join(SAL, "fuentes.tar"), "w", format=tarfile.PAX_FORMAT) as t:
        copiar(t, git(VMC, "archive", "--format=tar", "--prefix=bpgenvm-c/", foto_vmc))
        copiar(t, git(RAIZ, "archive", "--format=tar", foto_raiz, SQLITE_SRC))
        for n in SQL_SIN_GIT:
            t.add(os.path.join(SQL, n), arcname="bpgenvm-c/build/sql/" + n)
        t.add(tgz, arcname="bpgenvm-c/third_party/" + SDL_TGZ)
        for rel, ruta in ficheros_lvgl():
            t.add(ruta, arcname="bpgenvm-c/third_party/lvgl/" + rel)
    print("== la VM-C y el micro simulado de Linux, con la ventana, en %s ==" % DISTRO)
    if en_wsl("compilar.sh", COMPILAR, ruta_wsl(SAL)) != 0:
        print("  no se compilaron (los registros, en bpgenvm-c/build/linux)")
        return 1
    with open(os.path.join(SAL, "fuente.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(fuente(foto_vmc, foto_raiz))
    return comprobar()


def glibc_que_pide(datos):
    """La versión más alta de la glibc que nombra el binario (sus símbolos versionados: GLIBC_2.34…)."""
    versiones = [tuple(int(x) for x in v.split(b".")) for v in re.findall(rb"GLIBC_(\d+\.\d+(?:\.\d+)?)", datos)]
    return max(versiones) if versiones else None


def comprobar():
    """0 si están, son de x86-64, no piden una glibc posterior a la 2.35, los binarios llevan la ventana (piden la SDL2
    y la buscan a su lado) y salen de las fuentes de hoy."""
    mal, piden = [], []
    for n in BINARIOS + (SDL_LIB,):
        ruta = os.path.join(SAL, n)
        if not os.path.isfile(ruta):
            mal.append("falta bpgenvm-c/build/linux/%s" % n)
            continue
        with open(ruta, "rb") as f:
            datos = f.read()
        if datos[:4] != b"\x7fELF" or datos[4] != 2 or datos[18:20] != b"\x3e\x00":
            mal.append("%s no es de Linux de x86-64" % n)
            continue
        pide = glibc_que_pide(datos)
        if pide is None or pide > GLIBC_MAX:
            mal.append("%s pide la glibc %s (el tope, la %s: se compila en la Ubuntu 22.04)"
                       % (n, ".".join(map(str, pide)) if pide else "?", ".".join(map(str, GLIBC_MAX))))
        else:
            piden.append(pide)
        # La ventana: como montar-zip.sh con el .exe y su SDL2.dll, por sus nombres. El de la biblioteca que pide y el
        # $ORIGIN de donde la busca, en su tabla de nombres (cada uno, entre dos ceros).
        if n in BINARIOS and (b"\0" + SDL_LIB.encode() + b"\0" not in datos or b"\0$ORIGIN\0" not in datos):
            mal.append("%s no lleva la ventana: no pide %s a su lado (sin LVGL=1)" % (n, SDL_LIB))
    hecho = os.path.join(SAL, "fuente.txt")
    if not os.path.isfile(hecho):
        mal.append("falta bpgenvm-c/build/linux/fuente.txt")
    else:
        with open(hecho, encoding="utf-8") as f:
            antes = f.read()
        hoy = fuente(foto(VMC), foto(RAIZ))
        if antes != hoy:
            mal.append("no salen de las fuentes de hoy:")
            mal += ["  antes: " + a for a in antes.splitlines() if a not in hoy.splitlines()]
            mal += ["  hoy:   " + h for h in hoy.splitlines() if h not in antes.splitlines()]
    if mal:
        for m in mal:
            print("  " + m)
        print("  se rehacen con: python -I -X utf8 scripts/linux_bin.py")
        return 1
    print("  bin/ de Linux: %s, con la ventana (y %s a su lado), x86-64, de las fuentes de hoy; piden la glibc %s o"
          " posterior" % (" y ".join(BINARIOS), SDL_LIB, ".".join(map(str, max(piden)))))
    return 0


def main(argv):
    if not argv:
        return compilar()
    if argv == ["--comprobar"]:
        return comprobar()
    if len(argv) == 2 and argv[0] == "--copiar":
        # Con Python y no con `cp`: en el bash de Git (MSYS), con bin/bpvm-sim.exe al lado, `cp … bin/` escribe
        # bpvm-sim en bpvm-sim.exe (la magia del .exe de Cygwin), y pisaba los de Windows con los de Linux (11-dic;
        # lo cazó el guardián de zip_con_permisos.py: los .exe empezaban como un ELF).
        rc = comprobar()
        if rc == 0:
            for n in BINARIOS + (SDL_LIB,):
                shutil.copyfile(os.path.join(SAL, n), os.path.join(argv[1], n))
        return rc
    if len(argv) == 2 and argv[0] == "--probar-zip":
        if not os.path.isfile(argv[1]):
            print("  no existe %s" % argv[1])
            return 1
        return en_wsl("probar.sh", PROBAR, ruta_wsl(argv[1]))
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
