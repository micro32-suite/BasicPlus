#!/usr/bin/env python3
# placas_buses.py — 25-nov-2026 (V9 H1.10, #861): por qué pines sale cada bus en los micros donde eso es fijo —la RP2350 y
# las STM32; en las ESP32, por cualquiera, salvo la UART de bajo consumo—, sacado de los datos del fabricante y no
# copiado a mano:
#   - la RP2350, de su SDK (hardware/regs/io_bank0.h: las funciones de cada GPIO);
#   - las STM32, de los datos abiertos de ST (github.com/STMicroelectronics/STM32_open_pin_data: el XML del micro, con los
#     pines de su encapsulado, y el de sus funciones alternas; los mismos que trae CubeMX en db/mcu y db/mcu/IP): los
#     I2C y los SPI, sólo con las funciones alternas que pone la imagen (bpgenvm-c/stm32/port/gpio_stm32.c: los I2C,
#     AF4, y el I2C6, AF2; SPI1 y SPI2, AF5, y SPI3, AF6), y un pin que la tiene en otra no le vale; las UART, con
#     cualquiera (V9 #990: la imagen pone la de cada pin, de su tabla; la USART2 también recibe por el PA15, con la
#     AF3), y la LPUART1 con su número en BP, detrás de las normales: la 6 en el U575 y la 7 en el U5G9;
#   - las ESP32 (V9 #990, 16-dic), de su IDF: los I2C, los SPI y las UART normales van por la matriz del GPIO, por
#     cualquier pin («cualquiera»); la UART de bajo consumo, no: con su propia matriz (la P4 y la S31), por los pines
#     de su dominio (los que tienen canal en rtc_io_num_map: los que uart_set_pin da por buenos, con
#     rtc_gpio_is_valid_gpio); sin ella (la C5 y la C6), sólo por los suyos (soc/uart_pins.h). Cuántos, los que pone
#     la imagen (bpgenvm-c/esp32/common/gpio_esp32.c): los I2C, SOC_HP_I2C_NUM; los SPI, el 2 y, si lo hay, el 3; las
#     UART, las normales (SOC_UART_HP_NUM) y, detrás, la de bajo consumo.
# Escribe scripts/placas/buses.json, que es lo que lee placas_doc.py. Se vuelve a pasar si cambia la imagen o el micro.
#
#   python -I -X utf8 scripts/placas_buses.py <pico-sdk> <carpeta con los XML de ST> <esp-idf>
import io
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))

# El XML de cada STM32, el de sus funciones alternas y el número en BP de su LPUART1 (V9 #1000).
ST = {
    'stm32u575': ('STM32U575ZITxQ.xml', 'GPIO-STM32U5x_gpio_v1_0_Modes.xml', 6),
    'stm32u5g9': ('STM32U5G9ZJTxQ.xml', 'GPIO-STM32U5FG_gpio_v1_0_Modes.xml', 7),
}

# Las ESP32 de las placas, por el nombre de su carpeta en el IDF (components/soc/<micro>; la P4X es la esp32p4).
ESP = ('esp32s3', 'esp32c3', 'esp32c5', 'esp32c6', 'esp32p4', 'esp32s31')


def af_de_la_imagen(bus, n):
    if bus == 'I2C':
        return 'AF2' if n == 6 else 'AF4'     # V9 #1000: el I2C6 (sólo el U5G9) no tiene otra
    return 'AF6' if n == 3 else 'AF5'         # los SPI; las UART, con cualquiera (V9 #990)


def de_rp2350(sdk):
    h = os.path.join(sdk, 'src', 'rp2350', 'hardware_regs', 'include', 'hardware', 'regs', 'io_bank0.h')
    t = io.open(h, encoding='utf-8').read()
    b = {}
    for m in re.finditer(r'IO_BANK0_GPIO(\d+)_CTRL_FUNCSEL_VALUE_(I2C|SPI|UART)(\d)_(\w+) _u\(0x0?([123])\)', t):
        pin, bus, n, que, _ = m.groups()
        nombre = {'SS_N': 'CS', 'SCLK': 'SCK', 'TX': 'MOSI', 'RX': 'MISO'}.get(que, que) if bus == 'SPI' else que
        if nombre in ('CTS', 'RTS', 'CS'):   # el CS lo lleva el programa con un pin cualquiera
            continue
        b.setdefault('%s%s' % (bus, n), {}).setdefault(nombre, []).append(int(pin))
    return b


def de_st(carpeta, mcu, gpio, lpuart):
    m = io.open(os.path.join(carpeta, mcu), encoding='utf-8').read()
    g = io.open(os.path.join(carpeta, gpio), encoding='utf-8').read()
    # Los pines del encapsulado: PA0..PH15, por su nombre corto.
    tiene = set()
    for x in re.finditer(r'<Pin Name="(P[A-H]\d+)[^"]*" Position="[^"]+" Type="(I/O|MonoIO)"', m):
        tiene.add(x.group(1))
    b = {}
    for p in re.finditer(r'<GPIO_Pin PortName="P\w" Name="(P[A-H]\d+)[^"]*">(.*?)</GPIO_Pin>', g, re.S):
        pin, dentro = p.groups()
        if pin not in tiene:
            continue
        for s in re.finditer(r'<PinSignal Name="(\w+)">\s*<SpecificParameter Name="GPIO_AF">\s*'
                             r'<PossibleValue>GPIO_(AF\d+)_\w+</PossibleValue>', dentro):
            senal, af = s.groups()
            lp = re.match(r'LPUART1_(TX|RX)$', senal)             # V9 #1000: la LPUART1, con su número en BP
            if lp:
                b.setdefault('UART%d' % lpuart, {}).setdefault(lp.group(1), []).append(
                    (ord(pin[1]) - 65) * 16 + int(pin[2:]))
                continue
            k = re.match(r'(I2C|SPI|USART|UART)(\d)_(SCL|SDA|SCK|MISO|MOSI|TX|RX)$', senal)
            if not k:
                continue
            bus, n, que = k.group(1), int(k.group(2)), k.group(3)
            bus = 'UART' if bus == 'USART' else bus
            if bus == 'UART' and n == 1:          # el cable del IDE
                continue
            if bus == 'SPI' and n > 3 or bus != 'UART' and af != af_de_la_imagen(bus, n):
                continue
            b.setdefault('%s%d' % (bus, n), {}).setdefault(que, []).append((ord(pin[1]) - 65) * 16 + int(pin[2:]))
    return b


def de_esp32(idf, micro):
    soc = os.path.join(idf, 'components', 'soc', micro, 'include', 'soc')
    caps = io.open(os.path.join(soc, 'soc_caps.h'), encoding='utf-8').read()

    def cuantos(nombre):   # «#define SOC_X (2U)», «(2)» o «2»; sin él, 0
        m = re.search(r'#define\s+%s\s+\(?(\d+)U?\)?' % nombre, caps)
        return int(m.group(1)) if m else 0
    b = {}
    for n in range(cuantos('SOC_HP_I2C_NUM')):
        b['I2C%d' % n] = 'cualquiera'
    b['SPI2'] = 'cualquiera'                        # el SPI0 y el SPI1 son de la flash
    if cuantos('SOC_SPI_PERIPH_NUM') >= 3:
        b['SPI3'] = 'cualquiera'
    hp = cuantos('SOC_UART_HP_NUM')
    for n in range(hp):
        b['UART%d' % n] = 'cualquiera'
    if not cuantos('SOC_UART_LP_NUM'):
        return b
    if cuantos('SOC_LP_GPIO_MATRIX_SUPPORTED'):
        # rtc_io_num_map: un canal por GPIO, desde el 0; -1, ninguno.
        t = io.open(os.path.join(idf, 'components', 'esp_hal_gpio', micro, 'rtc_io_periph.c'), encoding='utf-8').read()
        tabla = re.sub(r'//[^\n]*', '', re.search(r'rtc_io_num_map\[\w+\]\s*=\s*\{(.*?)\};', t, re.S).group(1))
        canales = [x.strip() for x in tabla.split(',') if x.strip()]
        pines = [g for g, c in enumerate(canales) if c != '-1']
        b['UART%d' % hp] = {'TX': pines, 'RX': list(pines)}
    else:
        p = io.open(os.path.join(soc, 'uart_pins.h'), encoding='utf-8').read()
        b['UART%d' % hp] = {q: [int(re.search(r'#define\s+LP_U0%sD_GPIO_NUM\s+(\d+)' % q, p).group(1))]
                            for q in ('TX', 'RX')}
    return b


def main():
    if len(sys.argv) != 4:
        print('uso: placas_buses.py <pico-sdk> <carpeta con los XML de ST> <esp-idf>')
        return 2
    d = {'rp2350': de_rp2350(sys.argv[1])}
    for micro, (mcu, gpio, lpuart) in ST.items():
        d[micro] = de_st(sys.argv[2], mcu, gpio, lpuart)
    for micro in ESP:
        d[micro] = de_esp32(sys.argv[3], micro)
    for micro in d:
        for bus in d[micro]:
            if isinstance(d[micro][bus], dict):   # los de «cualquiera», sin lista
                for que in d[micro][bus]:
                    d[micro][bus][que].sort()
    f = os.path.join(AQUI, 'placas', 'buses.json')
    os.makedirs(os.path.dirname(f), exist_ok=True)
    io.open(f, 'w', encoding='utf-8', newline='\n').write(json.dumps(d, indent=1, sort_keys=True) + '\n')
    for micro in sorted(d):
        print(micro, ', '.join(sorted(d[micro])))
    return 0


sys.exit(main())
