# BasicPlus — inicio rápido

> 🇬🇧 [English version](en/QUICKSTART.md)

De cero a un LED parpadeando (o un "hola" por consola) en pocos minutos,
por plataforma: PC, RP2350 (Pico 2 / Metro), ESP32-S3, ESP32-C3, C5 y C6,
ESP32-P4, ESP32-S31 y STM32 (Nucleo y Discovery). Para el detalle fino de cada port:
los README de `bpgenvm-c/pico`, `bpgenvm-c/esp32` y `bpgenvm-c/stm32`, y el
`sdkconfig.defaults` de `bpgenvm-c/esp32p4`, `esp32c3`, `esp32c5`,
`esp32c6` y `esp32s31`.

> **Las placas con pantalla** (la C5, la C6, las P4, la S31 y la Discovery)
> necesitan, además de la imagen, **sus packs**: desde V7 la GUI no va en el
> firmware. Qué grabar y cómo: [Los packs de la
> placa](INSTALAR_FIRMWARE.md#packs); o, de una vez, el guion de tu placa
> ([guía del IDE §14.1](guia-ide.html#guiones-instalacion)).

---

## 1. PC (sin placa) — 5 minutos

Requisitos: JDK 8+, Maven, GCC (MinGW en Windows), `make`. Opcional, para
`function native` en placa: el **Arm GNU Toolchain** (`arm-none-eabi-gcc`)
para RP2350/STM32 y el RISC-V del ESP-IDF (`riscv32-esp-elf-gcc`) para el
ESP32-P4, la S31, la C3, la C5 y la C6 — instalación y configuración en la [guía del
IDE](guia-ide.html#aot).

```sh
# Toolchain (el formato de los packs, la VM Java y el compilador, en este orden) y VM C de host
mvn -f toolchain/pack/pom.xml install
mvn -f toolchain/miVM/pom.xml install
mvn -f toolchain/lexer-java/pom.xml install
cd bpgenvm-c && make && cd ..

# Compilar y ejecutar el blink en AMBAS VMs (en PC los GPIO loggean)
java -jar toolchain/lexer-java/target/basicplus-frontend.jar samples/blink.bp \
     --compile samples --backend=mivm
java -jar toolchain/miVM/target/bpgenvm-1.0.jar samples/Blink.mod
bpgenvm-c/build/bpgenvm-c --libdir=bpstdlib samples/Blink.mod     # --libdir: dónde está la stdlib
```

Si la salida del programa no es idéntica en las dos (las cabeceras de cada
VM sí difieren), eso es un bug nuestro: la paridad dual-VM es el invariante
del proyecto.

**El IDE** (recomendado para todo lo que sigue):

```sh
mvn -f toolchain/BpIde/pom.xml package
java -jar toolchain/BpIde/target/BpIde-9.0.jar     # o bpide.bat, en la raíz (cambia antes su ruta)
```

Abre `samples/blink.bp`, botón **Compilar**, menú **Ejecutar** — la salida
aparece en la consola inferior. **Ejecutar → Parar (Ctrl+F2)** aborta un
programa en marcha.

---

## 2. Raspberry Pi Pico 2 / Adafruit Metro RP2350

**Una sola imagen de firmware vale para las dos placas** — la variante
del chip (A/B) la detecta el firmware por hardware; lo demás se decide en
runtime (abajo, el caso Metro).

**Flashear**: BOOTSEL pulsado al conectar el USB → unidad `RP2350` →
copia `bpvm_pico.uf2` → la placa rebota sola con la VM dentro. Dónde
conseguir/compilar la imagen y el caso Metro:
[INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md).

**Primer programa desde el IDE**:

1. Abre el IDE → el explorador de la placa (abajo, a la izquierda) → selecciona
   el puerto de la placa → **Conectar**. **La primera vez**, una placa recién grabada
   viene sin particiones: el IDE se ofrece a abrir la **Gestión de placa** →
   *Proponer por defecto* → *Aplicar tamaños*, y la placa se reinicia ([guía
   del IDE §9.2](guia-ide.html#particiones); la C5 y la P4 de Waveshare se
   reparten solas). Después verás el árbol de ficheros del micro (`/lib`
   con la stdlib de la imagen —casi vacío si la placa lleva el
   `Stdlib.pack`—, `/app`, `/sys`).
2. Abre `samples/blink.bp` → **En la placa**. El IDE sube el `.mod`
   (y las dependencias que falten) y el LED parpadea. La salida del
   programa llega a la consola.
3. En la consola del micro (el prompt `/ >` bajo la Consola, [guía del
   IDE §7](guia-ide.html#consola)): `help` lista los comandos (`dir`, `run`,
   `kill`, `autorun`, `log`, `save`, `reset`…).

**Hacerlo autónomo**: con tu programa ya en la placa,

```
/> autorun Blink      ← escribe /sys/auto.txt y lo persiste
/> reset
```

A partir de ahí la placa arranca tu programa sola al enchufarla, sin PC.
El IDE puede conectarse igualmente con el programa corriendo: `kill` lo
para, `autorun off` lo retira. Nunca hace falta reflashear.

**Dos núcleos** (desde V7): la imagen usa los dos del RP2350, y dos hilos
de tu programa corren a la vez. Un programa de un solo hilo no gana nada:
`vm.runs=1` en el ENV lo deja con uno ([el detalle y su limitación
conocida](INSTALAR_FIRMWARE.md#nucleos)).

**Metro RP2350 (variante B)**: los 48 GPIO salen solos (variante detectada).
Lo demás va en dos sitios:

- **PSRAM** (8 MB como heap): `psram=1` en el **ENV** de la placa — botón
  **Entorno** del IDE, casilla PSRAM ([guía del IDE §9.3](guia-ide.html#entorno));
  el firmware lo lee al arrancar, así que `reset` después.
- **Identidad y pines de la placa** (`name`, `ledPin`, `neopixelPin`): un
  `/sys/board.json` subido desde el IDE; plantilla en
  `firmware/boards/metro-rp2350b.json` del paquete (`bpgenvm-c/pico/boards/` en el repo). `name` es lo que devuelve
  `Machine.getBoard()`; con `neopixelPin` el firmware enciende el NeoPixel al
  arrancar. El `psramCsPin` de la plantilla se ignora (el CS es fijo, GP47).

---

## 3. ESP32-S3

¡Ojo con los **dos puertos USB** de la DevKit! El **wire** (lo que usa el
IDE) va por el **bridge UART0**; el USB nativo (USB-Serial-JTAG) es solo
consola de logs. Detalle en `bpgenvm-c/esp32/README.md`.

**Flashear**: con la imagen fusionada de la release y `esptool`
(`pip install esptool`) es un comando — ver
[INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md) (también la vía `idf.py` si
compilas tú).

Después: IDE → **Conectar** al puerto del bridge → mismo flujo que en la Pico
(*En la placa*, consola, autorun). La PSRAM de 8 MB del módulo se usa sola
como memoria de la VM. Desde V7 usa sus dos núcleos: dos hilos de tu
programa corren a la vez ([dos núcleos](INSTALAR_FIRMWARE.md#nucleos)). En
el S3 las `native function` corren interpretadas (no hay AOT para Xtensa).

---

## 4. ESP32-C3, ESP32-C5 y ESP32-C6

Las tres tienen **un solo conector USB** (el USB-Serial-JTAG nativo) y
por él va el **wire**: un cable y el IDE conecta. La consola de
logs sale por UART0 (C3: GPIO20/21; C5: GPIO11/12; C6: GPIO16/17) — solo
hace falta con un adaptador, para depurar; el log de arranque se lee
igualmente desde el IDE (`log`).

**Flashear**: el modo descarga se entra **a mano** — BOOT pulsado, pulsa y
suelta RESET, suelta BOOT — y se graba la imagen fusionada con `esptool
--chip esp32c3` (o `esp32c5`, `esp32c6`). Al terminar, RESET otra vez.
Detalle en [INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md).

Después: IDE → **Conectar** al único puerto → mismo flujo (*En la placa*,
consola, autorun). Las `native function` se compilan y se aceleran (AOT,
ABI `ilp32`, con el `riscv32-esp-elf-gcc` del ESP-IDF).

- **La C3 y la C6** no tienen PSRAM: la VM dispone de hasta 128 KB (el
  arranque baja si no caben con lo que necesita el sistema; el botón
  **Info** dice cuántos). En ellas conviene el `Stdlib.pack`
  ([qué es](INSTALAR_FIRMWARE.md#stdlib-pack)).
- **El C6 de Waveshare (ESP32-C6-LCD-1.3)** trae una pantalla ST7789 de
  240×240 por SPI, sin táctil. Para pintar en ella hacen falta sus packs
  —`Stdlib.pack`, `GuiMini.pack` y `DriverSpi.pack`—, `packRam=136` y dos
  líneas del panel en el ENV: [Los packs de la
  placa](INSTALAR_FIRMWARE.md#packs). Después, la [guía de
  gráficos](gui.html).
- **La C5** (Waveshare ESP32-C5-Touch-LCD-2.8, *nueva en V7*) lleva 8 MB de
  PSRAM —la VM va en ella, sola— y 32 MB de flash, que se reparte sola: no
  hay particiones que hacer. Su pantalla táctil de 2,8" (ST7789 240×320,
  táctil CST3530) pinta con `Gui.pack`, `DriverSpi.pack`, `packRam=512` y
  las líneas del panel en el ENV ([Los packs de la
  placa](INSTALAR_FIRMWARE.md#packs)); tiene ranura TF. Si fusionas tú la
  imagen, ojo: su bootloader va en 0x2000 y su flash es de 32 MB
  ([INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md#esp32-c5)).

---

## 5. ESP32-P4 (placas con pantalla)

**Dos imágenes, del mismo código** (desde V8): `bpvm_esp32p4_merged.bin` para
las P4 de la revisión v1.x (la ESP32-P4-Function-EV de 7" y la Waveshare
Touch-LCD de 4,3") y `bpvm_esp32p4x_merged.bin` para la ESP32-P4X-Function-EV
(la v3.x). La revisión la dice `esptool -p <puerto> read-mac`, y una imagen de
la otra no arranca. En las de la v1.x, el panel se elige en runtime con la
clave `display` del **ENV** de la placa — sin clave, arranca con el perfil
de la EV.

**Flashear**: con la imagen fusionada y `esptool` — ver
[INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md) (la P4X, en [su
sección](INSTALAR_FIRMWARE.md#esp32-p4x)). El wire (lo que usa el IDE) va
por el puerto del **bridge USB-UART**, como en el S3; en la P4X, que no lo
lleva, por su puerto **USB Serial/JTAG**.

Después: IDE → **Conectar** → mismo flujo (*En la placa*, consola, autorun). Y
**la pantalla**: desde V7 llega por un pack —`Gui.pack` y un bloque de RAM
en el ENV, `SQLite=4`: [Los packs de la placa](INSTALAR_FIRMWARE.md#packs)—;
con ellos, los programas GUI (`import Gui`) pintan sobre el panel táctil —
todo el detalle en la [guía de gráficos](gui.html). En la Waveshare, pon
además `display=st7701` desde el botón **Entorno** del IDE y `reset`
([guía §23.4](gui.html#ej-pantalla)). O, de una vez, el guion de la
instalación: **Guiones → Ejecutar un guion…** → `gui-esp32p4-kit` (o
`gui-esp32p4-waveshare`; con la base de datos, `gui-bd-esp32p4-kit` o
`gui-bd-esp32p4-waveshare`) ([guía del IDE §14.1](guia-ide.html#guiones-instalacion)).
AOT activo (RISC-V con FPU): las
`native function` se aceleran como en las placas ARM. Y usa sus dos
núcleos: dos hilos de tu programa corren a la vez
([dos núcleos](INSTALAR_FIRMWARE.md#nucleos)).

---

## 6. ESP32-S31 (Waveshare ESP32-S31-Touch-LCD-4.3C)

*Nueva en V9.* Su imagen, `bpvm_esp32s31_merged.bin`. **Flashear**: con
`esptool`, por el puerto de su **bridge USB-UART** (un CH343), que es también
el del wire; hace falta un `esptool` que conozca la S31 (el 5.6, el del IDF
6.1.1). La primera vez trae la demo de Waveshare: se guarda una copia, se borra
la flash entera y se graba —los tres comandos, en
[INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md#esp32-s31)—; tras el borrado arranca
sin particiones: **Gestión de placa** → *Proponer por defecto* → *Aplicar
tamaños*.

Después: IDE → **Conectar** → mismo flujo (*En la placa*, consola, autorun).
Usa sus dos núcleos ([dos núcleos](INSTALAR_FIRMWARE.md#nucleos)), y AOT activo
(RISC-V con FPU, como la P4). Tiene WiFi y Bluetooth: por la WiFi también se
conecta el IDE, sin cable ([guía del IDE §6](guia-ide.html#placa)). Lo que lleva
soldado —la tarjeta SD, el sonido, el LED, el RS485, el CAN y el conector H4— lo
dicen seis líneas de su ENV, una vez, con el botón **Entorno** del IDE y `reset`
([INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md#esp32-s31)). **La pantalla** (4,3",
800×480, táctil) llega por un pack, como en la P4: `Gui.pack` y `SQLite=4` en el
ENV, sin clave `display`. O todo de una vez: el guion `gui-esp32s31` (con la base
de datos, `gui-bd-esp32s31`) ([guía del IDE §14.1](guia-ide.html#guiones-instalacion)).

---

## 7. STM32 (Nucleo-U575ZI-Q y Discovery U5G9J-DK2)

Dos placas, dos imágenes (`bpvm_stm32_nucleo.bin` y `bpvm_stm32_dk2.bin`).
**Flashear**: lo más simple es arrastrar el `.bin` a la unidad USB del
ST-LINK (`NOD_U575ZI` en la Nucleo, `DIS_U5G9J` en la Discovery);
alternativas (`STM32_Programmer_CLI`) y compilación propia (CubeIDE) en
[INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md).

El wire sale por el **VCP del ST-LINK** — el mismo cable USB. IDE →
**Conectar** a ese puerto → *En la placa* / consola / autorun, igual que en las
otras placas. AOT activo (mismo Cortex-M33 que el RP2350). La **Discovery**
añade la pantalla LTDC de 800×480 con táctil; desde V7 los programas GUI
pintan en ella con `Gui.pack` y `packRam=768` en el ENV ([Los packs de la
placa](INSTALAR_FIRMWARE.md#packs)). En esta familia el `Adc` funciona (el
ADC1, desde V7); el `Wdt` no tiene backend: lanza `RuntimeError`.

---

## ¿Y ahora qué?

- **[Manual del lenguaje](manual.html)** y **[Referencia](referencia.html)**
  (stdlib, CLI, artefactos) — la documentación completa.
- **[Interfaz gráfica](gui.html)** — la GUI en placas con pantalla
  (ESP32-P4, ESP32-S31, STM32-DK2, ESP32-C5, ESP32-C6): widgets, color y fuentes,
  formularios `.win`.
- `samples/` — ejemplos: GPIO OO, I²C/SPI/UART, threads, excepciones,
  tuplas, `native` AOT, TCP…
- `docs/PENDIENTES.md` — las limitaciones conocidas del lenguaje, dichas sin adornos.
