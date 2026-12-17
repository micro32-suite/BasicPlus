# BPVM Wire Protocol v1

> **Contrato entre cliente y servidor.** Cualquier implementación que
> cumpla este documento es interoperable. Sirve para que el `BpvmClient`
> del IDE hable contra una VM Java local, un firmware Pico por USB
> CDC, o un firmware Pico por TCP/WiFi — con el mismo código en el
> cliente.
>
> Decisión arquitectónica: **un solo socket, JSON-RPC con bulk
> binario inline** (Opción C de la conversación de diseño). Razones
> y alternativas descartadas en `docs/PROJECT_ROADMAP.md` H1.

*Versión 1.0. Conversación entre Eduardo y Claude Opus 4.7,
24-mayo-2026.*

---

## 1. Visión general

El protocolo permite al IDE:

- **Operar el filesystem remoto** (LIST, GET, PUT, DEL, MKDIR, ...).
- **Ejecutar programas BP** y recibir su output en streaming.
- **Recibir `IO.prompt()`** del programa y devolver la respuesta.
- **Depurar**: puntos de parada, pasos, la pila, las variables y la memoria (§6.4).
- **Consultar metadata** del dispositivo (versión, ID, freq, uptime).
- **Gestionar la placa**: su arranque, su entorno, sus particiones y su zona de packs (§6.5 y §6.6).

Servidor puede ser:
- VM Java en modo daemon (`java -jar bpgenvm-1.0.jar --listen=7332`).
- El firmware de una placa, por su puerto serie: el USB CDC de la Pico 2 y la Metro; el puente USB-UART de la S3,
  la P4 y la S31; el USB Serial/JTAG de la C3, la C5, la C6 y la P4X; y el ST-LINK (su VCP) de las STM32.
- El firmware de una placa con WiFi, por TCP (V8/H3; §2.3).
- El micro simulado (`tools/bpvm_sim.c`), por TCP (`127.0.0.1:5099`).

Cliente: el IDE BpIde, vía la abstracción `BpvmClient` con `Transport`
intercambiable.

---

## 2. Framing del wire

### 2.1 Mensajes JSON line-delimited

Cada mensaje es **un objeto JSON en una sola línea de texto**, terminado
con `\n` (0x0A). Encoding **UTF-8**.

```
{"type":"HELLO","id":1,"protoVersion":1}\n
```

El parser puede leer hasta encontrar `\n` y feed eso al JSON parser.
Los `\n` dentro de strings JSON van escapados como `\\n` — el wire
nunca contiene `\n` literal dentro de un mensaje.

### 2.2 Bulk binario inline

Algunos mensajes (PUT request, GET reply) llevan un **payload binario
adjunto**. La regla:

1. El mensaje JSON incluye un campo `bulk` con el número de bytes que
   siguen.
2. Inmediatamente después del `\n` del JSON, vienen **exactamente `bulk`
   bytes raw** (sin separador, sin encoding).
3. Tras esos bytes, el wire vuelve a modo "siguiente mensaje JSON".

Ejemplo PUT de un .mod de 3519 bytes:

```
{"type":"PUT","id":42,"path":"/app/Hello.mod","bulk":3519}\n
<3519 bytes raw del .mod, sin separador>
{"type":"HELLO","id":43,"protoVersion":1}\n   ← siguiente mensaje
```

El receptor debe leer el JSON primero, ver `bulk`, leer ese número
exacto de bytes, y solo entonces volver al modo line-delimited.

**Bulk siempre va bytes raw**, nunca base64. Razones: eficiencia (USB
CDC tiene ancho limitado) y simplicidad del parser embedded.

### 2.3 Por la red (V8/H3)

Una placa con WiFi habla este mismo protocolo por TCP, en el puerto **3333**, a la vez que por su cable de siempre. El puerto se
abre al tener IP y se cierra al perderla.

- **Habla uno a la vez: el último que ha mandado un mensaje entero.** Las respuestas y la salida del programa van a ése. Se cambia
  sólo entre mensajes, y lo que no empieza por `{` no es un mensaje. Así un cliente puede entrar con un programa corriendo y
  pararlo. Al cambiar de cable, lo que se le mandaba al de antes se corta, como con un `HELLO`.
- **Un cliente a la vez por la red:** uno nuevo sustituye al anterior, que con la WiFi suele ser uno muerto. Cuando se va, habla el
  cable local.
- **Un cliente muerto se ve solo:** SO_KEEPALIVE (a los 10 s de silencio, tres sondas cada 5 s), y un envío atascado 5 s lo da por
  perdido.
- Una conexión abierta cuenta como actividad para el apagado de la WiFi (`autoOff`, en `/sys/wifi.json`).
- **Sin seguridad, de momento:** la placa acepta a cualquier ordenador de la red.

**Buscar placas.** Por UDP al mismo puerto, a toda la red, cuando se le pide; la placa no se anuncia sola. Cada placa con IP contesta
a quien preguntó:

```json
{"type":"FIND"}
{"type":"FIND_REPLY","name":"basicplus-esp32p4","micro":"esp32p4","uniqueId":"E8F60AE0B380","ip":"192.168.1.53","port":3333}
```

`name` es el nombre de la placa en la red: el `hostname` de `/sys/net.json`, o `basicplus-<micro>`.

---

## 3. Estructura común de mensajes

Todo mensaje JSON contiene como mínimo:

| Campo | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| `type` | string | sí | Identifica el mensaje (`HELLO`, `RUN`, `OUTPUT`, ...). UPPERCASE. |
| `id` | integer | depende | Correlación request/reply. Ver §4. |

Los demás campos son específicos de cada `type`.

**IDs**: enteros monotónicos asignados por el cliente. El servidor
responde con el mismo `id`. No tienen significado más allá de la
correlación. Pueden reciclarse tras varios miles (mantenibles en
int32).

---

## 4. Modelo request / reply / event

Tres categorías de mensaje:

### 4.1 Request (client → server)

Lleva `id`. Espera una **reply síncrona** con el mismo `id`.

```json
{"type":"LIST","id":7,"path":""}
```

### 4.2 Reply (server → client)

Lleva el `id` correlacionado del request. Devuelve datos o error.

```json
{"type":"LIST_REPLY","id":7,"entries":[
  {"name":"/lib/Math.mod","size":2103,"crc":-1,"isDir":false,"mtime":0},
  {"name":"/lib/Gpio.mod","size":1844,"crc":-1,"isDir":false,"mtime":0}
],"omitted":0}
```

Para errores en respuesta a un request:

```json
{"type":"ERROR","id":7,"code":"NOT_FOUND","message":"path /lib/x not found"}
```

### 4.3 Event (server → client, sin id)

Notificaciones asíncronas no solicitadas. **No llevan `id`**.

```json
{"type":"OUTPUT","session":3,"data":"hola mundo\n"}
{"type":"BP_HIT","session":3,"bpId":1,"frame":{...}}
{"type":"EXITED","session":3,"status":"OK"}
```

### 4.4 Reglas de orden

- El cliente puede tener **múltiples requests in-flight** simultáneos
  (pipelining). Las replies pueden venir en cualquier orden.
- Los eventos pueden intercalarse libremente entre replies. Solo
  garantizan **orden por sesión** (todos los `OUTPUT` de la sesión 3
  llegan en el orden en que se generaron).

---

## 5. Versionado y capabilities

### 5.1 HELLO obligatorio al conectar

El cliente DEBE enviar `HELLO` como primer mensaje. El servidor
responde con `HELLO_REPLY` antes de aceptar ningún otro mensaje.

**Cliente**:
```json
{"type":"HELLO","id":1,"protoVersion":1,"clientName":"BpIde","clientBuild":"1.0.0"}
```

**Servidor**:
```json
{"type":"HELLO_REPLY","id":1,
 "protoVersion":1,
 "serverName":"bpvm-pico",
 "serverBuild":"May 24 2026 12:23:07",
 "version":"8.5",
 "capabilities":["META","FILES","TERMINAL","DEBUG","PACKS","BOOTSEL"]}
```

`version` (V9 `#907`, 25-nov; opcional): la versión de BasicPlus con que se compiló la imagen (o el micro simulado), la de
`include/bpvm_version.h` del runtime, que es la del producto. La pone el común, así que la dicen las cuatro familias y
el simulado. Con ella el IDE y `bp` avisan si no es la de la instalación: la imagen repone en cada arranque sus módulos de
`/lib`, delante de los del `Stdlib.pack`, y con una de otra versión lo nuevo no enlaza. Una imagen sin este campo es anterior
a la 8.5. La VM-Java no la dice: va con la instalación.

`putChunk` y `putWindow` (V7/H8 `#495`, 1-oct; opcionales): el trozo, en bytes, y la ventana —cuántos `PUT_DATA` sin
acuse— con que la placa quiere recibir la subida por trozos (§6.2). Los decide su búfer de comunicaciones: 512 B y 4 en
las cuatro familias. Sin ellos (un firmware anterior, la VM-Java), el cliente sube como siempre: trozos de 8 KB y un
acuse por trozo.

`imageCrc` (V7/H9, 2-oct; opcional): el sello de la IMAGEN que corre, ocho cifras hexadecimales —el CRC32 de zlib de
sus bytes en la flash—. `serverBuild` es la hora en que se compiló UN fichero y miente en un build incremental; esto
identifica la imagen exacta, y el PC calcula el mismo número sobre lo que compiló: en las ESP32, el `.bin` de la app
entero; en la Pico, la zona 3 de la flash (de `0x10014000` a `__flash_binary_end`, sin el ENV); en la STM32, de
`FLASH_BASE` al final de los valores iniciales de `.data`. La placa lo calcula la primera vez que se pide. Sin él (un
firmware anterior, el micro simulado, la VM-Java), no hay sello de imagen.

### 5.2 Negociación de versiones

- Si `protoVersion` del cliente > del servidor: servidor responde con
  su versión real. Cliente decide si baja o desconecta.
- Si `protoVersion` del cliente < del servidor: servidor habla en la
  versión pedida. Servidores nuevos retrocompatibles con clientes
  viejos.

### 5.3 Capabilities

Lista de strings que el servidor declara soportar. Permite a clientes
adaptar la UI (esconder pestaña Debug si no hay capability `DEBUG`,
por ejemplo).

Categorías actuales: `FILES`, `TERMINAL`, `DEBUG`, `META`; y `PACKS` (la zona de packs: los `PACK_*`,
comunes en `bpvm_bmgr_wire.c`; §6.6), `BOARDMGR` (la gestión de la placa: `STATE`, `ENV_*` y `PART_*`; §6.5) y
`BOOTSEL` (§6.1, sólo la Pico).

Quién declara qué (30-sep; hasta entonces la Pico y la ESP32 callaban `PACKS`, y la ESP32 `DEBUG`, aunque los
tenían):

| servidor | `META` `FILES` `TERMINAL` | `DEBUG` | `PACKS` | `BOARDMGR` | `BOOTSEL` |
|---|---|---|---|---|---|
| miVM (`DebugServer`) | sí | sí | — (el PC no tiene zona de packs) | — | — |
| Pico (RP2350) | sí | sí | sí | — (la tiene) | sí |
| ESP32 (todas) | sí | sí | sí | — (la tiene) | — |
| STM32 | sí | — (lo tiene desde V7/H10, 3-oct: el `RUN` común le trajo el depurador) | sí | — (la tiene) | — |
| micro simulado (`tools/bpvm_sim.c`) | sí | — (lo tiene: el mismo `RUN` común) | sí | sí | — |

Lo que se declara no es todo lo que hay. El IDE no mira esta lista: pide, y si le contestan con un `ERROR`, es que no
lo hay (así hace con `STATE` al conectar, §6.5).

Futuras: `BLE`, `PIO`, `AOT`, ...

---

## 6. Catálogo de mensajes

### 6.1 Familia META

#### `HELLO` (request)

Ver §5.1. **Obligatorio como primer mensaje.**

#### `INFO` (request)

Lee metadata del dispositivo (lo que hoy hace `Pico.boardName()` etc).

Request: `{"type":"INFO","id":N}`

Reply:
```json
{"type":"INFO_REPLY","id":N,
 "uniqueId":"164BCBA4363DA887",
 "boardName":"pico2",
 "arch":40,
 "aotReceta":"ARMV8M_MAIN_SOFTFP",
 "aotFlagsCrc":100061591,
 "mdnAbi":9,
 "cpuFreqHz":150000000,
 "uptimeMs":12345,
 "tempC":43.5,
 "fsTotalBytes":131072,
 "fsUsedBytes":18432}
```

Los campos **comunes** los pone `src/bpvm_repl.c` a partir de la struct que
rellena cada familia (`bpvm_repl_info_t`); lo propio de una familia entra por
`info_extra`. Cuatro de ellos describen **el código nativo que esta imagen puede
ejecutar**, y el IDE los usa para compilar a la ISA correcta y no subir un `.mdn`
que la placa rechazaría:

| campo | quién lo sabe | qué es |
|---|---|---|
| `arch` | la familia (`bpvm_mdn_host_arch()`) | `e_machine` del ELF: 40 ARM · 243 RISC-V · 94 Xtensa · 0 = sin nativo |
| `aotReceta` | el común, compile-time | **V7/H2 (`#441`)**: la receta de `bpvm_aot_recetas.h` que este firmware exige (`ARMV8M_MAIN_SOFTFP`, `RV32IMAFC_ILP32F`, `RV32IMC_ILP32`); `""` donde no hay (PC, Xtensa) |
| `aotFlagsCrc` | el común, compile-time | CRC32 IEEE del literal de esa receta, **sin signo** (0 sin receta); es lo que la cabecera v2 del `.mdn` lleva en `flags_crc` |
| `mdnAbi` | el común, compile-time | **V7/H5 (27-sep)**: la ABI de helpers que habla este firmware (`MDN_ABI_VERSION` de `mdn_format.h`; 0 sin receta). Un `.mdn` de otra la rechaza el cargador y el programa corre interpretado: con ella el IDE lo dice en vez de subirlo (así se tapó `#504` tres semanas), y la tanda explica un «SIN NATIVO» |

Un firmware de antes de V7/H2 no manda `aotReceta`/`aotFlagsCrc`, ni uno de antes del 27-sep `mdnAbi`: el IDE lee
por nombre y distingue «ausente» (firmware viejo: no compara) de «vacío» o 0 (sin receta).

**El bloque de RAM de los motores nativos** (V7/H8 `#602`, 1-oct), el mismo en las cuatro familias —era de la Pico, como
`sqlite*`—:

| campo | qué es |
|---|---|
| `packRamBase`, `packRamBytes` | dónde y cuánto (0 y 0 = no hay) |
| `packRamStatus` | el motivo de la regla común (`bpvm_packram_region`): `off` (no se pidió), `ok`, `low` (por debajo del mínimo de `SQLite=`), `nofit` (no cabe dejando a la VM su suelo) |
| `packRamKey`, `packRamAsked` | la clave del ENV que lo pidió (`packRam`, `SQLite` o `""`) y lo que pedía, en su unidad (KB, MB) |
| `packRamMinMb` | el mínimo de `SQLite=`, para que el remedio de un `low` lo diga la placa y no un número copiado en el IDE |

Una Pico con firmware anterior manda `sqliteBase`/`sqliteBytes`/`sqliteStatus`/`sqliteAskedMb`/`sqliteMinMb` (sólo
contaban la reserva en PSRAM): el IDE lee los dos.

`ioStackFree` (V7/H8 `#495`, paso 4): lo que le sobró de pila al hilo `io` en el último RUN, en bytes (la marca de
agua); -1 si no ha habido RUN o la plataforma no lo sabe (el PC). Desde el paso 4, `io` corre también el `GET` y el
`LIST` troceados durante un RUN: se publica para mirarlo, no suponerlo. Con 4 KB sobraban 332 B en la S3 y 700 en la
P4, y en la familia ESP32 pasó a 6 KB (2316 y 2748 libres); en la Pico y la STM32, 4 KB con 1208 libres (1-oct).

`runs` (V7/H12, etapa 2b, 5-oct): los runs permanentes EN VIGOR —las tareas `run` que la placa creó y esperan en la
cola—, no los que pide el ENV (`vm.runs`): una familia que aún no crea el segundo, o que no pudo (sin pila), dice 1; 0,
sin tarea `run` (la STM32, que corre el programa en la tarea del REPL). Sin `vm.runs` en el ENV, uno por núcleo de la
imagen (V7/H12, 6-oct): dos en la Pico 2, la Metro, la S3 y la P4. Un programa con SQLite o el depurador va con uno
aunque haya dos (lo dice el log del RUN); con natives, también, en las imágenes sin el contexto de la native por tarea
(las de un núcleo); la GUI, con los dos (sus builtins los ejecuta el run 0). `run2StackFreeBytes` (con dos runs: la Pico
y la familia ESP32): la marca de agua de la pila del segundo; `runStackFree` es la del run que cerró el último programa.

`wifi`, `ssid`, `rssi` e `ip` (V8/H3, en una placa con WiFi): el estado del enlace (`off`, `starting`, `connecting`, `connected`,
`noNetwork` o `badKey`), la red de `/sys/wifi.json`, su señal en dBm (0 si no está conectada) y la IP de ahora (`""` si no hay). Con
la IP, el IDE aprende por el cable a qué dirección conectarse por la red.

#### `TIME` (request)

Sincroniza el RTC del dispositivo con el wall clock del IDE.

Request: `{"type":"TIME","id":N,"epochSec":1779617006}`

Reply: `{"type":"TIME_REPLY","id":N}`

#### `PING` (request)

Keep-alive. Útil para detectar conexiones muertas. Se contesta siempre, también con un programa en marcha o parado en
el depurador (`#803`).

Request: `{"type":"PING","id":N}`

Reply: `{"type":"PONG","id":N}`

#### `RESET` (request)

Reboot del firmware. El servidor responde **antes** de rebootear; la
conexión se cae poco después.

Request: `{"type":"RESET","id":N}`

Reply: `{"type":"RESET_REPLY","id":N}` + conexión cerrada en <500ms.

Con un programa en marcha (V6/E1, `#452`): el programa para —su `EXITED` sale `KILLED`, «reiniciado por RESET»— y
DESPUÉS van el `RESET_REPLY` y el reinicio. El micro simulado, que no tiene silicio que reiniciar, contesta y corta la
conexión.

**Si el programa no para** (V8 `#840`, 18-nov; un hilo metido en una función en C que no vuelve, `#825`): a los 2 s del
`RESET`, la placa se reinicia igual —el `RESET_REPLY` y el reinicio, sin `EXITED`—, y lo apunta en su log («RESET: el
programa no ha parado en 2000 ms; se reinicia sin esperarlo»). Es un reinicio por software: el log de la RAM se conserva
(«log: RAM SUPERVIVIENTE»). Y después de un `KILL` el `RESET` también vale: durante un RUN, tras el `KILL` la placa sigue
leyendo el cable como durante el resto del RUN —el `RESET` se apunta; `HELLO` y `PING` se contestan; lo demás, `BUSY`—,
y un `KILL` de más (dos clics en Stop) lleva su `KILL_REPLY` con el primero, al parar el programa. Antes de `#840`, tras
el `KILL` la placa ya no leía el cable hasta que el programa paraba.

#### `BOOTSEL` (request, solo Pico)

Entra en modo bootloader. Disponible solo si capability `BOOTSEL`.

Request: `{"type":"BOOTSEL","id":N}`

Reply: `{"type":"BOOTSEL_REPLY","id":N}` + conexión cerrada.

---

### 6.2 Familia FILES

**La puerta del arranque** (en una placa; V7/H10 `#473`, 3-oct, la misma en todas; el porqué, `#691`): sin el FS
montado —el arranque se quedó por debajo del estado 2, §6.5—, `LIST`, `LIST_DIR`, `STAT`, `GET`, los `PUT`, `DEL`,
`MKDIR`, `RMDIR`, `RENAME`, `FORMAT`, `SAVE` y `DF` contestan `NOT_READY`, con el estado en que se quedó y lo que falta.
Lo mismo un `RUN` sin la VM (por debajo del estado 3), con el motivo del arranque. El log (`LOG_DUMP`, `LOG_CLEAR`) no
pasa por ella: si el arranque se quedó a medias, es cuando hace falta leerlo.

#### `LIST` (request)

Lista el FS ENTERO, desde la raíz y a lo ancho: sólo los ficheros (las carpetas no salen, y una vacía no se ve), cada
uno con su ruta: los de la raíz, a secas (`Hola.txt`); los demás, completa (`/lib/Core.mod`). El árbol del IDE usa ese
nombre tal cual en el `GET` y el `DEL`. El `path` no se mira (el árbol manda `""`); lo de una carpeta es `LIST_DIR`.
Así contestan las placas, el micro simulado y, desde V9 `#865`, la VM-Java (antes, ésta daba los hijos de una carpeta,
con su nombre a secas y las carpetas también: el árbol del panel enseñaba `app`, `data`, `lib` y `sys`, y nada más).

Request: `{"type":"LIST","id":N,"path":""}`

Reply:
```json
{"type":"LIST_REPLY","id":N,"entries":[
  {"name":"Hola.txt","size":12,"crc":-1,"isDir":false,"mtime":0},
  {"name":"/lib/Core.mod","size":20711,"crc":-1,"isDir":false,"mtime":0}
],"omitted":0}
```

`crc` es -1: el listado no lo calcula (`#398`); el de un fichero, con `STAT` y `"crc":true`. `mtime` es 0 (el FS de
las placas no lo guarda). `omitted`, lo que no salió (`#425`): una carpeta de más, que no se recorre, o un nombre que
no cabe; también lo dice el log.

`mal` (V7/H8 `E1`, 1-oct; sólo si hay problema): por qué la VM NO cargaría el fichero —un `.mod`, `.mdn` o `.pack`
dañado o de un formato que no carga—, en prosa: lo que el IDE enseña, en rojo. Lo examina la VM con la regla de su
cargador, leyendo sólo la cabecera (`bpvm_examen.h`); el contenido no. La VM-Java sólo marca `.mod`, que es lo único
que carga. Por ejemplo: `"dañado: la cabecera dice 144 B y el fichero tiene 94"`, `"formato no válido: MOD5, …"`,
`"formato no válido para esta placa: código de otra arquitectura (65535; esta VM ejecuta la 40)"`.

**Troceado** (V7/H8 `#495`, paso 4; si el cliente lo pide con `"chunked":true`): las entradas llegan en líneas
`LIST_PART` acotadas —las de un directorio; uno grande, en varias— y al final `LIST_END` con `omitted`. La placa
recorre un directorio por vuelta de su lazo, así que entre parte y parte pueden ir otros mensajes (la salida de un
programa, los trozos de un `GET`). Un servidor que no lo conoce contesta el `LIST_REPLY` entero, y el cliente acepta
las dos formas. Uno a la vez: otro troceado con uno en curso, `BUSY`.

```
C→S {"type":"LIST","id":9,"path":"","chunked":true}
S→C {"type":"LIST_PART","id":9,"entries":[{"name":"/app/Hello.mod","size":3519,"crc":-1,"isDir":false,"mtime":0}]}
S→C {"type":"LIST_PART","id":9,"entries":[{"name":"/lib/Core.mod","size":20711,"crc":-1,"isDir":false,"mtime":0},…]}
S→C {"type":"LIST_END","id":9,"omitted":0}
```

#### `LIST_DIR` (request)

Los hijos de UNA carpeta, ficheros y carpetas, con su nombre a secas: sin CRC y sin bajar a las subcarpetas (V5/H2, en
la Pico; el núcleo, `src/bpvm_listdir.c`, común desde V5/H6, y la respuesta, desde V6/U3.22: con ella lo ganó la
STM32). Lo usa `dir`, en la consola del panel de la placa del IDE (`PicoExplorer`): por él se ve también la tarjeta,
`/sd`, que el `LIST` no enseña. La VM-Java no lo tiene (`UNSUPPORTED`).

Request: `{"type":"LIST_DIR","id":N,"path":"/app"}` (sin `path`, la raíz)

Reply:
```json
{"type":"LIST_DIR_REPLY","id":N,"entries":[
  {"name":"Hello.mod","size":3519,"isDir":false},
  {"name":"datos","size":0,"isDir":true}
],"omitidas":0}
```

Salen 96 entradas como mucho: las demás las cuenta `omitidas` (y el log de la placa), nunca en silencio. Una carpeta
que no se puede listar, `NOT_FOUND`; con la zona de rascar ocupada (de ella sale la foto de la carpeta), `BUSY`; y con
un programa en marcha, `BUSY` (§6.3).

#### `STAT` (request)

Metadata de un fichero individual — por **ruta**, o (`#466`) por **nombre de módulo**.

Request: `{"type":"STAT","id":N,"path":"/app/Hello.mod"}`

Reply: `{"type":"STAT_REPLY","id":N,"size":3519,"magic":"MOD9","gen":7,"ifaceCrc":3166772865,"isDir":false,"mtime":0}`

Error si no existe: `{"type":"ERROR","id":N,"code":"NOT_FOUND",...}`

- `crc` sólo si se pide (`"crc":true`, #398): calcularlo para todo el FS en cada listado era el
  99 % del refresco del árbol. Es un entero **sin signo** (0…4294967295; `#466`: antes salía
  negativo con el bit 31 puesto, porque `long` es de 32 bits en las placas, y el IDE lo daba por
  distinto). -1 = no se pudo calcular.
- `magic` (`#466`): los 4 primeros bytes cuando parecen un módulo (`"MOD8"`, `"MOD9"`): su
  **formato**. Un fichero que no empieza por `MOD` no lo lleva.
- `gen` e `ifaceCrc` (V7/H9 `#624`, desde MOD8): la **versión** del módulo —la «version» de su
  proyecto, de la cabecera (+36)— y el CRC-32 de su interfaz (+40, sin signo). Hasta `#624` contaba
  como versión el `magic`, y con todo en MOD9 sólo quedaba el CRC para decidir. Un MOD7 o anterior
  no los lleva.

**Por nombre** (`#466`) — *«¿tienes `Math.mod`, donde sea?»*, la pregunta que el IDE hace por cada
dependencia antes de subirla:

Request: `{"type":"STAT","id":N,"name":"Math.mod","base":"/app/proj","crc":true}`

Reply: `{"type":"STAT_REPLY","id":N,"path":"/lib/Math.mod","size":1708,"magic":"MOD9","gen":7,"ifaceCrc":2768498097,"crc":123456,"isDir":false,"mtime":0}`

El device lo resuelve con **su propio resolvedor**, el del RUN (`base` → literal → `/app` → `/lib`
→ la zona de packs; V7/H2 `#493`: sin `/sys`), para que el IDE no lleve una copia del orden de
búsqueda. `base` es opcional: la carpeta del proyecto que se va a ejecutar. `path` dice dónde lo
tiene — si hay que reemplazarlo, se reemplaza ahí. Si sólo lo tiene un **pack grabado**, `path` es
la ruta cualificada `pack:<Pack>/Math.mod` (la placa lo ejecuta XIP desde ahí; `magic` y `crc`
salen igual): la zona ya no contesta al `stat` de `/app/X.mod` por el nombre, así que un `path`
de `/app` o `/lib` es un fichero de verdad. **La regla con esta respuesta, para una LIBRERÍA**
(V7/H9 `#624`, Eduardo, la de Java; `ReglaDeSubida` en `lexer-java`, y la tanda igual): se sube si no
está (`NOT_FOUND`), si su `magic` es otro (formato incompatible), o si su `gen` es anterior a la
mínima —la del `.mod` contra el que se compiló el programa—; con el mismo formato y una versión igual
o superior, la del device **vale** aunque el `crc` sea otro (otra compilación), y no se sube. Sin
`gen` (un firmware anterior a `#624`), la regla de antes: idéntico no se sube y distinto sí. Si hay
que subir, se sube donde está o, si está en un pack, a donde le toca (`/lib`), que va delante del
pack — un pack no se borra por un `DEL`. Un módulo del PROGRAMA se sube si cambia.

#### `GET` (request, reply con bulk)

Descarga un fichero. La reply lleva bulk con los bytes.

Request: `{"type":"GET","id":N,"path":"/app/Hello.mod"}`

Reply:
```
{"type":"GET_REPLY","id":N,"bulk":3519}\n
<3519 bytes raw>
```

**Troceado** (V7/H8 `#495`, paso 4; si el cliente lo pide con `"chunked":true`). Eduardo (28-sep): *«el get tiene que
trocearse y los paquetes de los diferentes comandos se pueden mezclar, tiene que ser el destinatario el que vaya
recogiendo los diferentes paquetes y los vaya agrupando»*.

```
C→S {"type":"GET","id":7,"path":"/app/datos.bin","chunked":true}
S→C {"type":"GET_PART","id":7,"off":0,"bulk":512}\n<512 bytes>
S→C {"type":"OUTPUT",…}                                  (lo que sea: entre trozo y trozo, el cable es de todos)
S→C {"type":"GET_PART","id":7,"off":512,"bulk":512}\n<512 bytes>
…
S→C {"type":"GET_END","id":7,"size":40000,"crc":3141592653}
```

- **Un trozo por vuelta** del lazo de la placa (o de su hilo `io`, durante un RUN), de hasta 512 B. Cada `GET_PART` es
  un mensaje entero —la línea y sus bytes, con el cerrojo del cable cogido una vez—; entre dos, cualquier otro.
- **Sin acuse**: recibe el cliente, que lee siempre; el control de flujo es el del cable (el NAK del USB, la ventana de
  TCP, la UART que espera). El cliente junta por `off`.
- **`GET_END`**: `size` es lo mandado y `crc` el CRC-32 de lo mandado (el de `STAT`); el cliente lo comprueba.
  `changed:true` si el fichero cambió de tamaño mientras se bajaba (lo escribe el programa) o se acabó antes: lo bajado
  puede no cuadrar. Lo que cambie sin cambiar de tamaño no se ve.
- **Un error a mitad**, `ERROR` con el id del `GET` (hoy, con el bulk anunciado, no había forma de decirlo).
- **Una descarga a la vez** (Eduardo: *«1 a 1»*): otra con una en curso, o con una subida a medias, `BUSY`; un `GET`
  entero con una troceada en curso, también. Un `LIST` sí puede ir con ella.
- **La cortan** —`ERROR` con su id, `ABORTED`— lo mismo que acaba una subida: un `HELLO`, un `RESET`, otra subida y los
  que escriben en el FS (`DEL`, `MKDIR`, `RMDIR`, `RENAME`, `FORMAT`, `SAVE`). Un `RUN`, no: sigue durante el programa.
  Un `HELLO` corta también un `LIST` troceado.
- Sin `chunked`, el `GET_REPLY` entero de siempre; un servidor que no lo conoce contesta así, y el cliente acepta las
  dos formas.

#### `PUT` (request con bulk)

Sube un fichero. El request lleva bulk con los bytes. Crea o
sobreescribe.

Request:
```
{"type":"PUT","id":N,"path":"/app/Hello.mod","bulk":3519}\n
<3519 bytes raw>
```

Reply: `{"type":"PUT_REPLY","id":N,"size":3519}` (`size`, lo escrito)

#### `PUT_BEGIN` / `PUT_DATA` / `PUT_END` (la subida por trozos, `#294`)

Para lo que no cabe de una pieza (el IDE: más de 8 KB).

```
C→S {"type":"PUT_BEGIN","id":1,"path":"/app/Big.mod","size":40000}
S→C {"type":"PUT_BEGIN_REPLY","id":1,"received":0}
C→S {"type":"PUT_DATA","id":2,"bulk":512}\n<512 bytes>        (hasta putWindow sin acuse, §5.1)
S→C {"type":"PUT_DATA_REPLY","id":2,"received":512}
…
C→S {"type":"PUT_END","id":N,"size":40000}
S→C {"type":"PUT_END_REPLY","id":N,"size":40000}
```

- **La ventana** (V7/H8 `#495`): el cliente puede mandar hasta `putWindow` trozos de `putChunk` bytes sin esperar su
  acuse; los acuses llegan en orden.
- **El fichero, abierto toda la subida** (`#495`, paso 1): lo recibido se junta en un bloque de la flash y se escribe por
  bloques.
- **Una subida que no termina se BORRA** (Eduardo, 1-oct: *«si queda la versión anterior el usuario se va a pensar que
  tiene el nuevo»*). La acaban un `HELLO` (un cliente nuevo), un `RUN`, un `RESET`, otra subida (`PUT`, `PUT_BEGIN`), un
  verbo que escribe en el FS (`DEL`, `MKDIR`, `RMDIR`, `RENAME`, `FORMAT`, `SAVE`), un error o un `PUT_END` que no cuadra
  (`SIZE_MISMATCH`); los que sólo leen pueden ir entre medias. Lo mismo un `PUT` de una pieza cuyo bulk no llega
  entero o no se puede escribir.
- **Un bulk a medias** se da por perdido a los `WIRE_V1_BULK_ESTANCADO_MS` (3 s, en `bpvm_wire_v1.h`) —`FATAL`
  `bulk underrun`— y el cable vuelve a estar en sincronía en la línea siguiente.
- **El segundo intento es del cliente** (Eduardo, 1-oct: *«que lo haga el IDE»*): uno, desde `PUT_BEGIN`, y sólo si
  falla el cable (sin respuesta, un `FATAL`, `SIZE_MISMATCH`, `NO_SESSION`); antes, el cable callado 3,5 s en los dos
  sentidos y un `HELLO`. Si la placa dice que no con nombre (`NO_SPACE`, la ruta…), a la primera.

#### `DEL` (request)

Borra un fichero.

Request: `{"type":"DEL","id":N,"path":"/app/old.mod"}`

Reply: `{"type":"DEL_REPLY","id":N}`

#### `MKDIR` / `RMDIR` (request)

Crea / borra una carpeta. Las carpetas existen DE VERDAD en las tres unidades (littlefs, FAT y el PC): esto decía
que MKDIR era «conceptualmente no-op, las carpetas existen al haber ficheros con ese prefijo», y dejó de ser cierto
con `U3.25`. MKDIR crea las intermedias que falten y, si la carpeta ya está, contesta OK; si con ese nombre hay un
FICHERO, `EXISTS` (desde `#631`, 2-oct: dice el motivo como `DEL` y `PUT`; antes, siempre `INTERNAL_ERROR`). RMDIR
sólo borra una carpeta vacía: `NOT_FOUND` si no está o no es una carpeta, `NOT_EMPTY` si tiene algo.

Request: `{"type":"MKDIR","id":N,"path":"/data/"}`

Reply: `{"type":"MKDIR_REPLY","id":N}`

#### `RENAME` (request)

Mueve/renombra.

Request: `{"type":"RENAME","id":N,"from":"/app/old.mod","to":"/app/new.mod"}`

Reply: `{"type":"RENAME_REPLY","id":N}`

#### `FORMAT` (request)

Borra todo el FS del usuario. La stdlib pre-instalada en `/lib/` se
re-instala al siguiente boot desde la imagen.

Request: `{"type":"FORMAT","id":N,"confirm":"YES"}`

Reply: `{"type":"FORMAT_REPLY","id":N}`

Si `confirm != "YES"`, error `MISSING_CONFIRM`. Si no se pudo formatear (o recrear `/sys`, `/lib` y `/app`), error
`INTERNAL_ERROR` («FORMAT: el FS no se pudo formatear»), con el motivo en el log de la placa (V7/H10, `#473` 466, 3-oct:
las tres familias contestaban OK pasara lo que pasara).

#### `SAVE` (request)

Persistir el FS. Con littlefs cada `close` ya persiste: contesta OK, que es la verdad, y `durationMs` (V6/U3: común a
las familias). No aplica a VM Java (siempre persiste).

Request: `{"type":"SAVE","id":N}`

Reply: `{"type":"SAVE_REPLY","id":N,"durationMs":47}`

#### `DF` (request)

Espacio en el FS **propio del micro** (la flash): `totalBytes`, `usedBytes` y `fileCount` son del mismo volumen; lo de
una unidad montada encima (`/sd`) no cuenta (V7/H10, `#473` 248, 3-oct: la cuenta sumaba la tarjeta). El de la tarjeta
lo da `SD_MOUNT`.

Request: `{"type":"DF","id":N}`

Reply: `{"type":"DF_REPLY","id":N,"totalBytes":131072,"usedBytes":18432,"freeBytes":112640,"fileCount":12}`

#### `SD_INFO` (request)

El diagnóstico de la tarjeta SD de la placa: la arranca y dice qué es, sin montar nada (V5/H1, en la Metro; desde
V7/H3, 24-sep, en el común, sobre el dispositivo que registra cada familia: `src/bpvm_sd_placa.c`). Lo usan `sd`, en
la consola del panel de la placa del IDE, y `tools/wire_serie.py sd`. La VM-Java no lo tiene (`UNSUPPORTED`).

Request: `{"type":"SD_INFO","id":N}`

Reply, siempre con `ok` y `motivo`; sin SD registrada, nada más:
```json
{"type":"SD_INFO_REPLY","id":N,"ok":false,"motivo":"…"}
```

Con ella:
- `medio` (`SPI`, `SDMMC`…); `peldano`, hasta dónde llegó el arranque de la tarjeta (si el medio no lo dice, 0 si
  arrancó y -1 si no); y `ultimoCmd` y `traza`, los bytes que la tarjeta mandó de verdad mientras se esperaba su
  respuesta, en hexadecimal (sólo si el medio los guarda; si no, 0 y `""`).
- Si arrancó (`ok` `true`), su identidad —`version`, `altaCap`, `bloques`, `producto`, `oem`, `fabricante`, `serie`,
  `anno` y `mes`— y su sector 0, que prueba que entrega datos y no sólo que contesta: `leeSector0` y, si se lee,
  `firma` (sus dos últimos bytes: `55 AA`) y `clase`: `VBR` (el FS empieza ahí; `oemFs`, el nombre del formateador) o
  `MBR` (una tabla de particiones: `particiones`, y de la primera, `parteTipo`, `parteLba`, `parteSectores` y el
  `oemFs` de su sector de arranque). Si no se lee, `motivoSector0`.

Los números de 32 bits —bloques, serie, LBA, sectores y, en `SD_MOUNT`, KB— van sin signo (`#550`).

#### `SD_MOUNT` (request)

Monta la tarjeta en `/sd` (V5/H2). El arranque ya la monta si está; esto es para después de meterla, o para volver a
mirar. Es un verbo aparte de `SD_INFO` a propósito: el diagnóstico no cambia nada. Lo usan `sd mount`, en la consola
del panel de la placa del IDE, y `tools/wire_serie.py sdmount`; la VM-Java no lo tiene (`UNSUPPORTED`).

Request: `{"type":"SD_MOUNT","id":N}`

Reply:
```json
{"type":"SD_MOUNT_REPLY","id":N,"ok":true,"motivo":"…","prefijo":"/sd","medio":"SPI","lba":8192,
 "etiqueta":"NO NAME","kbTotal":15554048,"kbLibres":15550976,"entradasRaiz":3,"primera":"datos.csv"}
```

Con SD registrada, `ok`, `motivo`, `prefijo`, `medio` y `lba` (el bloque donde empieza la partición) van siempre,
también al fallar: un fallo con `lba` 0 en una tarjeta con MBR es de la tabla, no del FAT. Montada, su resumen:
`etiqueta`, `kbTotal`, `kbLibres`, `entradasRaiz` y `primera` (la primera entrada de la raíz); o `resumenFalla` `true`,
si se monta pero no se deja recorrer. Sin SD registrada, `ok` `false` y `motivo`. A los dos verbos, si la respuesta no
cabe en el búfer de la placa, `INTERNAL_ERROR`.

#### `LOG_DUMP` (request)

Volcado del log persistente del firmware (`log.c`).

Request: `{"type":"LOG_DUMP","id":N}`

Reply: `{"type":"LOG_DUMP_REPLY","id":N,"text":"...multilínea..."}`

#### `LOG_CLEAR` (request)

Borra el log de la placa, el de la RAM y el de la flash, y empieza el nuevo con una línea que marca el corte. Lo usa
el IDE: `logclr`, en la consola del panel de la placa, y su comando `placa_borrar_log`. La VM-Java, a éste y a
`LOG_DUMP`, contesta `UNSUPPORTED`.

Request: `{"type":"LOG_CLEAR","id":N}`

Reply: `{"type":"LOG_CLEAR_REPLY","id":N}`

---

### 6.3 Familia TERMINAL

#### `RUN` (request)

Arranca un programa. Devuelve `sessionId`.

Request: `{"type":"RUN","id":N,"path":"/app/Hello.mod","arg":"opcional"}`

⚠️ **`args:[]` NUNCA EXISTIÓ, y no podía existir.** Este documento lo prometió desde el principio,
pero **ninguna línea de código lo parseó jamás** (grep de `"args"` en `bpgenvm-c/src`, `toolchain/miVM/src` y
`toolchain/BpIde/src`: cero), y no era un olvido — el mini-parser JSON de las placas **no sabe leer arrays
anidados** (`include/json_min.h:14`), así que implementarlo obligaría a tocar el parser de las cinco
familias. Corregido el 6-sep con `#412`.

**`arg`** (V6/`#412`, opcional): el **argumento de ejecución** del programa, cadena **escalar**. Lo
recoge el builtin `__runArg` que el compilador emite en `__startup`, y llega a `Main` **siempre como
una cadena del heap**. Si no viene, manda el valor por defecto que declare el fuente:

```basic
public function Main(arg: string := "mi valor por defecto")
  print "arg = [", arg, "]"
end Main
```

📌 **Y el autorun (`/sys/auto.txt`) NO pasa ninguno, a propósito** (Eduardo, 6-sep): el argumento es
para **probar** el programa con distintas opciones; una vez probado se fija el valor por defecto en
el fuente y la misión del autorun es sólo que arranque al encender el micro. O sea que **el valor por
defecto ES la configuración de despliegue**.

Reply: `{"type":"RUN_REPLY","id":N,"session":3}`

**El RUN es UNO** (V7/H10, «el RUN común», 3-oct): las cuatro familias y el micro simulado ejecutan el mismo
(`bpvm_repl_run`, `src/bpvm_repl.c`), cada una con su cintura —el bloque de la VM, leer el cable, reiniciar, sus
nativos—, así que los textos de aquí y los del `EXITED` son los mismos en todas. Errores **antes** de arrancar (sin
sesión ni `EXITED`): `INVALID_PARAM` «falta 'path'»; `NOT_FOUND` «fichero no existe» (la regla común: la carpeta del
proyecto, la ruta tal cual, `/app`, `/lib`; rutas de hasta 255 caracteres); `BUSY` «ya hay una sesión RUN en curso».

#### `KILL` (request)

Mata el programa en ejecución.

Request: `{"type":"KILL","id":N}` (un `session` que mande el cliente no se mira: hay un RUN a la vez).

Con un programa en marcha —también parado en un breakpoint (`#634`)—: `{"type":"KILL_REPLY","id":N}` y, **después**,
el `EXITED` (`KILLED`, «terminado por KILL»). Sin programa: `ERROR` `NO_SESSION` «no hay programa en ejecución», en las
cuatro familias, en el simulado (que contestaba `KILL_REPLY` hasta el 3-oct) y en la VM-Java (hasta V9 `#865`, también
`KILL_REPLY`, y dejaba la VM marcada: el programa siguiente moría al empezar). Un `KILL` que llega mientras el programa
arranca no se pierde: el poll se queda con él hasta que el programa para.

#### Durante un RUN

Mientras corre un programa, la placa atiende `HELLO` (un IDE que se conecta con algo en marcha), `PING`, `KILL` y `RESET`, el
ramo de depuración y —desde V7/H8 `#495`, paso 4— los de lectura que no monopolizan el cable: **`STAT` y el `GET` y el
`LIST` troceados**, cuyos trozos van entre la salida del programa. Lo demás contesta `BUSY` con el mismo texto en las
cuatro familias (*«ejecución en curso: sólo HELLO, KILL, RESET, STAT y GET/LIST troceados»*): los enteros (un `GET`
entero dejaría el cable sin salida ni `KILL` mientras dura), `LIST_DIR` (su foto del directorio sale de la zona de
rascar, la misma del `listDir` del programa) y los que escriben (escribir donde el programa lee es otra conversación).

#### `STDIN` (request, futuro)

Manda bytes al stdin del programa. **No implementado en v1.**

#### `OUTPUT` (event)

Stdout/stderr del programa. Se emite a medida que el programa
imprime. **Sin id** (es asíncrono).

Event: `{"type":"OUTPUT","session":3,"data":"hola mundo\n","stream":"stdout"}`

`stream` puede ser `"stdout"` o `"stderr"` (futuro). Por defecto
stdout.

**Las reglas de la salida** (V7/H10, el sink común `wire_v1_salida`, en `src/wire_v1_proto.c`; 3-oct):
- **sólo lo del programa**: los avisos del escáner de `.mdn` y del pack van al log de la placa, no aquí;
- **nada se tira**: una línea larga sale en varias tramas de, como mucho, 1 KB de `data` ya escapado, y ninguna parte
  un escape (`\u0001`) ni un carácter UTF-8 —el que llega a medias espera a la trama siguiente—; un byte que no es
  UTF-8 sale como U+FFFD;
- un NUL sale `\u0000` y la línea sigue (alguna familia cortaba ahí).

El texto de una sesión es la concatenación de los `data` de sus `OUTPUT`, en orden.

#### `PROMPT_REQUEST` (event)

El programa BP llamó a `IO.prompt(spec)`. El IDE debe mostrar el
form y responder. **El programa está bloqueado hasta la respuesta.**

Event:
```json
{"type":"PROMPT_REQUEST","session":3,"promptId":1,
 "spec":"{title:'Nombre',fields:[{name:'x',type:'text'}]}"}
```

Es de la VM-Java. La placa no lo manda nunca: allí `IO.prompt` lanza el mismo error que en miVM sin IDE (`#484`). A un
`PROMPT_RESPONSE` suelto, la Pico y las ESP32 contestan su `PROMPT_RESPONSE_REPLY`, vacío; la STM32 y el micro
simulado, `UNSUPPORTED`.

#### `PROMPT_RESPONSE` (request)

Respuesta al prompt. El cliente la envía como request normal con id;
el servidor confirma con reply.

Request:
```json
{"type":"PROMPT_RESPONSE","id":N,"session":3,"promptId":1,
 "values":"{x:'Eduardo'}"}
```

Reply: `{"type":"PROMPT_RESPONSE_REPLY","id":N}`

#### `EXITED` (event)

El programa terminó.

Event:
```json
{"type":"EXITED","session":3,"status":"OK","exitCode":0,
 "elapsedMs":123}
```

`status` ∈ `OK | RUNTIME_ERROR | LINK_ERROR | KILLED | INTERNAL_ERROR`.
Si `status=RUNTIME_ERROR`, también `errorMessage` y opcionalmente
`stackTrace`.

**La regla del `EXITED`**, una para las cuatro familias y el simulado (V7/H10; Eduardo, 2-oct):
- `OK`: `exitCode` 0, sin `errorMessage`;
- un fallo de **carga** (el programa no llegó a correr): `RUNTIME_ERROR`, `exitCode` **2** —el «no se pudo cargar» de
  la tabla común, el mismo que da el CLI— y `errorMessage` «falta el modulo 'X'» (con un consejo detrás, si la familia
  lo tiene), «load: <el porqué del cargador>» o «load: <estado>»; sin `OUTPUT` antes;
- `KILLED` (`exitCode` 130): «terminado por KILL», o «reiniciado por RESET» si lo paró un `RESET` —**nunca** el texto de
  una excepción vieja: la Pico y la ESP32 anteponían la última que se había lanzado, aunque se hubiera atrapado—;
- `LINK_ERROR`: el texto del enlace (abajo);
- el resto, `RUNTIME_ERROR` con el detalle de la excepción, o el nombre del estado;
- `INTERNAL_ERROR` (`exitCode` -1), «no se pudo inicializar la VM»: la placa no tenía el bloque de la VM.

`elapsedMs` mide de arrancar el programa a que sale su última línea (de `bpvm_run` a parar el hilo `io`).

**El EXITED sale SIEMPRE** (V7, `#557`, 25-sep): si el `errorMessage` no cabe en el
buffer de la placa (1.024 B en la Pico y el STM32, 2.048 en la ESP32 y en el micro
simulado; el error de enlace llega a 1.536), va **recortado** en un límite de carácter
y terminado en `...`. Antes, un mensaje que no cabía se llevaba el EXITED entero por
delante, y el IDE se quedaba esperando el final de un programa que ya había terminado.

**`nativos`** (V7/H5, 25-sep): los thunks de código nativo (AOT, `.mdn`) que se
registraron en ESTE RUN —0 si corrió todo interpretado—. Existe porque un
programa con funciones `native` da los MISMOS números interpretado que nativo:
la tanda de placas (`tools/tanda.py`, pruebas `"aot"`) comprueba con él que se
usó el código compilado. Sin receta AOT (el micro simulado, la S3) sale 0. Una
imagen de antes no lo manda; un cliente que no lo conozca lo ignora.

**`stackTrace`** (V8 `#582`, 4-nov): DÓNDE falló un programa, sólo en `RUNTIME_ERROR` y sólo si un error se quedó sin
atrapar. La cadena de llamadas de ese error, de dentro afuera, con 8 marcos como mucho; desde V9 (`#968`), la de donde
nació: si lo relanza un `finally`, el final de una función con `owner` o un `throw e`, la de la primera vez que se lanzó
(cada hilo la toma al lanzar una excepción, y un `THROW` de la misma la conserva):

```json
{"type":"EXITED","session":3,"status":"RUNTIME_ERROR","exitCode":1,"elapsedMs":12,"nativos":0,
 "stackTrace":"Prueba+50 Prueba+72 Prueba+99 Prueba+39",
 "errorMessage":"excepcion no atrapada: Core.RuntimeError: División por cero"}
```

Cada marco es `Módulo+rel`: `rel` es la instrucción SIGUIENTE a la que falló o llamó, contada desde el principio del código
del módulo. La placa no tiene el `.dbg` y da posiciones; el que lo tiene pone los nombres, como en el depurador: la línea es
la del `.dbg` para `rel - 1`. Lo que cae en la línea 0 (el `__init` del módulo) no es del programa. Lo hacen `TrazaError` en el
IDE y `tools/traza_dbg.py` en la tanda; un módulo sin `.dbg` se deja como `Módulo+rel`.

Las dos VMs mandan lo mismo, byte a byte, y va antes de `errorMessage`, que es lo que se recorta si no cabe. Con varios
hilos, la del primer error que quedó fijado, el mismo que dice `errorMessage`. Una imagen de antes no lo manda.

**`LINK_ERROR`** (el programa no llegó a arrancar: falló el enlace de sus
módulos): `errorMessage` lleva el texto del cargador, **byte-idéntico en las dos
VMs** y el mismo que el CLI imprime entre `=== ERROR DE LINK: … ===`. Los textos:
los de la norma de versiones (`MOD_FORMAT.md` §3.1: «es mas antiguo que…», «no es
la interfaz con la que se compilo…», «es mas reciente que … y extiende una clase
suya»), el «lib 'X' presente pero no exporta 'S' (la usa 'M'; version vieja?)» de
un símbolo ausente, y en MOD9 los rechazos **E0–E10** del enlace tardío
(`MOD_FORMAT.md` §13.7): siempre nombran el módulo, la clase y el miembro, y
terminan en «recompila 'X'». El IDE los muestra tal cual.

---

### 6.4 Familia DEBUG

El depurador habla dos dialectos, por la regla de oro de su hito (V2/H6, `docs/H6_TASKS.md`): el `.dbg` no va a la
placa (`CLAUDE.md`, «Paridad del debugger (wire)»).

- **La VM-Java** está fusionada —ejecuta el programa y tiene sus `.dbg`— y habla de ficheros y líneas: el punto de
  parada, en `file:line`; la parada, con su `frame`; las variables, con su nombre.
- **La placa** —la VM-C de las familias y del micro simulado— es un *device* puro: para en direcciones y da `pc`,
  `sp`, `bp`, `cs` y memoria cruda. El `.dbg` lo tiene el IDE, que traduce la línea a dirección (`pc = relPc + cs`, con
  el `cs` de la parada) y la dirección a línea y a nombres (`DeviceFrameResolver`).

La paridad del depurador es de comportamiento, no de bytes: quien depura ve lo mismo, y lo que le falta a la placa lo
pone el IDE. Lo agnóstico (la salida, el `EXITED`) sí es igual byte a byte. En los dos dialectos, un `session` en estos
mensajes no se mira: hay un programa a la vez.

| | VM-Java | placa |
|---|---|---|
| `SET_BP` | por `file` y `line` | por `pc`; 32 como mucho |
| `CLR_BP` | sí | sí |
| `LIST_BP` | sí | — |
| `PAUSE` | cuando sea | sólo antes del `RUN` |
| `CONTINUE`, `STEP` | con su `_REPLY` | sin respuesta: la parada siguiente, o el `EXITED` |
| `STEP` | un paso de línea (`into`, `over`, `out`) | una instrucción |
| `STOP` | — | sí |
| `STACK` | `[pc, bp]`, y `tid` | `[pc, bp]` |
| `LOCALS` | crudos y por nombre (`named`) | crudos |
| `READ_INT`, `READ_STRING` | sí | sí |
| `MODULE_PROPERTIES` | sí | — |
| `INSPECT` | mínimo | — |
| `EVAL` | `UNSUPPORTED` | — |
| la parada | `BP_HIT` o `STEP_DONE`, con `frame` | `BP_HIT`, crudo |
| `RESUMED` | sí | — |

**En la VM-Java, la parada de entrada.** Con su servidor (`--listen`), la VM-Java para siempre en la primera línea del
programa, si tiene su `.dbg`: un `BP_HIT` (con el `bpId` del punto de esa línea, o 0), se depure o no. Alguien tiene que
contestar: el Run del IDE contesta `CONTINUE` a cada parada; al depurar, el IDE enseña ésa o, si tiene puntos de
parada, sigue hasta el primero.

**En la placa, cuándo se atiende.** El depurador sólo se arma si antes del `RUN` llegó un `PAUSE` o algún `SET_BP`; si
no, el programa corre sin él. Antes del `RUN`, la placa atiende `PAUSE`, `SET_BP` y `CLR_BP`. Durante el `RUN`, lo del
depurador va a su cola de control (llena, `BUSY`) y se atiende sólo con el programa parado, en el lazo de pausa
(`src/bpvm_dbg_wire.c`): lo que llega con el programa en marcha espera a la próxima parada. Lo demás del cable, parado o
no, como durante el resto del `RUN` (§6.3). Así depura el IDE en la placa: `PAUSE`, `RUN` y, en la parada de entrada
(la primera instrucción), sus puntos de parada por dirección; después, `CONTINUE` (§7.4).

#### `SET_BP` (request)

Pone un punto de parada.

**VM-Java**: en `file:line` (el nombre del fichero, sin carpeta), antes del `RUN` o con el programa en marcha, y vale
desde ese momento. Otro en la misma línea devuelve el número del que hay. `enabled` es opcional (`true`): con `false`,
el de esa línea deja de parar —así quita el IDE un punto con el programa en marcha—, y si no había ninguno, `bpId` 0.

Request: `{"type":"SET_BP","id":N,"file":"Hello.bp","line":12,"enabled":true}`

**Placa**: en una dirección absoluta, `pc`: la de la línea, que el IDE saca del `.dbg` (`relPc + cs`). Caben 32
(`BPVM_MAX_BREAKPOINTS`): con la tabla llena, o sin `pc`, `bpId` es -1 (el IDE no deja poner más de 32 y dice en qué
línea no parará: V9 `#973`). Con el programa parado, uno en una dirección que ya tiene punto devuelve el número de ése.
Los de antes del `RUN` se apuntan y se ponen al arrancar; el número que devuelven es provisional (al ponerlos, la VM
los numera de nuevo). El IDE pone los suyos en la parada de entrada y, antes de cada «continuar» o paso, deja los de la
placa como están en el editor (V9 `#946`).

Request: `{"type":"SET_BP","id":N,"pc":4252}`

Reply, en las dos: `{"type":"SET_BP_REPLY","id":N,"bpId":1}`

#### `CLR_BP` (request)

Quita un punto, por el número que dio `SET_BP`; sin `bpId` (o con uno negativo), todos. Igual en las dos VMs, y
contesta también si no había ninguno con ese número.

Request: `{"type":"CLR_BP","id":N,"bpId":1}`

Reply: `{"type":"CLR_BP_REPLY","id":N}`

#### `LIST_BP` (request, la VM-Java)

Los puntos puestos. La placa no lo tiene: el IDE apunta los números que ella le da.

Request: `{"type":"LIST_BP","id":N}`

Reply:
```json
{"type":"LIST_BP_REPLY","id":N,"breakpoints":[
  {"bpId":1,"file":"Hello.bp","line":12,"enabled":true,"hits":3}
]}
```

#### `PAUSE` (request)

**VM-Java**: para el programa donde esté, en la próxima línea de cualquier hilo, con un `BP_HIT` de `bpId` 0 (una
parada sin punto). Con el programa ya parado, contesta y nada más.

**Placa**: sólo antes del `RUN`, y el programa para en su primera instrucción: la parada de entrada, con su `BP_HIT`
(de ella saca el IDE el `cs`). Con el programa en marcha no sirve: espera a la próxima parada, y allí contesta
`UNSUPPORTED`.

Request: `{"type":"PAUSE","id":N}`

Reply: `{"type":"PAUSE_REPLY","id":N}`

#### `CONTINUE` (request)

Sigue hasta el próximo punto de parada o el final del programa.

Request: `{"type":"CONTINUE","id":N}`

**VM-Java**: `{"type":"CONTINUE_REPLY","id":N}` y, al reanudarse, un `RESUMED`. **Placa**: sin respuesta; lo siguiente
es la próxima parada (`BP_HIT`) o el `EXITED`.

#### `STEP` (request)

**VM-Java**: un paso de línea; `mode` ∈ `into | over | out` (sin él, `into`; otro, `INVALID_PARAM`). Contesta
`STEP_REPLY` y, al acabar el paso, llega un `STEP_DONE`. Sus reglas son las de los depuradores de siempre (V9 `#945`):
volver a mitad de la línea que llamó no es entrar en ella, un punto de parada para también durante un paso, y el paso
es del hilo que estaba parado.

Request: `{"type":"STEP","id":N,"mode":"into"}`

Reply (VM-Java): `{"type":"STEP_REPLY","id":N}`

**Placa**: UNA instrucción, sea cual sea `mode`, y sin respuesta: la parada siguiente es otro `BP_HIT`. Los pasos de
línea los da el IDE (`PasoEnLaPlaca`, V9 `#944`), con las reglas de la VM-Java: instrucción a instrucción mientras no
cambia la línea, y una llamada en la que no se entra, entera, con un punto de parada temporal en su vuelta.

#### `STOP` (request, la placa)

Con el programa parado, lo acaba. Sin respuesta: el `EXITED` sale `RUNTIME_ERROR`, con `exitCode` 131 y el nombre de
ese estado en `errorMessage` —o `KILLED`, si había un `KILL` pedido (`#634`)—. El IDE no lo usa: su Stop manda `KILL`,
que vale con el programa parado y en marcha (§6.3). La VM-Java no lo tiene.

Request: `{"type":"STOP","id":N}`

#### `STACK` (request)

Los marcos del hilo parado, de dentro afuera: pares `[pc, bp]` —dónde está y la base de su marco—, siguiendo la cadena
de los marcos (el `pc` guardado en `bp-12`, y el `bp` en `bp-8`). Igual en las dos VMs: los nombres los pone el IDE,
con el `.dbg`.

Request: `{"type":"STACK","id":N}`

Reply: `{"type":"STACK_REPLY","id":N,"tid":1,"frames":[[4252,8236],[4190,8180]]}`

`tid`, sólo la VM-Java. Las dos cortan la cadena tras 256 marcos; la placa, también cuando no cabe en su búfer. En la
VM-Java, sin el programa parado, `INTERNAL_ERROR` (lo mismo `LOCALS`, `MODULE_PROPERTIES` e `INSPECT`).

#### `LOCALS` (request)

Las variables del marco parado: `locals`, los enteros de 32 bits que hay entre su `bp` y su `sp`, crudos, en las dos
VMs. La VM-Java añade `tid` y `named`: cada variable con su nombre, su tipo y su valor ya escrito, si el `.dbg` del
módulo trae las de la función (si no, vacío). La placa no: el IDE les pone nombre con el `.dbg` y lee lo que apuntan con
`READ_INT` y `READ_STRING`.

Request: `{"type":"LOCALS","id":N}`

Reply de la VM-Java:
```json
{"type":"LOCALS_REPLY","id":N,"tid":1,"locals":[5,0],"named":[
  {"name":"n","offset":0,"size":4,"isArray":false,"type":"integer","value":5,"display":"5"}]}
```

Reply de la placa: `{"type":"LOCALS_REPLY","id":N,"locals":[5,0]}`

#### `READ_INT` / `READ_STRING` (request)

La memoria de la VM: lo que necesita el IDE para enseñar las variables de la placa, que sólo da direcciones y valores
crudos. La placa los atiende con el programa parado; la VM-Java, también en marcha. El `READ_STRING` de la VM-Java es
espejo del de la placa (V7 `#589`).

- `READ_INT`: el entero de 32 bits en `addr`, una dirección absoluta de la memoria de la VM. Fuera de ella, la placa
  contesta `BAD_ADDR` —una dirección mala no puede tumbarla: `#326`—, y la VM-Java, `value` 0.
- `READ_STRING`: el texto de la cadena de `ref`, que es una REFERENCIA —un handle, o la de un literal—, no una
  dirección; 0 es la cadena vacía. Una que no resuelve (el objeto ya no vive, o cae fuera de la memoria), `BAD_REF`.

Request: `{"type":"READ_INT","id":N,"addr":8236}` · Reply: `{"type":"READ_INT_REPLY","id":N,"value":5}`

Request: `{"type":"READ_STRING","id":N,"ref":1073741864}` · Reply: `{"type":"READ_STRING_REPLY","id":N,"value":"hola"}`

#### `MODULE_PROPERTIES` (request, la VM-Java)

Las variables de módulo de los módulos cargados que no son de la stdlib, con el programa parado: de cada una, `module`,
`name`, `type`, `rawValue` (la palabra baja) y `display`, leídas como lee el IDE las de la placa (V9 H2.4). La placa no
lo tiene: el IDE las lee de su memoria con el `.dbg` (`READ_INT` en el `cs` del módulo más su desplazamiento), y sólo
las del módulo que se depura.

Request: `{"type":"MODULE_PROPERTIES","id":N}`

Reply:
```json
{"type":"MODULE_PROPERTIES_REPLY","id":N,"props":[
  {"module":"Hello","name":"cuenta","type":"integer","rawValue":3,"display":"3"}]}
```

#### `INSPECT` (request, la VM-Java)

Mínimo: si `ref` es una cadena, su texto; si no, el entero que hay en esa dirección. No recorre los campos de un objeto
—un objeto por dentro, su clase y sus campos, para V10 (`#952`)—. El IDE no lo usa, y la placa no lo tiene.

Request: `{"type":"INSPECT","id":N,"ref":1073741864,"depth":2}`

Reply: `{"type":"INSPECT_REPLY","id":N,"class":"string","value":"hola"}`, o
`{"type":"INSPECT_REPLY","id":N,"class":"?","ref":R,"rawInt":V,"depth":2}`

#### `EVAL` (request)

No existe: decidido que no (Eduardo, 23-nov). La VM-Java contesta `UNSUPPORTED`, y la placa no lo conoce.

#### `BP_HIT` (event)

El programa se ha parado.

**VM-Java**, en un punto de parada, en la parada de entrada o por un `PAUSE`:
```json
{"type":"BP_HIT","session":3,"bpId":1,"frame":{"file":"Hello.bp","line":12,"function":"?"},
 "tid":1,"absPc":4252,"bp":8236,"sp":8244,"cs":4096,"stackBase":8192}
```

`bpId` 0 es una parada sin punto (la de entrada, o un `PAUSE`). `function` va siempre `"?"`: la VM no la sabe. Lo de
detrás de `frame` es lo crudo, como en la placa (el `pc`, aquí `absPc`).

**Placa**, en cualquier parada —un punto, la de entrada, o la instrucción siguiente tras un `STEP`—, sin `bpId` ni
`frame`:
```json
{"type":"BP_HIT","session":3,"tid":1,"pc":4252,"sp":8244,"bp":8236,"cs":4096}
```

La línea la pone el IDE: la del `.dbg` para `pc - cs`.

#### `STEP_DONE` (event, la VM-Java)

El paso pedido ha acabado. Como el `BP_HIT` de la VM-Java, sin `bpId`. En la placa, la parada tras un `STEP` es un
`BP_HIT`.

Event:
```json
{"type":"STEP_DONE","session":3,"frame":{"file":"Hello.bp","line":13,"function":"?"},
 "tid":1,"absPc":4260,"bp":8236,"sp":8244,"cs":4096,"stackBase":8192}
```

#### `RESUMED` (event, la VM-Java)

El programa sigue tras una parada: `{"type":"RESUMED","session":3,"tid":1}`. Al IDE le sirve para quitar la marca de
la parada.

---

### 6.5 Familia de gestión de la placa (`STATE`, `ENV_*`, `PART_*`)

El arranque por capas de la placa, su entorno (el ENV) y sus particiones (V4/H9). Los atiende un núcleo común,
`src/bpvm_bmgr_wire.c`, con las mismas respuestas en las tres familias y en el micro simulado; desde V7/H10 (3-oct),
también es común lo de alrededor (`bpvm_bmgr_handle`, en `src/bpvm_repl.c`), y de cada familia queda su cintura
(`bpvm_bmgr_familia_t`): dónde está su ENV y cómo es su flash.

- No pasan por la puerta del arranque (§6.2): son lo que arregla una placa que no arranca.
- Durante un `RUN`, `BUSY` (§6.3).
- La VM-Java no los tiene (`UNSUPPORTED`): el PC no tiene ENV ni particiones.
- Errores de todos: sin gestor registrado, `UNSUPPORTED`; una placa cuya flash no cuadra, `INTERNAL_ERROR` con el
  porqué; una respuesta que no cabe, o sin búfer para hacerla, `INTERNAL_ERROR`; un verbo de la familia que no existe,
  `UNSUPPORTED`.
- El ENV va en dos copias, A y B. Los que escriben (`ENV_SET`, `ENV_DEL`, `PART_APPLY`) contestan en `slot` cuál se
  escribió (0, A; 1, B). Si la flash no escribe, `FLASH_ERROR`, y sigue el valor de antes: la otra copia no se toca
  (`#636`).

Quién los usa: el IDE, al conectar con una placa (`STATE`), en «Gestión de placa» (`STATE` y los `PART_*`) y en
«Variables de entorno» y sus comandos `entorno_listar`, `entorno_poner` y `entorno_borrar` (V9 `#876`); y
`tools/wire_serie.py`, con `env` y `part`.

#### `STATE` (request)

Hasta dónde llegó el arranque. Las capas: 0 `kernel` (sólo el cable), 1 `particiones`, 2 `fs` (el FS montado) y 3
`app` (la VM, lista para un `RUN`).

Request: `{"type":"STATE","id":N}`

Reply:
```json
{"type":"STATE_REPLY","id":N,"state":3,"name":"app","degraded":false,"reason":"","casi":false}
```

- `degraded`: un fallo cortó el arranque o, después, bajó la placa de capa; `reason` dice cuál. Quedarse por debajo a
  propósito no es degradarse.
- `casi` (V7/H7): la placa llega a la app, pero la zona de packs no deja grabar (sin formatear, o la cadena rota), o
  un motor de un pack no cargó; entonces, `"casi":true` y `aviso` con el porqué.
- El micro simulado no tiene arranque por capas: su `state` sale del ENV (sin ENV, 0; sin particiones, 1; con ellas,
  3), nunca `degraded`.

El IDE lo pregunta al conectar: si la placa no llegó a la app, va degradada o «casi», ofrece abrir «Gestión de
placa». Si contesta con un `ERROR` (la VM-Java), no dice nada.

#### `ENV_LS` (request)

Todas las variables del ENV.

Request: `{"type":"ENV_LS","id":N}`

Reply: `{"type":"ENV_LS_REPLY","id":N,"entries":[{"key":"log","value":"1"},{"key":"language","value":"es"}]}`

#### `ENV_GET` (request)

Una. Sin `key`, `INVALID_PARAM`; si no está, `NOT_FOUND`. El IDE no lo usa (`tools/tanda.py`, sí: el idioma de la
placa).

Request: `{"type":"ENV_GET","id":N,"key":"language"}`

Reply: `{"type":"ENV_GET_REPLY","id":N,"value":"es"}`

#### `ENV_SET` / `ENV_DEL` (request)

Pone una variable, o la quita. Sin `key` (o un `ENV_SET` sin `value`), `INVALID_PARAM`; si no cabe en el ENV,
`NO_SPACE`.

Request: `{"type":"ENV_SET","id":N,"key":"log","value":"1"}` · `{"type":"ENV_DEL","id":N,"key":"log"}`

Reply: `{"type":"ENV_SET_REPLY","id":N,"slot":1}` · `{"type":"ENV_DEL_REPLY","id":N,"slot":0}`

#### `PART_LS` (request)

Las particiones: el FS (`fs`) y la zona de packs (`packs`), en bytes, con su `offset` en la flash.

Request: `{"type":"PART_LS","id":N}`

Reply:
```json
{"type":"PART_LS_REPLY","id":N,"base":1589248,"usableFlash":5242880,"missing":false,"parts":[
  {"name":"fs","offset":1589248,"size":1032192},{"name":"packs","offset":2621440,"size":2621440}]}
```

`base`, dónde empiezan; `usableFlash`, la flash que se puede usar: hasta ahí llegan. Sin reparto en el ENV,
`"missing":true` y `parts` vacío. Con el FS arriba (V7/H7, 30-sep: los 32 MB de la P4 y la C5), `fsArriba`, sus bytes:
el FS es la flash que el chip tiene por encima, la zona entera es de los packs, y no hay reparto que pedir.

#### `PART_DEFAULTS` (request)

El reparto que propone la placa, de tamaños sólo.

Request: `{"type":"PART_DEFAULTS","id":N}`

Reply: `{"type":"PART_DEFAULTS_REPLY","id":N,"parts":[{"name":"fs","size":1032192},{"name":"packs","size":2621440}]}`

Con el FS arriba, `UNSUPPORTED`, con el porqué.

#### `PART_APPLY` (request)

Pone el reparto en el ENV: un campo por partición, con su tamaño en bytes. El de `fs` es obligatorio; `packs` es lo que
queda, y si llega, no se mira. Vale desde el próximo arranque: el IDE reinicia la placa y vuelve a conectar.

Request: `{"type":"PART_APPLY","id":N,"fs":1032192}`

Reply: `{"type":"PART_APPLY_REPLY","id":N,"slot":0}`

Sin `fs`, o un reparto que no vale, `INVALID_PARAM` con el porqué; un tamaño que no es múltiplo del sector de borrado
de la placa lo dice, con los dos múltiplos más cercanos (de una familia a otra cambia: 4 KB en la RP2350 y las ESP32,
8 KB en las STM32U5). No toca el ENV si no vale. Con el FS arriba, `UNSUPPORTED`.

---

### 6.6 Familia PACKS

La zona de packs (V4/H3): una partición de la flash con los packs grabados —la stdlib, las librerías, los motores
nativos— en una cadena que sólo crece. Un pack nuevo va al final; uno borrado se queda en ella, marcado. Los atiende el
mismo núcleo que la gestión de la placa (§6.5), en las tres familias (desde `#327`) y en el micro simulado.

- No pasan por la puerta del arranque. Sin zona, `UNSUPPORTED`, con el porqué: sin el FS no se monta, y eso no es lo
  mismo que una placa sin partición de packs.
- Durante un `RUN`, `BUSY`. La VM-Java, `UNSUPPORTED`.
- `offset` es el de un pack dentro de la zona: lo da `PACK_LS`, y lo piden `PACK_ENTRIES` y `PACK_DEL`.

Quién los usa: el IDE, en «Gestión de placa»; desde V9 (`#875`), también sus comandos (`packs_listar`,
`pack_ficheros`, `pack_grabar`, `pack_borrar` y `packs_formatear`) y `bp placa … packs` y `bp placa … pack <X>`; y
`tools/wire_serie.py`, con `packs`, `pack`, `packdel` y `packfmt`.

#### `PACK_LS` (request)

Los packs de la zona.

Request: `{"type":"PACK_LS","id":N}`

Reply:
```json
{"type":"PACK_LS_REPLY","id":N,"regionSize":2621440,"free":2498560,"chainOk":true,"count":1,"omitted":0,
 "activeOmitted":0,"packs":[{"name":"Stdlib","version":"9.0","date":1797379200,"size":122880,"files":41,
 "offset":0,"active":true,"crcOk":true}]}
```

- La zona: `regionSize`, sus bytes; `free`, lo que queda al final de la cadena; `chainOk`, si la cadena se recorre
  entera. Con la cadena rota, `free` 0: no se puede grabar hasta formatearla.
- Cada pack: `name`, `version`, `date` (segundos de Unix, sólo informativo), `size` (lo que ocupa en la zona, un
  múltiplo del bloque de borrado), `files`, `offset`, `active` (`false`, borrado) y `crcOk` (su cabecera y su contenido,
  comprobados).
- Caben 16: los vivos primero y, en el hueco, los borrados más recientes (`#539`). `count` es el total de la cadena;
  `omitted`, cuántos no van en `packs`, y `activeOmitted`, cuántos de ésos están vivos.

#### `PACK_ENTRIES` (request)

Los ficheros de dentro de un pack. Sin `offset`, `INVALID_PARAM`; si ahí no hay un pack, `NOT_FOUND`.

Request: `{"type":"PACK_ENTRIES","id":N,"offset":0}`

Reply:
```json
{"type":"PACK_ENTRIES_REPLY","id":N,"offset":0,"count":41,"entries":[
  {"tipo":"mft","nombre":"manifest","size":212},{"tipo":"mod","nombre":"Collections","size":20480}]}
```

`tipo`, la extensión, en minúsculas; `nombre`, sin ella. Van 32 como mucho; `count` es el total.

#### `PACK_BURN_BEGIN` / `PACK_BURN_DATA` / `PACK_BURN_END` (request)

Graba un pack, a trozos: la RAM que gasta la placa no depende del tamaño del pack.

```
C → S: PACK_BURN_BEGIN id=1 size=40960
S → C: PACK_BURN_BEGIN_REPLY id=1 offset=122880 chunkMax=4096 flashAddr=… ramBase=… ramSize=…
C → S: PACK_BURN_DATA id=2 bulk=4096
       <4096 bytes>
S → C: PACK_BURN_DATA_REPLY id=2 received=4096
       … hasta mandar los 40960 …
C → S: PACK_BURN_END id=12
S → C: PACK_BURN_END_REPLY id=12 offset=122880
```

- `PACK_BURN_BEGIN`: `size`, el del pack entero, de 128 bytes como poco y múltiplo del bloque de borrado (4 KB en la
  RP2350 y las ESP32, 8 KB en las STM32U5). La placa busca el final de la cadena, mira que quepa, lo borra y abre la
  grabación. Contesta dónde irá (`offset`), el trozo mayor (`chunkMax`), y las dos direcciones con las que se sella un
  pack nativo antes de grabarlo (V5/H8): `flashAddr`, la que verá la CPU, y `ramBase`, dónde irán los estáticos del
  motor —lo primero libre por encima de los motores vivos (V7/H6)—, con `ramSize`, lo que queda desde ahí. `ramBase`
  0: la placa no da RAM a los motores. Un `BEGIN` nuevo deja la grabación anterior sin daño: no llegó a verse.
- `PACK_BURN_DATA`: el pack, en orden, en trozos de hasta `chunkMax` bytes, múltiplos de 16. Contesta lo recibido
  hasta ahora.
- `PACK_BURN_END`: comprueba el pack releyéndolo de la flash y, si cuadra, escribe su cabecera: sólo entonces existe.
  Contesta su `offset`.

Errores: `PACK_BURN_BEGIN` sin `size` y un `PACK_BURN_DATA` sin trozo (o mayor que `chunkMax`), `INVALID_PARAM`; un
`size` menor de 128, o una cabecera que no es la de un pack, `BAD_PACK`; un `size` que no es múltiplo del bloque,
`BAD_ALIGN`; si no cabe, o la cadena está rota, `NO_SPACE`; sin grabación abierta, un trozo que no es múltiplo de 16 o
que se pasa del `size`, o un `PACK_BURN_END` antes de mandarlo todo, `INVALID_STATE`; lo releído que no es lo mandado,
`VERIFY_FAIL`, con el paso en que falló; la flash que no borra o no escribe, `FLASH_ERROR`. Tras un error, el pack no
aparece.

#### `PACK_DEL` (request)

Borra un pack: lo marca como borrado, y su sitio en la zona sigue ocupado (`PACK_FORMAT` la vacía entera). Sin
`offset`, `INVALID_PARAM`; si ahí no hay un pack, `NOT_FOUND`; si ya estaba borrado, `INVALID_STATE`; la flash que no
escribe, `FLASH_ERROR` o `VERIFY_FAIL`.

Request: `{"type":"PACK_DEL","id":N,"offset":122880}`

Reply: `{"type":"PACK_DEL_REPLY","id":N,"offset":122880}`

#### `PACK_FORMAT` (request)

Borra la zona entera, con todos sus packs: para estrenarla, o para arreglar una cadena rota. Pide `"confirm":"YES"`,
escrito (sin él, `INVALID_PARAM`). Si había una grabación a medias, se pierde.

Request: `{"type":"PACK_FORMAT","id":N,"confirm":"YES"}`

Reply: `{"type":"PACK_FORMAT_REPLY","id":N,"regionSize":2621440}`

#### El reinicio (V7 `#671`, 8-oct)

Los motores de los packs se cargan una vez por arranque. Si un `PACK_BURN_END`, un `PACK_DEL` o un `PACK_FORMAT` cambia
la zona con motores ya cargados, su respuesta lleva `"reinicia":true`, y la placa se reinicia: detrás manda un
`RESET_REPLY` con el mismo `id` (§6.1) y arranca de nuevo, con los motores de ahora. Sin motores cargados, no hace
falta: los de la zona nueva se cargan en el siguiente `INFO` o `RUN`.

---

## 7. Flujos típicos

### 7.1 Conexión inicial

```
C → S: HELLO id=1 protoVersion=1
S → C: HELLO_REPLY id=1 protoVersion=1 serverName="bpvm-pico"
        capabilities=["META","FILES","TERMINAL","DEBUG","PACKS","BOOTSEL"]
C → S: TIME id=2 epochSec=1779617006
S → C: TIME_REPLY id=2
C → S: INFO id=3
S → C: INFO_REPLY id=3 boardName="pico2" cpuFreqHz=150000000 ...
```

### 7.2 Upload + Run

```
C → S: LIST id=10 path=""
S → C: LIST_REPLY id=10 entries=[{"name":"/app/Hello.mod","size":3519,...}] omitted=0
       ← detecta que size coincide; salta el PUT
C → S: RUN id=11 path="/app/Hello.mod" arg="opcional"
S → C: RUN_REPLY id=11 session=3
S → C: OUTPUT session=3 data="hola\n"
S → C: OUTPUT session=3 data="mundo\n"
S → C: EXITED session=3 status=OK exitCode=0 elapsedMs=42
```

### 7.3 Upload con bulk

```
C → S: PUT id=20 path="/app/New.mod" bulk=2048
       <2048 bytes raw>
S → C: PUT_REPLY id=20 size=2048
```

### 7.4 Debug session

Con la VM-Java (y, al reanudarse tras cada parada, un `RESUMED`):

```
C → S: SET_BP id=30 file="Hello.bp" line=12
S → C: SET_BP_REPLY id=30 bpId=1
C → S: RUN id=31 path="/app/Hello.mod"
S → C: RUN_REPLY id=31 session=3
S → C: BP_HIT session=3 bpId=0 frame={file="Hello.bp" line=3 function="?"} ...   ← la parada de entrada
C → S: CONTINUE id=32
S → C: CONTINUE_REPLY id=32
S → C: OUTPUT session=3 data="starting...\n"
S → C: BP_HIT session=3 bpId=1 frame={file="Hello.bp" line=12 function="?"} tid=1 absPc=4252 ...
C → S: LOCALS id=33
S → C: LOCALS_REPLY id=33 tid=1 locals=[5,0] named=[{name="n" ... display="5"}]
C → S: STEP id=34 mode="over"
S → C: STEP_REPLY id=34
S → C: STEP_DONE session=3 frame={file="Hello.bp" line=13 function="?"} ...
C → S: CONTINUE id=35
S → C: CONTINUE_REPLY id=35
S → C: OUTPUT session=3 data="done\n"
S → C: EXITED session=3 status=OK exitCode=0
```

Con la placa, como lo hace el IDE:

```
C → S: PAUSE id=30
S → C: PAUSE_REPLY id=30
C → S: RUN id=31 path="/app/Hello.mod"
S → C: RUN_REPLY id=31 session=3
S → C: BP_HIT session=3 tid=1 pc=4104 sp=8204 bp=8204 cs=4096   ← la parada de entrada: el cs
C → S: SET_BP id=32 pc=4252                                       ← la línea 12: relPc 156 + cs
S → C: SET_BP_REPLY id=32 bpId=1
C → S: CONTINUE id=33                                             (sin respuesta)
S → C: OUTPUT session=3 data="starting...\n"
S → C: BP_HIT session=3 tid=1 pc=4252 sp=8244 bp=8236 cs=4096
C → S: LOCALS id=34
S → C: LOCALS_REPLY id=34 locals=[5,0]                            ← los nombres, del .dbg
C → S: STEP id=35 mode="into"                                     (una instrucción; sin respuesta)
S → C: BP_HIT session=3 tid=1 pc=4256 sp=8244 bp=8236 cs=4096
C → S: KILL id=36                                                 ← el Stop del IDE
S → C: KILL_REPLY id=36
S → C: EXITED session=3 status=KILLED exitCode=130
```

### 7.5 Prompt durante ejecución

```
C → S: RUN id=40 path="/app/AskName.mod"
S → C: RUN_REPLY id=40 session=4
S → C: OUTPUT session=4 data="¿Cómo te llamas?\n"
S → C: PROMPT_REQUEST session=4 promptId=1 spec="..."
       ← el cliente muestra el dialog
C → S: PROMPT_RESPONSE id=41 session=4 promptId=1 values="{x:'Eduardo'}"
S → C: PROMPT_RESPONSE_REPLY id=41
S → C: OUTPUT session=4 data="Hola Eduardo\n"
S → C: EXITED session=4 status=OK
```

---

## 8. Reglas de error

### 8.1 Códigos de error estándar

Los `code` de `ERROR` replies son strings estables:

| Código | Significado |
|---|---|
| `NOT_FOUND` | Path no existe. |
| `EXISTS` | Recurso ya existe (cuando PUT debe ser exclusivo). |
| `INVALID_PATH` | Path mal formado. |
| `INVALID_PARAM` | Param fuera de rango o de tipo incorrecto. |
| `NOT_EMPTY` | `RMDIR` de una carpeta que tiene algo. |
| `NO_SPACE` | No cabe: el FS lleno, el ENV (§6.5) o la zona de packs (§6.6); en la Pico y la STM32, también un bulk mayor que su búfer. |
| `BULK_TOO_BIG` | Las ESP32: un bulk mayor que su búfer de recepción. |
| `SIZE_MISMATCH` | Un `PUT_END` cuyo `size` no es lo recibido (§6.2). |
| `BUSY` | Recurso ocupado (RUN sobre sesión activa, multi-cliente; lo que una placa no atiende durante un RUN, §6.3). |
| `MISSING_CONFIRM` | Operación destructiva sin `confirm:"YES"`. |
| `EVAL_ERROR` | No lo da nadie: `EVAL` no existe (§6.4). |
| `NO_SESSION` | sessionId no existe o ya terminó. |
| `NOT_READY` | La placa no ha llegado al estado que hace falta: un verbo de fichero sin el FS, un `RUN` sin la VM (§6.2). |
| `FLASH_ERROR` | La flash no borra o no escribe: el ENV (sigue el valor de antes; §6.5) o la zona de packs (§6.6). |
| `BAD_PACK` | La imagen no es un pack que valga (§6.6). |
| `BAD_ALIGN` | `PACK_BURN_BEGIN` con un `size` que no es múltiplo del bloque de borrado (§6.6). |
| `INVALID_STATE` | Una grabación de pack sin su `PACK_BURN_BEGIN`, o que no cuadra con él; un `PACK_DEL` de uno ya borrado. |
| `VERIFY_FAIL` | Lo grabado, releído de la flash, no es lo mandado; el mensaje dice en qué paso (§6.6). |
| `BAD_ADDR` | `READ_INT` fuera de la memoria de la VM (la placa; §6.4). |
| `BAD_REF` | `READ_STRING` con una referencia que no resuelve (§6.4). |
| `UNSUPPORTED` | Operación no soportada por este servidor (ver capabilities). |
| `PROTOCOL_ERROR` | Mensaje mal formado o secuencia inválida. |
| `INTERNAL_ERROR` | Bug del servidor. Incluye `message` para diagnóstico. |
| `ABORTED` | Una transferencia troceada (`GET`, `LIST`) cortada a medias: llegó un verbo que no convive con ella (§6.2). |
| `LINE_TIMEOUT` | Una línea llegó a medias y se estancó 3 s: el servidor la tira y lo dice con este `ERROR`, **sin `id`** (§8.7). |

### 8.2 Mensajes desconocidos

Si el servidor recibe un `type` que no reconoce:

```json
{"type":"ERROR","id":<id del request>,"code":"UNSUPPORTED",
 "message":"unknown type: FROBNICATE"}
```

Si el mensaje no llevaba `id`, se ignora silenciosamente (era un
"event" no entendido, no hay a quién responder).

### 8.3 Mensajes mal formados

JSON inválido o estructura imposible → el servidor envía:

```json
{"type":"FATAL","code":"PROTOCOL_ERROR","message":"invalid JSON at byte 42"}
```

Y **cierra la conexión**. El cliente puede reconectar.

### 8.4 ID duplicado

Si el cliente envía dos requests con el mismo `id` antes de recibir
la primera reply: el servidor procesa el primero, ignora el segundo
silenciosamente y loguea. (No vale la pena romper la conexión por
esto.)

### 8.5 Bulk size mismatch

Si el bulk declarado son N bytes y al leer solo llegan M < N antes
de timeout: `FATAL` + cierre de conexión.

### 8.6 Conexión muerta

Por la red, si la otra punta desaparece sin despedirse, TCP no avisa. Si el cliente no oye nada en 10 s y no hay nada
en vuelo, envía `PING`; vale cualquier respuesta. Si en 5 s más no llega ni un byte, la conexión está muerta: la cierra y
lo dice. El programa no se toca: puede seguir en marcha, y al volver a conectar se puede parar. Por el cable no hace
falta: quitar el USB da un error en el acto. (`#803`.)

### 8.7 Línea a medias (V8, `#693`)

Si una línea empieza a llegar y se estanca `WIRE_V1_ESTANCADA_MS` (3 s) sin
un byte más ni su `\n`, el servidor la tira —sin plazo, el mensaje siguiente
se le pegaría detrás y se perdería con ella— y lo dice:

```json
{"type":"ERROR","code":"LINE_TIMEOUT","message":"una línea llegó a medias y se tira: repítela"}
```

**Sin `id`**: lo que llegó no dice de qué orden era. Es la última que mandó
el cliente (con otra detrás, la línea no se habría estancado), así que el
cliente la repite una vez sin decir nada y, si tampoco, avisa. La placa lo
apunta además en su log. Hasta V8 se tiraba en silencio, a los 300 ms.

El IDE repite también, una vez, un `RUN` o un `KILL` que no contesta en
5 s. En esa segunda vez, `BUSY` (al `RUN`) o `NO_SESSION` (al `KILL`) es que
la primera llegó y sólo se perdió su respuesta. Un `RUN` sin respuesta cuyo
programa ya manda su salida o su `EXITED` no se repite: llegó, y repetirlo
lo ejecutaría dos veces.

---

## 9. Restricciones de v1

Cosas que la v1 del protocolo NO soporta. Aceptables; cabe en v2.

- **Múltiples sesiones activas a la vez**. v1: una sesión RUN
  simultánea por servidor. Lanzar RUN cuando ya hay sesión activa →
  `ERROR code=BUSY`.
- **Múltiples clientes conectados**. v1: un cliente a la vez. Si llega
  un segundo, el servidor lo rechaza con error (o cierra la primera
  según política).
- **Streaming bidireccional** (`STDIN` interactivo durante RUN). El
  modelo actual es: el programa imprime, espera prompts, no lee
  stdin libre.
- **Compresión del wire**. Bulk va raw; mensajes JSON van uncompressed.
  Suficiente a las velocidades actuales (USB CDC 115200 ≈ 11 KB/s,
  TCP/WiFi ≈ MB/s).
- **TLS/autenticación**. v1 asume LAN doméstica o USB. Sin auth.

---

## 10. Decisiones para v2

Anotadas aquí para no perderlas:

- **Multi-sesión**: cada `RUN` lanza una sesión independiente. Output
  se distingue por `session`. Ya está parcialmente hecho — solo
  hay que quitar la restricción de "una a la vez".
- **Multi-cliente**: varios IDEs hablando al mismo servidor. Require
  mutex de FS y de sesiones.
- **STDIN streaming**: para REPLs interactivos tipo
  `>>> 2 + 2 → 4`.
- **Eventos de telemetría**: stream periódico de métricas del
  dispositivo (mem libre, temp, GC stats).
- **Compresión opcional**: capability `COMPRESS` con LZ4 para bulks
  grandes en conexiones lentas (USB CDC).
- **Subscription/unsubscription**: el cliente declara qué eventos
  quiere recibir (e.g. solo OUTPUT, no telemetría).
- **Versionado richer**: capabilities con versión (`DEBUG:2` para
  debug v2 con time-travel, etc.).

---

## 11. Apéndice: tabla resumen de mensajes

| Type | Dir | Reply | Familia | Bulk |
|---|---|---|---|---|
| `HELLO` | C→S | `HELLO_REPLY` | META | – |
| `INFO` | C→S | `INFO_REPLY` | META | – |
| `TIME` | C→S | `TIME_REPLY` | META | – |
| `PING` | C→S | `PONG` | META | – |
| `RESET` | C→S | `RESET_REPLY` | META | – |
| `BOOTSEL` | C→S | `BOOTSEL_REPLY` | META (la Pico) | – |
| `FIND` | C→S, por UDP (§2.3) | `FIND_REPLY` | – | – |
| `LIST` | C→S | `LIST_REPLY` | FILES | – |
| `LIST_DIR` | C→S | `LIST_DIR_REPLY` | FILES (placa) | – |
| `STAT` | C→S | `STAT_REPLY` | FILES | – |
| `GET` | C→S | `GET_REPLY` | FILES | reply lleva bulk |
| `GET_PART` / `GET_END` | S→C | trozos de un `GET` troceado | FILES | `GET_PART` lleva bulk (`#495`) |
| `LIST_PART` / `LIST_END` | S→C | trozos de un `LIST` troceado | FILES | `#495` |
| `PUT` | C→S | `PUT_REPLY` | FILES | request lleva bulk |
| `PUT_BEGIN` / `PUT_DATA` / `PUT_END` | C→S | `PUT_BEGIN_REPLY` / `PUT_DATA_REPLY` / `PUT_END_REPLY` | FILES | `PUT_DATA` lleva bulk |
| `DEL` | C→S | `DEL_REPLY` | FILES | – |
| `MKDIR` | C→S | `MKDIR_REPLY` | FILES | – |
| `RMDIR` | C→S | `RMDIR_REPLY` | FILES | – |
| `RENAME` | C→S | `RENAME_REPLY` | FILES | – |
| `FORMAT` | C→S | `FORMAT_REPLY` | FILES | – |
| `SAVE` | C→S | `SAVE_REPLY` | FILES (placa) | – |
| `DF` | C→S | `DF_REPLY` | FILES | – |
| `SD_INFO` | C→S | `SD_INFO_REPLY` | FILES (placa) | – |
| `SD_MOUNT` | C→S | `SD_MOUNT_REPLY` | FILES (placa) | – |
| `LOG_DUMP` | C→S | `LOG_DUMP_REPLY` | FILES (placa) | – |
| `LOG_CLEAR` | C→S | `LOG_CLEAR_REPLY` | FILES (placa) | – |
| `RUN` | C→S | `RUN_REPLY` | TERMINAL | – |
| `KILL` | C→S | `KILL_REPLY` | TERMINAL | – |
| `OUTPUT` | S→C | – (event) | TERMINAL | – |
| `PROMPT_REQUEST` | S→C | – (event) | TERMINAL (VM-Java) | – |
| `PROMPT_RESPONSE` | C→S | `PROMPT_RESPONSE_REPLY` | TERMINAL | – |
| `EXITED` | S→C | – (event) | TERMINAL | – |
| `SET_BP` | C→S | `SET_BP_REPLY` | DEBUG | – |
| `CLR_BP` | C→S | `CLR_BP_REPLY` | DEBUG | – |
| `LIST_BP` | C→S | `LIST_BP_REPLY` | DEBUG (VM-Java) | – |
| `PAUSE` | C→S | `PAUSE_REPLY` | DEBUG | – |
| `CONTINUE` | C→S | `CONTINUE_REPLY` (la placa no contesta) | DEBUG | – |
| `STEP` | C→S | `STEP_REPLY` (la placa no contesta) | DEBUG | – |
| `STOP` | C→S | – (el `EXITED`) | DEBUG (placa) | – |
| `EVAL` | C→S | no existe: `UNSUPPORTED` | DEBUG | – |
| `STACK` | C→S | `STACK_REPLY` | DEBUG | – |
| `LOCALS` | C→S | `LOCALS_REPLY` | DEBUG | – |
| `READ_INT` | C→S | `READ_INT_REPLY` | DEBUG | – |
| `READ_STRING` | C→S | `READ_STRING_REPLY` | DEBUG | – |
| `MODULE_PROPERTIES` | C→S | `MODULE_PROPERTIES_REPLY` | DEBUG (VM-Java) | – |
| `INSPECT` | C→S | `INSPECT_REPLY` | DEBUG (VM-Java) | – |
| `BP_HIT` | S→C | – (event) | DEBUG | – |
| `STEP_DONE` | S→C | – (event) | DEBUG (VM-Java) | – |
| `RESUMED` | S→C | – (event) | DEBUG (VM-Java) | – |
| `STATE` | C→S | `STATE_REPLY` | BOARDMGR | – |
| `ENV_LS` | C→S | `ENV_LS_REPLY` | BOARDMGR | – |
| `ENV_GET` | C→S | `ENV_GET_REPLY` | BOARDMGR | – |
| `ENV_SET` | C→S | `ENV_SET_REPLY` | BOARDMGR | – |
| `ENV_DEL` | C→S | `ENV_DEL_REPLY` | BOARDMGR | – |
| `PART_LS` | C→S | `PART_LS_REPLY` | BOARDMGR | – |
| `PART_DEFAULTS` | C→S | `PART_DEFAULTS_REPLY` | BOARDMGR | – |
| `PART_APPLY` | C→S | `PART_APPLY_REPLY` | BOARDMGR | – |
| `PACK_LS` | C→S | `PACK_LS_REPLY` | PACKS | – |
| `PACK_ENTRIES` | C→S | `PACK_ENTRIES_REPLY` | PACKS | – |
| `PACK_BURN_BEGIN` | C→S | `PACK_BURN_BEGIN_REPLY` | PACKS | – |
| `PACK_BURN_DATA` | C→S | `PACK_BURN_DATA_REPLY` | PACKS | request lleva bulk |
| `PACK_BURN_END` | C→S | `PACK_BURN_END_REPLY` | PACKS | – |
| `PACK_DEL` | C→S | `PACK_DEL_REPLY` | PACKS | – |
| `PACK_FORMAT` | C→S | `PACK_FORMAT_REPLY` | PACKS | – |
| `ERROR` | S→C | reply a request | – | – |
| `FATAL` | S→C | – (event, cierra conn) | – | – |

**Total: 58 peticiones** (una, `EVAL`, que no existe) **y 12 mensajes del servidor que no son el `_REPLY` de una**:
los eventos, los trozos de un `GET` o un `LIST` troceado, `ERROR` y `FATAL`.

---

*Versión 1.0. Conversación entre Eduardo y Claude Opus 4.7,
24-mayo-2026. Documento vivo: actualizar cuando se modifique un
mensaje o se añada uno nuevo. Cambios incompatibles → bump de
`protoVersion` a 2.*
