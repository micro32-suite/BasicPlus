# Tandas T1 — las placas conducidas

## Tanda 2026-12-16 07:03:12

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7.json` (12 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-15 16:31:52) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-15 19:47:12) - sabor `v2-gui1-lvgl0`
- placas conectadas: 2 (esp32s31@COM23, esp32p4@COM15)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 394 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 10 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 340 | 3 |
| MachineId | MachineId | c713b04e | 452 | ok | 0 | 13 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 69 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 379 | 8 |
| ErroresConTipo | ErroresConTipo | 50f98278 | 10833 | ok | 0 | 30 | 48 |
| ErroresDeLaCarga | ErroresDeLaCarga | f3b503fc | 2350 | ok | 0 | 340 | 9 |
| ErroresFueraDelBuffer | ErroresFueraDelBuffer | 7a99863a | 1389 | ok | 0 | 16 | 5 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 15 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 14 | 23 |
| PinesPantalla | PinesPantalla | 89bc200b | 3709 | ok | 0 | 19 | 3 |

### Placa esp32s31 - 1C2904FFFED0

- sello: boardName=`esp32s31` uniqueId=`1C2904FFFED0` serverName=`bpvm-esp32s31` serverBuild=`Dec 15 2026 17:20:50` version=`8.5` imageCrc=`1f4b05a2` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/esp32s31/build/bpvm_esp32s31.bin (16-12 06:55)
- imagen: arch=243 variant=None cpuFreqHz=320000000 resetReason=power-on uptimeMs=199267 fs=1138688/5193728 B vmHeapBytes=8369152
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM23
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 800x480)
- inventario /lib+/app: 81 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 187 | 394 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 4 | 10 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 305 | 340 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 15 | 13 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 504 | 69 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 835 | 378 | EXITED OK exit=0 |
| ErroresConTipo | **ASERCIONES** | 649 | 30 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 576 | 340 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 67 | 16 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 150 | 15 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (RV32IMAFC_ILP32F) |
| NatEstrecha | **IDENTICO** | 201 | 14 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (RV32IMAFC_ILP32F) |
| PinesPantalla | **ASERCIONES** | 161 | 19 | 12 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=201202 fsUsed=1142784 vmHeapBytes=8369152 pila libre: run=10608 io=9040 tareaREPL=9040 heap del sistema, minimo libre=132424
- tras ThrowSinAtrapar: uptimeMs=201899 fsUsed=1142784 vmHeapBytes=8369152 pila libre: run=10608 io=9040 tareaREPL=9040 heap del sistema, minimo libre=132424
- tras ThreadTrasMain: uptimeMs=203337 fsUsed=1142784 vmHeapBytes=8369152 pila libre: run=13208 io=9040 tareaREPL=9040 heap del sistema, minimo libre=132424
- tras MachineId: uptimeMs=204071 fsUsed=1142784 vmHeapBytes=8369152 pila libre: run=10608 io=9040 tareaREPL=9040 heap del sistema, minimo libre=132424
- tras GuiWinJson: uptimeMs=206724 fsUsed=1146880 vmHeapBytes=8369152 pila libre: run=10608 io=8908 tareaREPL=8908 heap del sistema, minimo libre=122664
- tras GuiShot: uptimeMs=209642 fsUsed=1155072 vmHeapBytes=8369152 pila libre: run=10608 io=8908 tareaREPL=8908 heap del sistema, minimo libre=122548
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.shot` (8718 B, crc d9978987) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.png`; antes del RUN: no existia
- tras ErroresConTipo: uptimeMs=213796 fsUsed=1163264 vmHeapBytes=8369152 pila libre: run=10608 io=8908 tareaREPL=8908 heap del sistema, minimo libre=122200
- tras ErroresDeLaCarga: uptimeMs=215498 fsUsed=1155072 vmHeapBytes=8369152 pila libre: run=10608 io=8908 tareaREPL=8908 heap del sistema, minimo libre=122200
- tras ErroresFueraDelBuffer: uptimeMs=216382 fsUsed=1155072 vmHeapBytes=8369152 pila libre: run=10608 io=8908 tareaREPL=8908 heap del sistema, minimo libre=122200
- tras NatErrores: uptimeMs=222635 fsUsed=1159168 vmHeapBytes=8369152 pila libre: run=10476 io=8908 tareaREPL=8908 heap del sistema, minimo libre=119228
- tras NatEstrecha: uptimeMs=224387 fsUsed=1155072 vmHeapBytes=8369152 pila libre: run=10476 io=8908 tareaREPL=8908 heap del sistema, minimo libre=119228
- tras PinesPantalla: uptimeMs=225788 fsUsed=1155072 vmHeapBytes=8369152 pila libre: run=10476 io=8908 tareaREPL=8908 heap del sistema, minimo libre=119228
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

- sello: boardName=`esp32p4` uniqueId=`E8F60AE0B380` serverName=`bpvm-esp32p4` serverBuild=`Dec 15 2026 17:21:30` version=`8.5` imageCrc=`f18b7eba` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/esp32p4/build/bpvm_esp32p4.bin (16-12 06:55)
- imagen: arch=243 variant=None cpuFreqHz=360000000 resetReason=power-on uptimeMs=201015 fs=729088/16777216 B vmHeapBytes=25145344
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM15
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 480x800)
- inventario /lib+/app: 39 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 193 | 394 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 11 | 10 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 312 | 340 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 21 | 13 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 740 | 62 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 657 | 391 | EXITED OK exit=0 |
| ErroresConTipo | **ASERCIONES** | 661 | 30 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 797 | 340 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 72 | 16 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 153 | 15 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (RV32IMAFC_ILP32F) |
| NatEstrecha | **IDENTICO** | 208 | 14 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (RV32IMAFC_ILP32F) |
| PinesPantalla | **ASERCIONES** | 100 | 19 | 7 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=202664 fsUsed=733184 vmHeapBytes=25145344 pila libre: run=13204 io=24864 tareaREPL=24864 heap del sistema, minimo libre=218468
- tras ThrowSinAtrapar: uptimeMs=203336 fsUsed=733184 vmHeapBytes=25145344 pila libre: run=10608 io=24864 tareaREPL=24864 heap del sistema, minimo libre=218468
- tras ThreadTrasMain: uptimeMs=204385 fsUsed=733184 vmHeapBytes=25145344 pila libre: run=10608 io=24864 tareaREPL=24864 heap del sistema, minimo libre=218468
- tras MachineId: uptimeMs=205536 fsUsed=733184 vmHeapBytes=25145344 pila libre: run=10608 io=24864 tareaREPL=24864 heap del sistema, minimo libre=218468
- tras GuiWinJson: uptimeMs=208572 fsUsed=737280 vmHeapBytes=25145344 pila libre: run=10608 io=24708 tareaREPL=24708 heap del sistema, minimo libre=213944
- tras GuiShot: uptimeMs=211359 fsUsed=745472 vmHeapBytes=25145344 pila libre: run=10608 io=24708 tareaREPL=24708 heap del sistema, minimo libre=213780
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE0B380\GuiShot.shot` (8243 B, crc cde419d3) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE0B380\GuiShot.png`; antes del RUN: no existia
- tras ErroresConTipo: uptimeMs=215778 fsUsed=753664 vmHeapBytes=25145344 pila libre: run=10608 io=24708 tareaREPL=24708 heap del sistema, minimo libre=213504
- tras ErroresDeLaCarga: uptimeMs=217997 fsUsed=745472 vmHeapBytes=25145344 pila libre: run=10560 io=24708 tareaREPL=24708 heap del sistema, minimo libre=213504
- tras ErroresFueraDelBuffer: uptimeMs=218864 fsUsed=745472 vmHeapBytes=25145344 pila libre: run=10560 io=24708 tareaREPL=24708 heap del sistema, minimo libre=213504
- tras NatErrores: uptimeMs=221000 fsUsed=749568 vmHeapBytes=25145344 pila libre: run=10428 io=24708 tareaREPL=24708 heap del sistema, minimo libre=210380
- tras NatEstrecha: uptimeMs=222752 fsUsed=745472 vmHeapBytes=25145344 pila libre: run=10428 io=24708 tareaREPL=24708 heap del sistema, minimo libre=210380
- tras PinesPantalla: uptimeMs=224287 fsUsed=745472 vmHeapBytes=25145344 pila libre: run=10428 io=24708 tareaREPL=24708 heap del sistema, minimo libre=210380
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

| prueba | esp32s31@COM23 | esp32p4@COM15 |
|---|---|---|
| MathRango | IDENTICO | IDENTICO |
| ThrowSinAtrapar | IDENTICO | IDENTICO |
| ThreadTrasMain | IDENTICO | IDENTICO |
| MachineId | NO-PETA | NO-PETA |
| GuiWinJson | IDENTICO | IDENTICO |
| GuiShot | NO-PETA | NO-PETA |
| ErroresConTipo | ASERCIONES | ASERCIONES |
| ErroresDeLaCarga | ASERCIONES | ASERCIONES |
| ErroresFueraDelBuffer | ASERCIONES | ASERCIONES |
| NatErrores | IDENTICO | IDENTICO |
| NatEstrecha | IDENTICO | IDENTICO |
| PinesPantalla | ASERCIONES | ASERCIONES |

NECESITA OJOS: GuiShot en esp32s31@COM23: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.png  
NECESITA OJOS: GuiShot en esp32p4@COM15: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE0B380\GuiShot.png  


## Tanda 2026-12-16 16:19:29

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7.json` (12 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-16 09:26:56) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-16 09:27:19) - sabor `v2-gui1-lvgl0`
- placas conectadas: 2 (esp32s3@COM9, esp32c3@COM3)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 11 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 20 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 315 | 3 |
| MachineId | MachineId | c713b04e | 452 | ok | 0 | 14 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 68 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 385 | 8 |
| ErroresConTipo | ErroresConTipo | 50f98278 | 10833 | ok | 0 | 32 | 48 |
| ErroresDeLaCarga | ErroresDeLaCarga | f3b503fc | 2350 | ok | 0 | 325 | 9 |
| ErroresFueraDelBuffer | ErroresFueraDelBuffer | 7a99863a | 1389 | ok | 0 | 19 | 5 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 12 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 10 | 23 |
| PinesPantalla | PinesPantalla | 89bc200b | 3709 | ok | 0 | 19 | 3 |

### Placa esp32s3 - 98A316E6EE90

- sello: boardName=`esp32s3` uniqueId=`98A316E6EE90` serverName=`bpvm-esp32` serverBuild=`Dec 16 2026 10:17:37` version=`8.5` imageCrc=`364ededc` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/esp32/build/bpvm_esp32.bin (16-12 10:17)
- imagen: arch=94 variant=None cpuFreqHz=160000000 resetReason=power-on uptimeMs=175184 fs=204800/9199616 B vmHeapBytes=7844864
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM9
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 26 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 191 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 11 | 20 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 315 | 315 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 19 | 14 | EXITED OK exit=0 |
| GuiWinJson | **SALTADA** | - | 68 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| GuiShot | **SALTADA** | - | 385 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| ErroresConTipo | **ASERCIONES** | 662 | 32 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 426 | 325 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 70 | 19 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **SALTADA** | - | 12 | prueba de AOT y esta placa no tiene receta (aotReceta vacia en su INFO: x86 o Xtensa): aqui el codigo nativo no se puede probar |
| NatEstrecha | **SALTADA** | - | 10 | prueba de AOT y esta placa no tiene receta (aotReceta vacia en su INFO: x86 o Xtensa): aqui el codigo nativo no se puede probar |
| PinesPantalla | **ASERCIONES** | 33 | 19 | 1 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=176773 fsUsed=208896 vmHeapBytes=7844864 pila libre: run=12772 io=8528 tareaREPL=8528 heap del sistema, minimo libre=52972
- tras ThrowSinAtrapar: uptimeMs=177416 fsUsed=208896 vmHeapBytes=7844864 pila libre: run=12772 io=8528 tareaREPL=8528 heap del sistema, minimo libre=52972
- tras ThreadTrasMain: uptimeMs=178430 fsUsed=208896 vmHeapBytes=7844864 pila libre: run=12780 io=8528 tareaREPL=8528 heap del sistema, minimo libre=52972
- tras MachineId: uptimeMs=179231 fsUsed=208896 vmHeapBytes=7844864 pila libre: run=12772 io=8496 tareaREPL=8496 heap del sistema, minimo libre=52972
- tras ErroresConTipo: uptimeMs=183283 fsUsed=217088 vmHeapBytes=7844864 pila libre: run=11764 io=8496 tareaREPL=8496 heap del sistema, minimo libre=48140
- tras ErroresDeLaCarga: uptimeMs=184986 fsUsed=208896 vmHeapBytes=7844864 pila libre: run=10708 io=8496 tareaREPL=8496 heap del sistema, minimo libre=48140
- tras ErroresFueraDelBuffer: uptimeMs=186113 fsUsed=208896 vmHeapBytes=7844864 pila libre: run=10708 io=8496 tareaREPL=8496 heap del sistema, minimo libre=48140
- tras PinesPantalla: uptimeMs=187733 fsUsed=208896 vmHeapBytes=7844864 pila libre: run=10708 io=8496 tareaREPL=8496 heap del sistema, minimo libre=48140
- ejecutadas (con EXITED) 8 de 12 listadas; no terminaron 0; saltadas 4; no llegaron a arrancar 0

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

### Placa esp32c3 - E072A1214078

- sello: boardName=`esp32c3` uniqueId=`E072A1214078` serverName=`bpvm-esp32c3` serverBuild=`Dec 16 2026 10:18:14` version=`8.5` imageCrc=`d56ae610` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/esp32c3/build/bpvm_esp32c3.bin (16-12 10:18)
- imagen: arch=243 variant=None cpuFreqHz=160000000 resetReason=USB uptimeMs=181696 fs=94208/1523712 B vmHeapBytes=98304
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM3
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 5 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 8 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 6 | 20 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 313 | 315 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 5 | 14 | EXITED OK exit=0 |
| GuiWinJson | **SALTADA** | - | 68 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| GuiShot | **SALTADA** | - | 385 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| ErroresConTipo | **ASERCIONES** | 230 | 32 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 376 | 325 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 109 | 19 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 33 | 12 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (RV32IMC_ILP32) |
| NatEstrecha | **IDENTICO** | 33 | 10 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (RV32IMC_ILP32) |
| PinesPantalla | **ASERCIONES** | 16 | 19 | 1 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=182416 fsUsed=98304 vmHeapBytes=98304 pila libre: run=8528 io=9136 tareaREPL=9136 heap del sistema, minimo libre=83456
- tras ThrowSinAtrapar: uptimeMs=182961 fsUsed=98304 vmHeapBytes=98304 pila libre: run=8528 io=9136 tareaREPL=9136 heap del sistema, minimo libre=83456
- tras ThreadTrasMain: uptimeMs=183829 fsUsed=98304 vmHeapBytes=98304 pila libre: run=8528 io=9136 tareaREPL=9136 heap del sistema, minimo libre=83456
- tras MachineId: uptimeMs=184430 fsUsed=98304 vmHeapBytes=98304 pila libre: run=8528 io=9136 tareaREPL=9136 heap del sistema, minimo libre=83456
- tras ErroresConTipo: uptimeMs=185613 fsUsed=106496 vmHeapBytes=98304 pila libre: run=8060 io=9136 tareaREPL=9136 heap del sistema, minimo libre=78044
- tras ErroresDeLaCarga: uptimeMs=186498 fsUsed=98304 vmHeapBytes=98304 pila libre: run=6552 io=9136 tareaREPL=9136 heap del sistema, minimo libre=78044
- tras ErroresFueraDelBuffer: uptimeMs=186997 fsUsed=98304 vmHeapBytes=98304 pila libre: run=6552 io=9136 tareaREPL=9136 heap del sistema, minimo libre=78044
- tras NatErrores: uptimeMs=190647 fsUsed=102400 vmHeapBytes=98304 pila libre: run=6552 io=9136 tareaREPL=9136 heap del sistema, minimo libre=78044
- tras NatEstrecha: uptimeMs=191451 fsUsed=98304 vmHeapBytes=98304 pila libre: run=6552 io=9136 tareaREPL=9136 heap del sistema, minimo libre=78044
- tras PinesPantalla: uptimeMs=192007 fsUsed=98304 vmHeapBytes=98304 pila libre: run=6552 io=9136 tareaREPL=9136 heap del sistema, minimo libre=78044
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
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-RV32IMC_ILP32\NatErrores.mod | 7099 | 0909b701 | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-RV32IMC_ILP32\NatEstrecha.mod | 3254 | 017f9538 | ok |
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

| prueba | esp32s3@COM9 | esp32c3@COM3 |
|---|---|---|
| MathRango | IDENTICO | IDENTICO |
| ThrowSinAtrapar | IDENTICO | IDENTICO |
| ThreadTrasMain | IDENTICO | IDENTICO |
| MachineId | NO-PETA | NO-PETA |
| GuiWinJson | SALTADA | SALTADA |
| GuiShot | SALTADA | SALTADA |
| ErroresConTipo | ASERCIONES | ASERCIONES |
| ErroresDeLaCarga | ASERCIONES | ASERCIONES |
| ErroresFueraDelBuffer | ASERCIONES | ASERCIONES |
| NatErrores | SALTADA | IDENTICO |
| NatEstrecha | SALTADA | IDENTICO |
| PinesPantalla | ASERCIONES | ASERCIONES |

SALTADA: GuiWinJson en esp32s3@COM9: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: GuiShot en esp32s3@COM9: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: NatErrores en esp32s3@COM9: prueba de AOT y esta placa no tiene receta (aotReceta vacia en su INFO: x86 o Xtensa): aqui el codigo nativo no se puede probar  
SALTADA: NatEstrecha en esp32s3@COM9: prueba de AOT y esta placa no tiene receta (aotReceta vacia en su INFO: x86 o Xtensa): aqui el codigo nativo no se puede probar  
SALTADA: GuiWinJson en esp32c3@COM3: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: GuiShot en esp32c3@COM3: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  


## Tanda 2026-12-16 16:21:41

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7.json` (12 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-16 09:26:56) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-16 09:27:19) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (stm32u575@COM5)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 11 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 10 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 335 | 3 |
| MachineId | MachineId | c713b04e | 452 | ok | 0 | 11 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 61 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 385 | 8 |
| ErroresConTipo | ErroresConTipo | 50f98278 | 10833 | ok | 0 | 30 | 48 |
| ErroresDeLaCarga | ErroresDeLaCarga | f3b503fc | 2350 | ok | 0 | 334 | 9 |
| ErroresFueraDelBuffer | ErroresFueraDelBuffer | 7a99863a | 1389 | ok | 0 | 17 | 5 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 16 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 10 | 23 |
| PinesPantalla | PinesPantalla | 89bc200b | 3709 | ok | 0 | 23 | 3 |

### Placa stm32u575 - 203436414230500D00350041

- sello: boardName=`stm32u575` uniqueId=`203436414230500D00350041` serverName=`bpvm-stm32` serverBuild=`Dec 16 2026 10:15:33` version=`8.5` imageCrc=`fbe01bba` capacidades=["META", "FILES", "TERMINAL", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/stm32/Nucleo_u575b/Nucleo_u575b/Debug/Nucleo_u575b.elf (16-12 10:15)
- imagen: arch=40 variant=None cpuFreqHz=160000000 resetReason=software uptimeMs=28396 fs=401408/516096 B vmHeapBytes=507904
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM5
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 22 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 196 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 7 | 10 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 311 | 335 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 23 | 11 | EXITED OK exit=0 |
| GuiWinJson | **SALTADA** | - | 61 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| GuiShot | **SALTADA** | - | 385 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| ErroresConTipo | **ASERCIONES** | 687 | 30 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 415 | 334 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 66 | 17 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 159 | 16 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (ARMV8M_MAIN_SOFTFP) |
| NatEstrecha | **IDENTICO** | 211 | 10 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (ARMV8M_MAIN_SOFTFP) |
| PinesPantalla | **ASERCIONES** | 40 | 23 | 1 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=29548 fsUsed=409600 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThrowSinAtrapar: uptimeMs=30200 fsUsed=409600 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThreadTrasMain: uptimeMs=31181 fsUsed=409600 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras MachineId: uptimeMs=31700 fsUsed=409600 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ErroresConTipo: uptimeMs=34554 fsUsed=417792 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ErroresDeLaCarga: uptimeMs=35741 fsUsed=409600 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ErroresFueraDelBuffer: uptimeMs=36341 fsUsed=409600 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras NatErrores: uptimeMs=38365 fsUsed=409600 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras NatEstrecha: uptimeMs=39688 fsUsed=409600 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras PinesPantalla: uptimeMs=40665 fsUsed=409600 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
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

| prueba | stm32u575@COM5 |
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

SALTADA: GuiWinJson en stm32u575@COM5: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: GuiShot en stm32u575@COM5: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  


## Tanda 2026-12-16 16:41:49

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7.json` (12 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-16 09:26:56) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-16 09:27:19) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (stm32u5g9@COM12)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 18 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 23 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 315 | 3 |
| MachineId | MachineId | c713b04e | 452 | ok | 0 | 13 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 63 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 387 | 8 |
| ErroresConTipo | ErroresConTipo | 50f98278 | 10833 | ok | 0 | 32 | 48 |
| ErroresDeLaCarga | ErroresDeLaCarga | f3b503fc | 2350 | ok | 0 | 341 | 9 |
| ErroresFueraDelBuffer | ErroresFueraDelBuffer | 7a99863a | 1389 | ok | 0 | 18 | 5 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 15 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 10 | 23 |
| PinesPantalla | PinesPantalla | 89bc200b | 3709 | ok | 0 | 20 | 3 |

### Placa stm32u5g9 - 20353850553250040015002D

- sello: boardName=`stm32u5g9` uniqueId=`20353850553250040015002D` serverName=`bpvm-stm32` serverBuild=`Dec 16 2026 10:15:56` version=`8.5` imageCrc=`27284235` capacidades=["META", "FILES", "TERMINAL", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/stm32/Discovery_u5g9j/Discovery_u5g9j/Debug/Discovery_u5g9j.elf (16-12 10:16)
- imagen: arch=40 variant=None cpuFreqHz=160000000 resetReason=software uptimeMs=31572 fs=360448/1032192 B vmHeapBytes=1032192
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM12
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 800x480)
- inventario /lib+/app: 28 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 196 | 18 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 7 | 23 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 311 | 315 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 23 | 13 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 631 | 66 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 676 | 409 | EXITED OK exit=0 |
| ErroresConTipo | **ASERCIONES** | 696 | 32 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 390 | 341 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 125 | 18 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 160 | 15 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (ARMV8M_MAIN_SOFTFP) |
| NatEstrecha | **IDENTICO** | 212 | 10 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (ARMV8M_MAIN_SOFTFP) |
| PinesPantalla | **ASERCIONES** | 178 | 20 | 11 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=32802 fsUsed=368640 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThrowSinAtrapar: uptimeMs=33461 fsUsed=368640 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThreadTrasMain: uptimeMs=34266 fsUsed=368640 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras MachineId: uptimeMs=35024 fsUsed=368640 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras GuiWinJson: uptimeMs=37484 fsUsed=376832 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras GuiShot: uptimeMs=39850 fsUsed=385024 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\stm32u5g9_203538505532\GuiShot.shot` (8718 B, crc d9978987) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\stm32u5g9_203538505532\GuiShot.png`; antes del RUN: no existia
- tras ErroresConTipo: uptimeMs=43361 fsUsed=393216 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ErroresDeLaCarga: uptimeMs=44570 fsUsed=385024 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ErroresFueraDelBuffer: uptimeMs=45281 fsUsed=385024 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras NatErrores: uptimeMs=47286 fsUsed=385024 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras NatEstrecha: uptimeMs=48620 fsUsed=385024 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras PinesPantalla: uptimeMs=49986 fsUsed=385024 vmHeapBytes=1032192 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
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
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-ARMV8M_MAIN_SOFTFP\NatErrores.mod | 6631 | ea701218 | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-ARMV8M_MAIN_SOFTFP\NatEstrecha.mod | 3014 | 938817bb | ok |
| /app/PinesPantalla.mod | bpgenvm-c\build\tanda\PinesPantalla\PinesPantalla.mod | 3709 | 89bc200b | ok |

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

| prueba | stm32u5g9@COM12 |
|---|---|
| MathRango | IDENTICO |
| ThrowSinAtrapar | IDENTICO |
| ThreadTrasMain | IDENTICO |
| MachineId | NO-PETA |
| GuiWinJson | IDENTICO |
| GuiShot | NO-PETA |
| ErroresConTipo | ASERCIONES |
| ErroresDeLaCarga | ASERCIONES |
| ErroresFueraDelBuffer | ASERCIONES |
| NatErrores | IDENTICO |
| NatEstrecha | IDENTICO |
| PinesPantalla | ASERCIONES |

NECESITA OJOS: GuiShot en stm32u5g9@COM12: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\stm32u5g9_203538505532\GuiShot.png  


## Tanda 2026-12-16 16:43:48

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7.json` (12 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-16 09:26:56) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-16 09:27:19) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (esp32p4@COM17)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 10 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 11 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 323 | 3 |
| MachineId | MachineId | c713b04e | 452 | ok | 0 | 13 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 69 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 381 | 8 |
| ErroresConTipo | ErroresConTipo | 50f98278 | 10833 | ok | 0 | 34 | 48 |
| ErroresDeLaCarga | ErroresDeLaCarga | f3b503fc | 2350 | ok | 0 | 333 | 9 |
| ErroresFueraDelBuffer | ErroresFueraDelBuffer | 7a99863a | 1389 | ok | 0 | 20 | 5 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 15 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 12 | 23 |
| PinesPantalla | PinesPantalla | 89bc200b | 3709 | ok | 0 | 22 | 3 |

### Placa esp32p4 - E8F60AE80FD4

- sello: boardName=`esp32p4` uniqueId=`E8F60AE80FD4` serverName=`bpvm-esp32p4` serverBuild=`Dec 16 2026 10:20:09` version=`8.5` imageCrc=`4a3b50b2` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: OTRA: la compilada en el PC (bpgenvm-c/esp32p4/build/bpvm_esp32p4.bin (16-12 10:17)) da 332ece73
- imagen: arch=243 variant=None cpuFreqHz=400000000 resetReason=USB uptimeMs=212196 fs=143360/5193728 B vmHeapBytes=25145344
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM17
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 1024x600)
- inventario /lib+/app: 18 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 9 | 10 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 10 | 11 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 312 | 323 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 9 | 13 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 614 | 72 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 658 | 388 | EXITED OK exit=0 |
| ErroresConTipo | **ASERCIONES** | 223 | 34 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 401 | 333 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 51 | 20 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 16 | 15 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (RV32IMAFC_ILP32F) |
| NatEstrecha | **IDENTICO** | 14 | 12 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (RV32IMAFC_ILP32F) |
| PinesPantalla | **ASERCIONES** | 43 | 22 | 7 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=213145 fsUsed=147456 vmHeapBytes=25145344 pila libre: run=10608 io=24988 tareaREPL=24988 heap del sistema, minimo libre=239640
- tras ThrowSinAtrapar: uptimeMs=213767 fsUsed=147456 vmHeapBytes=25145344 pila libre: run=10608 io=24988 tareaREPL=24988 heap del sistema, minimo libre=239640
- tras ThreadTrasMain: uptimeMs=214592 fsUsed=147456 vmHeapBytes=25145344 pila libre: run=10608 io=24988 tareaREPL=24988 heap del sistema, minimo libre=239640
- tras MachineId: uptimeMs=215185 fsUsed=147456 vmHeapBytes=25145344 pila libre: run=10608 io=24988 tareaREPL=24988 heap del sistema, minimo libre=239640
- tras GuiWinJson: uptimeMs=218220 fsUsed=151552 vmHeapBytes=25145344 pila libre: run=10608 io=24824 tareaREPL=24824 heap del sistema, minimo libre=239640
- tras GuiShot: uptimeMs=220960 fsUsed=163840 vmHeapBytes=25145344 pila libre: run=10608 io=24824 tareaREPL=24824 heap del sistema, minimo libre=239640
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE80FD4\GuiShot.shot` (12280 B, crc b46c8ec2) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE80FD4\GuiShot.png`; antes del RUN: no existia
- tras ErroresConTipo: uptimeMs=223223 fsUsed=172032 vmHeapBytes=25145344 pila libre: run=12052 io=24824 tareaREPL=24824 heap del sistema, minimo libre=239640
- tras ErroresDeLaCarga: uptimeMs=224855 fsUsed=163840 vmHeapBytes=25145344 pila libre: run=10608 io=24824 tareaREPL=24824 heap del sistema, minimo libre=239640
- tras ErroresFueraDelBuffer: uptimeMs=225726 fsUsed=163840 vmHeapBytes=25145344 pila libre: run=10588 io=24824 tareaREPL=24824 heap del sistema, minimo libre=239640
- tras NatErrores: uptimeMs=227616 fsUsed=167936 vmHeapBytes=25145344 pila libre: run=10456 io=24824 tareaREPL=24824 heap del sistema, minimo libre=239640
- tras NatEstrecha: uptimeMs=228806 fsUsed=163840 vmHeapBytes=25145344 pila libre: run=10456 io=24824 tareaREPL=24824 heap del sistema, minimo libre=239640
- tras PinesPantalla: uptimeMs=229990 fsUsed=163840 vmHeapBytes=25145344 pila libre: run=10476 io=24824 tareaREPL=24824 heap del sistema, minimo libre=239640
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

- la placa NO lleva la imagen compilada en el PC: imageCrc 4a3b50b2, bpgenvm-c/esp32p4/build/bpvm_esp32p4.bin (16-12 10:17) da 332ece73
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

| prueba | esp32p4@COM17 |
|---|---|
| MathRango | IDENTICO |
| ThrowSinAtrapar | IDENTICO |
| ThreadTrasMain | IDENTICO |
| MachineId | NO-PETA |
| GuiWinJson | IDENTICO |
| GuiShot | NO-PETA |
| ErroresConTipo | ASERCIONES |
| ErroresDeLaCarga | ASERCIONES |
| ErroresFueraDelBuffer | ASERCIONES |
| NatErrores | IDENTICO |
| NatEstrecha | IDENTICO |
| PinesPantalla | ASERCIONES |

NECESITA OJOS: GuiShot en esp32p4@COM17: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE80FD4\GuiShot.png  


## Tanda 2026-12-16 16:47:05

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7.json` (12 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-16 09:26:56) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-16 09:27:19) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (esp32c6@COM3)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 14 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 13 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 330 | 3 |
| MachineId | MachineId | c713b04e | 452 | ok | 0 | 11 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 78 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 404 | 8 |
| ErroresConTipo | ErroresConTipo | 50f98278 | 10833 | ok | 0 | 30 | 48 |
| ErroresDeLaCarga | ErroresDeLaCarga | f3b503fc | 2350 | ok | 0 | 331 | 9 |
| ErroresFueraDelBuffer | ErroresFueraDelBuffer | 7a99863a | 1389 | ok | 0 | 18 | 5 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 13 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 11 | 23 |
| PinesPantalla | PinesPantalla | 89bc200b | 3709 | ok | 0 | 21 | 3 |

### Placa esp32c6 - 58E6C5FFFEF9

- sello: boardName=`esp32c6` uniqueId=`58E6C5FFFEF9` serverName=`bpvm-esp32c6` serverBuild=`Dec 16 2026 10:19:26` version=`8.5` imageCrc=`b6625d91` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/esp32c6/build/bpvm_esp32c6.bin (16-12 10:19)
- imagen: arch=243 variant=None cpuFreqHz=160000000 resetReason=software uptimeMs=25266 fs=176128/1261568 B vmHeapBytes=114688
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM3
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 240x240)
- inventario /lib+/app: 6 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 7 | 14 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 4 | 13 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 306 | 330 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 5 | 11 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 1037 | 62 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 639 | 397 | EXITED OK exit=0 |
| ErroresConTipo | **ASERCIONES** | 196 | 30 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 425 | 331 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 27 | 18 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 23 | 13 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (RV32IMC_ILP32) |
| NatEstrecha | **IDENTICO** | 18 | 11 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (RV32IMC_ILP32) |
| PinesPantalla | **ASERCIONES** | 16 | 21 | 1 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=25833 fsUsed=180224 vmHeapBytes=114688 pila libre: run=6144 io=5028 tareaREPL=5028 heap del sistema, minimo libre=59904
- tras ThrowSinAtrapar: uptimeMs=26456 fsUsed=180224 vmHeapBytes=114688 pila libre: run=6144 io=5028 tareaREPL=5028 heap del sistema, minimo libre=59904
- tras ThreadTrasMain: uptimeMs=27301 fsUsed=180224 vmHeapBytes=114688 pila libre: run=6144 io=5028 tareaREPL=5028 heap del sistema, minimo libre=59904
- tras MachineId: uptimeMs=27902 fsUsed=180224 vmHeapBytes=114688 pila libre: run=6144 io=5028 tareaREPL=5028 heap del sistema, minimo libre=59904
- tras GuiWinJson: uptimeMs=30307 fsUsed=184320 vmHeapBytes=114688 pila libre: run=6144 io=4896 tareaREPL=4896 heap del sistema, minimo libre=29656
- tras GuiShot: uptimeMs=32271 fsUsed=184320 vmHeapBytes=114688 pila libre: run=5588 io=4896 tareaREPL=4896 heap del sistema, minimo libre=29656
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32c6_58E6C5FFFEF9\GuiShot.shot` (3038 B, crc 7459129a) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32c6_58E6C5FFFEF9\GuiShot.png`; antes del RUN: no existia
- tras ErroresConTipo: uptimeMs=33438 fsUsed=192512 vmHeapBytes=114688 pila libre: run=5588 io=4896 tareaREPL=4896 heap del sistema, minimo libre=29656
- tras ErroresDeLaCarga: uptimeMs=34440 fsUsed=184320 vmHeapBytes=114688 pila libre: run=4504 io=4896 tareaREPL=4896 heap del sistema, minimo libre=29656
- tras ErroresFueraDelBuffer: uptimeMs=34824 fsUsed=184320 vmHeapBytes=114688 pila libre: run=4504 io=4896 tareaREPL=4896 heap del sistema, minimo libre=29656
- tras NatErrores: uptimeMs=36143 fsUsed=188416 vmHeapBytes=114688 pila libre: run=4504 io=4896 tareaREPL=4896 heap del sistema, minimo libre=29656
- tras NatEstrecha: uptimeMs=36979 fsUsed=184320 vmHeapBytes=114688 pila libre: run=4504 io=4896 tareaREPL=4896 heap del sistema, minimo libre=29656
- tras PinesPantalla: uptimeMs=37595 fsUsed=184320 vmHeapBytes=114688 pila libre: run=4504 io=4896 tareaREPL=4896 heap del sistema, minimo libre=29656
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
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-RV32IMC_ILP32\NatErrores.mod | 7099 | 0909b701 | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-RV32IMC_ILP32\NatEstrecha.mod | 3254 | 017f9538 | ok |
| /app/PinesPantalla.mod | bpgenvm-c\build\tanda\PinesPantalla\PinesPantalla.mod | 3709 | 89bc200b | ok |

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

| prueba | esp32c6@COM3 |
|---|---|
| MathRango | IDENTICO |
| ThrowSinAtrapar | IDENTICO |
| ThreadTrasMain | IDENTICO |
| MachineId | NO-PETA |
| GuiWinJson | IDENTICO |
| GuiShot | NO-PETA |
| ErroresConTipo | ASERCIONES |
| ErroresDeLaCarga | ASERCIONES |
| ErroresFueraDelBuffer | ASERCIONES |
| NatErrores | IDENTICO |
| NatEstrecha | IDENTICO |
| PinesPantalla | ASERCIONES |

NECESITA OJOS: GuiShot en esp32c6@COM3: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32c6_58E6C5FFFEF9\GuiShot.png  


## Tanda 2026-12-16 16:49:38

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7.json` (12 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-16 09:26:56) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-16 09:27:19) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (esp32c5@COM6)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 13 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 14 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 314 | 3 |
| MachineId | MachineId | c713b04e | 452 | ok | 0 | 12 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 64 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 411 | 8 |
| ErroresConTipo | ErroresConTipo | 50f98278 | 10833 | ok | 0 | 36 | 48 |
| ErroresDeLaCarga | ErroresDeLaCarga | f3b503fc | 2350 | ok | 0 | 345 | 9 |
| ErroresFueraDelBuffer | ErroresFueraDelBuffer | 7a99863a | 1389 | ok | 0 | 18 | 5 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 13 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 11 | 23 |
| PinesPantalla | PinesPantalla | 89bc200b | 3709 | ok | 0 | 19 | 3 |

### Placa esp32c5 - 10BDA3FFFEDF

- sello: boardName=`esp32c5` uniqueId=`10BDA3FFFEDF` serverName=`bpvm-esp32c5` serverBuild=`Dec 16 2026 10:18:51` version=`8.5` imageCrc=`4c44e14c` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/esp32c5/build/bpvm_esp32c5.bin (16-12 10:19)
- imagen: arch=243 variant=None cpuFreqHz=240000000 resetReason=software uptimeMs=26337 fs=208896/16777216 B vmHeapBytes=7320576
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM6
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 240x320)
- inventario /lib+/app: 32 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 15 | 13 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 14 | 14 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 316 | 314 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 13 | 12 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 912 | 62 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 631 | 378 | EXITED OK exit=0 |
| ErroresConTipo | **ASERCIONES** | 384 | 36 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 392 | 345 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 263 | 18 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 37 | 13 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (RV32IMC_ILP32) |
| NatEstrecha | **IDENTICO** | 32 | 11 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (RV32IMC_ILP32) |
| PinesPantalla | **ASERCIONES** | 21 | 19 | 1 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=27059 fsUsed=212992 vmHeapBytes=7320576 pila libre: run=13152 io=9108 tareaREPL=9108 heap del sistema, minimo libre=40244
- tras ThrowSinAtrapar: uptimeMs=27825 fsUsed=212992 vmHeapBytes=7320576 pila libre: run=13152 io=9108 tareaREPL=9108 heap del sistema, minimo libre=40244
- tras ThreadTrasMain: uptimeMs=28705 fsUsed=212992 vmHeapBytes=7320576 pila libre: run=13152 io=9108 tareaREPL=9108 heap del sistema, minimo libre=40244
- tras MachineId: uptimeMs=29114 fsUsed=212992 vmHeapBytes=7320576 pila libre: run=13152 io=9108 tareaREPL=9108 heap del sistema, minimo libre=40244
- tras GuiWinJson: uptimeMs=31662 fsUsed=217088 vmHeapBytes=7320576 pila libre: run=12608 io=8976 tareaREPL=8976 heap del sistema, minimo libre=33652
- tras GuiShot: uptimeMs=33975 fsUsed=217088 vmHeapBytes=7320576 pila libre: run=11732 io=8976 tareaREPL=8976 heap del sistema, minimo libre=33516
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32c5_10BDA3FFFEDF\GuiShot.shot` (3350 B, crc f0589b1a) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32c5_10BDA3FFFEDF\GuiShot.png`; antes del RUN: no existia
- tras ErroresConTipo: uptimeMs=35816 fsUsed=225280 vmHeapBytes=7320576 pila libre: run=11732 io=8976 tareaREPL=8976 heap del sistema, minimo libre=32928
- tras ErroresDeLaCarga: uptimeMs=36764 fsUsed=217088 vmHeapBytes=7320576 pila libre: run=10736 io=8976 tareaREPL=8976 heap del sistema, minimo libre=32928
- tras ErroresFueraDelBuffer: uptimeMs=37700 fsUsed=217088 vmHeapBytes=7320576 pila libre: run=10736 io=8976 tareaREPL=8976 heap del sistema, minimo libre=32928
- tras NatErrores: uptimeMs=39037 fsUsed=221184 vmHeapBytes=7320576 pila libre: run=10736 io=8976 tareaREPL=8976 heap del sistema, minimo libre=30340
- tras NatEstrecha: uptimeMs=39915 fsUsed=217088 vmHeapBytes=7320576 pila libre: run=10736 io=8976 tareaREPL=8976 heap del sistema, minimo libre=30340
- tras PinesPantalla: uptimeMs=40590 fsUsed=217088 vmHeapBytes=7320576 pila libre: run=10736 io=8976 tareaREPL=8976 heap del sistema, minimo libre=30340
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
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-RV32IMC_ILP32\NatErrores.mod | 7099 | 0909b701 | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-RV32IMC_ILP32\NatEstrecha.mod | 3254 | 017f9538 | ok |
| /app/PinesPantalla.mod | bpgenvm-c\build\tanda\PinesPantalla\PinesPantalla.mod | 3709 | 89bc200b | ok |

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

| prueba | esp32c5@COM6 |
|---|---|
| MathRango | IDENTICO |
| ThrowSinAtrapar | IDENTICO |
| ThreadTrasMain | IDENTICO |
| MachineId | NO-PETA |
| GuiWinJson | IDENTICO |
| GuiShot | NO-PETA |
| ErroresConTipo | ASERCIONES |
| ErroresDeLaCarga | ASERCIONES |
| ErroresFueraDelBuffer | ASERCIONES |
| NatErrores | IDENTICO |
| NatEstrecha | IDENTICO |
| PinesPantalla | ASERCIONES |

NECESITA OJOS: GuiShot en esp32c5@COM6: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32c5_10BDA3FFFEDF\GuiShot.png  


## Tanda 2026-12-16 16:55:57

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\c931\p7\lista_p7.json` (12 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-16 09:26:56) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-16 09:27:19) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (esp32p4@COM14)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 12 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 11 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 319 | 3 |
| MachineId | MachineId | c713b04e | 452 | ok | 0 | 11 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 63 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 385 | 8 |
| ErroresConTipo | ErroresConTipo | 50f98278 | 10833 | ok | 0 | 34 | 48 |
| ErroresDeLaCarga | ErroresDeLaCarga | f3b503fc | 2350 | ok | 0 | 330 | 9 |
| ErroresFueraDelBuffer | ErroresFueraDelBuffer | 7a99863a | 1389 | ok | 0 | 21 | 5 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 12 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 11 | 23 |
| PinesPantalla | PinesPantalla | 89bc200b | 3709 | ok | 0 | 19 | 3 |

### Placa esp32p4 - 6055F9FB058D

- sello: boardName=`esp32p4` uniqueId=`6055F9FB058D` serverName=`bpvm-esp32p4` serverBuild=`Dec 16 2026 10:16:50` version=`8.5` imageCrc=`332ece73` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/esp32p4/build/bpvm_esp32p4.bin (16-12 10:17)
- imagen: arch=243 variant=None cpuFreqHz=360000000 resetReason=software uptimeMs=61925 fs=204800/7168000 B vmHeapBytes=25145344
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM14
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 1024x600)
- inventario /lib+/app: 20 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 191 | 12 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 10 | 11 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 314 | 319 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 21 | 11 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 753 | 63 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 909 | 386 | EXITED OK exit=0 |
| ErroresConTipo | **ASERCIONES** | 661 | 34 | 47 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresDeLaCarga | **ASERCIONES** | 437 | 330 | 4 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ErroresFueraDelBuffer | **ASERCIONES** | 76 | 21 | 2 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| NatErrores | **IDENTICO** | 154 | 12 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (RV32IMAFC_ILP32F) |
| NatEstrecha | **IDENTICO** | 208 | 11 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (RV32IMAFC_ILP32F) |
| PinesPantalla | **ASERCIONES** | 101 | 19 | 7 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=63539 fsUsed=208896 vmHeapBytes=25145344 pila libre: run=13196 io=24864 tareaREPL=24864 heap del sistema, minimo libre=219840
- tras ThrowSinAtrapar: uptimeMs=64318 fsUsed=208896 vmHeapBytes=25145344 pila libre: run=13196 io=24864 tareaREPL=24864 heap del sistema, minimo libre=219840
- tras ThreadTrasMain: uptimeMs=65864 fsUsed=208896 vmHeapBytes=25145344 pila libre: run=10476 io=24864 tareaREPL=24864 heap del sistema, minimo libre=219840
- tras MachineId: uptimeMs=66729 fsUsed=208896 vmHeapBytes=25145344 pila libre: run=13196 io=24864 tareaREPL=24864 heap del sistema, minimo libre=219840
- tras GuiWinJson: uptimeMs=70398 fsUsed=212992 vmHeapBytes=25145344 pila libre: run=10476 io=24708 tareaREPL=24708 heap del sistema, minimo libre=215836
- tras GuiShot: uptimeMs=73638 fsUsed=225280 vmHeapBytes=25145344 pila libre: run=10476 io=24708 tareaREPL=24708 heap del sistema, minimo libre=214860
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_6055F9FB058D\GuiShot.shot` (12280 B, crc b46c8ec2) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_6055F9FB058D\GuiShot.png`; antes del RUN: no existia
- tras ErroresConTipo: uptimeMs=79090 fsUsed=233472 vmHeapBytes=25145344 pila libre: run=12040 io=24708 tareaREPL=24708 heap del sistema, minimo libre=214508
- tras ErroresDeLaCarga: uptimeMs=81118 fsUsed=225280 vmHeapBytes=25145344 pila libre: run=10560 io=24708 tareaREPL=24708 heap del sistema, minimo libre=214508
- tras ErroresFueraDelBuffer: uptimeMs=82385 fsUsed=225280 vmHeapBytes=25145344 pila libre: run=10560 io=24708 tareaREPL=24708 heap del sistema, minimo libre=214508
- tras NatErrores: uptimeMs=85111 fsUsed=229376 vmHeapBytes=25145344 pila libre: run=10428 io=24708 tareaREPL=24708 heap del sistema, minimo libre=211532
- tras NatEstrecha: uptimeMs=87001 fsUsed=225280 vmHeapBytes=25145344 pila libre: run=10428 io=24708 tareaREPL=24708 heap del sistema, minimo libre=211532
- tras PinesPantalla: uptimeMs=88717 fsUsed=225280 vmHeapBytes=25145344 pila libre: run=10428 io=24708 tareaREPL=24708 heap del sistema, minimo libre=211532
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

| prueba | esp32p4@COM14 |
|---|---|
| MathRango | IDENTICO |
| ThrowSinAtrapar | IDENTICO |
| ThreadTrasMain | IDENTICO |
| MachineId | NO-PETA |
| GuiWinJson | IDENTICO |
| GuiShot | NO-PETA |
| ErroresConTipo | ASERCIONES |
| ErroresDeLaCarga | ASERCIONES |
| ErroresFueraDelBuffer | ASERCIONES |
| NatErrores | IDENTICO |
| NatEstrecha | IDENTICO |
| PinesPantalla | ASERCIONES |

NECESITA OJOS: GuiShot en esp32p4@COM14: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_6055F9FB058D\GuiShot.png  

