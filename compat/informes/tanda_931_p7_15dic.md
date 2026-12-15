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



## Tanda 2026-12-15 20:51:53

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7.json` (12 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-15 16:31:52) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-15 19:47:12) - sabor `v2-gui1-lvgl0`
- placas conectadas: 3 (rp2350a@COM11, esp32s31@COM23, esp32p4@COM15)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 11 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 11 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 327 | 3 |
| MachineId | MachineId | c713b04e | 452 | ok | 0 | 10 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 75 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 392 | 8 |
| ErroresConTipo | ErroresConTipo | 50f98278 | 10833 | ok | 0 | 30 | 48 |
| ErroresDeLaCarga | ErroresDeLaCarga | f3b503fc | 2350 | ok | 0 | 342 | 9 |
| ErroresFueraDelBuffer | ErroresFueraDelBuffer | 7a99863a | 1389 | ok | 0 | 20 | 5 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 13 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 11 | 23 |
| PinesPantalla | PinesPantalla | 89bc200b | 3709 | ok | 0 | 20 | 3 |

### Placa rp2350a - 16DC4045D878A3DD

- sello: boardName=`rp2350a` uniqueId=`16DC4045D878A3DD` serverName=`bpvm-pico` serverBuild=`Dec 15 2026 17:20:45` version=`8.5` imageCrc=`aec8303a` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS", "BOOTSEL"]
- imagen: la COMPILADA en el PC: bpgenvm-c/pico/build/bpvm_pico.elf (15-12 19:53)
- imagen: arch=40 variant=A cpuFreqHz=150000000 resetReason=reinicio pedido uptimeMs=2726304 fs=319488/1048576 B vmHeapBytes=285152
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM11
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 50 ficheros en /lib+/app, omitidos=1

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 21 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 196 | 11 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 309 | 327 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 7 | 10 | EXITED OK exit=0 |
| GuiWinJson | **SALTADA** | - | 75 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| GuiShot | **SALTADA** | - | 392 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| ErroresConTipo | **ASERCIONES** | 700 | 30 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 449 | 342 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 33 | 20 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 43 | 13 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (ARMV8M_MAIN_SOFTFP) |
| NatEstrecha | **IDENTICO** | 53 | 11 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (ARMV8M_MAIN_SOFTFP) |
| PinesPantalla | **ASERCIONES** | 17 | 20 | 1 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=2727289 fsUsed=323584 vmHeapBytes=285152 pila libre: run=13160 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras ThrowSinAtrapar: uptimeMs=2728061 fsUsed=323584 vmHeapBytes=285152 pila libre: run=13608 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras ThreadTrasMain: uptimeMs=2728811 fsUsed=323584 vmHeapBytes=285152 pila libre: run=13608 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras MachineId: uptimeMs=2729301 fsUsed=323584 vmHeapBytes=285152 pila libre: run=13160 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras ErroresConTipo: uptimeMs=2731232 fsUsed=331776 vmHeapBytes=285152 pila libre: run=13160 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras ErroresDeLaCarga: uptimeMs=2732294 fsUsed=323584 vmHeapBytes=285152 pila libre: run=13160 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras ErroresFueraDelBuffer: uptimeMs=2732781 fsUsed=323584 vmHeapBytes=285152 pila libre: run=10896 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras NatErrores: uptimeMs=2735986 fsUsed=327680 vmHeapBytes=285152 pila libre: run=13160 io=8912 tareaREPL=8912 heap del sistema, minimo libre=6352
- tras NatEstrecha: uptimeMs=2737077 fsUsed=323584 vmHeapBytes=285152 pila libre: run=10896 io=8912 tareaREPL=8912 heap del sistema, minimo libre=6352
- tras PinesPantalla: uptimeMs=2737753 fsUsed=323584 vmHeapBytes=285152 pila libre: run=13160 io=8912 tareaREPL=8912 heap del sistema, minimo libre=6352
- ejecutadas (con EXITED) 10 de 12 listadas; no terminaron 0; saltadas 2; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/MathRango.mod | bpgenvm-c\build\tanda\MathRango\MathRango.mod | 1611 | 20879ea5 | ok |
| /app/ThrowSinAtrapar.mod | bpgenvm-c\build\tanda\ThrowSinAtrapar\ThrowSinAtrapar.mod | 295 | 7f318799 | ok |
| /app/ThreadTrasMain.mod | bpgenvm-c\build\tanda\ThreadTrasMain\ThreadTrasMain.mod | 532 | 8c5bcf3b | ok |
| /app/MachineId.mod | bpgenvm-c\build\tanda\MachineId\MachineId.mod | 452 | c713b04e | ok |
| /app/ErroresConTipo.mod | bpgenvm-c\build\tanda\ErroresConTipo\ErroresConTipo.mod | 10833 | 50f98278 | ok (por trozos) |
| /app/ErroresDeLaCarga.mod | bpgenvm-c\build\tanda\ErroresDeLaCarga\ErroresDeLaCarga.mod | 2350 | f3b503fc | ok |
| /app/ErroresFueraDelBuffer.mod | bpgenvm-c\build\tanda\ErroresFueraDelBuffer\ErroresFueraDelBuffer.mod | 1389 | 7a99863a | ok |
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-ARMV8M_MAIN_SOFTFP\NatErrores.mod | 6631 | ea701218 | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-ARMV8M_MAIN_SOFTFP\NatEstrecha.mod | 3014 | 938817bb | ok |
| /app/PinesPantalla.mod | bpgenvm-c\build\tanda\PinesPantalla\PinesPantalla.mod | 3709 | 89bc200b | ok |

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

### Placa esp32s31 - 1C2904FFFED0

- sello: boardName=`esp32s31` uniqueId=`1C2904FFFED0` serverName=`bpvm-esp32s31` serverBuild=`Dec 15 2026 17:20:50` version=`8.5` imageCrc=`612924a4` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: OTRA: la compilada en el PC (bpgenvm-c/esp32s31/build/bpvm_esp32s31.bin (15-12 20:44)) da 34ced125
- imagen: arch=243 variant=None cpuFreqHz=320000000 resetReason=power-on uptimeMs=12439066 fs=1118208/5193728 B vmHeapBytes=8369152
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM23
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 800x480)
- inventario /lib+/app: 78 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 187 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 4 | 11 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 308 | 327 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 14 | 10 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 502 | 62 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 820 | 387 | EXITED OK exit=0 |
| ErroresConTipo | **ASERCIONES** | 713 | 30 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 389 | 342 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 70 | 20 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 147 | 13 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (RV32IMAFC_ILP32F) |
| NatEstrecha | **IDENTICO** | 201 | 11 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (RV32IMAFC_ILP32F) |
| PinesPantalla | **ASERCIONES** | 160 | 20 | 12 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=12440932 fsUsed=1122304 vmHeapBytes=8369152 pila libre: run=10572 io=9040 tareaREPL=9040 heap del sistema, minimo libre=128248
- tras ThrowSinAtrapar: uptimeMs=12441566 fsUsed=1122304 vmHeapBytes=8369152 pila libre: run=13644 io=9040 tareaREPL=9040 heap del sistema, minimo libre=128248
- tras ThreadTrasMain: uptimeMs=12442566 fsUsed=1122304 vmHeapBytes=8369152 pila libre: run=10572 io=9040 tareaREPL=9040 heap del sistema, minimo libre=128248
- tras MachineId: uptimeMs=12443298 fsUsed=1122304 vmHeapBytes=8369152 pila libre: run=13644 io=9040 tareaREPL=9040 heap del sistema, minimo libre=128248
- tras GuiWinJson: uptimeMs=12445837 fsUsed=1126400 vmHeapBytes=8369152 pila libre: run=10572 io=8908 tareaREPL=8908 heap del sistema, minimo libre=122372
- tras GuiShot: uptimeMs=12448737 fsUsed=1134592 vmHeapBytes=8369152 pila libre: run=10572 io=8908 tareaREPL=8908 heap del sistema, minimo libre=122236
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.shot` (8718 B, crc d9978987) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.png`; antes del RUN: no existia
- tras ErroresConTipo: uptimeMs=12452703 fsUsed=1142784 vmHeapBytes=8369152 pila libre: run=12076 io=8908 tareaREPL=8908 heap del sistema, minimo libre=121888
- tras ErroresDeLaCarga: uptimeMs=12454368 fsUsed=1134592 vmHeapBytes=8369152 pila libre: run=10572 io=8908 tareaREPL=8908 heap del sistema, minimo libre=121888
- tras ErroresFueraDelBuffer: uptimeMs=12455287 fsUsed=1134592 vmHeapBytes=8369152 pila libre: run=10572 io=8908 tareaREPL=8908 heap del sistema, minimo libre=121888
- tras NatErrores: uptimeMs=12461276 fsUsed=1138688 vmHeapBytes=8369152 pila libre: run=10440 io=8908 tareaREPL=8908 heap del sistema, minimo libre=118856
- tras NatEstrecha: uptimeMs=12463086 fsUsed=1134592 vmHeapBytes=8369152 pila libre: run=10440 io=8908 tareaREPL=8908 heap del sistema, minimo libre=118856
- tras PinesPantalla: uptimeMs=12464515 fsUsed=1134592 vmHeapBytes=8369152 pila libre: run=10572 io=8908 tareaREPL=8908 heap del sistema, minimo libre=118856
- ejecutadas (con EXITED) 12 de 12 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/MathRango.mod | bpgenvm-c\build\tanda\MathRango\MathRango.mod | 1611 | 20879ea5 | ok |
| /app/ThrowSinAtrapar.mod | bpgenvm-c\build\tanda\ThrowSinAtrapar\ThrowSinAtrapar.mod | 295 | 7f318799 | ok |
| /app/ThreadTrasMain.mod | bpgenvm-c\build\tanda\ThreadTrasMain\ThreadTrasMain.mod | 532 | 8c5bcf3b | ok |
| /app/MachineId.mod | bpgenvm-c\build\tanda\MachineId\MachineId.mod | 452 | c713b04e | ok |
| /app/main.win | samples\formdemo\resources\main.win | 390 | 548edd67 | ok |
| /app/GuiWinJson.mod | bpgenvm-c\build\tanda\GuiWinJson\GuiWinJson.mod | 2041 | da986853 | ok |
| /app/GuiShot.mod | bpgenvm-c\build\tanda\GuiShot\GuiShot.mod | 1347 | 567b251c | ok |
| /app/ErroresConTipo.mod | bpgenvm-c\build\tanda\ErroresConTipo\ErroresConTipo.mod | 10833 | 50f98278 | ok (por trozos) |
| /app/ErroresDeLaCarga.mod | bpgenvm-c\build\tanda\ErroresDeLaCarga\ErroresDeLaCarga.mod | 2350 | f3b503fc | ok |
| /app/ErroresFueraDelBuffer.mod | bpgenvm-c\build\tanda\ErroresFueraDelBuffer\ErroresFueraDelBuffer.mod | 1389 | 7a99863a | ok |
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-RV32IMAFC_ILP32F\NatErrores.mod | 7195 | 9c66720d | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-RV32IMAFC_ILP32F\NatEstrecha.mod | 3254 | 86d2d68b | ok |
| /app/PinesPantalla.mod | bpgenvm-c\build\tanda\PinesPantalla\PinesPantalla.mod | 3709 | 89bc200b | ok |

notas de dependencias:

- la placa NO lleva la imagen compilada en el PC: imageCrc 612924a4, bpgenvm-c/esp32s31/build/bpvm_esp32s31.bin (15-12 20:44) da 34ced125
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

### Placa esp32p4 - E8F60AE0B380

- sello: boardName=`esp32p4` uniqueId=`E8F60AE0B380` serverName=`bpvm-esp32p4` serverBuild=`Dec 15 2026 17:21:30` version=`8.5` imageCrc=`66638358` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: OTRA: la compilada en el PC (bpgenvm-c/esp32p4/build/bpvm_esp32p4.bin (15-12 20:04)) da 0bdb5cce
- imagen: arch=243 variant=None cpuFreqHz=360000000 resetReason=software uptimeMs=160121 fs=729088/16777216 B vmHeapBytes=25145344
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM15
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 480x800)
- inventario /lib+/app: 39 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 192 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 10 | 11 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 315 | 327 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 20 | 10 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 738 | 67 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 667 | 386 | EXITED OK exit=0 |
| ErroresConTipo | **ASERCIONES** | 791 | 30 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 410 | 342 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 72 | 20 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 154 | 13 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (RV32IMAFC_ILP32F) |
| NatEstrecha | **IDENTICO** | 208 | 11 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (RV32IMAFC_ILP32F) |
| PinesPantalla | **ASERCIONES** | 100 | 20 | 7 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=162244 fsUsed=733184 vmHeapBytes=25145344 pila libre: run=13864 io=24996 tareaREPL=24996 heap del sistema, minimo libre=223816
- tras ThrowSinAtrapar: uptimeMs=162855 fsUsed=733184 vmHeapBytes=25145344 pila libre: run=14044 io=24996 tareaREPL=24996 heap del sistema, minimo libre=223816
- tras ThreadTrasMain: uptimeMs=163858 fsUsed=733184 vmHeapBytes=25145344 pila libre: run=14044 io=24996 tareaREPL=24996 heap del sistema, minimo libre=223668
- tras MachineId: uptimeMs=164673 fsUsed=733184 vmHeapBytes=25145344 pila libre: run=13784 io=24996 tareaREPL=24996 heap del sistema, minimo libre=223488
- tras GuiWinJson: uptimeMs=167767 fsUsed=733184 vmHeapBytes=25145344 pila libre: run=12744 io=24840 tareaREPL=24840 heap del sistema, minimo libre=213944
- tras GuiShot: uptimeMs=170481 fsUsed=741376 vmHeapBytes=25145344 pila libre: run=11660 io=24840 tareaREPL=24840 heap del sistema, minimo libre=213780
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE0B380\GuiShot.shot` (8243 B, crc cde419d3) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE0B380\GuiShot.png`; antes del RUN: no existia
- tras ErroresConTipo: uptimeMs=174848 fsUsed=737280 vmHeapBytes=25145344 pila libre: run=11660 io=24840 tareaREPL=24840 heap del sistema, minimo libre=213504
- tras ErroresDeLaCarga: uptimeMs=176418 fsUsed=729088 vmHeapBytes=25145344 pila libre: run=13460 io=24840 tareaREPL=24840 heap del sistema, minimo libre=213504
- tras ErroresFueraDelBuffer: uptimeMs=177613 fsUsed=729088 vmHeapBytes=25145344 pila libre: run=12604 io=24840 tareaREPL=24840 heap del sistema, minimo libre=213504
- tras NatErrores: uptimeMs=179474 fsUsed=733184 vmHeapBytes=25145344 pila libre: run=12604 io=24840 tareaREPL=24840 heap del sistema, minimo libre=210380
- tras NatEstrecha: uptimeMs=180864 fsUsed=729088 vmHeapBytes=25145344 pila libre: run=10428 io=24840 tareaREPL=24840 heap del sistema, minimo libre=210380
- tras PinesPantalla: uptimeMs=182523 fsUsed=729088 vmHeapBytes=25145344 pila libre: run=10428 io=24840 tareaREPL=24840 heap del sistema, minimo libre=210380
- ejecutadas (con EXITED) 12 de 12 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/MathRango.mod | bpgenvm-c\build\tanda\MathRango\MathRango.mod | 1611 | 20879ea5 | ok |
| /app/ThrowSinAtrapar.mod | bpgenvm-c\build\tanda\ThrowSinAtrapar\ThrowSinAtrapar.mod | 295 | 7f318799 | ok |
| /app/ThreadTrasMain.mod | bpgenvm-c\build\tanda\ThreadTrasMain\ThreadTrasMain.mod | 532 | 8c5bcf3b | ok |
| /app/MachineId.mod | bpgenvm-c\build\tanda\MachineId\MachineId.mod | 452 | c713b04e | ok |
| /app/main.win | samples\formdemo\resources\main.win | 390 | 548edd67 | ok |
| /app/GuiWinJson.mod | bpgenvm-c\build\tanda\GuiWinJson\GuiWinJson.mod | 2041 | da986853 | ok |
| /app/GuiShot.mod | bpgenvm-c\build\tanda\GuiShot\GuiShot.mod | 1347 | 567b251c | ok |
| /app/ErroresConTipo.mod | bpgenvm-c\build\tanda\ErroresConTipo\ErroresConTipo.mod | 10833 | 50f98278 | ok (por trozos) |
| /app/ErroresDeLaCarga.mod | bpgenvm-c\build\tanda\ErroresDeLaCarga\ErroresDeLaCarga.mod | 2350 | f3b503fc | ok |
| /app/ErroresFueraDelBuffer.mod | bpgenvm-c\build\tanda\ErroresFueraDelBuffer\ErroresFueraDelBuffer.mod | 1389 | 7a99863a | ok |
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-RV32IMAFC_ILP32F\NatErrores.mod | 7195 | 9c66720d | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-RV32IMAFC_ILP32F\NatEstrecha.mod | 3254 | 86d2d68b | ok |
| /app/PinesPantalla.mod | bpgenvm-c\build\tanda\PinesPantalla\PinesPantalla.mod | 3709 | 89bc200b | ok |

notas de dependencias:

- la placa NO lleva la imagen compilada en el PC: imageCrc 66638358, bpgenvm-c/esp32p4/build/bpvm_esp32p4.bin (15-12 20:04) da 0bdb5cce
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

| prueba | rp2350a@COM11 | esp32s31@COM23 | esp32p4@COM15 |
|---|---|---|---|
| MathRango | IDENTICO | IDENTICO | IDENTICO |
| ThrowSinAtrapar | IDENTICO | IDENTICO | IDENTICO |
| ThreadTrasMain | IDENTICO | IDENTICO | IDENTICO |
| MachineId | NO-PETA | NO-PETA | NO-PETA |
| GuiWinJson | SALTADA | IDENTICO | IDENTICO |
| GuiShot | SALTADA | NO-PETA | NO-PETA |
| ErroresConTipo | ASERCIONES | ASERCIONES | ASERCIONES |
| ErroresDeLaCarga | ASERCIONES | ASERCIONES | ASERCIONES |
| ErroresFueraDelBuffer | ASERCIONES | ASERCIONES | ASERCIONES |
| NatErrores | IDENTICO | IDENTICO | IDENTICO |
| NatEstrecha | IDENTICO | IDENTICO | IDENTICO |
| PinesPantalla | ASERCIONES | ASERCIONES | ASERCIONES |

SALTADA: GuiWinJson en rp2350a@COM11: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: GuiShot en rp2350a@COM11: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
NECESITA OJOS: GuiShot en esp32s31@COM23: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.png  
NECESITA OJOS: GuiShot en esp32p4@COM15: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE0B380\GuiShot.png  


## Tanda 2026-12-15 21:09:27

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7_pio_i2c.json` (1 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-15 16:31:52) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-15 19:47:12) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (rp2350a@COM11)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| PioI2cContrato | PioI2cContrato | c75238eb | 6251 | ok | 0 | 96 | 75 |

### Placa rp2350a - 16DC4045D878A3DD

- sello: boardName=`rp2350a` uniqueId=`16DC4045D878A3DD` serverName=`bpvm-pico` serverBuild=`Dec 15 2026 17:20:45` version=`8.5` imageCrc=`aec8303a` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS", "BOOTSEL"]
- imagen: la COMPILADA en el PC: bpgenvm-c/pico/build/bpvm_pico.elf (15-12 19:53)
- imagen: arch=40 variant=A cpuFreqHz=150000000 resetReason=reinicio pedido uptimeMs=3775172 fs=327680/1048576 B vmHeapBytes=285152
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM11
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 52 ficheros en /lib+/app, omitidos=1

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| PioI2cContrato | **PETA** | 712 | 96 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.RuntimeError: derailed heap (internal VM failure)) en PioI2cContrato.bp:27 < PioI2cContrato.bp:157 < PioI2cContrato.bp:211 |

- tras PioI2cContrato: uptimeMs=3777551 fsUsed=327680 vmHeapBytes=285152 pila libre: run=10896 io=8912 tareaREPL=8912 heap del sistema, minimo libre=6352
<details><summary>PioI2cContrato: cola del stderr del host</summary>

```
la t0: rango [507904..508100) = 49 palabras, 13 son refs al heap
[gc] vivo=8680 liberado=30648 heap=[83840..123168) freelist=si
[gc] reservas: de_lista=2474 de_bump=662 astilla=1
[gc] libres: 7 huecos, 30648 B en total, el mayor 13224 | altas=2512
[bpvm] GC: bump 123168 -> 123168 (recupera 0 B, tope 53534, heap 83840..501280)
[bpvm] pila: el main llegó a 760 de 16384 B
[bpvm] hilos: 0 arrancados, como mucho 1 a la vez (el main incluido)
[bpvm] mutex: 1 creados, la tabla llegó a 1
[bpvm] fin de RUN: la memoria del programa vuelve a su sitio (0 bloques sin liberar; plataforma: 9 vivos)

```
</details>

- ejecutadas (con EXITED) 1 de 1 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/PioI2cContrato.mod | bpgenvm-c\build\tanda\PioI2cContrato\PioI2cContrato.mod | 6251 | c75238eb | ok (por trozos) |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia I2c: en la zona de packs (pack:Stdlib/I2c.mod, crc igual): se ejecuta XIP, no se sube
- dependencia modPio: en la zona de packs (pack:Stdlib/modPio.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Spi: en la zona de packs (pack:Stdlib/Spi.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Uart: en la zona de packs (pack:Stdlib/Uart.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Gpio: en la zona de packs (pack:Stdlib/Gpio.mod, crc igual): se ejecuta XIP, no se sube
- dependencia IO: en la zona de packs (pack:Stdlib/IO.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados

### Matriz pruebas x placas

| prueba | rp2350a@COM11 |
|---|---|
| PioI2cContrato | PETA |



## Tanda 2026-12-15 21:32:51

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7_pio_i2c.json` (1 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-15 16:31:52) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-15 19:47:12) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (rp2350a@COM11)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| PioI2cContrato | PioI2cContrato | c75238eb | 6251 | ok | 0 | 88 | 75 |

### Placa rp2350a - 16DC4045D878A3DD

- sello: boardName=`rp2350a` uniqueId=`16DC4045D878A3DD` serverName=`bpvm-pico` serverBuild=`Dec 15 2026 17:20:45` version=`8.5` imageCrc=`9bddf359` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS", "BOOTSEL"]
- imagen: la COMPILADA en el PC: bpgenvm-c/pico/build/bpvm_pico.elf (15-12 21:31)
- imagen: arch=40 variant=A cpuFreqHz=150000000 resetReason=reinicio pedido uptimeMs=22437 fs=344064/1048576 B vmHeapBytes=252384
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM11
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 57 ficheros en /lib+/app, omitidos=1

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| PioI2cContrato | **ASERCIONES** | 734 | 88 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras PioI2cContrato: uptimeMs=24885 fsUsed=352256 vmHeapBytes=252384 pila libre: run=12520 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- ejecutadas (con EXITED) 1 de 1 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/PioI2cContrato.mod | bpgenvm-c\build\tanda\PioI2cContrato\PioI2cContrato.mod | 6251 | c75238eb | ok (por trozos) |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia I2c: en la zona de packs (pack:Stdlib/I2c.mod, crc igual): se ejecuta XIP, no se sube
- dependencia modPio: en la zona de packs (pack:Stdlib/modPio.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Spi: en la zona de packs (pack:Stdlib/Spi.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Uart: en la zona de packs (pack:Stdlib/Uart.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Gpio: en la zona de packs (pack:Stdlib/Gpio.mod, crc igual): se ejecuta XIP, no se sube
- dependencia IO: en la zona de packs (pack:Stdlib/IO.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados

### Matriz pruebas x placas

| prueba | rp2350a@COM11 |
|---|---|
| PioI2cContrato | ASERCIONES |



## Tanda 2026-12-15 21:33:06

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7.json` (12 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-15 16:31:52) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-15 19:47:12) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (rp2350a@COM11)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 11 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 10 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 331 | 3 |
| MachineId | MachineId | c713b04e | 452 | ok | 0 | 12 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 68 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 389 | 8 |
| ErroresConTipo | ErroresConTipo | 50f98278 | 10833 | ok | 0 | 32 | 48 |
| ErroresDeLaCarga | ErroresDeLaCarga | f3b503fc | 2350 | ok | 0 | 340 | 9 |
| ErroresFueraDelBuffer | ErroresFueraDelBuffer | 7a99863a | 1389 | ok | 0 | 18 | 5 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 13 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 10 | 23 |
| PinesPantalla | PinesPantalla | 89bc200b | 3709 | ok | 0 | 19 | 3 |

### Placa rp2350a - 16DC4045D878A3DD

- sello: boardName=`rp2350a` uniqueId=`16DC4045D878A3DD` serverName=`bpvm-pico` serverBuild=`Dec 15 2026 17:20:45` version=`8.5` imageCrc=`9bddf359` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS", "BOOTSEL"]
- imagen: la COMPILADA en el PC: bpgenvm-c/pico/build/bpvm_pico.elf (15-12 21:31)
- imagen: arch=40 variant=A cpuFreqHz=150000000 resetReason=reinicio pedido uptimeMs=42316 fs=344064/1048576 B vmHeapBytes=252384
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM11
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 57 ficheros en /lib+/app, omitidos=1

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 23 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 199 | 10 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 308 | 331 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 9 | 12 | EXITED OK exit=0 |
| GuiWinJson | **SALTADA** | - | 68 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| GuiShot | **SALTADA** | - | 389 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| ErroresConTipo | **ASERCIONES** | 712 | 32 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 455 | 340 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 35 | 18 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 44 | 13 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (ARMV8M_MAIN_SOFTFP) |
| NatEstrecha | **IDENTICO** | 53 | 10 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (ARMV8M_MAIN_SOFTFP) |
| PinesPantalla | **ASERCIONES** | 18 | 19 | 1 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=43173 fsUsed=348160 vmHeapBytes=252384 pila libre: run=12520 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras ThrowSinAtrapar: uptimeMs=43955 fsUsed=348160 vmHeapBytes=252384 pila libre: run=12520 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras ThreadTrasMain: uptimeMs=44709 fsUsed=348160 vmHeapBytes=252384 pila libre: run=12520 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras MachineId: uptimeMs=45201 fsUsed=348160 vmHeapBytes=252384 pila libre: run=12520 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras ErroresConTipo: uptimeMs=47310 fsUsed=356352 vmHeapBytes=252384 pila libre: run=12472 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras ErroresDeLaCarga: uptimeMs=48372 fsUsed=348160 vmHeapBytes=252384 pila libre: run=12472 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras ErroresFueraDelBuffer: uptimeMs=48892 fsUsed=348160 vmHeapBytes=252384 pila libre: run=12472 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- tras NatErrores: uptimeMs=50397 fsUsed=352256 vmHeapBytes=252384 pila libre: run=10896 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6352
- tras NatEstrecha: uptimeMs=51499 fsUsed=348160 vmHeapBytes=252384 pila libre: run=10896 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6352
- tras PinesPantalla: uptimeMs=52174 fsUsed=348160 vmHeapBytes=252384 pila libre: run=12472 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6352
- ejecutadas (con EXITED) 10 de 12 listadas; no terminaron 0; saltadas 2; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/MathRango.mod | bpgenvm-c\build\tanda\MathRango\MathRango.mod | 1611 | 20879ea5 | ok |
| /app/ThrowSinAtrapar.mod | bpgenvm-c\build\tanda\ThrowSinAtrapar\ThrowSinAtrapar.mod | 295 | 7f318799 | ok |
| /app/ThreadTrasMain.mod | bpgenvm-c\build\tanda\ThreadTrasMain\ThreadTrasMain.mod | 532 | 8c5bcf3b | ok |
| /app/MachineId.mod | bpgenvm-c\build\tanda\MachineId\MachineId.mod | 452 | c713b04e | ok |
| /app/ErroresConTipo.mod | bpgenvm-c\build\tanda\ErroresConTipo\ErroresConTipo.mod | 10833 | 50f98278 | ok (por trozos) |
| /app/ErroresDeLaCarga.mod | bpgenvm-c\build\tanda\ErroresDeLaCarga\ErroresDeLaCarga.mod | 2350 | f3b503fc | ok |
| /app/ErroresFueraDelBuffer.mod | bpgenvm-c\build\tanda\ErroresFueraDelBuffer\ErroresFueraDelBuffer.mod | 1389 | 7a99863a | ok |
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-ARMV8M_MAIN_SOFTFP\NatErrores.mod | 6631 | ea701218 | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-ARMV8M_MAIN_SOFTFP\NatEstrecha.mod | 3014 | 938817bb | ok |
| /app/PinesPantalla.mod | bpgenvm-c\build\tanda\PinesPantalla\PinesPantalla.mod | 3709 | 89bc200b | ok |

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

### Matriz pruebas x placas

| prueba | rp2350a@COM11 |
|---|---|
| MathRango | IDENTICO |
| ThrowSinAtrapar | IDENTICO |
| ThreadTrasMain | IDENTICO |
| MachineId | NO-PETA |
| GuiWinJson | SALTADA |
| GuiShot | SALTADA |
| ErroresConTipo | ASERCIONES |
| ErroresDeLaCarga | ASERCIONES |
| ErroresFueraDelBuffer | ASERCIONES |
| NatErrores | IDENTICO |
| NatEstrecha | IDENTICO |
| PinesPantalla | ASERCIONES |

SALTADA: GuiWinJson en rp2350a@COM11: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: GuiShot en rp2350a@COM11: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  


## Tanda 2026-12-15 21:44:42

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7_pio_spi.json` (1 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-15 16:31:52) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-15 19:47:12) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (rp2350a@COM11)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| PioSpiContrato | PioSpiContrato | 7a4ffe8b | 6696 | ok | 0 | 89 | 209 |

### Placa rp2350a - 16DC4045D878A3DD

- sello: boardName=`rp2350a` uniqueId=`16DC4045D878A3DD` serverName=`bpvm-pico` serverBuild=`Dec 15 2026 17:20:45` version=`8.5` imageCrc=`9bddf359` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS", "BOOTSEL"]
- imagen: la COMPILADA en el PC: bpgenvm-c/pico/build/bpvm_pico.elf (15-12 21:31)
- imagen: arch=40 variant=A cpuFreqHz=150000000 resetReason=reinicio pedido uptimeMs=655759 fs=344064/1048576 B vmHeapBytes=252384
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM11
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 57 ficheros en /lib+/app, omitidos=1

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| PioSpiContrato | **ASERCIONES** | 498 | 89 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras PioSpiContrato: uptimeMs=658050 fsUsed=344064 vmHeapBytes=252384 pila libre: run=12784 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- ejecutadas (con EXITED) 1 de 1 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/PioSpiContrato.mod | bpgenvm-c\build\tanda\PioSpiContrato\PioSpiContrato.mod | 6696 | 7a4ffe8b | ok (por trozos) |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Spi: en la zona de packs (pack:Stdlib/Spi.mod, crc igual): se ejecuta XIP, no se sube
- dependencia modPio: en la zona de packs (pack:Stdlib/modPio.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Gpio: en la zona de packs (pack:Stdlib/Gpio.mod, crc igual): se ejecuta XIP, no se sube
- dependencia I2c: en la zona de packs (pack:Stdlib/I2c.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Uart: en la zona de packs (pack:Stdlib/Uart.mod, crc igual): se ejecuta XIP, no se sube
- dependencia IO: en la zona de packs (pack:Stdlib/IO.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados

### Matriz pruebas x placas

| prueba | rp2350a@COM11 |
|---|---|
| PioSpiContrato | ASERCIONES |



## Tanda 2026-12-15 21:48:51

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7_i2c_pico.json` (1 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-15 16:31:52) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-15 19:47:12) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (rp2350a@COM11)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| I2cContrato | I2cContrato | 6e7aef62 | 6160 | ok | 0 | 23 | 74 |

### Placa rp2350a - 16DC4045D878A3DD

- sello: boardName=`rp2350a` uniqueId=`16DC4045D878A3DD` serverName=`bpvm-pico` serverBuild=`Dec 15 2026 17:20:45` version=`8.5` imageCrc=`9bddf359` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS", "BOOTSEL"]
- imagen: la COMPILADA en el PC: bpgenvm-c/pico/build/bpvm_pico.elf (15-12 21:31)
- imagen: arch=40 variant=A cpuFreqHz=150000000 resetReason=reinicio pedido uptimeMs=904503 fs=335872/1048576 B vmHeapBytes=252384
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM11
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 56 ficheros en /lib+/app, omitidos=1

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| I2cContrato | **ASERCIONES** | 886 | 23 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras I2cContrato: uptimeMs=906863 fsUsed=335872 vmHeapBytes=252384 pila libre: run=12656 io=8920 tareaREPL=8920 heap del sistema, minimo libre=6632
- ejecutadas (con EXITED) 1 de 1 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/I2cContrato.mod | bpgenvm-c\build\tanda\I2cContrato\I2cContrato.mod | 6160 | 6e7aef62 | ok (por trozos) |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia I2c: en la zona de packs (pack:Stdlib/I2c.mod, crc igual): se ejecuta XIP, no se sube
- dependencia modSoftI2C: en la zona de packs (pack:Stdlib/modSoftI2C.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados

### Matriz pruebas x placas

| prueba | rp2350a@COM11 |
|---|---|
| I2cContrato | ASERCIONES |


