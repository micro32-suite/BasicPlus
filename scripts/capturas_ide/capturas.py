"""Las capturas del IDE de los docs, rehechas con el IDE de hoy (V9 #1005): las siete de la guía del IDE, en español
(docs/img/) y en inglés (docs/img/en/), cada una con el IDE en su idioma.

    python -I -X utf8 scripts/capturas_ide/capturas.py [--placa COM4] [--idiomas es,en] [--trabajo C:\\tmp\\bpcap]
                                                       [--salida CARPETA] [-v]

Arranca el IDE de verdad (el jar de toolchain/BpIde/target/), en cada idioma con una carpeta de usuario nueva —como
quien lo estrena—, maximizado, y le da sus propias órdenes, las de sus botones y menús (Escenas.java, que se compila
aquí contra ese jar). Las capturas, desde fuera, con ventanas.ps1 (PrintWindow: sin traer las ventanas delante). Sólo
Windows. Unos tres minutos por idioma; mientras, el IDE está a la vista y no hay que tocarlo.

Necesita el jar del IDE (mvn -f toolchain/BpIde/pom.xml package), javac (el JDK) y el micro simulado de
bpgenvm-c/build/ con LVGL, para GuiColorDemo (make -C bpgenvm-c LVGL=1 SQLITE=1 sim; antes de la red, otra vez sin
LVGL). La del INFO, de una placa (--placa COM4; la de los docs, de una Metro RP2350): sin --placa, ésa se queda como
está. A la placa no se le graba nada: se conecta, se le pide el INFO y se desconecta.

Escribe en docs/img/ y docs/img/en/ (o en --salida, con es/ y en/ dentro); se miran antes de commitearlas, con
git status docs/img. En la carpeta de trabajo, las copias de los ejemplos y las carpetas de usuario del IDE (con su
micro simulado): se puede borrar.
"""
import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
MARCA = '.capturas_ide'   # la carpeta de trabajo es de este script si lleva este fichero

# Lo que se pulsa y se espera, en el idioma del IDE (Sí, Aceptar…: los de Java; lo demás, los del IDE).
TEXTOS = {
    'es': dict(pais='ES', si='Sí', aceptar='Aceptar', proponer='Proponer por defecto', aplicar='Aplicar tamaños',
               propuestos='Tamaños por defecto propuestos', ha_vuelto='La placa ha vuelto',
               gestion='Gestión de placa', errores='Errores', consola='Consola', variables='Variables',
               info='INFO del dispositivo'),
    'en': dict(pais='US', si='Yes', aceptar='OK', proponer='Propose Defaults', aplicar='Apply Sizes',
               propuestos='Default sizes proposed', ha_vuelto='The board is back',
               gestion='Board Management', errores='Errors', consola='Console', variables='Variables',
               info='Device INFO'),
}

# Los recortes, en píxeles del área cliente de la ventana del IDE. Los de una parte de la ventana: el editor, desde su
# raya de arriba, y lo primero del panel de abajo, tantos píxeles como diga aquí.
ABAJO = {
    'ide-errores': 135,   # sus pestañas, la cabecera de la tabla y los tres errores
    'ide-debug': 155,     # sus pestañas y las variables
    'ide-prompt': 25,     # sólo sus pestañas
}
MARGEN_INFO = 27   # el del INFO: el explorador, de lo alto hasta 27 px por debajo del diálogo

# Dónde se ponen las ventanas que van encima (como arrastrarlas): su esquina, a tantos píxeles del borde derecho del
# área cliente y de lo alto del editor.
DATOS = (390, 214)       # el formulario de IO.prompt, a la derecha del código
SIMULADO = (520, 44)     # la ventana del micro simulado, arriba a la derecha
VENTANA_SIMULADO = 'micro simulado (480x320)'   # su título (el del simulador, sin traducir)


class Fallo(Exception):
    pass


def ventanas(*args):
    """ventanas.ps1 con esos argumentos; lo que diga, o Fallo."""
    cmd = ['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(AQUI / 'ventanas.ps1')]
    r = subprocess.run(cmd + list(args), capture_output=True)
    out = r.stdout.decode('utf-8', 'replace').strip()
    if r.returncode != 0:
        err = r.stderr.decode('utf-8', 'replace').strip()
        raise Fallo('ventanas.ps1 %s: %s' % (' '.join(args), (err or out).splitlines()[0] if (err or out) else '?'))
    return out


class Ide:
    """El IDE con Escenas.java: una orden por línea, «n orden», y su respuesta, «n bien …» o «n MAL …»."""

    def __init__(self, idioma, trabajo, jar, clases, hablador):
        self.idioma = idioma
        self.hablador = hablador
        self.ordenes = trabajo / ('ordenes-%s.txt' % idioma)
        self.respuestas = trabajo / ('respuestas-%s.txt' % idioma)
        self.ordenes.write_text('', encoding='utf-8')
        self.respuestas.write_text('', encoding='utf-8')
        home = trabajo / ('home-' + idioma)
        home.mkdir()
        self.salida_ide = trabajo / ('ide-%s.log' % idioma)
        self._log = open(self.salida_ide, 'wb')
        # Sin las animaciones de Windows (el botón por defecto palpita): lo que se captura, igual cada vez.
        cmd = ['java', '-Dswing.disablevistaanimation=true', '-Duser.home=%s' % home, '-Duser.language=' + idioma,
               '-Duser.country=' + TEXTOS[idioma]['pais'], '-cp', '%s;%s' % (jar, clases),
               'com.mycompany.bpide.Escenas', str(self.ordenes), str(self.respuestas)]
        self.proc = subprocess.Popen(cmd, cwd=str(RAIZ), stdout=self._log, stderr=subprocess.STDOUT)
        self.n = 0
        self.pendientes = {}   # n -> (orden, puede_fallar): las que responden más tarde
        self.espera_respuesta('0', 'arrancar', 120)

    def _leidas(self):
        r = {}
        for linea in self.respuestas.read_text(encoding='utf-8').splitlines():
            n, _, resto = linea.partition(' ')
            r[n] = resto
        return r

    def espera_respuesta(self, n, orden, plazo):
        fin = time.monotonic() + plazo
        while True:
            leidas = self._leidas()
            for p, (o, puede_fallar) in list(self.pendientes.items()):
                if p in leidas:
                    del self.pendientes[p]
                    if self.hablador:
                        print('    (%s => %s)' % (o, leidas[p]))
                    if leidas[p].startswith('MAL') and not puede_fallar:
                        raise Fallo('«%s»: %s' % (o, leidas[p]))
            if n in leidas:
                return leidas[n]
            if self.proc.poll() is not None:
                raise Fallo('el IDE se cerró (código %s); lo que dijo, en %s' % (self.proc.returncode, self.salida_ide))
            if time.monotonic() > fin:
                raise Fallo('«%s»: sin respuesta en %d s' % (orden, plazo))
            time.sleep(0.2)

    def orden(self, orden, plazo=120, esperar=True, puede_fallar=False):   # el arnés, lo suyo, hasta 90 s
        """La manda; si esperar, espera su respuesta (y falla si es MAL, salvo puede_fallar). Si no, su número."""
        self.n += 1
        n = str(self.n)
        with open(self.ordenes, 'a', encoding='utf-8') as f:
            f.write('%s %s\n' % (n, orden))
        if not esperar:
            self.pendientes[n] = (orden, puede_fallar)
            return n
        r = self.espera_respuesta(n, orden, plazo)
        if self.hablador:
            print('    %s => %s' % (orden, r))
        if r.startswith('MAL') and not puede_fallar:
            raise Fallo('«%s»: %s' % (orden, r))
        return r

    def geometria(self, ventana=''):
        r = self.orden('geometria ' + ventana if ventana else 'geometria')
        g = {}
        for trozo in r[len('bien '):].split(';'):
            k, _, v = trozo.partition('=')
            g[k] = v if k in ('principal', 'titulo') else tuple(int(x) for x in v.split(','))
        return g

    def cierra(self):
        """Que salga; si no sale, a la fuerza (con lo que haya lanzado: el lanzador de java abre otro proceso)."""
        if self.proc.poll() is None:
            try:
                self.orden('fin', esperar=False)
                self.proc.wait(20)
            except (subprocess.TimeoutExpired, OSError):
                subprocess.run(['taskkill', '/PID', str(self.proc.pid), '/T', '/F'], capture_output=True)
        self._log.close()


def escenas(ide, t, trabajo, salida, placa):
    """Las siete, en el orden en que una lleva a la otra. Devuelve las que ha hecho."""
    hechas = []
    w = str(trabajo)

    def captura(nombre, recorte=None, encima=(), activa=''):
        # La que sale activa (la del IDE, o el diálogo de la escena): delante de verdad, la de Windows; y en Java, su
        # foco y el cursor, sin parpadear.
        g = ide.geometria(activa) if activa else ide.geometria()
        ventanas('-Delante', g['titulo'] if activa else g['principal'])
        ide.orden('activa ' + activa if activa else 'activa')
        time.sleep(0.8)   # lo último que se pidió, ya pintado
        g = ide.geometria()
        args = ['-Principal', g['principal'], '-Salida', str(salida / (nombre + '.png'))]
        if encima:
            args += ['-Encima', '|'.join(encima)]
        if recorte:
            args += ['-Recorte', ','.join(str(x) for x in recorte)]
        print('  ' + ventanas(*args))
        hechas.append(nombre)

    def del_editor(nombre):
        g = ide.geometria()
        ex, ey = g['editor'][0], g['editor'][1] - 1
        return (ex, ey, g['cliente'][0] - ex, g['abajo'][1] + ABAJO[nombre] - ey)

    def mueve(titulo, donde):
        g = ide.geometria()
        x = g['origen'][0] + g['cliente'][0] - donde[0]
        y = g['origen'][1] + g['editor'][1] + donde[1]
        ventanas('-Mover', titulo, '-X', str(x), '-Y', str(y))

    # 1 · Vacío, recién abierto.
    time.sleep(3)   # maximizado y pintado
    captura('ide-vacio')

    # 2 · El proyecto de ejemplo abierto, con el micro simulado conectado y el programa ya subido. El simulado es
    # nuevo (lo es la carpeta de usuario): primero, lo de la primera vez, configurarlo.
    ide.orden(r'ventana abrir_proyecto proyecto=%s\samples\sampleproject\App.bpbuild' % w)
    ide.orden(r'ventana abrir fichero=%s\samples\sampleproject\src\App.bp' % w)
    ide.orden('ventana construir')   # con él, el árbol del proyecto enseña lo construido (ejecutar no lo refresca)
    ide.orden('ventana micro_simulado arrancar=true', esperar=False)
    ide.orden('boton ' + t['si'])   # «Esta placa está sin configurar (estado 0 — kernel)…»
    ide.orden('boton ' + t['proponer'])
    ide.orden('espera ' + t['propuestos'])
    ide.orden('boton ' + t['aceptar'])
    ide.orden('boton ' + t['aplicar'])
    ide.orden('espera ' + t['ha_vuelto'])   # se reinicia con el reparto nuevo y vuelve
    ide.orden('boton ' + t['aceptar'])
    ide.orden('cierra ' + t['gestion'])
    ide.orden('ventana ejecutar_placa', plazo=180)
    ide.orden('ventana limpiar_consola')
    captura('ide-proyecto')

    # 3 · Los errores: el blink con tres (los de la guía, §4), compilado.
    ide.orden('ventana cerrar_proyecto')
    ide.orden(r'ventana abrir fichero=%s\errores\blink.bp' % w)
    ide.orden('cierra_las_demas')
    ide.orden('ventana compilar', puede_fallar=True)   # falla: es lo que se enseña
    ide.orden('pestana ' + t['errores'])
    ide.orden('linea 27')
    captura('ide-errores', del_editor('ide-errores'))

    # 4 · El depurador: dos puntos de parada, y parado en el segundo con i = 2 (depurar y cinco «continuar»).
    blink = r'%s\samples\blink.bp' % w
    ide.orden('ventana abrir fichero=' + blink)
    ide.orden('cierra_las_demas')
    ide.orden('ventana punto_parada fichero=%s linea=18 poner=true' % blink)
    ide.orden('ventana punto_parada fichero=%s linea=22 poner=true' % blink)
    ide.orden('ventana depurar')
    for _ in range(5):
        ide.orden('ventana continuar')
    ide.orden('pestana ' + t['variables'])
    captura('ide-debug', del_editor('ide-debug'))

    # 5 · IO.prompt: el formulario del IDE, a la derecha del código.
    ide.orden('ventana parar_depuracion')
    ide.orden(r'ventana abrir fichero=%s\samples\prompttest.bp' % w)
    ide.orden('cierra_las_demas')
    ide.orden('pestana ' + t['consola'])
    ide.orden('ventana limpiar_consola')
    n = ide.orden('ventana ejecutar', esperar=False)   # acaba cuando se acepta el formulario
    ide.orden('espera Datos')
    mueve('Datos', DATOS)
    captura('ide-prompt', del_editor('ide-prompt'), encima=['Datos'], activa='Datos')
    ide.orden('boton ' + t['aceptar'])
    ide.espera_respuesta(n, 'ventana ejecutar', 60)

    # 6 · GuiColorDemo en el micro simulado: su ventana, arriba a la derecha.
    ide.orden(r'ventana abrir fichero=%s\samples\GuiColorDemo.bp' % w)
    ide.orden('cierra_las_demas')
    ide.orden('ventana limpiar_consola')
    ide.orden('ventana ejecutar_placa', esperar=False, puede_fallar=True)   # no acaba: lo para «parar»
    ide.orden('consola == widgets ==', plazo=120)
    time.sleep(2)   # que el simulado pinte la pantalla
    mueve(VENTANA_SIMULADO, SIMULADO)
    captura('BpIde_VM_GuiColorDemo', encima=[VENTANA_SIMULADO])
    ide.orden('ventana parar', puede_fallar=True)

    # 7 · El INFO de una placa de verdad.
    if placa:
        ide.orden('ventana placa_conectar conectar=false')   # el micro simulado: con él conectado, no deja
        ide.orden('ventana placa_conectar conectar=true tipo=serie donde=' + placa, plazo=90)
        n = ide.orden('ventana placa_info', esperar=False)   # acaba cuando se cierra su diálogo
        ide.orden('espera ' + t['info'])
        time.sleep(0.8)
        g = ide.geometria(t['info'])
        if 'ventana' not in g:
            raise Fallo('no encuentro la ventana del INFO («%s»)' % t['info'])
        x0, y0 = 0, g['explorador'][1] - 1
        abajo = g['ventana'][1] + g['ventana'][3] + MARGEN_INFO
        captura('ide-info', (x0, y0, g['editor'][0], abajo - y0), encima=[g['titulo']], activa=t['info'])
        ide.orden('boton ' + t['aceptar'])
        ide.espera_respuesta(n, 'ventana placa_info', 30)
        ide.orden('ventana placa_conectar conectar=false', plazo=30)
    return hechas


def prepara(trabajo, jar):
    """La carpeta de trabajo, nueva: el arnés compilado y las copias de los ejemplos."""
    if ' ' in str(trabajo):
        raise Fallo('la carpeta de trabajo no puede llevar espacios (las órdenes del IDE van separadas por espacios)')
    if trabajo.exists():
        if (trabajo / MARCA).exists():
            shutil.rmtree(trabajo)
        elif any(trabajo.iterdir()):
            raise Fallo('%s ya existe y no la hizo este script: bórrala, o dale otra con --trabajo' % trabajo)
    trabajo.mkdir(parents=True, exist_ok=True)
    (trabajo / MARCA).write_text('la carpeta de trabajo de scripts/capturas_ide/capturas.py: se puede borrar\n',
                                 encoding='utf-8')
    clases = trabajo / 'clases'
    clases.mkdir()   # el javac de Java 8 no la crea
    r = subprocess.run(['javac', '-encoding', 'UTF-8', '-nowarn', '-cp', str(jar), '-d', str(clases),
                        str(AQUI / 'Escenas.java')], capture_output=True, text=True)
    if r.returncode != 0:
        raise Fallo('Escenas.java no compila contra %s:\n%s' % (jar.name, r.stdout + r.stderr))
    m = trabajo / 'samples'
    m.mkdir()
    for f in ('blink.bp', 'prompttest.bp', 'GuiColorDemo.bp'):
        shutil.copyfile(RAIZ / 'samples' / f, m / f)
    r = subprocess.run(['git', '-C', str(RAIZ), 'ls-files', 'samples/sampleproject'], capture_output=True, text=True)
    proyecto = r.stdout.splitlines()
    if r.returncode != 0 or not proyecto:
        raise Fallo('git ls-files samples/sampleproject no dio nada: %s' % r.stderr.strip())
    for f in proyecto:   # lo que lleva el repositorio, sin lo que haya construido nadie
        (trabajo / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(RAIZ / f, trabajo / f)
    (trabajo / 'errores').mkdir()
    shutil.copyfile(AQUI / 'errores' / 'blink.bp', trabajo / 'errores' / 'blink.bp')
    return clases


def main():
    ap = argparse.ArgumentParser(description='Las capturas del IDE de los docs, con el IDE de hoy.')
    ap.add_argument('--placa', help='el puerto de la placa del INFO (COM4); sin él, esa captura no se rehace')
    ap.add_argument('--idiomas', default='es,en')
    ap.add_argument('--trabajo', default=r'C:\tmp\bpcap', help='carpeta de trabajo (C:\\tmp\\bpcap)')
    ap.add_argument('--salida', help='dónde escribirlas, con es/ y en/ dentro (docs/img y docs/img/en)')
    ap.add_argument('-v', action='store_true', help='cada orden al IDE, y su respuesta')
    a = ap.parse_args()

    idiomas = [i.strip() for i in a.idiomas.split(',') if i.strip()]
    for i in idiomas:
        if i not in TEXTOS:
            sys.exit('no sé el idioma «%s» (sé: %s)' % (i, ', '.join(TEXTOS)))
    jares = sorted(p for p in (RAIZ / 'toolchain' / 'BpIde' / 'target').glob('BpIde-*.jar')
                   if not p.name.startswith('original-'))
    if len(jares) != 1:
        sys.exit('hace falta UN jar del IDE en toolchain/BpIde/target (mvn -f toolchain/BpIde/pom.xml package); hay %d'
                 % len(jares))
    if shutil.which('javac') is None:
        sys.exit('hace falta javac (el JDK) en el PATH')
    if not (RAIZ / 'bpgenvm-c' / 'build' / 'bpvm-sim.exe').is_file():
        sys.exit('falta el micro simulado: make -C bpgenvm-c LVGL=1 SQLITE=1 sim')
    trabajo = Path(a.trabajo)

    try:
        clases = prepara(trabajo, jares[0])
        total = []
        for i in idiomas:
            if a.salida:
                salida = Path(a.salida) / i
            else:
                salida = RAIZ / 'docs' / 'img' if i == 'es' else RAIZ / 'docs' / 'img' / i
            salida.mkdir(parents=True, exist_ok=True)
            print('%s, con %s:' % (i, jares[0].name))
            ide = Ide(i, trabajo, jares[0], clases, a.v)
            try:
                total += ['%s/%s' % (i, h) for h in escenas(ide, TEXTOS[i], trabajo, salida, a.placa)]
            finally:
                ide.cierra()
    except Fallo as e:
        sys.exit('FALLO: %s' % e)
    print('hechas: %d (%s)%s' % (len(total), ', '.join(idiomas),
                                 '' if a.placa else '; el INFO no, sin --placa'))
    print('Míralas antes de commitearlas: git status docs/img')


if __name__ == '__main__':
    main()
