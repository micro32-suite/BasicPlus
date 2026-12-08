# Tandas T1 — las placas conducidas

## Tanda 2026-12-08 15:45:09

- manifiesto: `bpgenvm-c\tools\tanda_v9.json` (10 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-07 17:59:53) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-08 15:45:04) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (esp32s31@COM23)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 230 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 10 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 321 | 3 |
| MachineId | MachineId | 820cc555 | 452 | ok | 0 | 11 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 77 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 380 | 8 |
| DatosGrandes | DatosGrandes | 9907ff6f | 34291 | ok | 0 | 15 | 11 |
| DatosAnchos | DatosAnchos | 580d3e40 | 71917 | ok | 0 | 21 | 12 |
| HeapInfo | HeapInfo | 4b75cc0b | 1228 | ok | 0 | 18 | 10 |
| HeapCompact | HeapCompact | f3bdc550 | 3560 | ok | 0 | 16 | 17 |

### Placa esp32s31 - 1C2904FFFED0

- sello: boardName=`esp32s31` uniqueId=`1C2904FFFED0` serverName=`bpvm-esp32s31` serverBuild=`Dec  8 2026 14:32:24` version=`8.5` imageCrc=`11e8aa2e` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: sin comparar: no se que imagen compila el PC para esp32s31
- imagen: arch=243 variant=None cpuFreqHz=320000000 resetReason=software uptimeMs=3528452 fs=995328/5193728 B vmHeapBytes=8369152
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM23
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 800x480)
- inventario /lib+/app: 49 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 187 | 230 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 4 | 10 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 311 | 321 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 14 | 11 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 414 | 64 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 644 | 374 | EXITED OK exit=0 |
| DatosGrandes | **IDENTICO** | 62 | 15 | EXITED OK exit=0; host rc=0 |
| DatosAnchos | **IDENTICO** | 68 | 21 | EXITED OK exit=0; host rc=0 |
| HeapInfo | **IDENTICO** | 70 | 18 | EXITED OK exit=0; host rc=0 |
| HeapCompact | **IDENTICO** | 226 | 16 | EXITED OK exit=0; host rc=0 |

- tras MathRango: uptimeMs=3530303 fsUsed=995328 vmHeapBytes=8369152 pila libre: run=10284 io=9676 tareaREPL=9676 heap del sistema, minimo libre=66740
- tras ThrowSinAtrapar: uptimeMs=3530963 fsUsed=995328 vmHeapBytes=8369152 pila libre: run=12124 io=9676 tareaREPL=9676 heap del sistema, minimo libre=66740
- tras ThreadTrasMain: uptimeMs=3531987 fsUsed=995328 vmHeapBytes=8369152 pila libre: run=10284 io=9676 tareaREPL=9676 heap del sistema, minimo libre=66740
- tras MachineId: uptimeMs=3532991 fsUsed=995328 vmHeapBytes=8369152 pila libre: run=12124 io=9676 tareaREPL=9676 heap del sistema, minimo libre=66740
- tras GuiWinJson: uptimeMs=3535474 fsUsed=999424 vmHeapBytes=8369152 pila libre: run=12124 io=9320 tareaREPL=9320 heap del sistema, minimo libre=66740
- tras GuiShot: uptimeMs=3538143 fsUsed=1007616 vmHeapBytes=8369152 pila libre: run=10284 io=9320 tareaREPL=9320 heap del sistema, minimo libre=66740
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.shot` (8718 B, crc d9978987) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.png`; antes del RUN: no existia
- tras DatosGrandes: uptimeMs=3543314 fsUsed=1040384 vmHeapBytes=8369152 pila libre: run=10284 io=9320 tareaREPL=9320 heap del sistema, minimo libre=66740
- tras DatosAnchos: uptimeMs=3551321 fsUsed=1077248 vmHeapBytes=8369152 pila libre: run=11992 io=9320 tareaREPL=9320 heap del sistema, minimo libre=66740
- tras HeapInfo: uptimeMs=3552239 fsUsed=1007616 vmHeapBytes=8369152 pila libre: run=11992 io=9320 tareaREPL=9320 heap del sistema, minimo libre=66740
- tras HeapCompact: uptimeMs=3554123 fsUsed=1007616 vmHeapBytes=8369152 pila libre: run=11992 io=9320 tareaREPL=9320 heap del sistema, minimo libre=66740
- ejecutadas (con EXITED) 10 de 10 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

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
| /app/DatosGrandes.mod | bpgenvm-c\build\tanda\DatosGrandes\DatosGrandes.mod | 34291 | 9907ff6f | ok (por trozos) |
| /app/DatosAnchos.mod | bpgenvm-c\build\tanda\DatosAnchos\DatosAnchos.mod | 71917 | 580d3e40 | ok (por trozos) |
| /app/HeapInfo.mod | bpgenvm-c\build\tanda\HeapInfo\HeapInfo.mod | 1228 | 4b75cc0b | ok |
| /app/HeapCompact.mod | bpgenvm-c\build\tanda\HeapCompact\HeapCompact.mod | 3560 | f3bdc550 | ok |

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

| prueba | esp32s31@COM23 |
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

NECESITA OJOS: GuiShot en esp32s31@COM23: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.png  

