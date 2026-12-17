# BasicPlus — quick start

> 🇪🇸 [Versión en español](../QUICKSTART.md)

From zero to a blinking LED (or a "hello" on the console) in a few minutes,
platform by platform: PC, RP2350 (Pico 2 / Metro), ESP32-S3, ESP32-C3, C5
and C6, ESP32-P4, ESP32-S31 and STM32 (Nucleo and Discovery). For the fine detail of
each port: the READMEs in `bpgenvm-c/pico`, `bpgenvm-c/esp32` and
`bpgenvm-c/stm32`, and the `sdkconfig.defaults` of `bpgenvm-c/esp32p4`,
`esp32c3`, `esp32c5`, `esp32c6` and `esp32s31`.

> **The display boards** (the C5, the C6, the P4s, the S31 and the Discovery) need,
> besides the image, **their packs**: since V7 the GUI is not in the
> firmware. What to burn and how: [The board's
> packs](INSTALAR_FIRMWARE.md#packs); or, in one go, your board's script
> ([IDE guide §14.1](guia-ide.html#guiones-instalacion)).

---

## 1. PC (no board) — 5 minutes

Requirements: JDK 8+, Maven, GCC (MinGW on Windows), `make`. Optional, for
`function native` on a board: the **Arm GNU Toolchain** (`arm-none-eabi-gcc`)
for RP2350/STM32 and the ESP-IDF RISC-V one (`riscv32-esp-elf-gcc`) for the
ESP32-P4, the S31, the C3, the C5 and the C6 — installation and setup in the [IDE
guide](guia-ide.html#aot).

```sh
# Toolchain (the pack format, the Java VM and the compiler, in this order) and host C VM
mvn -f toolchain/pack/pom.xml install
mvn -f toolchain/miVM/pom.xml install
mvn -f toolchain/lexer-java/pom.xml install
cd bpgenvm-c && make && cd ..

# Compile and run the blink on BOTH VMs (on a PC the GPIOs log)
java -jar toolchain/lexer-java/target/basicplus-frontend.jar samples/blink.bp \
     --compile samples --backend=mivm
java -jar toolchain/miVM/target/bpgenvm-1.0.jar samples/Blink.mod
bpgenvm-c/build/bpgenvm-c --libdir=bpstdlib samples/Blink.mod     # --libdir: where the stdlib is
```

If the program's output is not identical on both (each VM's banner lines do
differ), that is a bug on our side: dual-VM parity is the project's
invariant.

**The IDE** (recommended for everything that follows):

```sh
mvn -f toolchain/BpIde/pom.xml package
java -jar toolchain/BpIde/target/BpIde-8.5.jar     # or bpide.bat, at the root (fix its path first)
```

Open `samples/blink.bp`, **Compile** button, **Run** menu — the output
shows up in the lower console. **Run → Stop (Ctrl+F2)** aborts a running
program.

---

## 2. Raspberry Pi Pico 2 / Adafruit Metro RP2350

**A single firmware image serves both boards** — the chip variant (A/B) is
detected by the firmware from the hardware; the rest is decided at runtime
(the Metro case, below).

**Flashing**: hold BOOTSEL while plugging the USB → an `RP2350` drive
appears → copy `bpvm_pico.uf2` → the board reboots by itself with the VM
inside. Where to get/build the image and the Metro case:
[INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md).

**First program from the IDE**:

1. Open the IDE → the board explorer (bottom left) → pick the board's port →
   **Connect**. **The first time**, a freshly flashed board comes without
   partitions: the IDE offers to open **Board Management** → *Propose
   Defaults* → *Apply Sizes*, and the board
   restarts ([IDE guide §9.2](guia-ide.html#particiones); the C5 and the
   Waveshare P4 lay themselves out). Then you will see the micro's file tree
   (`/lib` with the image's stdlib —nearly empty if the board carries the
   `Stdlib.pack`—, `/app`, `/sys`).
2. Open `samples/blink.bp` → **Run on Device**. The IDE uploads the
   `.mod` (and any missing dependencies) and the LED blinks. The program
   output arrives at the console.
3. In the micro console (the `/ >` prompt under the Console, [IDE guide
   §7](guia-ide.html#consola)): `help` lists the commands (`dir`, `run`,
   `kill`, `autorun`, `log`, `save`, `reset`…).

**Making it standalone**: with your program already on the board,

```
/> autorun Blink      ← writes /sys/auto.txt and persists it
/> reset
```

From then on the board starts your program by itself when powered, no PC.
The IDE can still connect while the program runs: `kill` stops it,
`autorun off` removes it. Reflashing is never needed.

**Two cores** (since V7): the image uses both cores of the RP2350, and two
threads of your program run at the same time. A single-threaded program
gains nothing: `vm.runs=1` in the ENV leaves it with one ([the detail and
its known limitation](INSTALAR_FIRMWARE.md#nucleos)).

**Metro RP2350 (variant B)**: the 48 GPIOs come on their own (variant
detected). The rest lives in two places:

- **PSRAM** (8 MB as heap): `psram=1` in the board's **ENV** — the IDE's
  **Environment** button, PSRAM checkbox
  ([IDE guide §9.3](guia-ide.html#entorno)); the firmware reads it at boot,
  so `reset` afterwards.
- **Board identity and pins** (`name`, `ledPin`, `neopixelPin`): a
  `/sys/board.json` uploaded from the IDE; template in
  `firmware/boards/metro-rp2350b.json` in the package (`bpgenvm-c/pico/boards/` in the repo). `name` is what
  `Machine.getBoard()` returns; with `neopixelPin` the firmware lights the
  NeoPixel at boot. The template's `psramCsPin` is ignored (the CS is fixed,
  GP47).

---

## 3. ESP32-S3

Mind the DevKit's **two USB ports**! The **wire** (what the IDE uses) goes
through the **UART0 bridge**; the native USB (USB-Serial-JTAG) is log
console only. Details in `bpgenvm-c/esp32/README.md`.

**Flashing**: with the merged image from the release and `esptool`
(`pip install esptool`) it is one command — see
[INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md) (also the `idf.py` route if you
build it yourself).

Then: IDE → **Connect** to the bridge port → same flow as on the Pico
(*Run on Device*, console, autorun). The module's 8 MB of PSRAM is used as VM
memory on its own. Since V7 it uses both its cores: two threads of your
program run at the same time ([two cores](INSTALAR_FIRMWARE.md#nucleos)). On
the S3, `native function`s run interpreted (there is no AOT for Xtensa).

---

## 4. ESP32-C3, ESP32-C5 and ESP32-C6

All three have **a single USB connector** (the native USB-Serial-JTAG)
and the **wire** goes through it: one cable and the IDE
connects. The log console comes out on UART0 (C3: GPIO20/21; C5: GPIO11/12;
C6: GPIO16/17) — only needed with an adapter, for debugging; the boot log
can be read from the IDE anyway (`log`).

**Flashing**: download mode is entered **by hand** — hold BOOT, press and
release RESET, release BOOT — and the merged image is written with
`esptool --chip esp32c3` (or `esp32c5`, `esp32c6`). When done, RESET again.
Details in [INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md).

Then: IDE → **Connect** to the only port → same flow (*Run on Device*, console,
autorun). `native function`s are compiled and accelerated (AOT, `ilp32` ABI,
with the ESP-IDF's `riscv32-esp-elf-gcc`).

- **The C3 and the C6** have no PSRAM: the VM gets up to 128 KB (the boot
  goes lower if they do not fit with what the system needs; the **Info**
  button says how many). On them the `Stdlib.pack` is worth having
  ([what it is](INSTALAR_FIRMWARE.md#stdlib-pack)).
- **The Waveshare C6 (ESP32-C6-LCD-1.3)** carries an ST7789 240×240 SPI
  display, no touch. Painting on it takes its packs —`Stdlib.pack`,
  `GuiMini.pack` and `DriverSpi.pack`—, `packRam=136` and two panel lines in
  the ENV: [The board's packs](INSTALAR_FIRMWARE.md#packs). Then, the [GUI
  guide](gui.html).
- **The C5** (Waveshare ESP32-C5-Touch-LCD-2.8, *new in V7*) has 8 MB of
  PSRAM —the VM goes there, by itself— and 32 MB of flash, which lays itself
  out: no partitions to make. Its 2.8" touch display (ST7789 240×320,
  CST3530 touch) paints with `Gui.pack`, `DriverSpi.pack`, `packRam=512` and
  the panel lines in the ENV ([The board's
  packs](INSTALAR_FIRMWARE.md#packs)); it has a TF slot. If you merge the
  image yourself, mind that its bootloader goes at 0x2000 and its flash is
  32 MB ([INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md#esp32-c5)).

---

## 5. ESP32-P4 (display boards)

**Two images, from the same code** (since V8): `bpvm_esp32p4_merged.bin` for
the revision v1.x P4 boards (the 7" ESP32-P4-Function-EV and the 4.3"
Waveshare Touch-LCD) and `bpvm_esp32p4x_merged.bin` for the
ESP32-P4X-Function-EV (v3.x). `esptool -p <port> read-mac` tells the revision,
and an image for the other one does not boot. On the v1.x ones, the panel is
chosen at runtime with the `display` key of the board's **ENV** — with no
key, it boots with the EV profile.

**Flashing**: with the merged image and `esptool` — see
[INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md) (the P4X, in [its
section](INSTALAR_FIRMWARE.md#esp32-p4x)). The wire (what the IDE uses)
goes through the **USB-UART bridge** port, as on the S3; on the P4X, which
has none, through its **USB Serial/JTAG** port.

Then: IDE → **Connect** → same flow (*Run on Device*, console, autorun). And
**the display**: since V7 it comes through a pack —`Gui.pack` and a RAM
block in the ENV, `SQLite=4`: [The board's
packs](INSTALAR_FIRMWARE.md#packs)—; with them, GUI programs (`import Gui`)
paint on the touch panel — full detail in the [GUI guide](gui.html). On the
Waveshare, also set `display=st7701` from the IDE's **Environment**
button and `reset` ([guide §23.4](gui.html#ej-pantalla)). Or, in one go, the
installation's script: **Scripts → Run a Script…** → `gui-esp32p4-kit` (or
`gui-esp32p4-waveshare`; with the database, `gui-bd-esp32p4-kit` or
`gui-bd-esp32p4-waveshare`) ([IDE guide §14.1](guia-ide.html#guiones-instalacion)).
AOT enabled (RISC-V with FPU): `native function`s are accelerated as on the ARM
boards. And it uses both its cores: two threads of your program run at the
same time ([two cores](INSTALAR_FIRMWARE.md#nucleos)).

---

## 6. ESP32-S31 (Waveshare ESP32-S31-Touch-LCD-4.3C)

*New in V9.* Its image, `bpvm_esp32s31_merged.bin`. **Flashing**: with
`esptool`, through the port of its **USB-UART bridge** (a CH343), which is also
the wire's; it takes an `esptool` that knows the S31 (5.6, the one in IDF
6.1.1). The first time it carries Waveshare's demo: keep a copy, erase the
whole flash and write the image —the three commands, in
[INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md#esp32-s31)—; after the erase it boots
with no partitions: **Board Management** → *Propose Defaults* → *Apply Sizes*.

Then: IDE → **Connect** → same flow (*Run on Device*, console, autorun). It
uses both its cores ([two cores](INSTALAR_FIRMWARE.md#nucleos)), and AOT is
enabled (RISC-V with FPU, like the P4). It has WiFi and Bluetooth: over the
WiFi the IDE connects too, with no cable ([IDE guide §6](guia-ide.html#placa)).
What it has soldered on —the SD card, the sound, the LED, the RS485, the CAN and
the H4 connector— is stated by six lines of its ENV, once, with the IDE's
**Environment** button and `reset` ([INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md#esp32-s31)).
**The display** (4.3", 800×480, touch) comes through a pack, as on the P4:
`Gui.pack` and `SQLite=4` in the ENV, with no `display` key. Or all in one go:
the `gui-esp32s31` script (with the database, `gui-bd-esp32s31`)
([IDE guide §14.1](guia-ide.html#guiones-instalacion)).

---

## 7. STM32 (Nucleo-U575ZI-Q and Discovery U5G9J-DK2)

Two boards, two images (`bpvm_stm32_nucleo.bin` and `bpvm_stm32_dk2.bin`).
**Flashing**: the simplest is dragging the `.bin` onto the ST-LINK USB
drive (`NOD_U575ZI` on the Nucleo, `DIS_U5G9J` on the Discovery);
alternatives (`STM32_Programmer_CLI`) and building it yourself (CubeIDE) in
[INSTALAR_FIRMWARE](INSTALAR_FIRMWARE.md).

The wire goes through the **ST-LINK VCP** — the same USB cable. IDE →
**Connect** to that port → *Run on Device* / console / autorun, same as on the
other boards. AOT enabled (same Cortex-M33 as the RP2350). The **Discovery**
adds the 800×480 LTDC display with touch; since V7, GUI programs paint on it
with `Gui.pack` and `packRam=768` in the ENV ([The board's
packs](INSTALAR_FIRMWARE.md#packs)). On this family `Adc` works (ADC1,
since V7); `Wdt` has no backend: it throws `RuntimeError`.

---

## What next?

- **[Language manual](manual.html)** and **[Reference](referencia.html)**
  (stdlib, CLI, on-disk artifacts) — the full documentation.
- **[Graphical interface](gui.html)** — the GUI on display boards
  (ESP32-P4, ESP32-S31, STM32-DK2, ESP32-C5, ESP32-C6): widgets, color and fonts,
  `.win` forms.
- `samples/` — examples: OO GPIO, I²C/SPI/UART, threads, exceptions,
  tuples, `native` AOT, TCP…
- `docs/PENDIENTES.md` *(Spanish)* — the language's known limitations, stated plainly.
