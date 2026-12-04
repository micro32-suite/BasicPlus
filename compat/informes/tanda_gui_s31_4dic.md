# Tandas T1 — las placas conducidas

## Tanda 2026-12-04 20:59:02

- manifiesto: `bpgenvm-c\tools\tanda_v7.json` (50 pruebas listadas, filtro --prueba GuiWinJson,GuiShot,GuiArbolG2,GuiAnidadaGc)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-04 10:13:55) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-04 17:47:19) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (esp32s31@COM23)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| GuiWinJson | GuiWinJson | ea106f91 | 2041 | ok | 0 | 321 | 17 |
| GuiShot | GuiShot | f794de7d | 1347 | ok | 0 | 401 | 8 |
| GuiArbolG2 | GuiArbolG2 | 7c6be348 | 5305 | ok | 0 | 82 | 39 |
| GuiAnidadaGc | GuiAnidadaGc | ee9de506 | 1124 | ok | 0 | 155 | 1 |

### Placa esp32s31 - 1C2904FFFED0

- sello: boardName=`esp32s31` uniqueId=`1C2904FFFED0` serverName=`bpvm-esp32s31` serverBuild=`Dec  4 2026 18:33:53` version=`8.5` imageCrc=`5d081da4` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: sin comparar: no se que imagen compila el PC para esp32s31
- imagen: arch=243 variant=None cpuFreqHz=320000000 resetReason=software uptimeMs=231883 fs=61440/5193728 B vmHeapBytes=8369152
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM23
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 800x480)
- inventario /lib+/app: 5 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| GuiWinJson | **IDENTICO** | 624 | 69 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 605 | 393 | EXITED OK exit=0 |
| GuiArbolG2 | **IDENTICO** | 788 | 73 | EXITED OK exit=0; host rc=0 |
| GuiAnidadaGc | **IDENTICO** | 16228 | 147 | EXITED OK exit=0; host rc=0 |

- tras GuiWinJson: uptimeMs=234705 fsUsed=69632 vmHeapBytes=8369152 pila libre: run=12448 io=9468 tareaREPL=9468 heap del sistema, minimo libre=170496
- tras GuiShot: uptimeMs=237057 fsUsed=77824 vmHeapBytes=8369152 pila libre: run=11364 io=9468 tareaREPL=9468 heap del sistema, minimo libre=170372
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.shot` (8718 B, crc d9978987) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.png`; antes del RUN: no existia
- tras GuiArbolG2: uptimeMs=241093 fsUsed=81920 vmHeapBytes=8369152 pila libre: run=11364 io=9468 tareaREPL=9468 heap del sistema, minimo libre=168404
- tras GuiAnidadaGc: uptimeMs=258877 fsUsed=77824 vmHeapBytes=8369152 pila libre: run=13444 io=9468 tareaREPL=9468 heap del sistema, minimo libre=168404
- ejecutadas (con EXITED) 4 de 4 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/main.win | samples\formdemo\resources\main.win | 390 | 548edd67 | ok |
| /app/GuiWinJson.mod | bpgenvm-c\build\tanda\GuiWinJson\GuiWinJson.mod | 2041 | ea106f91 | ok |
| /app/GuiShot.mod | bpgenvm-c\build\tanda\GuiShot\GuiShot.mod | 1347 | f794de7d | ok |
| /app/GuiArbolG2.mod | bpgenvm-c\build\tanda\GuiArbolG2\GuiArbolG2.mod | 5305 | 7c6be348 | ok (por trozos) |
| /app/GuiAnidadaGc.mod | bpgenvm-c\build\tanda\GuiAnidadaGc\GuiAnidadaGc.mod | 1124 | ee9de506 | ok |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Gui: en la zona de packs (pack:Stdlib/Gui.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Json: en la zona de packs (pack:Stdlib/Json.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Collections: en la zona de packs (pack:Stdlib/Collections.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Str: en la zona de packs (pack:Stdlib/Str.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados y los artefactos (GuiShot.shot)

### Matriz pruebas x placas

| prueba | esp32s31@COM23 |
|---|---|
| GuiWinJson | IDENTICO |
| GuiShot | NO-PETA |
| GuiArbolG2 | IDENTICO |
| GuiAnidadaGc | IDENTICO |

NECESITA OJOS: GuiShot en esp32s31@COM23: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.png  

