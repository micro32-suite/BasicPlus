# Tandas T1 — las placas conducidas

## Tanda 2026-12-05 16:25:12

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\h5\tanda_931_lista.json` (13 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-05 13:01:36) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-05 13:01:20) - sabor `v2-gui1-lvgl0`
- placas conectadas: 2 (esp32s31@COM23, stm32u575@COM5)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 11 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 10 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 331 | 3 |
| MachineId | MachineId | 820cc555 | 452 | ok | 0 | 12 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 66 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 392 | 8 |
| ErroresConTipo | ErroresConTipo | f2019bc4 | 10833 | ok | 0 | 32 | 48 |
| ParseNumero | ParseNumero | 6f07db60 | 3359 | ok | 0 | 12 | 52 |
| Utf8Descodifica | Utf8Descodifica | 1d74e213 | 9055 | ok | 0 | 33 | 76 |
| CharCodeAtFuera | CharCodeAtFuera | 65252865 | 2261 | ok | 0 | 13 | 12 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 14 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 27 | 23 |
| UartPcPlaca | UartPcPlaca | 9e6c0e92 | 2160 | ok | 0 | 30 | 8 |

### Placa esp32s31 - 1C2904FFFED0

- sello: boardName=`esp32s31` uniqueId=`1C2904FFFED0` serverName=`bpvm-esp32s31` serverBuild=`Dec  5 2026 16:09:21` version=`8.5` imageCrc=`ea12c959` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS"]
- imagen: sin comparar: no se que imagen compila el PC para esp32s31
- imagen: arch=243 variant=None cpuFreqHz=320000000 resetReason=software uptimeMs=445889 fs=73728/5193728 B vmHeapBytes=8369152
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM23
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: si (INFO screenW x screenH = 800x480)
- inventario /lib+/app: 8 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 187 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 5 | 10 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 307 | 331 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 15 | 12 | EXITED OK exit=0 |
| GuiWinJson | **IDENTICO** | 699 | 67 | EXITED OK exit=0; host rc=0 |
| GuiShot | **NO-PETA** | 615 | 400 | EXITED OK exit=0 |
| ErroresConTipo | **ASERCIONES** | 638 | 32 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ParseNumero | **IDENTICO** | 498 | 12 | EXITED OK exit=0; host rc=0 |
| Utf8Descodifica | **IDENTICO** | 767 | 33 | EXITED OK exit=0; host rc=0 |
| CharCodeAtFuera | **IDENTICO** | 114 | 13 | EXITED OK exit=0; host rc=0 |
| NatErrores | **IDENTICO** | 149 | 14 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (RV32IMAFC_ILP32F) |
| NatEstrecha | **IDENTICO** | 203 | 27 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (RV32IMAFC_ILP32F) |
| UartPcPlaca | **ASERCIONES** | 153 | 30 | 6 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=447219 fsUsed=77824 vmHeapBytes=8369152 pila libre: run=12644 io=9824 tareaREPL=9824 heap del sistema, minimo libre=176632
- tras ThrowSinAtrapar: uptimeMs=447780 fsUsed=77824 vmHeapBytes=8369152 pila libre: run=12644 io=9824 tareaREPL=9824 heap del sistema, minimo libre=176632
- tras ThreadTrasMain: uptimeMs=448707 fsUsed=77824 vmHeapBytes=8369152 pila libre: run=12644 io=9776 tareaREPL=9776 heap del sistema, minimo libre=176632
- tras MachineId: uptimeMs=449398 fsUsed=77824 vmHeapBytes=8369152 pila libre: run=12644 io=9776 tareaREPL=9776 heap del sistema, minimo libre=176632
- tras GuiWinJson: uptimeMs=452488 fsUsed=81920 vmHeapBytes=8369152 pila libre: run=12432 io=9468 tareaREPL=9468 heap del sistema, minimo libre=170496
- tras GuiShot: uptimeMs=454911 fsUsed=90112 vmHeapBytes=8369152 pila libre: run=11348 io=9468 tareaREPL=9468 heap del sistema, minimo libre=170372
- artefacto GuiShot.shot de GuiShot: bajado a `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.shot` (8718 B, crc d9978987) -> PNG `C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.png`; antes del RUN: no existia
- tras ErroresConTipo: uptimeMs=459317 fsUsed=98304 vmHeapBytes=8369152 pila libre: run=11772 io=9468 tareaREPL=9468 heap del sistema, minimo libre=170372
- tras ParseNumero: uptimeMs=460820 fsUsed=90112 vmHeapBytes=8369152 pila libre: run=11772 io=9468 tareaREPL=9468 heap del sistema, minimo libre=170372
- tras Utf8Descodifica: uptimeMs=463222 fsUsed=98304 vmHeapBytes=8369152 pila libre: run=11348 io=9468 tareaREPL=9468 heap del sistema, minimo libre=170372
- tras CharCodeAtFuera: uptimeMs=464063 fsUsed=90112 vmHeapBytes=8369152 pila libre: run=11348 io=9468 tareaREPL=9468 heap del sistema, minimo libre=170372
- tras NatErrores: uptimeMs=466232 fsUsed=94208 vmHeapBytes=8369152 pila libre: run=11216 io=9468 tareaREPL=9468 heap del sistema, minimo libre=167012
- tras NatEstrecha: uptimeMs=467964 fsUsed=90112 vmHeapBytes=8369152 pila libre: run=11640 io=9468 tareaREPL=9468 heap del sistema, minimo libre=167012
- tras UartPcPlaca: uptimeMs=469168 fsUsed=86016 vmHeapBytes=8369152 pila libre: run=11640 io=9468 tareaREPL=9468 heap del sistema, minimo libre=167012
- ejecutadas (con EXITED) 13 de 13 listadas; no terminaron 0; saltadas 0; no llegaron a arrancar 0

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
| /app/ErroresConTipo.mod | bpgenvm-c\build\tanda\ErroresConTipo\ErroresConTipo.mod | 10833 | f2019bc4 | ok (por trozos) |
| /app/ParseNumero.mod | bpgenvm-c\build\tanda\ParseNumero\ParseNumero.mod | 3359 | 6f07db60 | ok |
| /app/Utf8Descodifica.mod | bpgenvm-c\build\tanda\Utf8Descodifica\Utf8Descodifica.mod | 9055 | 1d74e213 | ok (por trozos) |
| /app/CharCodeAtFuera.mod | bpgenvm-c\build\tanda\CharCodeAtFuera\CharCodeAtFuera.mod | 2261 | 65252865 | ok |
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-RV32IMAFC_ILP32F\NatErrores.mod | 7239 | b1123a01 | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-RV32IMAFC_ILP32F\NatEstrecha.mod | 3254 | 86d2d68b | ok |
| /app/UartPcPlaca.mod | bpgenvm-c\build\tanda\UartPcPlaca\UartPcPlaca.mod | 2160 | 9e6c0e92 | ok |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Math: en la zona de packs (pack:Stdlib/Math.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Gui: en la zona de packs (pack:Stdlib/Gui.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Json: en la zona de packs (pack:Stdlib/Json.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Collections: en la zona de packs (pack:Stdlib/Collections.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Str: en la zona de packs (pack:Stdlib/Str.mod, crc igual): se ejecuta XIP, no se sube
- dependencia IO: en la zona de packs (pack:Stdlib/IO.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Packs: en la zona de packs (pack:Stdlib/Packs.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Uart: en la zona de packs (pack:Stdlib/Uart.mod, crc igual): se ejecuta XIP, no se sube
- dependencia modPcUart: en la zona de packs (pack:Stdlib/modPcUart.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados y los artefactos (GuiShot.shot)

### Placa stm32u575 - 203436414230500D00350041

- sello: boardName=`stm32u575` uniqueId=`203436414230500D00350041` serverName=`bpvm-stm32` serverBuild=`Dec  5 2026 16:09:03` version=`8.5` imageCrc=`1a3011f4` capacidades=["META", "FILES", "TERMINAL", "PACKS"]
- imagen: la COMPILADA en el PC: bpgenvm-c/stm32/Nucleo_u575b/Nucleo_u575b/Debug/Nucleo_u575b.elf (05-12 16:09)
- imagen: arch=40 variant=None cpuFreqHz=160000000 resetReason=software uptimeMs=551773 fs=188416/516096 B vmHeapBytes=507904
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM5
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 1 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 196 | 11 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 7 | 10 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 310 | 331 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 23 | 12 | EXITED OK exit=0 |
| GuiWinJson | **SALTADA** | - | 66 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| GuiShot | **SALTADA** | - | 392 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| ErroresConTipo | **ASERCIONES** | 677 | 32 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ParseNumero | **IDENTICO** | 509 | 12 | EXITED OK exit=0; host rc=0 |
| Utf8Descodifica | **IDENTICO** | 817 | 33 | EXITED OK exit=0; host rc=0 |
| CharCodeAtFuera | **IDENTICO** | 121 | 13 | EXITED OK exit=0; host rc=0 |
| NatErrores | **IDENTICO** | 159 | 14 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (ARMV8M_MAIN_SOFTFP) |
| NatEstrecha | **IDENTICO** | 212 | 27 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (ARMV8M_MAIN_SOFTFP) |
| UartPcPlaca | **ASERCIONES** | 96 | 30 | 6 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=552953 fsUsed=196608 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThrowSinAtrapar: uptimeMs=553615 fsUsed=196608 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ThreadTrasMain: uptimeMs=554584 fsUsed=196608 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras MachineId: uptimeMs=555309 fsUsed=196608 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ErroresConTipo: uptimeMs=558232 fsUsed=204800 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras ParseNumero: uptimeMs=559431 fsUsed=196608 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras Utf8Descodifica: uptimeMs=561959 fsUsed=204800 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras CharCodeAtFuera: uptimeMs=562687 fsUsed=196608 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras NatErrores: uptimeMs=564482 fsUsed=196608 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras NatEstrecha: uptimeMs=565807 fsUsed=196608 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- tras UartPcPlaca: uptimeMs=566636 fsUsed=188416 vmHeapBytes=507904 pila libre: run=-1 io=3248 tareaREPL=None heap del sistema, minimo libre=None
- ejecutadas (con EXITED) 11 de 13 listadas; no terminaron 0; saltadas 2; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/MathRango.mod | bpgenvm-c\build\tanda\MathRango\MathRango.mod | 1611 | 20879ea5 | ok |
| /app/ThrowSinAtrapar.mod | bpgenvm-c\build\tanda\ThrowSinAtrapar\ThrowSinAtrapar.mod | 295 | 7f318799 | ok |
| /app/ThreadTrasMain.mod | bpgenvm-c\build\tanda\ThreadTrasMain\ThreadTrasMain.mod | 532 | 8c5bcf3b | ok |
| /app/MachineId.mod | bpgenvm-c\build\tanda\MachineId\MachineId.mod | 452 | 820cc555 | ok |
| /app/ErroresConTipo.mod | bpgenvm-c\build\tanda\ErroresConTipo\ErroresConTipo.mod | 10833 | f2019bc4 | ok (por trozos) |
| /app/ParseNumero.mod | bpgenvm-c\build\tanda\ParseNumero\ParseNumero.mod | 3359 | 6f07db60 | ok |
| /app/Utf8Descodifica.mod | bpgenvm-c\build\tanda\Utf8Descodifica\Utf8Descodifica.mod | 9055 | 1d74e213 | ok (por trozos) |
| /app/CharCodeAtFuera.mod | bpgenvm-c\build\tanda\CharCodeAtFuera\CharCodeAtFuera.mod | 2261 | 65252865 | ok |
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-ARMV8M_MAIN_SOFTFP\NatErrores.mod | 6683 | 9d803961 | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-ARMV8M_MAIN_SOFTFP\NatEstrecha.mod | 3014 | 938817bb | ok |
| /app/UartPcPlaca.mod | bpgenvm-c\build\tanda\UartPcPlaca\UartPcPlaca.mod | 2160 | 9e6c0e92 | ok |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Math: en la zona de packs (pack:Stdlib/Math.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Collections: en la zona de packs (pack:Stdlib/Collections.mod, crc igual): se ejecuta XIP, no se sube
- dependencia IO: en la zona de packs (pack:Stdlib/IO.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Str: en la zona de packs (pack:Stdlib/Str.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Json: en la zona de packs (pack:Stdlib/Json.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Packs: en la zona de packs (pack:Stdlib/Packs.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Uart: en la zona de packs (pack:Stdlib/Uart.mod, crc igual): se ejecuta XIP, no se sube
- dependencia modPcUart: en la zona de packs (pack:Stdlib/modPcUart.mod, crc igual): se ejecuta XIP, no se sube
- limpieza: 0 fichero(s) de /app borrados y los artefactos (GuiShot.shot)

### Matriz pruebas x placas

| prueba | esp32s31@COM23 | stm32u575@COM5 |
|---|---|---|
| MathRango | IDENTICO | IDENTICO |
| ThrowSinAtrapar | IDENTICO | IDENTICO |
| ThreadTrasMain | IDENTICO | IDENTICO |
| MachineId | NO-PETA | NO-PETA |
| GuiWinJson | IDENTICO | SALTADA |
| GuiShot | NO-PETA | SALTADA |
| ErroresConTipo | ASERCIONES | ASERCIONES |
| ParseNumero | IDENTICO | IDENTICO |
| Utf8Descodifica | IDENTICO | IDENTICO |
| CharCodeAtFuera | IDENTICO | IDENTICO |
| NatErrores | IDENTICO | IDENTICO |
| NatEstrecha | IDENTICO | IDENTICO |
| UartPcPlaca | ASERCIONES | ASERCIONES |

NECESITA OJOS: GuiShot en esp32s31@COM23: C:\lenguajes\pm\bpgenvm-c\build\tanda\GuiShot\esp32s31_1C2904FFFED0\GuiShot.png  
SALTADA: GuiWinJson en stm32u575@COM5: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: GuiShot en stm32u575@COM5: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  


## Tanda 2026-12-05 16:59:02

- manifiesto: `..\..\Users\Eduardo\AppData\Local\Temp\claude\2cbf9ff7f3759075\576fc834-e260-4649-ba6c-131c549812a9\scratchpad\h5\tanda_931_lista.json` (13 pruebas listadas)
- oraculo: jar `toolchain\lexer-java\target\basicplus-frontend.jar` (2026-12-05 13:01:36) - exe `bpgenvm-c\build\bpgenvm-c.exe` (2026-12-05 13:01:20) - sabor `v2-gui1-lvgl0`
- placas conectadas: 1 (rp2350a@COM11)

### Oraculo por prueba (PC)

| prueba | modulo | crc .mod | tamano | compilacion | host rc | ms host | lineas salida |
|---|---|---|---|---|---|---|---|
| MathRango | MathRango | 20879ea5 | 1611 | ok | 0 | 15 | 29 |
| ThrowSinAtrapar | ThrowSinAtrapar | 7f318799 | 295 | ok | 1 | 10 | 1 |
| ThreadTrasMain | ThreadTrasMain | 8c5bcf3b | 532 | ok | 0 | 337 | 3 |
| MachineId | MachineId | 820cc555 | 452 | ok | 0 | 11 | 3 |
| GuiWinJson | GuiWinJson | da986853 | 2041 | ok | 0 | 64 | 17 |
| GuiShot | GuiShot | 567b251c | 1347 | ok | 0 | 388 | 8 |
| ErroresConTipo | ErroresConTipo | f2019bc4 | 10833 | ok | 0 | 31 | 48 |
| ParseNumero | ParseNumero | 6f07db60 | 3359 | ok | 0 | 10 | 52 |
| Utf8Descodifica | Utf8Descodifica | 1d74e213 | 9055 | ok | 0 | 34 | 76 |
| CharCodeAtFuera | CharCodeAtFuera | 65252865 | 2261 | ok | 0 | 11 | 12 |
| NatErrores | NatErrores | 10aa73ed | 4415 | ok | 0 | 12 | 13 |
| NatEstrecha | NatEstrecha | 4ee536d8 | 2056 | ok | 0 | 11 | 23 |
| UartPcPlaca | UartPcPlaca | 9e6c0e92 | 2160 | ok | 0 | 29 | 8 |

### Placa rp2350a - 16DC4045D878A3DD

- sello: boardName=`rp2350a` uniqueId=`16DC4045D878A3DD` serverName=`bpvm-pico` serverBuild=`Dec  5 2026 16:51:57` version=`8.5` imageCrc=`9bd17cfc` capacidades=["META", "FILES", "TERMINAL", "DEBUG", "PACKS", "BOOTSEL"]
- imagen: la COMPILADA en el PC: bpgenvm-c/pico/build/bpvm_pico.elf (05-12 16:52)
- imagen: arch=40 variant=A cpuFreqHz=150000000 resetReason=reinicio pedido uptimeMs=202181 fs=110592/1048576 B vmHeapBytes=287672
- al conectar: nada corria (KILL: NO_SESSION)
- transporte: serie COM11
- idioma: en (el de su ENV; su oraculo, en el mismo)
- pantalla: no (INFO sin screenW/screenH: la imagen no lleva LVGL)
- inventario /lib+/app: 10 ficheros en /lib+/app, omitidos=0

| prueba | veredicto | ms placa | ms host | detalle |
|---|---|---|---|---|
| MathRango | **IDENTICO** | 22 | 15 | EXITED OK exit=0; host rc=0 |
| ThrowSinAtrapar | **IDENTICO** | 194 | 10 | EXITED RUNTIME_ERROR exit=1 (exception not caught: Core.IndexError: ALOAD: index out of range 99 (length=3)) en ThrowSinAtrapar.bp:26; host rc=1 |
| ThreadTrasMain | **IDENTICO** | 309 | 337 | EXITED OK exit=0; host rc=0 |
| MachineId | **NO-PETA** | 8 | 11 | EXITED OK exit=0 |
| GuiWinJson | **SALTADA** | - | 64 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| GuiShot | **SALTADA** | - | 388 | necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL) |
| ErroresConTipo | **ASERCIONES** | 511 | 31 | 0 comprobaciones OK y ninguna mala (EXITED OK exit=0) |
| ParseNumero | **IDENTICO** | 137 | 10 | EXITED OK exit=0; host rc=0 |
| Utf8Descodifica | **IDENTICO** | 509 | 34 | EXITED OK exit=0; host rc=0 |
| CharCodeAtFuera | **IDENTICO** | 36 | 11 | EXITED OK exit=0; host rc=0 |
| NatErrores | **IDENTICO** | 44 | 12 | EXITED OK exit=0; host rc=0; nativo 12/12 thunks (ARMV8M_MAIN_SOFTFP) |
| NatEstrecha | **IDENTICO** | 52 | 11 | EXITED OK exit=0; host rc=0; nativo 7/7 thunks (ARMV8M_MAIN_SOFTFP) |
| UartPcPlaca | **ASERCIONES** | 174 | 29 | 6 comprobaciones OK y ninguna mala (EXITED OK exit=0) |

- tras MathRango: uptimeMs=202846 fsUsed=114688 vmHeapBytes=287672 pila libre: run=12736 io=9688 tareaREPL=9688 heap del sistema, minimo libre=6632
- tras ThrowSinAtrapar: uptimeMs=203448 fsUsed=114688 vmHeapBytes=287672 pila libre: run=13176 io=9688 tareaREPL=9688 heap del sistema, minimo libre=6632
- tras ThreadTrasMain: uptimeMs=204173 fsUsed=114688 vmHeapBytes=287672 pila libre: run=12736 io=9688 tareaREPL=9688 heap del sistema, minimo libre=6632
- tras MachineId: uptimeMs=204704 fsUsed=114688 vmHeapBytes=287672 pila libre: run=12736 io=9688 tareaREPL=9688 heap del sistema, minimo libre=6632
- tras ErroresConTipo: uptimeMs=206195 fsUsed=122880 vmHeapBytes=287672 pila libre: run=12144 io=9688 tareaREPL=9688 heap del sistema, minimo libre=6632
- tras ParseNumero: uptimeMs=206763 fsUsed=114688 vmHeapBytes=287672 pila libre: run=12360 io=9688 tareaREPL=9688 heap del sistema, minimo libre=6632
- tras Utf8Descodifica: uptimeMs=208283 fsUsed=122880 vmHeapBytes=287672 pila libre: run=12360 io=9688 tareaREPL=9688 heap del sistema, minimo libre=6632
- tras CharCodeAtFuera: uptimeMs=208729 fsUsed=114688 vmHeapBytes=287672 pila libre: run=12360 io=9688 tareaREPL=9688 heap del sistema, minimo libre=6632
- tras NatErrores: uptimeMs=209898 fsUsed=118784 vmHeapBytes=287672 pila libre: run=12360 io=9688 tareaREPL=9688 heap del sistema, minimo libre=6352
- tras NatEstrecha: uptimeMs=210803 fsUsed=114688 vmHeapBytes=287672 pila libre: run=12064 io=9688 tareaREPL=9688 heap del sistema, minimo libre=6352
- tras UartPcPlaca: uptimeMs=211703 fsUsed=114688 vmHeapBytes=287672 pila libre: run=12360 io=9688 tareaREPL=9688 heap del sistema, minimo libre=6352
- ejecutadas (con EXITED) 11 de 13 listadas; no terminaron 0; saltadas 2; no llegaron a arrancar 0

subido a /app:

| remoto | origen | tamano | crc32 | resultado |
|---|---|---|---|---|
| /app/MathRango.mod | bpgenvm-c\build\tanda\MathRango\MathRango.mod | 1611 | 20879ea5 | ok |
| /app/ThrowSinAtrapar.mod | bpgenvm-c\build\tanda\ThrowSinAtrapar\ThrowSinAtrapar.mod | 295 | 7f318799 | ok |
| /app/ThreadTrasMain.mod | bpgenvm-c\build\tanda\ThreadTrasMain\ThreadTrasMain.mod | 532 | 8c5bcf3b | ok |
| /app/MachineId.mod | bpgenvm-c\build\tanda\MachineId\MachineId.mod | 452 | 820cc555 | ok |
| /app/ErroresConTipo.mod | bpgenvm-c\build\tanda\ErroresConTipo\ErroresConTipo.mod | 10833 | f2019bc4 | ok (por trozos) |
| /app/ParseNumero.mod | bpgenvm-c\build\tanda\ParseNumero\ParseNumero.mod | 3359 | 6f07db60 | ok |
| /app/Utf8Descodifica.mod | bpgenvm-c\build\tanda\Utf8Descodifica\Utf8Descodifica.mod | 9055 | 1d74e213 | ok (por trozos) |
| /app/CharCodeAtFuera.mod | bpgenvm-c\build\tanda\CharCodeAtFuera\CharCodeAtFuera.mod | 2261 | 65252865 | ok |
| /app/NatErrores.mod | bpgenvm-c\build\tanda\NatErrores\aot-ARMV8M_MAIN_SOFTFP\NatErrores.mod | 6683 | 9d803961 | ok (por trozos) |
| /app/NatEstrecha.mod | bpgenvm-c\build\tanda\NatEstrecha\aot-ARMV8M_MAIN_SOFTFP\NatEstrecha.mod | 3014 | 938817bb | ok |
| /app/UartPcPlaca.mod | bpgenvm-c\build\tanda\UartPcPlaca\UartPcPlaca.mod | 2160 | 9e6c0e92 | ok |

notas de dependencias:

- dependencia Core: en la zona de packs (pack:Stdlib/Core.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Math: en la zona de packs (pack:Stdlib/Math.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Machine: en la zona de packs (pack:Stdlib/Machine.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Collections: en la zona de packs (pack:Stdlib/Collections.mod, crc igual): se ejecuta XIP, no se sube
- dependencia IO: en la zona de packs (pack:Stdlib/IO.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Str: en la zona de packs (pack:Stdlib/Str.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Json: en la zona de packs (pack:Stdlib/Json.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Packs: en la zona de packs (pack:Stdlib/Packs.mod, crc igual): se ejecuta XIP, no se sube
- dependencia Uart: en la zona de packs (pack:Stdlib/Uart.mod, crc igual): se ejecuta XIP, no se sube
- dependencia modPcUart: en la zona de packs (pack:Stdlib/modPcUart.mod, crc igual): se ejecuta XIP, no se sube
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
| ParseNumero | IDENTICO |
| Utf8Descodifica | IDENTICO |
| CharCodeAtFuera | IDENTICO |
| NatErrores | IDENTICO |
| NatEstrecha | IDENTICO |
| UartPcPlaca | ASERCIONES |

SALTADA: GuiWinJson en rp2350a@COM11: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  
SALTADA: GuiShot en rp2350a@COM11: necesita pantalla y la placa no la tiene (INFO sin screenW/screenH: la imagen no lleva LVGL)  

