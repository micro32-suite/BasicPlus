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

