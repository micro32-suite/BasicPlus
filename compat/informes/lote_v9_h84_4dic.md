# Tandas T1 — las placas conducidas

## Tanda 2026-12-04 07:02:54

- manifiesto: `bpgenvm-c\tools\tanda_v9.json` (10 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-03 13:19:16) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-03 13:27:07) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (stm32u575@COM5)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 2270c82e | 1611 | ok | 0 | 11 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 9b053410 | 295 | ok | 1 | 12 | 1 |
| ThreadTrasMain | ThreadTrasMain | 97dd1bb5 | 532 | ok | 0 | 315 | 3 |
| MachineId | MachineId | 42a7e155 | 452 | ok | 0 | 13 | 3 |
| GuiWinJson | GuiWinJson | ea106f91 | 2041 | ok | 0 | 84 | 17 |
| GuiShot | GuiShot | f794de7d | 1347 | ok | 0 | 389 | 8 |
| DatosGrandes | DatosGrandes | 822e223a | 34291 | ok | 0 | 16 | 11 |
| DatosAnchos | DatosAnchos | e70ef4fb | 71917 | ok | 0 | 12 | 12 |
| HeapInfo | HeapInfo | 53946845 | 1228 | ok | 0 | 12 | 10 |
| HeapCompact | HeapCompact | 3e213ca1 | 3560 | ok | 0 | 19 | 17 |

### Placa stm32u575 - 203436414230500D00350041

- sello: boardName=`stm32u575` uniqueId=`203436414230500D00350041` serverName=`bpvm-stm32` serverBuild=`Dec  4 2026 06:54:43` version=`8.5` imageCrc=`392cc597` capacidades=["META", "FILES", "TERMINAL", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/stm32/Nucleo_u575b/Nucleo_u575b/Debug/Nucleo_u575b.elf (04-12 06:54)
- imagen: arch=40 variant=None cpuFreqHz=160000000 resetReason=software uptimeMs=39950 fs=434176/516096 B vmHeapBytes=507904
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM5
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 28 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 196 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 7 | 12 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 310 | 315 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 23 | 13 | EXITED OK exit=0 |
| GuiWinJson | **SALTADA** | - | 84 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| GuiShot | **SALTADA** | - | 389 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| DatosGrandes | **IDENTICO** | 69 | 16 | EXITED OK exit=0; host rc=0 |
| DatosAnchos | **IDENTICO** | 76 | 12 | EXITED OK exit=0; host rc=0 |
| HeapInfo | **IDENTICO** | 80 | 12 | EXITED OK exit=0; host rc=0 |
| HeapCompact | **IDENTICO** | 232 | 19 | EXITED OK exit=0; host rc=0 |

- tras MathRango: uptimeMs=41248 fsUsed=442368 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThrowSinAtrapar: uptimeMs=41912 fsUsed=442368 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThreadTrasMain: uptimeMs=42711 fsUsed=442368 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras MachineId: uptimeMs=43267 fsUsed=442368 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras DatosGrandes: uptimeMs=47190 fsUsed=475136 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras DatosAnchos: uptimeMs=54853 fsUsed=507904 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras HeapInfo: uptimeMs=55543 fsUsed=442368 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras HeapCompact: uptimeMs=56838 fsUsed=442368 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- ejecutadas (con EXITED) 8 de 10 listadas; no terminaron 0; saltadas 2; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/MathRango.mod | bpgenvm-c\build\tanda\MathRango\MathRango.mod | 1611 | 2270c82e | ok |
| /app/ThrowSinAtrapar.mod | bpgenvm-c\build\tanda\ThrowSinAtrapar\ThrowSinAtrapar.mod | 295 | 9b053410 | ok |
| /app/ThreadTrasMain.mod | bpgenvm-c\build\tanda\ThreadTrasMain\ThreadTrasMain.mod | 532 | 97dd1bb5 | ok |
| /app/MachineId.mod | bpgenvm-c\build\tanda\MachineId\MachineId.mod | 452 | 42a7e155 | ok |
| /app/DatosGrandes.mod | bpgenvm-c\build\tanda\DatosGrandes\DatosGrandes.mod | 34291 | 822e223a | ok (por trozos) |
| /app/DatosAnchos.mod | bpgenvm-c\build\tanda\DatosAnchos\DatosAnchos.mod | 71917 | e70ef4fb | ok (por trozos) |
| /app/HeapInfo.mod | bpgenvm-c\build\tanda\HeapInfo\HeapInfo.mod | 1228 | 53946845 | ok |
| /app/HeapCompact.mod | bpgenvm-c\build\tanda\HeapCompact\HeapCompact.mod | 3560 | 3e213ca1 | ok |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Math: en la zona de packs (pack:Stdlib/Math.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Heap: en la zona de packs (pack:Stdlib/Heap.mod, crc igual): se ejecuta XIP, no se sube
- dependencia IO: en la zona de packs (pack:Stdlib/IO.mod, crc igual): se ejecuta XIP, no se sube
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
| DatosGrandes | IDENTICO |
| DatosAnchos | IDENTICO |
| HeapInfo | IDENTICO |
| HeapCompact | IDENTICO |

SALTADA: GuiWinJson en stm32u575@COM5: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: GuiShot en stm32u575@COM5: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  


## Tanda 2026-12-04 07:32:09

- manifiesto: `bpgenvm-c\tools\tanda_v9.json` (10 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-03 13:19:16) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-03 13:27:07) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (esp32p4@COM15)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 2270c82e | 1611 | ok | 0 | 12 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 9b053410 | 295 | ok | 1 | 11 | 1 |
| ThreadTrasMain | ThreadTrasMain | 97dd1bb5 | 532 | ok | 0 | 324 | 3 |
| MachineId | MachineId | 42a7e155 | 452 | ok | 0 | 13 | 3 |
| GuiWinJson | GuiWinJson | ea106f91 | 2041 | ok | 0 | 71 | 17 |
| GuiShot | GuiShot | f794de7d | 1347 | ok | 0 | 387 | 8 |
| DatosGrandes | DatosGrandes | 822e223a | 34291 | ok | 0 | 15 | 11 |
| DatosAnchos | DatosAnchos | e70ef4fb | 71917 | ok | 0 | 12 | 12 |
| HeapInfo | HeapInfo | 53946845 | 1228 | ok | 0 | 11 | 10 |
| HeapCompact | HeapCompact | 3e213ca1 | 3560 | ok | 0 | 15 | 17 |

### Placa esp32p4 - E8F60AE0B380

- sello: boardName=`esp32p4` uniqueId=`E8F60AE0B380` serverName=`bpvm-esp32p4` serverBuild=`Dec  3 2026 12:19:24` version=`8.5` imageCrc=`18808204` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/esp32p4/build/bpvm_esp32p4.bin (04-12 06:55)
- imagen: arch=243 variant=None cpuFreqHz=360000000 resetReason=software uptimeMs=1016254 fs=180224/16777216 B vmHeapBytes=25145344
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM15
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 480x800)
- inventario /lib+/app: 18 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 196 | 12 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 10 | 11 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 318 | 324 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 21 | 13 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 385 | 61 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 658 | 394 | EXITED OK exit=0 |
| DatosGrandes | **IDENTICO** | 72 | 15 | EXITED OK exit=0; host rc=0 |
| DatosAnchos | **IDENTICO** | 78 | 12 | EXITED OK exit=0; host rc=0 |
| HeapInfo | **IDENTICO** | 86 | 11 | EXITED OK exit=0; host rc=0 |
| HeapCompact | **IDENTICO** | 236 | 15 | EXITED OK exit=0; host rc=0 |

- tras MathRango: uptimeMs=1017822 fsUsed=184320 vmHeapBytes=25145344 pila libre: run=10444 io=24936 tareaREPL=24936 heap del sistema, minimo libre=199564
- tras ThrowSinAtrapar: uptimeMs=1018512 fsUsed=184320 vmHeapBytes=25145344 pila libre: run=10444 io=24936 tareaREPL=24936 heap del sistema, minimo libre=199564
- tras ThreadTrasMain: uptimeMs=1019771 fsUsed=184320 vmHeapBytes=25145344 pila libre: run=10444 io=24936 tareaREPL=24936 heap del sistema, minimo libre=199564
- tras MachineId: uptimeMs=1020771 fsUsed=184320 vmHeapBytes=25145344 pila libre: run=13264 io=24936 tareaREPL=24936 heap del sistema, minimo libre=199564
- tras GuiWinJson: uptimeMs=1023613 fsUsed=188416 vmHeapBytes=25145344 pila libre: run=13248 io=24936 tareaREPL=24936 heap del sistema, minimo libre=199564
- tras GuiShot: uptimeMs=1026553 fsUsed=196608 vmHeapBytes=25145344 pila libre: run=10444 io=24936 tareaREPL=24936 heap del sistema, minimo libre=199564
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE0B380\GuiShot.shot` (8243 B, crc cde419d3) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE0B380\GuiShot.png`; antes del RUN: no existia
- tras DatosGrandes: uptimeMs=1031978 fsUsed=229376 vmHeapBytes=25145344 pila libre: run=13152 io=24936 tareaREPL=24936 heap del sistema, minimo libre=199564
- tras DatosAnchos: uptimeMs=1040278 fsUsed=266240 vmHeapBytes=25145344 pila libre: run=13152 io=24936 tareaREPL=24936 heap del sistema, minimo libre=199564
- tras HeapInfo: uptimeMs=1041419 fsUsed=196608 vmHeapBytes=25145344 pila libre: run=10444 io=24936 tareaREPL=24936 heap del sistema, minimo libre=199564
- tras HeapCompact: uptimeMs=1043243 fsUsed=196608 vmHeapBytes=25145344 pila libre: run=12368 io=24936 tareaREPL=24936 heap del sistema, minimo libre=199564
- ejecutadas (con EXITED) 10 de 10 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/MathRango.mod | bpgenvm-c\build\tanda\MathRango\MathRango.mod | 1611 | 2270c82e | ok |
| /app/ThrowSinAtrapar.mod | bpgenvm-c\build\tanda\ThrowSinAtrapar\ThrowSinAtrapar.mod | 295 | 9b053410 | ok |
| /app/ThreadTrasMain.mod | bpgenvm-c\build\tanda\ThreadTrasMain\ThreadTrasMain.mod | 532 | 97dd1bb5 | ok |
| /app/MachineId.mod | bpgenvm-c\build\tanda\MachineId\MachineId.mod | 452 | 42a7e155 | ok |
| /app/main.win | samples\formdemo\resources\main.win | 390 | 548edd67 | ok |
| /app/GuiWinJson.mod | bpgenvm-c\build\tanda\GuiWinJson\GuiWinJson.mod | 2041 | ea106f91 | ok |
| /app/GuiShot.mod | bpgenvm-c\build\tanda\GuiShot\GuiShot.mod | 1347 | f794de7d | ok |
| /app/DatosGrandes.mod | bpgenvm-c\build\tanda\DatosGrandes\DatosGrandes.mod | 34291 | 822e223a | ok (por trozos) |
| /app/DatosAnchos.mod | bpgenvm-c\build\tanda\DatosAnchos\DatosAnchos.mod | 71917 | e70ef4fb | ok (por trozos) |
| /app/HeapInfo.mod | bpgenvm-c\build\tanda\HeapInfo\HeapInfo.mod | 1228 | 53946845 | ok |
| /app/HeapCompact.mod | bpgenvm-c\build\tanda\HeapCompact\HeapCompact.mod | 3560 | 3e213ca1 | ok |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Math: en la zona de packs (pack:Stdlib/Math.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Gui: en la zona de packs (pack:Stdlib/Gui.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Json: en la zona de packs (pack:Stdlib/Json.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Collections: en la zona de packs (pack:Stdlib/Collections.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Str: en la zona de packs (pack:Stdlib/Str.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Heap: en la zona de packs (pack:Stdlib/Heap.mod, crc igual): se ejecuta XIP, no se sube
- dependencia IO: en la zona de packs (pack:Stdlib/IO.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados y los artefactos (GuiShot.shot)

### Matriz pruebas x placas

| prueba | esp32p4@COM15 |
|---|---|
| MathRango | IDENTICO |
| ThrowSinAtrapar | IDENTICO |
| ThreadTrasMain | IDENTICO |
| MachineId | NO-PETA |
| GuiWinJson | IDENTICO |
| GuiShot | NO-PETA |
| DatosGrandes | IDENTICO |
| DatosAnchos | IDENTICO |
| HeapInfo | IDENTICO |
| HeapCompact | IDENTICO |

NECESITA OJOS: GuiShot en esp32p4@COM15: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32p4_E8F60AE0B380\GuiShot.png  


## Tanda 2026-12-04 07:38:42

- manifiesto: `bpgenvm-c\tools\tanda_v9.json` (10 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-03 13:19:16) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-03 13:27:07) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (rp2350b@COM4)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 2270c82e | 1611 | ok | 0 | 11 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 9b053410 | 295 | ok | 1 | 12 | 1 |
| ThreadTrasMain | ThreadTrasMain | 97dd1bb5 | 532 | ok | 0 | 331 | 3 |
| MachineId | MachineId | 42a7e155 | 452 | ok | 0 | 11 | 3 |
| GuiWinJson | GuiWinJson | ea106f91 | 2041 | ok | 0 | 63 | 17 |
| GuiShot | GuiShot | f794de7d | 1347 | ok | 0 | 378 | 8 |
| DatosGrandes | DatosGrandes | 822e223a | 34291 | ok | 0 | 12 | 11 |
| DatosAnchos | DatosAnchos | e70ef4fb | 71917 | ok | 0 | 11 | 12 |
| HeapInfo | HeapInfo | 53946845 | 1228 | ok | 0 | 13 | 10 |
| HeapCompact | HeapCompact | 3e213ca1 | 3560 | ok | 0 | 18 | 17 |

### Placa rp2350b - 4CE219E14C8F8E1C

- sello: boardName=`rp2350b` uniqueId=`4CE219E14C8F8E1C` serverName=`bpvm-pico` serverBuild=`Dec  3 2026 12:18:18` version=`8.5` imageCrc=`8a0f59c9` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS", "BOOTSEL"]
- imagen: la COMPILADA en el PC: bpgenvm-c/pico/build/bpvm_pico_m.elf (04-12 06:54)
- imagen: arch=40 variant=B cpuFreqHz=150000000 resetReason=reinicio pedido uptimeMs=1141629 fs=573440/10248192 B vmHeapBytes=6275072
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM4
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 72 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 22 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 277 | 12 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 317 | 331 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 15 | 11 | EXITED OK exit=0 |
| GuiWinJson | **SALTADA** | - | 63 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| GuiShot | **SALTADA** | - | 378 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| DatosGrandes | **IDENTICO** | 23 | 12 | EXITED OK exit=0; host rc=0 |
| DatosAnchos | **IDENTICO** | 25 | 11 | EXITED OK exit=0; host rc=0 |
| HeapInfo | **IDENTICO** | 38 | 13 | EXITED OK exit=0; host rc=0 |
| HeapCompact | **IDENTICO** | 264 | 18 | EXITED OK exit=0; host rc=0 |

- tras MathRango: uptimeMs=1142613 fsUsed=577536 vmHeapBytes=6275072 pila libre: run=12616 io=9664 tareaREPL=9664 heap del sistema, minimo libre=6632
- tras ThrowSinAtrapar: uptimeMs=1143678 fsUsed=577536 vmHeapBytes=6275072 pila libre: run=12616 io=9664 tareaREPL=9664 heap del sistema, minimo libre=6632
- tras ThreadTrasMain: uptimeMs=1144726 fsUsed=577536 vmHeapBytes=6275072 pila libre: run=12616 io=9664 tareaREPL=9664 heap del sistema, minimo libre=6632
- tras MachineId: uptimeMs=1145272 fsUsed=577536 vmHeapBytes=6275072 pila libre: run=12616 io=9664 tareaREPL=9664 heap del sistema, minimo libre=6632
- tras DatosGrandes: uptimeMs=1146528 fsUsed=610304 vmHeapBytes=6275072 pila libre: run=12616 io=9664 tareaREPL=9664 heap del sistema, minimo libre=6632
- tras DatosAnchos: uptimeMs=1148610 fsUsed=647168 vmHeapBytes=6275072 pila libre: run=12616 io=9664 tareaREPL=9664 heap del sistema, minimo libre=6632
- tras HeapInfo: uptimeMs=1149214 fsUsed=577536 vmHeapBytes=6275072 pila libre: run=12616 io=9664 tareaREPL=9664 heap del sistema, minimo libre=6632
- tras HeapCompact: uptimeMs=1150160 fsUsed=577536 vmHeapBytes=6275072 pila libre: run=12616 io=9664 tareaREPL=9664 heap del sistema, minimo libre=6632
- ejecutadas (con EXITED) 8 de 10 listadas; no terminaron 0; saltadas 2; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/MathRango.mod | bpgenvm-c\build\tanda\MathRango\MathRango.mod | 1611 | 2270c82e | ok |
| /app/ThrowSinAtrapar.mod | bpgenvm-c\build\tanda\ThrowSinAtrapar\ThrowSinAtrapar.mod | 295 | 9b053410 | ok |
| /app/ThreadTrasMain.mod | bpgenvm-c\build\tanda\ThreadTrasMain\ThreadTrasMain.mod | 532 | 97dd1bb5 | ok |
| /app/MachineId.mod | bpgenvm-c\build\tanda\MachineId\MachineId.mod | 452 | 42a7e155 | ok |
| /app/DatosGrandes.mod | bpgenvm-c\build\tanda\DatosGrandes\DatosGrandes.mod | 34291 | 822e223a | ok (por trozos) |
| /app/DatosAnchos.mod | bpgenvm-c\build\tanda\DatosAnchos\DatosAnchos.mod | 71917 | e70ef4fb | ok (por trozos) |
| /app/HeapInfo.mod | bpgenvm-c\build\tanda\HeapInfo\HeapInfo.mod | 1228 | 53946845 | ok |
| /app/HeapCompact.mod | bpgenvm-c\build\tanda\HeapCompact\HeapCompact.mod | 3560 | 3e213ca1 | ok |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Math: en la zona de packs (pack:Stdlib/Math.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Heap: en la zona de packs (pack:Stdlib/Heap.mod, crc igual): se ejecuta XIP, no se sube
- dependencia IO: en la zona de packs (pack:Stdlib/IO.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados y los artefactos (GuiShot.shot)

### Matriz pruebas x placas

| prueba | rp2350b@COM4 |
|---|---|
| MathRango | IDENTICO |
| ThrowSinAtrapar | IDENTICO |
| ThreadTrasMain | IDENTICO |
| MachineId | NO-PETA |
| GuiWinJson | SALTADA |
| GuiShot | SALTADA |
| DatosGrandes | IDENTICO |
| DatosAnchos | IDENTICO |
| HeapInfo | IDENTICO |
| HeapCompact | IDENTICO |

SALTADA: GuiWinJson en rp2350b@COM4: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: GuiShot en rp2350b@COM4: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  

