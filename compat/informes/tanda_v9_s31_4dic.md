# Tandas T1 — las placas conducidas

## Tanda 2026-12-04 16:49:01

- manifiesto: `bpgenvm-c\tools\tanda_v9.json` (10 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-04 10:13:55) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-03 13:27:07) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (esp32s31@COM23)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 2270c82e | 1611 | ok | 0 | 14 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 9b053410 | 295 | ok | 1 | 14 | 1 |
| ThreadTrasMain | ThreadTrasMain | 97dd1bb5 | 532 | ok | 0 | 337 | 3 |
| MachineId | MachineId | 42a7e155 | 452 | ok | 0 | 15 | 3 |
| GuiWinJson | GuiWinJson | ea106f91 | 2041 | ok | 0 | 88 | 17 |
| GuiShot | GuiShot | f794de7d | 1347 | ok | 0 | 398 | 8 |
| DatosGrandes | DatosGrandes | 822e223a | 34291 | ok | 0 | 15 | 11 |
| DatosAnchos | DatosAnchos | e70ef4fb | 71917 | ok | 0 | 15 | 12 |
| HeapInfo | HeapInfo | 53946845 | 1228 | ok | 0 | 14 | 10 |
| HeapCompact | HeapCompact | 3e213ca1 | 3560 | ok | 0 | 20 | 17 |

### Placa esp32s31 - 1C2904FFFED0

- sello: boardName=`esp32s31` uniqueId=`1C2904FFFED0` serverName=`bpvm-esp32s31` serverBuild=`Dec  4 2026 16:39:36` version=`8.5` imageCrc=`3d862b22` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: sin comparar: no se que imagen compila el PC para esp32s31
- imagen: arch=243 variant=None cpuFreqHz=320000000 resetReason=software uptimeMs=63322 fs=188416/5193728 B vmHeapBytes=16233472
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM23
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 19 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 189 | 14 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 6 | 14 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 312 | 337 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 17 | 15 | EXITED OK exit=0 |
| GuiWinJson | **SALTADA** | - | 88 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| GuiShot | **SALTADA** | - | 398 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| DatosGrandes | **IDENTICO** | 62 | 15 | EXITED OK exit=0; host rc=0 |
| DatosAnchos | **IDENTICO** | 68 | 15 | EXITED OK exit=0; host rc=0 |
| HeapInfo | **IDENTICO** | 74 | 14 | EXITED OK exit=0; host rc=0 |
| HeapCompact | **IDENTICO** | 421 | 20 | EXITED OK exit=0; host rc=0 |

- tras MathRango: uptimeMs=64607 fsUsed=192512 vmHeapBytes=16233472 pila libre: run=13556 io=8720 tareaREPL=8720 heap del sistema, minimo libre=183844
- tras ThrowSinAtrapar: uptimeMs=65161 fsUsed=192512 vmHeapBytes=16233472 pila libre: run=13556 io=8720 tareaREPL=8720 heap del sistema, minimo libre=183844
- tras ThreadTrasMain: uptimeMs=66276 fsUsed=192512 vmHeapBytes=16233472 pila libre: run=13484 io=8720 tareaREPL=8720 heap del sistema, minimo libre=183844
- tras MachineId: uptimeMs=66995 fsUsed=192512 vmHeapBytes=16233472 pila libre: run=13484 io=8720 tareaREPL=8720 heap del sistema, minimo libre=183844
- tras DatosGrandes: uptimeMs=70827 fsUsed=225280 vmHeapBytes=16233472 pila libre: run=13484 io=8720 tareaREPL=8720 heap del sistema, minimo libre=183780
- tras DatosAnchos: uptimeMs=78369 fsUsed=262144 vmHeapBytes=16233472 pila libre: run=13484 io=8720 tareaREPL=8720 heap del sistema, minimo libre=183716
- tras HeapInfo: uptimeMs=79136 fsUsed=192512 vmHeapBytes=16233472 pila libre: run=11940 io=8720 tareaREPL=8720 heap del sistema, minimo libre=183716
- tras HeapCompact: uptimeMs=81155 fsUsed=192512 vmHeapBytes=16233472 pila libre: run=11924 io=8720 tareaREPL=8720 heap del sistema, minimo libre=178604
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

- dependencia Core: ya en /lib/Core.mod (crc igual; resuelto por nombre, como el RUN)
- dependencia Math: ya en /lib/Math.mod (crc igual; resuelto por nombre, como el RUN)
- dependencia Machine: ya en /lib/Machine.mod (crc igual; resuelto por nombre, como el RUN)
- dependencia Heap: ya en /lib/Heap.mod (crc igual; resuelto por nombre, como el RUN)
- dependencia IO: ya en /lib/IO.mod (crc igual; resuelto por nombre, como el RUN)
- limpieza: 0 fichero(s) de /app borrados y los artefactos (GuiShot.shot)

### Matriz pruebas x placas

| prueba | esp32s31@COM23 |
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

SALTADA: GuiWinJson en esp32s31@COM23: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: GuiShot en esp32s31@COM23: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  

