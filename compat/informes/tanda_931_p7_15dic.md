# Tandas T1 — las placas conducidas

## Tanda 2026-12-15 10:19:32

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7.json` (12 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-14 21:00:57) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-14 21:01:14) - sabor `v2-gui1-lvgl0`
- placas conectadas: 2 (stm32u575@COM5, stm32u5g9@COM12)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 11 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 10 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 330 | 3 |
| MachineId | MachineId | 820cc555 | 452 | ok | 0 | 13 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 73 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 378 | 8 |
| ErroresConTipo | ErroresConTipo | 50f98278 | 10833 | ok | 0 | 32 | 48 |
| ErroresDeLaCarga | ErroresDeLaCarga | f3b503fc | 2350 | ok | 0 | 332 | 9 |
| ErroresFueraDelBuffer | ErroresFueraDelBuffer | 7a99863a | 1389 | ok | 0 | 21 | 5 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 28 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 10 | 23 |
| PinesPantalla | PinesPantalla | de6f0059 | 3709 | ok | 0 | 19 | 3 |

### Placa stm32u575 - 203436414230500D00350041

- sello: boardName=`stm32u575` uniqueId=`203436414230500D00350041` serverName=`bpvm-stm32` serverBuild=`Dec 15 2026 10:14:35` version=`8.5` imageCrc=`f29161fd` capacidades=["META", "FILES", "TERMINAL", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/stm32/Nucleo_u575b/Nucleo_u575b/Debug/Nucleo_u575b.elf (15-12 10:14)
- imagen: arch=40 variant=None cpuFreqHz=160000000 resetReason=software uptimeMs=43367 fs=319488/516096 B vmHeapBytes=507904
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM5
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 15 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 196 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 8 | 10 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 311 | 330 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 24 | 13 | EXITED OK exit=0 |
| GuiWinJson | **SALTADA** | - | 73 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| GuiShot | **SALTADA** | - | 378 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| ErroresConTipo | **ASERCIONES** | 690 | 32 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 379 | 332 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 65 | 21 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 159 | 28 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (ARMV8M_MAIN_SOFTFP) |
| NatEstrecha | **IDENTICO** | 209 | 10 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (ARMV8M_MAIN_SOFTFP) |
| PinesPantalla | **ASERCIONES** | 40 | 19 | 1 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=44498 fsUsed=327680 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThrowSinAtrapar: uptimeMs=45144 fsUsed=327680 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThreadTrasMain: uptimeMs=46108 fsUsed=327680 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras MachineId: uptimeMs=46623 fsUsed=327680 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ErroresConTipo: uptimeMs=49475 fsUsed=335872 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ErroresDeLaCarga: uptimeMs=50572 fsUsed=327680 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ErroresFueraDelBuffer: uptimeMs=51179 fsUsed=327680 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras NatErrores: uptimeMs=55796 fsUsed=327680 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras NatEstrecha: uptimeMs=57116 fsUsed=327680 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras PinesPantalla: uptimeMs=58082 fsUsed=327680 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- ejecutadas (con EXITED) 10 de 12 listadas; no terminaron 0; saltadas 2; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/MathRango.mod | bpgenvm-c\build\tanda\MathRango\MathRango.mod | 1611 | 20879ea5 | ok |
| /app/ThrowSinAtrapar.mod | bpgenvm-c\build\tanda\ThrowSinAtrapar\ThrowSinAtrapar.mod | 295 | 7f318799 | ok |
| /app/ThreadTrasMain.mod | bpgenvm-c\build\tanda\ThreadTrasMain\ThreadTrasMain.mod | 532 | 8c5bcf3b | ok |
| /app/MachineId.mod | bpgenvm-c\build\tanda\MachineId\MachineId.mod | 452 | 820cc555 | ok |
| /app/ErroresConTipo.mod | bpgenvm-c\build\tanda\ErroresConTipo\ErroresConTipo.mod | 10833 | 50f98278 | ok (por trozos) |
| /app/ErroresDeLaCarga.mod | bpgenvm-c\build\tanda\ErroresDeLaCarga\ErroresDeLaCarga.mod | 2350 | f3b503fc | ok |
| /app/ErroresFueraDelBuffer.mod | bpgenvm-c\build\tanda\ErroresFueraDelBuffer\ErroresFueraDelBuffer.mod | 1389 | 7a99863a | ok |
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-ARMV8M_MAIN_SOFTFP\NatErrores.mod | 6631 | ea701218 | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-ARMV8M_MAIN_SOFTFP\NatEstrecha.mod | 3014 | 938817bb | ok |
| /app/PinesPantalla.mod | bpgenvm-c\build\tanda\PinesPantalla\PinesPantalla.mod | 3709 | de6f0059 | ok |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Math: en la zona de packs (pack:Stdlib/Math.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Collections: en la zona de packs (pack:Stdlib/Collections.mod, crc igual): se ejecuta XIP, no se sube
- dependencia IO: en la zona de packs (pack:Stdlib/IO.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Str: en la zona de packs (pack:Stdlib/Str.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Overlays: en la zona de packs (pack:Stdlib/Overlays.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Gpio: en la zona de packs (pack:Stdlib/Gpio.mod, crc igual): se ejecuta XIP, no se sube
- dependencia I2c: en la zona de packs (pack:Stdlib/I2c.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados y los artefactos (GuiShot.shot)

### Placa stm32u5g9 - 20353850553250040015002D

- sello: boardName=`stm32u5g9` uniqueId=`20353850553250040015002D` serverName=`bpvm-stm32` serverBuild=`Dec 15 2026 10:14:53` version=`8.5` imageCrc=`13f517d7` capacidades=["META", "FILES", "TERMINAL", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/stm32/Discovery_u5g9j/Discovery_u5g9j/Debug/Discovery_u5g9j.elf (15-12 10:14)
- imagen: arch=40 variant=None cpuFreqHz=160000000 resetReason=software uptimeMs=149155 fs=286720/1032192 B vmHeapBytes=1032192
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM12
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 800x480)
- inventario /lib+/app: 22 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 196 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 8 | 10 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 311 | 330 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 24 | 13 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 631 | 113 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 675 | 395 | EXITED OK exit=0 |
| ErroresConTipo | **ASERCIONES** | 695 | 32 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 387 | 332 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 108 | 21 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 160 | 28 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (ARMV8M_MAIN_SOFTFP) |
| NatEstrecha | **IDENTICO** | 211 | 10 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (ARMV8M_MAIN_SOFTFP) |
| PinesPantalla | **ASERCIONES** | 177 | 19 | 11 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=150318 fsUsed=294912 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThrowSinAtrapar: uptimeMs=150984 fsUsed=294912 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThreadTrasMain: uptimeMs=151968 fsUsed=294912 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras MachineId: uptimeMs=152500 fsUsed=294912 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras GuiWinJson: uptimeMs=155134 fsUsed=303104 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras GuiShot: uptimeMs=157502 fsUsed=311296 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\stm32u5g9_203538505532\GuiShot.shot` (8718 B, crc d9978987) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\stm32u5g9_203538505532\GuiShot.png`; antes del RUN: no existia
- tras ErroresConTipo: uptimeMs=161003 fsUsed=319488 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ErroresDeLaCarga: uptimeMs=162204 fsUsed=311296 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ErroresFueraDelBuffer: uptimeMs=162921 fsUsed=311296 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras NatErrores: uptimeMs=164455 fsUsed=311296 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras NatEstrecha: uptimeMs=165352 fsUsed=311296 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras PinesPantalla: uptimeMs=166715 fsUsed=311296 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- ejecutadas (con EXITED) 12 de 12 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/MathRango.mod | bpgenvm-c\build\tanda\MathRango\MathRango.mod | 1611 | 20879ea5 | ok |
| /app/ThrowSinAtrapar.mod | bpgenvm-c\build\tanda\ThrowSinAtrapar\ThrowSinAtrapar.mod | 295 | 7f318799 | ok |
| /app/ThreadTrasMain.mod | bpgenvm-c\build\tanda\ThreadTrasMain\ThreadTrasMain.mod | 532 | 8c5bcf3b | ok |
| /app/MachineId.mod | bpgenvm-c\build\tanda\MachineId\MachineId.mod | 452 | 820cc555 | ok |
| /app/main.win | samples\formdemo\resources\main.win | 390 | 548edd67 | ok |
| /app/GuiWinJson.mod | bpgenvm-c\build\tanda\GuiWinJson\GuiWinJson.mod | 2041 | da986853 | ok |
| /app/GuiShot.mod | bpgenvm-c\build\tanda\GuiShot\GuiShot.mod | 1347 | 567b251c | ok |
| /app/ErroresConTipo.mod | bpgenvm-c\build\tanda\ErroresConTipo\ErroresConTipo.mod | 10833 | 50f98278 | ok (por trozos) |
| /app/ErroresDeLaCarga.mod | bpgenvm-c\build\tanda\ErroresDeLaCarga\ErroresDeLaCarga.mod | 2350 | f3b503fc | ok |
| /app/ErroresFueraDelBuffer.mod | bpgenvm-c\build\tanda\ErroresFueraDelBuffer\ErroresFueraDelBuffer.mod | 1389 | 7a99863a | ok |
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-ARMV8M_MAIN_SOFTFP\NatErrores.mod | 6631 | ea701218 | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-ARMV8M_MAIN_SOFTFP\NatEstrecha.mod | 3014 | 938817bb | ok |
| /app/PinesPantalla.mod | bpgenvm-c\build\tanda\PinesPantalla\PinesPantalla.mod | 3709 | de6f0059 | ok |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Math: en la zona de packs (pack:Stdlib/Math.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Gui: en la zona de packs (pack:Stdlib/Gui.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Json: en la zona de packs (pack:Stdlib/Json.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Collections: en la zona de packs (pack:Stdlib/Collections.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Str: en la zona de packs (pack:Stdlib/Str.mod, crc igual): se ejecuta XIP, no se sube
- dependencia IO: en la zona de packs (pack:Stdlib/IO.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Overlays: en la zona de packs (pack:Stdlib/Overlays.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Gpio: en la zona de packs (pack:Stdlib/Gpio.mod, crc igual): se ejecuta XIP, no se sube
- dependencia I2c: en la zona de packs (pack:Stdlib/I2c.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados y los artefactos (GuiShot.shot)

### Matriz pruebas x placas

| prueba | stm32u575@COM5 | stm32u5g9@COM12 |
|---|---|---|
| MathRango | IDENTICO | IDENTICO |
| ThrowSinAtrapar | IDENTICO | IDENTICO |
| ThreadTrasMain | IDENTICO | IDENTICO |
| MachineId | NO-PETA | NO-PETA |
| GuiWinJson | SALTADA | IDENTICO |
| GuiShot | SALTADA | NO-PETA |
| ErroresConTipo | ASERCIONES | ASERCIONES |
| ErroresDeLaCarga | ASERCIONES | ASERCIONES |
| ErroresFueraDelBuffer | ASERCIONES | ASERCIONES |
| NatErrores | IDENTICO | IDENTICO |
| NatEstrecha | IDENTICO | IDENTICO |
| PinesPantalla | ASERCIONES | ASERCIONES |

SALTADA: GuiWinJson en stm32u575@COM5: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: GuiShot en stm32u575@COM5: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
NECESITA OJOS: GuiShot en stm32u5g9@COM12: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\stm32u5g9_203538505532\GuiShot.png  


## Tanda 2026-12-15 10:21:32

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7_contratos.json` (2 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-14 21:00:57) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-14 21:01:14) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (stm32u575@COM5)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| I2cContrato | I2cContrato | f3a9a5ad | 6160 | ok | 0 | 23 | 74 |
| SpiContrato | SpiContrato | 32dec0b9 | 6671 | ok | 0 | 28 | 156 |

### Placa stm32u575 - 203436414230500D00350041

- sello: boardName=`stm32u575` uniqueId=`203436414230500D00350041` serverName=`bpvm-stm32` serverBuild=`Dec 15 2026 10:14:35` version=`8.5` imageCrc=`f29161fd` capacidades=["META", "FILES", "TERMINAL", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/stm32/Nucleo_u575b/Nucleo_u575b/Debug/Nucleo_u575b.elf (15-12 10:14)
- imagen: arch=40 variant=None cpuFreqHz=160000000 resetReason=software uptimeMs=160276 fs=319488/516096 B vmHeapBytes=507904
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM5
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 15 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| I2cContrato | **PETA** | 13982 | 23 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.RuntimeError: SoftI2C 80/81: el pin 81 (scl) no sube: sin resistencia, o alguien lo sujeta) en modSoftI2C.bp:330 < modSoftI2C.bp:313 < modSoftI2C.bp:195 < I2cContrato.bp:213 |
| SpiContrato | **ASERCIONES** | 531 | 28 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras I2cContrato: uptimeMs=176121 fsUsed=327680 vmHeapBytes=507904 pila libre: run=-1 io=3360 tareaREPL=None heap del sistema, minimo libre=None
<details><summary>I2cContrato: cola del stderr del host</summary>

```
 pila t0: rango [507904..508112) = 52 palabras, 14 son refs al heap
[gc] vivo=8760 liberado=30568 heap=[30080..69408) freelist=si
[gc] reservas: de_lista=2193 de_bump=869 astilla=0
[gc] libres: 8 huecos, 30568 B en total, el mayor 13132 | altas=2220
[bpvm] GC: bump 69408 -> 69408 (recupera 0 B, tope 59821, heap 30080..500440)
[bpvm] pila: el main llegó a 872 de 16384 B
[bpvm] hilos: 0 arrancados, como mucho 1 a la vez (el main incluido)
[bpvm] mutex: 1 creados, la tabla llegó a 1
[bpvm] fin de RUN: la memoria del programa vuelve a su sitio (0 bloques sin liberar; plataforma: 9 vivos)

```
</details>

- tras SpiContrato: uptimeMs=178086 fsUsed=319488 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- ejecutadas (con EXITED) 2 de 2 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/I2cContrato.mod | bpgenvm-c\build\tanda\I2cContrato\I2cContrato.mod | 6160 | f3a9a5ad | ok (por trozos) |
| /app/SpiContrato.mod | bpgenvm-c\build\tanda\SpiContrato\SpiContrato.mod | 6671 | 32dec0b9 | ok (por trozos) |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia I2c: en la zona de packs (pack:Stdlib/I2c.mod, crc igual): se ejecuta XIP, no se sube
- dependencia modSoftI2C: en la zona de packs (pack:Stdlib/modSoftI2C.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Spi: en la zona de packs (pack:Stdlib/Spi.mod, crc igual): se ejecuta XIP, no se sube
- dependencia modSoftSpi: en la zona de packs (pack:Stdlib/modSoftSpi.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Gpio: en la zona de packs (pack:Stdlib/Gpio.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados

### Matriz pruebas x placas

| prueba | stm32u575@COM5 |
|---|---|
| I2cContrato | PETA |
| SpiContrato | ASERCIONES |


