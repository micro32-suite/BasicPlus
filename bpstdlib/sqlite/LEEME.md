# SQLite.pack — todo lo suyo, en una carpeta

Decisión de Eduardo (14-ago): *«todo el tema del SQLite.pack debería tener una
carpeta propia»*, y dentro va todo — fuentes, el nativo de cada familia y el
build. Antes estaba repartido entre `bpstdlib/` (la librería BP), `samples/` (el
ORM) y `notas/p4/` (el proyecto), y eso costaba dos cosas concretas:

- una librería que **convive con los ejemplos ECLIPSA a su propio pack** sin que
  nadie lo pida (el FS gana al pack, por diseño). El 13-ago la prueba del
  ORM-desde-el-pack no probaba nada por eso;
- y el pack **no se podía reconstruir desde un clon limpio**: los ingredientes
  vivían en carpetas ignoradas por git.

## Qué hay aquí

    SQLite.bp        la librería BP que envuelve el motor
    Orm.bp           el ORM que va encima
    SQLite.bpbuild   el proyecto del pack
    nativo/          los INGREDIENTES que no se pueden regenerar sin toolchain
    nativo/src/      el PEGAMENTO en C y los dos scripts de build
    out/             el build (ignorado por git)

## La cadena, de arriba abajo

    sqlite-amalgamation-3530400.zip        de sqlite.org — SQLite 3.53.4
      (NO está en el repo: es de terceros, oficial y se identifica por versión.
       Se descomprime en `bpgenvm-c/build/sql/`, que es donde lo buscan los
       scripts — y si falta lo DICEN, en vez de fallar más abajo)
            │
            │  nativo/src/build_sqlite.sh      (ARM, cortex-m33)
            │  nativo/src/build_sqlite_rv.sh   (RISC-V, ESP32-P4)
            │
            │  Cada uno compila la amalgama con las opciones de SQLite —las
            │  MISMAS en las dos— y le enlaza el pegamento:
            │
            │      sqlite_pack.c   la entrada `bp_pack_init` y el shim de libc
            │      sqlite_shim.c   lo que SQLite espera del sistema
            │      vfs_bp.c        el VFS sobre las ranuras de la tabla BIOS.
            │                      NO es opcional: `sqlite3_initialize()` falla
            │                      con SQLITE_ERROR si no hay ningún vfs, y en
            │                      silencio. Costó tres grabaciones (8-ago).
            │      vfs_min.c       el gemelo del anterior sobre stdio, para
            │                      probarlo en el PC. No entra en el enlace.
            ▼
    sqlite.elf  (~653 KB ARM · ~1,5 MB RISC-V)      intermedio, no se guarda
            │  java basicplus.frontend.NpackBuild <elf> \
            │       <arm-cortex-m33|riscv32-esp-p4> <salida.npk>
            ▼
    nativo/sqlite.npk.ARMV8   464.399 B     ← el motor, con su tabla de relocs
    nativo/sqlite.npk.RISCV   618.168 B
            │  + SQLite.bp y Orm.bp compilados, y el PUENTE AOT de cada familia
            │    (las `native` de SQLite.bp) DENTRO de SQLite.mod: lo compila el
            │    AOT con los dos toolchains cruzados y lo funde en el .mod (V9
            │    #1025, 19-dic; hasta entonces iba también suelto, un .mdn por
            │    familia, y la placa cargaba el mismo código dos veces).
            │    Y NADA de la stdlib (V7 #623,
            │    8-oct): Core y Str los saca la placa del Stdlib.pack. Hasta
            │    entonces iban copias dentro, y una rancia (12-sep: un Str.mod
            │    MOD6 del 20-ago) tapaba la del firmware para TODOS los
            │    programas; ahora el compilador no mete la stdlib en un pack
            │    LIBRERIA, y lo dice al construirlo.
            ▼
    out/SQLite.pack          1.114.112 B   (con Core y Str, 1.138.688)

**El motor, uno por familia** (`.npk`). Los dos están versionados a propósito, por la
misma razón por la que lo están los `.mod` de la stdlib: hacen falta para trabajar y
**no todo el mundo puede regenerarlos** —hacen falta la amalgama y dos toolchains
cruzados—. Lo que no se guarda es lo que sale de ellos (`out/`, y el `.elf`
intermedio). El puente, tampoco (desde `#1025`): lo escribe el compilador en cada
build, en la ABI del día, dentro de `SQLite.mod`.

## Cómo se construye

    copy nativo\sqlite.npk.* out\
    bp build bpstdlib/sqlite/SQLite.bpbuild

El copiado NO es un descuido: el pack recoge del `outDir` los `.mod` y los `.npk`
(`PackStep.OUTDIR_TYPES`) y el compilador sólo genera los primeros. El motor es un
ingrediente, no una salida.

Y con `bp build` (o *Construir proyecto* en el IDE), no con el compilador a secas:
es `bp` quien hace el AOT —compila el puente de cada familia de `aot.targets` y lo
funde en `SQLite.mod`—. El compilador solo (`java -jar basicplus-frontend.jar
--project …`) no lo hace, y el pack saldría sin puente: SQLite lanzaría «falta el
codigo nativo del pack» en todas las placas. La red lo para (`packs-abi`, abajo).

⚠️ **Sin los dos toolchains, no hay pack** (V9 `#1025`): las `native` de `SQLite.bp` son
de pack (`import v1 from pack "SQLI"`), y sin su puente no corren interpretadas, LANZAN.
Así que si el AOT no puede compilarlo para alguna familia —sin toolchain, o un fallo—,
`bp build` lo dice y no construye el pack. Hasta el 19-dic era al revés: el AOT era MUDO
por línea de comandos, y por eso los `.mdn` estaban versionados aquí, y había que
regenerarlos a mano cada vez que cambiaba `SQLite.bp`, `Orm.bp` o `MDN_ABI_VERSION`
(#504: los del 20-ago eran de ABI 4 y la VM hablaba 6 — SQLite rota en todas las placas
sin que nadie lo viera). Ahora el puente sale de cada build.

**Desde `#575` (26-sep) hay red**: pasó otra vez —la VM subió a la ABI 9 y los `.mdn` se
quedaron en la 8, con SQLite sin natives en toda placa con imagen nueva— y ahora `compat.sh
check` (el frente `packs-abi`, `compat/packs_abi.py`) se pone en ROJO si un nativo de un pack
grabable (`packs/`, los `out/`) va en otra ABI que la de la VM; y desde `#1025`, también si un
pack lleva un `.mdn` suelto, o si `SQLite.mod` no lleva el puente de cada familia de sus motores.

**El texto (V8, `#724`, 27-oct)**: el puente trae el texto de SQLite entero (antes lo cortaba en 512 bytes) y
`getStr` lo descodifica —`EncodingError` si no es UTF-8 válido, o «�» con `getStr(i, true)`—: SQLite guarda los bytes
que le den sin mirarlos. En el PC lo prueba `make test-sqltexto` (bpgenvm-c),
con el puente que escribe el compilador en cada vuelta, y está en la red.

## Cómo se comprueba que un cambio no rompió nada

Reconstruir y comparar el pack con el anterior. Si sale de otro tamaño, falta
algo: la última vez faltaban `Core.mod`, `Str.mod` y los dos `.mdn`, y la
diferencia (16 KB) lo cantó antes de que nadie lo grabara en una placa.

Desde `#623` (8-oct) `Core.mod` y `Str.mod` ya NO van, a propósito: un pack librería no lleva la
stdlib, la placa la saca del `Stdlib.pack` (y quien graba lo avisa si la placa no lo tiene). Lo que
tiene que llevar: `SQLite.mod` (desde `#1025`, con el puente de las dos familias dentro), `Orm.mod`, los
dos `.npk` y el manifest (`python compat/packs_abi.py --listar bpstdlib/sqlite/out/SQLite.pack`).

Los `.mod` sí pueden cambiar de tamaño legítimamente cuando cambia el compilador
—al regenerar el 15-ago, `Orm.mod` pasó de tener `any` en su interfaz a tener
`Object` (#389)—; lo que no puede cambiar es **qué entradas** lleva el pack.

## ⚠️ El `.npk` de ARM está RANCIO respecto a estas fuentes (19-ago)

Al traer aquí el pegamento se comprobó lo obvio —reconstruir y comparar— y salió
algo que nadie había mirado:

- **RISC-V reproduce BYTE A BYTE**: `sqlite.npk.RISCV`, 618.168 B idénticos, y sus
  números son los que canta el P4 al arrancar (`flash 529796 data 6916 bss 1368`).
  Ese es el control que dice que la receta de aquí es la buena.
- **ARM no**: sale 8 B más grande y con el punto de entrada corrido
  (`0x114` en vez de `0x10c`). O sea que `sqlite.npk.ARMV8` se generó ANTES de
  algún cambio del pegamento y nadie lo regeneró — el mismo desfase de artefacto
  que ya ha costado tiempo otras veces, esta vez en un binario que se publica.

No se tocó: estamos en CODE FREEZE y regenerarlo obliga a verificarlo en la Metro.
**Queda para `H13`**, la tanda de pruebas del cierre.

Y de paso: hasta el 19-ago el script de ARM NO compilaba la amalgama, usaba un
`sqlite3.o` conservado en `notas/` porque *«sqlite3.c no está en el árbol»*. Ya lo
está, así que ahora los dos scripts hacen lo mismo. Con aquel `.o` el resultado
tampoco coincide con el `.npk` versionado, así que no se conservó.
