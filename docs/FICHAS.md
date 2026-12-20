# BasicPlus — Registro de FICHAS

> **Por qué existe este fichero.** Las fichas se numeran (`#384`, `#417`…) y vamos
> por el 400 y pico, pero hasta el 14-ago-2026 **no estaban en ningún fichero**:
> vivían en la lista de tareas de una sesión y en su transcript. Consecuencia
> medida ese mismo día: se dio una lista de 11 pendientes cuando había **36**, se
> dio por pendiente lo que estaba hecho (H7) y lo que se había decidido no hacer
> (la release 4.0.1). Un número de ficha que no se puede buscar no sirve de nada.
>
> **Cómo se mantiene.** Al abrir una ficha, una línea aquí. Al cerrarla, se marca
> con su commit y se queda — el registro de lo cerrado es lo que evita volver a
> darlo por pendiente. Una línea por ficha, empezando por `#NNN`, para que un
> `grep` conteste.
>
> ## 🔒 ESTE FICHERO ES LA FUENTE ÚNICA DE VERDAD
>
> **Decisión de Eduardo (17-ago):** *«Estado y pendientes son ficheros de trabajo
> tuyos. Pero el que dice realmente cuál es la situación es Fichas.»* Si
> `docs/ESTADO.md` o `docs/PENDIENTES.md` dicen otra cosa que este fichero, **manda
> éste** y lo otro se corrige, no al revés.
>
> El motivo no es de orden, es que ya costaba tiempo: el mismo 17-ago, `PENDIENTES`
> daba por abiertos dos bugs cerrados ese día, `ESTADO` daba por pendiente un censo
> hecho, y por la mañana `ESTADO` contradecía a la ficha #417. Medido: de las 51
> fichas que citaba `ESTADO`, **49 eran una segunda copia de las de aquí**. Eduardo:
> *«me estoy volviendo loco con cosas que aparecen y desaparecen»*.
>
> **Lo que no está aquí no es oficial** (Eduardo, 13-dic, al aparecer pendientes que no estaban aquí: en el archivo de
> V8, en otros documentos y en la conversación): *«Nuestra fuente de verdad para las pendientes es fichas, punto. Me
> parece bien que se revisen otros documentos y se rescaten cosas pero hasta que no estén en fichas no es oficial.»* Lo
> que se rescata de otro sitio se trae aquí, con su número; hasta entonces, no cuenta.
>
> **Dónde vive.** `docs/FICHAS.md`, **versionado en git desde el 17-ago**. Estuvo en
> `notas/` (ignorado por git) mientras era material de la versión en curso, pero una
> fuente de verdad sin historial no tiene red: los commits de esa sesión no pudieron
> incluirla. Sigue sin publicarse hasta que V5 cierre — versionar y publicar son
> cosas distintas.
>
> Reconstruido el 14-ago del último `task_reminder` del transcript de la sesión
> `25fabe6b`, más el `git log`.
>
> **El archivo (6-dic-2026).** Lo de V8 hacia atrás está en `docs/HECHO_V8_FICHAS.md`, tal cual estaba aquí: las
> versiones publicadas de la 8.1 a la 6, §ABIERTAS hasta V8 (los bloques de V7 y de V8, con sus hitos) y las cerradas
> de V6 y de V5. Eduardo: *«De fichas, todo lo que sea de la V8 hacia atrás se puede archivar»*. Aquí queda V9, con
> la 8.5. Una ficha de antes se busca allí por su número. Las que seguían abiertas se archivaron sin cerrar, con sus
> números al principio de §ABIERTAS «por si vuelven», y así salieron del recuento: fue un error. **Lo abierto no se
> archiva**: el 13-dic volvieron aquí, a V10 (al principio de §ABIERTAS). Al archivar una versión, sólo lo cerrado.

---

## 🚀 V9.0 PUBLICADA — 20-dic-2026 · los dispositivos

V9 empezó el 21-nov (Eduardo: *«Lo de la versión 8 ya es historia»*), con la 8.5 publicada por el camino (27-nov); sus
diez hitos, cerrados, y las fichas sueltas, cerradas o 🧊 a V10. La recta final —la documentación, las pruebas finales
en las doce placas (19-dic) y las pruebas manuales del IDE de Eduardo (20-dic)—, hecha. **Lo siguiente, V10** (Eduardo,
11-dic: la última con novedades; la abre él): lo que va a ella, las fichas 🧊 de §ABIERTAS y su cuaderno,
`docs/V10_IDEAS.md`.

| qué | dónde |
|---|---|
| commits publicados | BasicPlus `6f3a27ee`, `toolchain` `33f3649`, `runtime` `77292d9` · el del traspaso, después |
| etiquetas | `v9.0` (anotada, «Micro32 Suite v9.0») en los tres |
| release | https://github.com/micro32-suite/BasicPlus/releases/tag/v9.0 («Micro32 Suite v9.0», Latest) |
| artefacto **único** | `Micro32-Suite-9.0.zip`, para Windows y Linux — 45.854.749 B, `sha256 3b52c98f…beff` |
| web | https://micro32-suite.github.io/BasicPlus/ y `/en/`, build `built` sobre `6f3a27ee` |

**Verificado, no supuesto:** el ZIP **bajado de la release** es, byte a byte, el de `dist`; y frente al de prueba, con
el que se grabaron las doce placas y Eduardo hizo sus pruebas del IDE, 931 de sus 944 ficheros son iguales —el IDE, el
compilador, las VMs, los packs y el firmware—: cambian los documentos de ese día, `PLACAS.md` y la hora de compilación
de los dos micros simulados. La web sirve lo de la 9.0 (las portadas, `pruebas.html`, las notas y `PENDIENTES`), con
los volúmenes en ES y EN y la captura, todos con 200. Lo que salió de las pruebas manuales del IDE, `#1030`, a V10 y
documentado (*«Ok, podemos publicar como está»*); la prueba de una IA sin contexto (`PUBLICAR` §1), sin hacer, por lo
mismo. Eduardo, las notas: *«OK, vale perfectamente»*; y para publicar: *«si»*.

---

## ✅ V9 — del 21-nov al 20-dic-2026 (publicada: la 9.0)

Eduardo: *«Lo de la versión 8 ya es historia. A partir de ahora trabajaremos sobre la versión 9.»* Sus hitos los nombra
él (los dos primeros, el 22-nov: abajo). Lo que V8 le pasó, en `PENDIENTES` («Para V9»); sus fichas, archivadas el
6-dic (arriba, «El archivo»). Con la versión abierta, sus normas: nada sube a GitHub hasta cerrarla, salvo el parche
de un fallo de lo publicado; y sus charlas de diseño, a `notas/`, no a `docs/`.

**El alcance de V9** (Eduardo, 21-nov): *«Tenemos bastantes pendientes heredados de V8. También tenemos la 2ª parte de
las pruebas de Mono. En el IDE me gustaría poner todos los textos como resources y poder cambiar fácilmente entre
inglés y español. En un futuro podemos añadir algún idioma adicional pero no en V9. Además tenemos que hacer que la IA
pueda manejar el IDE, para empezar lo que hablamos en su día. Lo principal de la V9 será actualizar y ampliar las
librerías de dispositivos (I2C, SPI, UART, etc.). De las que podamos hacemos una versión software para los micros con
pocos puertos. Y poco más, con eso será suficiente.»* Cinco temas; los hitos, con su número, cuando él los nombre:

- **Lo principal: las librerías de dispositivos** —I2C, SPI, UART…, al día y ampliadas; y, donde se pueda, su versión
  por software para los micros con pocos puertos—. Lo ya decidido: el plan del 14-nov (📋 bajo la tabla de hitos de
  V8): primero los streams y las interfaces (`#723`, el modelo de `V8_IDEAS` §E8) y los dispositivos encima, porque
  los streams cambian sus clases; la UART, una interfaz y sus clases (el número de UART en el micro; un nombre en el
  PC); en la Pico 2, el driver de la PIO y la UART y el SPI por PIO; lo de software, en C y mejor en natives o en un
  motor de un pack, para no engordar el firmware (la SRAM y la flash de los micros pequeños).
- **Los pendientes heredados de V8:** las fichas pasadas a V9 (una veintena: `#845`, la (b) de `#847`, `#848`…) y
  `PENDIENTES` «Para V9».
- **Mono, la 2ª parte:** los temas que quedaron de la tabla de 22 (🧩 H6, H7 y H8). Con lo dicho el 7-nov: a V9 no se
  le promete nada del lenguaje; se estudia qué es razonable llevar a JC.
- **El IDE en dos idiomas:** todos sus textos como recursos y el cambio fácil entre inglés y español (otro idioma,
  después de V9). Hoy, unos doscientos textos a la vista en 11 de sus 50 ficheros (contados por encima), sin
  `ResourceBundle`, y la ventana mezcla los dos idiomas. Es el **H7** (2-dic); el censo de ese día, bastante más: unos
  1 300–1 500 textos que ve el usuario (la ventana, la consola y los comandos).
- **La IA maneja el IDE:** `#728`, por donde quedó dicho el 24-oct: compilar y ejecutar (PC, micro simulado y placa)
  con la salida de la consola; después, el depurador.
- **Y una placa, cuando llegue: la ESP32-S31 con su pantalla** (Eduardo: *«Es casi una P4 pero con la radio
  integrada. A partir de lo que tenemos no creo que nos cueste mucho tener una imagen para esa placa»*): 16 MB de
  PSRAM y 16 MB de flash; la pantalla, de 4,3" o de 5" (por confirmar cuando llegue). El 1-dic, a punto de llegar: *«Será un
  buen ejercicio crear una imagen. Con ella tendremos 4 placas ESP32 con pantalla: la C6, la C5, la S31 y las P4. La S31
  se sitúa un poco por debajo de la P4 pero incluye Wifi y Bluetooth, es una buena opción.»* Su papel: *«un equipo con
  pantalla mediana y radio, y la P4 cuando quieras pantallas grandes o el máximo de memoria y CPU»*.

**El orden** (Eduardo, ese mismo día): *«Igual es mejor empezar por los pendientes, no me gusta tener tantos abiertos.
Hacemos una primera tanda cerrando unos cuantos y después vamos haciendo el resto de temas. El orden lo vamos
improvisando un poco pero los temas ya los tenemos aquí.»* Lo primero, pues, una tanda de pendientes.
Y el 22-nov, cerradas las dos primeras tandas: *«Si te parece bien aparcamos las pendientes por ahora. Yo empezaría H2
para después hacer H1»*. Los pendientes, aparcados; ahora, el H2 (la IA maneja el IDE), y después el H1.

**El cierre de V9** (Eduardo, 6-dic, al abrir el H10): *«El H10 lo empezaremos mas adelante, no ahora. Bien, H10 será
el último hito de esta versión, ya llevamos suficientes temas. Despues vendrá la documentación, las pruebas finales y
publicar, igual que en anteriores versiones. Mañana vemos H2, a ver que podemos avanzar. Y cuando terminemos H2, los
otros dos hitos que tenemos empezados para ir acabándalos. Y en medio vamos cerrando los pendientes que podamos.»* O
sea: no hay más hitos que los diez. El orden: el H2 (el 7-dic); después, los otros dos empezados, el H6 (cerrado
también el 7-dic) y el H9 (cerrado el 8-dic); entre medias, las fichas sueltas que se puedan cerrar; el H10, más
adelante; y al final, como en las versiones anteriores, la documentación, las pruebas finales y la publicación.

**Lo que queda** (Eduardo, 8-dic, con los nueve primeros hitos cerrados): *«Los próximos dias iremos haciendo
pendientes y dejamos H10 para unos dias mas adelante. Con eso tendremos la V9 a poco para acabar.»* Ahora, las fichas
sueltas; el H10, después.

**Lo que queda** (Eduardo, 19-dic, acabadas las pruebas finales en las doce placas): *«Con esto solamente quedan 2
cosas: unas pruebas manuales sobre todo el IDE y publicar.»* Ninguna ficha de V9 abierta: lo demás, cerrado o 🧊 a V10.
Y de las pruebas manuales del IDE (20-dic), una: `#1030`, el árbol de la placa y una carpeta de nombre largo,
a V10 y documentada (Eduardo: *«Ok, podemos publicar como está»*).

🏁 **Los hitos de V9** (los nombra Eduardo; los dos primeros, el 22-nov, a la vista del análisis de otra sesión: *«Lo
que veas que se puede aprovechar apúntalo como mejoras pendientes y le dedicamos un hito»*; del nombre, *«OK, puede ser
el hito 1»*; y de `#728`, *«lo puedes meter dentro o lo puedes poner como hito 2, y sí, se complementan»*). El detalle,
en §ABIERTAS, en el bloque de V9:

| hito | qué | estado |
|---|---|---|
| **H1** | **una IA trabaja con BasicPlus**: lo que les falta a las herramientas para que una IA escriba, compile, ejecute y compruebe un programa —en el PC, en el micro simulado y en la placa— con sólo lo publicado (`#852`–`#861`) | ✅ **CERRADO el 28-nov** (Eduardo: *«Si, cierra H1»*): los diez apartados, hechos y vistos —los últimos, por Eduardo con el ZIP de prueba de la V8.5, y `#861`, con las placas del lote, el 27-nov—; la prueba de la base de datos y la prueba final, la de una IA sin contexto (`#902` a `#911`); y la de una persona que no programa, con la V8.5 (`#913` a `#916`) |
| **H2** | **la IA maneja el IDE** (`#728`): cargar un fuente, compilar, conectar a un dispositivo, ejecutar, depurar y cerrar, desde la IA; cada acción del IDE, un comando, con la `Action` de Swing como su cara en la ventana y MCP como la de la IA (Eduardo, 22-nov). Va antes que el H1 | ✅ **CERRADO el 7-dic** (Eduardo: *«Yo cerraría H2, ya damos de alta los pendientes que faltan. Lo importante de H2 es que la IA funcione»*): los cuatro apartados, hechos —la IA carga un fuente, lo compila y lo ejecuta en el PC, en el micro simulado y en la placa, y depura: para en un punto, lee las variables y da los pasos—; lo que salió por el camino, a las sueltas, pendiente: `#865` (*«fuera de H2, no tiene que ver nada con la IA»*), `#946` a `#949` (*«lo resolvemos como pendientes»*), `#951` (los tipos «?» de la prueba; hecha el 7-dic) y `#952` (los objetos por dentro); lo de antes: abierto el 22-nov; H2.1, el análisis, H2.2, los comandos (53, probados por Eduardo), y H2.3, la IA por MCP (probado por una IA de verdad en la Pico 2 y en la VM-C), hechos; H2.4 (el depurador, por la IA), analizado y aplazado a una segunda fase (23-nov; el 25, fuera de la V8.5): lo que haga falta, lo dirá el uso, en el H1; el 28-nov, Eduardo: *«Lo de la IA quedó bastante bien. Mas adelante lo retomaremos y terminamos con los comandos de debug y en principio nada mas»* (y lo del rodaje, en el H2, abajo); **retomado el 7-dic** (*«continuamos, H2»*): los tres detalles del rodaje, hechos (`202bee8` en `toolchain`), y el H2.4, empezando por la prueba de una IA depurando con los comandos de hoy: hecha; `#944` y `#945`, hechas (`3dfbff4` en `toolchain`); las globales en el resultado, hechas (`bc68d95` en `toolchain`), y `#950`, vista al probarlas, también |
| **H3** | **el I2C y el SPI por software** (Eduardo, 24-nov): una clase base por bus, la del periférico y la de software, que se intercambian cambiando sólo el constructor; las de software, cada una en su módulo (`#881`–`#884`) | ✅ **cerrado el 5-dic** (Eduardo: *«Ad7177 ahora no podemos probarlo, quizás mas adelante pero no se si en v9»*), abierto el 24-nov; el I2C, hecho y visto en las tres familias con un sensor; el SPI, decidido y hecho el 29-nov (Eduardo: *«OK, adelante»*), y visto en la Pico 2 con un BME688; el 5-dic, la Pico 2 con la imagen de hoy, `#920`, hecha, y el `Ad7177` con un `Spi.Device`, hecho y probado en el PC; y visto en la Nucleo y en la S31 con el BME688 (en la S31, `#935` y `#937`, hechas). El `Ad7177` en una placa, a `#938` (🧊, falta el chip; **cerrada sin probarlo** el 16-dic); `#934`, suelta (un bit corrido una vez, apuntada por si vuelve) |
| **H4** | **Mono, la 2ª parte** (`#745`): los temas de H8 que quedaron, del 12 (el `switch`) al 22 (los genéricos), tema a tema y con el método de V8 (`V8_IDEAS`, «H8, tema a tema»): lo que el traductor y `CsSystem` pueden, y los ajustes pequeños del lenguaje que decida Eduardo (*«si hay algun ajuste pequeño que no represente demasiado problema lo podemos hacer»*) | ✅ **CERRADO el 28-nov** (Eduardo: *«Si cierra H4»*), el día que se abrió (*«Al #745 lo ponemos como H4 y lo empezamos ahora»*); el 12 (el `switch`), 19 de 22, y el 13 (los bucles), 11 de 11; el 14 (los inicializadores), 9 de 14, y el 15 (las tuplas), 3 de 10; el 16 (los operadores propios), 34 de 48, el 17 (los indexadores), 25 de 48, y el 18 (`??` y `?.`, por el traductor y no al lenguaje: *«A mi el operador ? no me gusta»*), 9 de 24, y el 19 (los patrones), 1 de 8: cerrados el 28-nov; en el lote, 923 (eran 848); el 20 (`struct`) y el 21 (los delegados), aplazados (a `PENDIENTES`: *«Lo del struct es delicado»*; *«hay que pensarlo un poco mas»*); y el 22 (los genéricos), 204 de 910 (eran 184), por el traductor; y al cerrarlo, un `bool` como texto, «True» como en C# (*«Y también arregla lo del bool»*). En el lote de Mono, de 848 a 943 |
| **H5** | **la UART del PC** (Eduardo, 28-nov): como el I2C del H3, una clase base y dos que heredan de ella, con los mismos métodos y otro constructor: la de la UART del micro y la del PC (un puerto serie de Windows o Linux, por su nombre) | ✅ **CERRADO el 5-dic** (Eduardo: *«OK, cierra H5»*): visto en las placas y con un puerto USB de verdad; lo de antes: abierto el 28-nov (Eduardo: *«Para H5 ( o el que corresponda ) hacemos un UART para PC»*); analizado y decidido el mismo día (*«OK»*): `Uart.UART`, `Uart.HardUART` (y `Port`, el de siempre) y `modPcUart.PcUART`, sin los streams; hecho y probado con un par de puertos unidos: en Windows (COM40 ↔ COM41), las dos VMs, igual byte a byte; en Linux (WSL), la VM-C; y **la VM-Java en Linux, el 5-dic**: no abría un pseudoterminal —sin DTR ni RTS, purejavacomm lanza; la VM-C no hace caso del fallo— y ahora sí (`d7e913e` en `toolchain`); las dos VMs, igual byte a byte, e iguales que en Windows salvo el nombre del puerto y el fin de línea; y **visto en las placas el 5-dic**: `PcUART` da su error en la S31 y en la Nucleo, grabadas con las imágenes de `#931` (*«Sí, las dos»*), y en el micro simulado (`UartPcPlaca`, 6 de 6 en las tres); y con un puerto USB de verdad, un FTDI en bucle, las dos VMs, igual byte a byte de 9600 a 921600 baudios (`UartPcBucle`). **Lo que faltaba, hecho**, y cerrado |
| **H6** | **la PIO del RP2350, `modPio`** (Eduardo, 29-nov: *«Estoy pensando en hacer una librería para la PIO de la Pico»*): elegir la PIO, varios programas cortos en cada una y una máquina por bus; y sobre ella, `PioSPI`, `PioI2C` y `PioUART`, que heredan de `Spi.SPI`, `I2c.I2C` y `Uart.UART` | ✅ **CERRADO el 7-dic** (Eduardo: *«OK, haz la documentación. Los pines a pendientes y cerramos H6»*): `modPio` —la PIO y sus máquinas desde BP, sin ensamblador— y, sobre ella, `PioSPI`, `PioI2C` y `PioUART`, probados en la Pico 2, y su documentación (`referencia.html` §14.5b, en los dos idiomas); los pines del 32 al 47, a las sueltas, `#953` (cerrada el 16-dic); lo de antes: abierto el 29-nov (*«OK, H6»*); hechas la fase 1, el writer (`modPio.Program`: los códigos de `pioasm`), y la 2, la PIO y la máquina (`modPio.PIO` y `StateMachine`, en C; sus primitivas, en `modPio.bp`: 19 de 19 en la Pico 2); de la 3, los buses, `PioSPI` (el contrato del SPI, 40 de 40 con el BME688) y `PioUART` (6-dic: en la Pico 2, contra el eco de un FTDI en el PC, 9 de 9 a 9600, 115200 y 921600), y `PioI2C` (7-dic: en la Pico 2 con un BME280, el contrato del I2C como el del periférico, y 23 de 23) |
| **H7** | **el IDE en dos idiomas** (Eduardo, 21-nov: *«En el IDE me gustaría poner todos los textos como resources y poder cambiar fácilmente entre inglés y español»*): todos sus textos como recursos, y el cambio de idioma; otro idioma, después de V9 | ✅ **CERRADO el 5-dic** (Eduardo, con el IDE en inglés delante: *«OK, el IDE en inglés es correcto»*): las cuatro fases, hechas y vistas; lo de antes: abierto el 2-dic (*«El IDE, pongamos los textos en resources y hagamos que se pueda cambiar de idioma. Es grande pero es bastante sistemático»*; *«Date un hito, el siguiente»*); el censo, hecho (unos 1 300–1 500 textos que ve el usuario); el mecanismo, decidido el 2-dic (la convención de Swing y las carpetas de Maven: cada clase con sus ficheros, `FrmMain.properties`, `FrmMain_en`, `FrmMain_es`, en un paquete `resources` de `src/main/resources`, y claves `componente.text`; el de por defecto, el inglés; el idioma, el del sistema al arrancar; en UTF-8); las fases, propuestas (`notas/V9_H7_idiomas.md`); **H7.1, la prueba** (los 18 botones de la barra, el mecanismo y el menú del idioma), hecha el 2-dic (`3c8d949` en `toolchain`), a falta de verla Eduardo; y **la ventana principal**, entera (`2974ad5` y `8e63a63`); y **las demás ventanas y diálogos** (`d422bc1`): **H7.1 hecho**, a falta de verlo Eduardo; **H7.2, la consola, hecho** (`d2f918b`, `0f62265`, `422a1a6`); **H7.3, los comandos, hecho** (`b12cf78`, `918fcc2`, `4a75927`, `ff3923a`, `ebe9232`, `1a80a9f`, `b3027f6`, `2d4e908`: lo que va a la IA, en inglés; lo que lee la persona, en el idioma del IDE); **H7.4, la ayuda en su idioma y el censo final, hecho** (`a438119`): **las cuatro fases, hechas**; y vistas por Eduardo el 5-dic, con el IDE en inglés |
| **H8** | **los mensajes del compilador y de las VMs, en dos idiomas** (`#924`; Eduardo, 2-dic: *«Los mensajes deberían hacerse con resources igual que los formularios. En este caso el fichero/los ficheros de mensajes pueden tener el nombre que queramos y se cargan al arrancar»*) | ✅ **CERRADO el 5-dic** (Eduardo, con el IDE en inglés: *«OK, las VMs salen en el idioma del IDE»*, y del compilador, *«Si, los errores salen en el idioma del IDE»*): las cinco fases, hechas y vistas; fuera del hito, `#926`, `#927` (con las estrechas de `#928`) y `#929` (se decide con `#931`, los códigos de error); lo de antes: abierto el 2-dic (*«OK, un hito H8»*); el censo, hecho (`#924`: unas 2 190 frases en el compilador, 830 en la VM-Java, 1 190 en la VM-C y 380 en los firmwares); por fases, de lo barato a lo caro: el compilador y el IDE, la VM-Java, la VM-C del PC, los firmwares y `bp`; las trazas de diagnóstico y el log de la placa, más adelante (`#926`); **H8.1, la prueba, hecha** (`6e26109`: los errores léxicos, de punta a punta hasta la IA); **el compilador, hecho** (2-dic: los errores sintácticos de BP y de JC, los semánticos, lo que dice al compilar, las interfaces, el proyecto, los DAOs, los packs, el traductor, el emisor y el AOT; en español, la misma salida byte a byte en los 886 fuentes del corpus); **H8.2, la VM-Java, hecha** (3-dic, `3bbf4c5`: lo que dicen las dos VMs —las excepciones que ve el programa, la carga y el enlace— en `mensajes/Vm`, el fichero del que la VM-C generará su tabla, y lo suyo en `mensajes/MiVm`; en español, la misma salida byte a byte en los 225 programas del corpus de paridad); **H8.3, la VM-C del PC, hecha** (3-dic, `17ce026` en `runtime`, `984f2a8` y `de73430` en `toolchain`: lo que dice la VM-C, de una tabla generada de `mensajes/Vm` —el de las dos VMs— y `mensajes/VmC`, 575 claves; en el PC, el idioma del sistema o el de `--idioma=`, y el IDE y `bp` le pasan el suyo; las placas llevan la tabla en la flash y hablan español hasta el H8.4; en español, la misma salida byte a byte en los 225 programas del corpus, y en inglés, la de la VM-Java en inglés); **H8.4, decidido** (3-dic: la tabla, en la imagen, leída de la flash sólo cuando hay un error; el idioma, una clave del ENV, `idioma`, y por defecto el inglés); **H8.4, hecho a falta de las placas** (3-dic, `9e5f173` en `runtime` y `f3055f0` en `toolchain`: el idioma de cada placa, el de su ENV, leído al arrancar; lo que sólo dicen las placas, a la tabla —684 claves—, y fuera de sus imágenes lo que sólo dice el PC; el micro simulado, como una placa; `tanda.py`, con el idioma de cada una; compiladas las nueve imágenes; **probado en las placas** el 4-dic, `d5f3bc1` en `runtime`: la Nucleo, la Metro y la P4, sin la clave, con `es` y con un valor que no vale, y la tanda de V9 en las tres; el banco frente a la 8.5, igual o mejor salvo el `PrintBench` de la Metro, +10 %: la lotería de M (`#734`); sus placas, como están —sin la clave, en inglés— (Eduardo: *«Yo lo dejaría como está»*): **H8.4, cerrado** el 4-dic; en la red, `#928`: en inglés, el texto que el AOT escribe en una native no es el del intérprete; la división, arreglada el 3-dic, y las estrechas, con `#927`); **H8.5, `bp`, analizado y decidido** (4-dic: unos 200 textos suyos, en cinco clases; Eduardo: *«El idioma del PC por defecto»*: el del sistema, como lo demás del PC, y `--idioma=` para fijarlo; `#925`); **H8.5, hecho** (4-dic, `094a12a` en `toolchain`: sus textos, en recursos —`mensajes/Bp` y los de `PlacaCli`—; `bp --idioma=es|en` fija el de `bp` y el de lo que arranca; la traza con sus nombres, en el idioma de los mensajes; en español, los mismos bytes que antes en una batería de 56 órdenes; `#925`, cerrada): **las cinco fases, hechas**; quedan, fuera de ellas, `#926` (más adelante), `#927` (aplazado) y lo de `#928` que va con él, `#929` (de la tanda de V7 del 4-dic: `PinesPantalla` se comprueba con los textos en español, y la P4 habla inglés; por decidir), y que Eduardo lo vea para cerrar el hito; los mensajes de los módulos, aparte: `#927` (analizado el 4-dic: hoy van a la RAM con su módulo; propuesto, en ficheros leídos al fallar; **aplazado** el mismo día, Eduardo: *«Lo aplazamos de momento»*) |
| **H9** | **la ESP32-S31** (Eduardo, 4-dic: *«He recibido la ESP32-S31 así que vamos a jugar un poco con ella. Abre un hito e intentamos construir nuestro firmware»*): la imagen de la Waveshare ESP32-S31-Touch-LCD-4.3C, activando lo que ya tiene la familia ESP32; la pantalla, después (LVGL, en el pack; su driver, en la imagen, como la P4) | ✅ **CERRADO el 8-dic** (Eduardo: *«No lo arregles ahora, apúntalo. Terminemos con H9 primero»*): la S31 con su imagen —la pantalla y el táctil, la SD, el sonido, los pines de la placa, la WiFi y el Bluetooth—, con el IDF 6.1.1, la flash en QIO y el asignador, el GC y los handles en la IRAM; probada con las tandas de V7 y de V9; en todo lo que se publica (`placas.json`, sus dos guiones, el ZIP y el manual) y en `MEMORIA.md`; y la P4, con la imagen de HEAD. Lo que salió por el camino, a las sueltas: `#956` a `#962` (al final de esta fila). Lo de antes: retomado el 8-dic (Eduardo: *«Continuamos, H9»*; en pausa desde el 6-dic: *«dejamos la S31 de momento, ya la retomaremos mas adelante»*); abierto el 4-dic; la placa, en el COM23 (ESP32-S31 v0.0, 16 MB de flash y 16 de PSRAM octal); el IDF 6.1 la conoce, en vista previa; por etapas. **1) La imagen sin pantalla, hecha** el 4-dic: arranca, contesta al IDE y pasa la tanda de V9. **2) La tanda de V7 cazó un fallo suyo**: los nativos, copiados a la PSRAM sin sincronizar sus cachés (instrucciones y datos, separadas), se colgaban; **arreglado** el mismo día (un gancho del cargador de `.mdn`), y la tanda, bien; probado también en la P4 y la C5, grabadas con él. **3) La pantalla, hecha** el 4-dic (`dd8ffac` en `runtime`): su driver en la imagen, como la P4 (Eduardo: *«Mira el driver primero por si hay que hacer mas cambios»*): el panel RGB de 800×480, la luz y el táctil GT911, con sus 23 pines fuera de `Machine.pins()` y el I2C de la placa compartido; en la placa, `SQLite=4` y los packs Stdlib y Gui. La tanda de la GUI, bien, y Eduardo, con la pantalla delante: *«OK, todo funciona OK»*. **Los pines, decididos** (Eduardo, 4-dic: *«Los únicos que quedan libres son los 6 de la regleta de conexiones. Los otros pines existen pero quedan asignados con una función ya definida»*): `Machine.pins()` tiene que acabar en los GPIO 48 a 53; hoy da 29 (los de la pantalla, ya fuera). **Y el 5-dic, ampliado** (Eduardo: *«El pin 55 ha de estar disponible para el led. Y los pines del I2C, del RS485, del CAN y los 6 del conector»*): el LED (55), el I2C de la placa (SDA 0 y SCL 1, compartido con el táctil), el RS485 (TX 6, RX 7 y su dirección, el RTS, en el 61, que es también el botón BOOT), el CAN (TX 4 y RX 5) y los 48 a 53 del conector; los números, de los ficheros de la placa de Waveshare (los del esquema). El RS485 pide la UART en su modo half-duplex, con la dirección por el RTS (el 61), como el ejemplo de Waveshare: nuestra `Uart` no lo tiene (sólo TX y RX; el RTS, en ninguna familia), a decidir cómo (Eduardo: *«No se si en nuestra UART soportamos esa opción»*). Vistos el 5-dic: el LED, y el SPI y la UART en el conector. **4) La SD, hecha** el 6-dic (`80b75ba` en `runtime`; Eduardo: *«Podemos hacer la SD y el sonido y ver los pines después»*): por SDMMC, como la P4, con su driver pasado a la familia y una clave nueva en la línea `sd`, `pullup` (la placa no lleva pull-ups: los del micro); sin detector de tarjeta, como la P4 (su contacto sólo va a un diodo de protección). En la placa, su línea `sd` en el ENV, con el OK de Eduardo; `SdCard`, dos veces, y `BusTest` (2 MB ida y vuelta a 20 MHz, 0 diferencias); tras un reinicio, monta otra vez. **5) El sonido, hecho** el 6-dic (`e21c75e` en `runtime`): el ES8389 de la placa, en el I2C del táctil (0x10), por I2S y sin MCLK, con su amplificador en el GPIO 57; la cintura de la P4 pasa a la familia, y el `mclk` de la línea `audio`, a opcional. Sin MCLK, el códec sólo tiene reloj para 8000, 16000, 44100 y 48000 Hz: con otra frecuencia, `Sound.play` da el error antes de sonar (`admite`, un campo nuevo de la cintura). Y el I2S, con el APLL: con el cristal, el reloj por defecto de la S31, a 44,1 y 48 kHz se oía con distorsión (Eduardo: *«2 pitidos bien y 2 con distorsión»*). En la placa, su línea `audio` en el ENV, con el OK de Eduardo; `SoundDemo` (*«OK, funciona perfecto»*) y un pitido a las cuatro frecuencias (*«Los 4 pitidos OK»*); la imagen creció una página y movió la zona de los packs: el Gui, sellado otra vez. La P4 compila con la cintura movida; se graba en su lote. **6) Los pines: el inventario y la regla** (6-dic; Eduardo: *«Ahora deberíamos listar los periféricos de la placa»*): de los 60 pines del micro, 8 son del sistema (la flash y el cable); de los otros 52, todos van a un periférico de la placa salvo los 6 del conector, y sólo el 60 está sin cablear (R94, sin montar). La regla: un periférico cableado, sólo sus pines (*«solamente ha de dejar utilizar sus pines asignados»*); los libres del micro, sólo los 6 del conector (*«solamente deben admitir unos de los 6 pines que disponemos en el conector»*); y las UART que no son la 0, también los tres del RS485 (*«podemos utilizar los 3 pines del RS-485 y los 6 libres»*). Propuestas, líneas del ENV que describen la placa (`rs485`, `can`, `led` y `conector`), con `Machine.pins()` en los 14; Eduardo: *«1) OK»*. De ahí, `#940`: la UART no comprueba sus pines, en ninguna familia. **7) Los pines, el paso 1, hecho** el 6-dic (`00a8425` en `runtime`): las cuatro líneas; con `conector`, lo que nadie toma al arrancar es de la placa y sale de `Machine.pins()`; el LED, para un `Pin` o un PWM y no para un bus; el RS485, sólo para una UART; el CAN, de nadie; y los pines de la SD por SDIO, del sistema (también en la P4). `test-placa`, en la red. En la placa, las cuatro líneas en su ENV, con el OK de Eduardo: `Machine.pins()` da 14, y cada pin, su error. **El I²C, probado** con el BME280 de Eduardo: en el conector, el I²C 1 por la matriz y el I²C por software (SDA 49, SCL 48; sus cables, cruzados al principio); y en los pines 5 y 6 de H4, el I²C 0 de la placa, por su adaptador de nivel, junto al códec, el reloj, el táctil y el IMU. **El CAN, sin probar** (Eduardo: *«no tenemos periféricos ni driver»*: `#939`, V10). **El RS485, a las pruebas finales** (Eduardo: *«necesito un adaptador que ahora mismo no dispongo»*). **8) Los pines, el paso 2, hecho** el 6-dic (`#940`, `0666388` en `runtime` y `081966d` en `toolchain`): la UART reserva sus pines como un bus, en las dos VMs; el RS485 de la placa, para ella y entero; las líneas `rs485` y `can`, enteras o nada; en la placa, cada caso con su error. **9) La zona de los packs, reescrita en el mismo sitio** (8-dic; Eduardo: *«1) OK»*, y para formatear y grabar la imagen de hoy, *«Las dos»*): la caché de datos de la S31 escribe en diferido, y con una sola vista la cintura deja al IDF invalidarla; el IDF 6.1 invalida, por la dirección de la vista, la de datos y las de instrucciones de los dos núcleos. En la placa: borrar (reescribe la cabecera en su sitio y la relee), tres veces, bien; formatear con la caché caliente —ocho programas leyendo el Stdlib viejo, sin motores cargados y por tanto sin el reinicio de `#671`—, y la lista, vacía; y encima el Gui, el Stdlib de hoy y SQLite —en el sitio del Stdlib viejo—, verificados al releerlos. La tanda de V9 (`compat/informes/tanda_v9_s31_8dic.md`): ocho idénticos y los dos que no petan; y `SqlDemo`, bien (sin oráculo en el PC: su motor va en el pack; se compara con la P4 en su lote). Sin tocar el código. Con la imagen de hoy (sólo la partición de la app; la vista y el bloque de RAM, donde estaban) y SQLite en la placa por primera vez. **10) La pantalla con la flash, sin parpadeo** (8-dic): el botón que escribe y borra 256 KB (2,2 s) con el panel encendido, y Eduardo delante: *«Todo funcionó bien, la imagen también»* (la imagen ya llevaba `CONFIG_LCD_RGB_ISR_IRAM_SAFE`, lo de `#916` para un panel RGB). Y `PinesPantalla`, con la rama de la S31 (`83928bf` en `runtime`): siete pines de la pantalla, los dos del bus del táctil, el bus compartido y el 50 del conector; en la placa, en inglés, los FALLO son sólo el idioma (`#929`, como en la P4). **11) La WiFi y el Bluetooth, probados** (8-dic): la WiFi, con la red de Eduardo (sus datos, puestos en la placa por un guion, sin enseñarlos); el Bluetooth busca (el teclado y el ratón de Eduardo, y uno ajeno), los empareja y los conecta, y en la pantalla escriben y mueven la flecha (Eduardo: *«El ratón funcionaba pero un poco lento»*; *«Lo de la Wifi no noté nada»*). El ratón, medido (`S31RatonRitmo`, 5 s moviéndolo): con la WiFi, 73 y 83 posiciones por segundo y huecos de hasta 89 y 46 ms; sin ella, 86 y 21 ms. Lo lento, por mirar (Eduardo: *«cierto retraso. También puede ser la relación de desplazamiento»*): LVGL lee la entrada y repinta cada 33 ms, y la flecha se mueve lo mismo que el ratón, sin aceleración. Y al acabar un programa que encendió el Bluetooth, la placa se reiniciaba (lo que dejaba la pantalla con rayas): `#955`, hecha y cerrada (`e29d3ca` en `runtime`). Vistos de paso, por mirar: el Bluetooth avisa al encender de que su reloj lento es el RC de 136 kHz (*«may not maintain ACL»*), y la GUI, al arrancar, de un «conflict found for GPIO[2]» (el INT del táctil). **12) El IDF 6.1.1 y el rendimiento** (8-dic; Eduardo: *«puedes instalar el IDF 6.1.1 cuando quieras»*): las ESP32 se compilan ya con él (`aa21886` en `runtime`); en la S31, el Gui y SQLite, sellados otra vez para su vista nueva. La S31, un 30 % más rápida que con el 6.1 (y no por las Zc); la P4, un 3-4 % más lenta. La S31 frente a la P4: al interpretar, un 77 % de su tiempo; al asignar memoria, más del doble (su caché de instrucciones: 16 KB y sin L2 detrás). Los dos núcleos, ×1,98. Eduardo: *«a la hora de elegir micro saber que tienen rendimientos similares significa que se puede escoger cualquiera de los dos sin problemas»*. **13) La imagen definitiva** (8-dic, `f6b9177` en `runtime`; Eduardo: *«si con unos pequeños cambios mejoramos el rendimiento de la S31 nos sale casi gratis»*, y a ésta, *«OK, me parece bien»*): la flash en QIO y el asignador, el GC y los handles en la IRAM (10 KB): `AllocBench` −51 % (1 378 ms; la P4, 1 289), lo demás −2 a −5 % y la pantalla −22 %; la RAM interna libre con la WiFi, el Bluetooth y la GUI a la vez, de 77 a 66,7 KB; cada variante, en el bloque. Con ella, las tandas (`compat/informes/tanda_v9_s31_8dic_definitiva.md` y `tanda_v7_s31_8dic_definitiva.md`): la de V9, como antes; la de V7, 43 idénticos —los nativos y la GUI, también— y `PinesPantalla`, sólo por el idioma (`#929`). **14) SQLite y los dos avisos de la 11)** (8-dic): en la flash interna, la S31 escribe entre un 1 y un 23 % más deprisa que la P4 y lee más despacio (el motor corre desde la flash, por la caché); y en la flash interna va 26 veces más lento que en la SD de la misma placa: `#957`. El aviso del Bluetooth ya no sale con el 6.1.1 (el 6.1 avisaba siempre; el 6.1.1, sólo si el controlador duerme, y el nuestro no); el del GPIO 2 es del componente del GT911, que pone el INT de salida para elegir su dirección y luego de entrada, y el IDF avisa del cambio: inofensivo, se queda. **15) La instalación** (8-dic; Eduardo: *«4) OK»*): la S31, en `placas.json` (sus seis enlaces, comprobados) y en `docs/PLACAS.md`, con lo que contesta la placa (`esp32s31.txt`); sus dos guiones, `gui-esp32s31` y `gui-bd-esp32s31`, con las seis líneas de lo que lleva soldado; su imagen en el ZIP (`bpvm_esp32s31_merged.bin`: su receta, en `PUBLICAR.md`, probada; la app, idéntica a la compilada); su sección en `INSTALAR_FIRMWARE.md` (las seis líneas, esptool y el `--preview` del IDF); y el manual, en los dos idiomas: la referencia (el apéndice del ENV, las plataformas, la CPU y el NeoPixel), las guías de la GUI, de la base de datos y del IDE, el QUICKSTART y `PENDIENTES.md`. Y la ayuda de `placa_comprobar` para la IA (`b3dece5` en `toolchain`), y `tanda.py`, con su imagen (`3a77bdb` en `runtime`: la placa y el PC, el mismo CRC). Al leer la placa para `PLACAS.md`, `PinesPlaca` pierde los pines del sistema: en inglés no entiende el porqué (`#929`). Las `Suelta*` se quedan sin rama: sólo las corre `tanda_667.json`, que no es de la publicación. Las portadas y las cuentas de las pruebas, al publicar (`PUBLICAR.md`). **16) El lote de la P4** (8-dic; Eduardo: *«5) OK»*; su `Estacion`, parada con un KILL antes y otra vez en marcha con un reset al acabar): su imagen ya era la de la 6.1.1 (la del paso 12), con el código de HEAD; grabada otra vez sólo para que la placa y el PC den el mismo CRC (`2b06983a`; cambiaron dos sectores, el descriptor y el hash), con el `nm` antes (las mismas páginas: los packs, sin regrabar); el `Stdlib.pack` de hoy (los 40 módulos de `bpstdlib`, byte a byte; el viejo, de 38 ficheros, se queda en la zona, tapado por el nuevo); arranca en 0,39 s (los 2,2 s del paso 12 no se repiten); y `SqlDemo`, idéntico a la S31, en 6,2 y 7,5 s (la S31, 2,6: escribir en su flash interna, `#957`). La `Estacion` guarda su base en `estacion.db`, en la flash interna. El Bluetooth de `#955`, sin probar en ella: su ENV no lleva `radio=c6`. **17) Lo que gasta, en `MEMORIA.md`** (8-dic; Eduardo: *«1) si»*: `log=1` en su ENV para medir, y quitado después): con la WiFi conectada, en reposo, 164 KB libres de RAM interna; lo que gasta un programa, mucho menos que en la C6 (la GUI, 13,7 KB en vez de 38,3), y el mínimo, 113 KB con la GUI; lo nuestro fijo, 97 934 B, y de ellos 7,5 KB son las tablas de la PIO, que la S31 no tiene: `#961` (Eduardo: *«En las otras familias con decir que el número de PIOs es =0 es suficiente»*). **18) El Bluetooth en la P4** (8-dic; Eduardo: *«2) si»*): con `radio=c6` en su ENV, no enciende si la WiFi no se ha encendido antes desde el arranque, «the esp_hosted events: ESP_ERR_INVALID_STATE»; un fallo de lo publicado, del 11-nov: `#962`, con las tres pruebas de `#955`. `radio=c6` se queda en su ENV (la C6, en reset hasta que la pidan). A pendientes (Eduardo, 8-dic: *«Entonces centremonos en terminar H9. El resto abre pendientes si es necesario»*): el modo RS485, el paso 3 de los pines (`#958`: no está hecho, y se prueba con el adaptador); el ratón (`#956`); SQLite en la flash interna (`#957`); las demás ESP32 con el 6.1.1, y QIO, con los packs de la GUI de la C5, que no cargan desde el 4-dic (`#959`); el código nativo en la SRAM, la idea de Eduardo del 4-dic que estaba en el bloque (`#960`); las tablas de la PIO, fuera de las familias que no la tienen (`#961`); el Bluetooth de la P4 sin la WiFi (`#962`); y la CPU de la S31, fija a 320 MHz como la P4 a 360 (el IDF le da también 240), con el bajo consumo (`#490`, V10) |
| **H10** | **los streams** (`#723`; Eduardo, 6-dic: *«Y si los streams contituyen un hito por si mismos»*): en cada canal (`File`, `Uart`, `Socket`…), un `InputStream` y un `OutputStream` de bytes, y encima un `TextReader` o un `TextWriter`; y lo que cambie en las clases de dispositivos al tenerlos | ✅ **CERRADO el 10-dic** (Eduardo: *«Esta tarde las pruebas que faltan y cerramos H10 y #942»*): `IO.InputStream` e `IO.OutputStream`, las clases base, y los streams de `Net.Tcp` (`ed2c1fd` en `toolchain`, `f19c760` en `runtime`) y de `Uart.UART`, todas las UART (`0dccde9` en `runtime`; Eduardo: *«Lo siguiente sería añadirlo a UART»*), en las dos VMs, igual byte a byte; en placa, la Pico 2, la S31 y la P4, igual que en el PC; el socket, en la S31 por la WiFi; y la UART de verdad, con el cable, en la S31 y en la Pico 2, tras arreglar `#942` y `#978` (`fb4eb54` en `runtime`). A V10, en `#979`: los ficheros, el `TextReader` y el `TextWriter`, los demás canales y los `Data…Stream` (Eduardo, 10-dic: *«Si lo de la UART funciona yo creo que para la V9 sería suficiente y la extensión a los archivos lo podemos dejar para V10.»*). Lo que salió por el camino, a las sueltas: `#977` (y `#978`, cerrada). Lo de antes: empezado el 10-dic (Eduardo: *«Vamos a empezar H10»*; *«Hacemos una primera versión sobre canales tcp/ip ( Socket ) y luego la podemos extender a archivos y otros dispositivos»*); abierto el 6-dic; por diseñar: el modelo de Eduardo del 24-oct, con sus diez preguntas (`V8_IDEAS` §E8). La interfaz común de los buses y sus clases, hechas antes y sin streams (H3, H5 y H6) |

**La V8.5 — PUBLICADA el 27-nov** (abajo, «🚀 V8.5 PUBLICADA»; CONGELADA el 26-nov) (Eduardo: *«OK, congelamos»*, pasada la prueba de la IA y arreglado lo que encontró, `#913` a
`#916`; *«si no hay tiempo podemos publicar el sábado, no nos hemos comprometido a ninguna fecha»*). Lo de antes: (Eduardo, 25-nov) se
publica el viernes 27-nov si es posible —*«OK, entonces publicamos el viernes si es posible.»*—, con lo
hecho desde la V8.1. Congelada de hecho desde el 25-nov: no se hace código nuevo, sólo se arreglan fallos —*«de hecho ya hemos
congelado, no hacemos código nuevo salvo para corregir bugs»*—; la congelación formal, tras la prueba de la IA con el ZIP nuevo
(*«No podemos congelar codigo hasta que pasemos la prueba de la IA»*). Hecho el 26-nov: el ZIP de prueba y la IA; la versión, 8.5
(`9736a953`); las nueve imágenes, de una vez y del mismo árbol, selladas en `dist/firmware` (`bd57c065`: todas dicen la 8.5), y los
packs. Hecho el 27-nov: el lote de las once placas, desde `dist/firmware` (`a0c7b1a9`: los nueve guiones, y `#861`, `#890`,
`#892` y `#902`, vistos), y lo que tenía que ver Eduardo, con el ZIP de prueba (*«Las pruebas OK»*): las fichas, cerradas. Y el
27-nov, también: `pruebas.html`, las notas y las portadas, el ZIP y, con su OK (*«OK, adelante»*), la publicación. Fuera, por decisión suya: `#865`, `#879`,
`#884`, el H2.4 y `#917` (*«A V9, con una nota»*).

## 🚀 V8.5 PUBLICADA — 27-nov-2026 · la IA

Lo hecho de V9 hasta el 25-nov, adelantado (Eduardo, 25-nov: *«Quizás podemos sacar una versión 8.5 con lo que tenemos
hasta ahora, los parches y la IA»*): el IDE habla MCP y una IA programa la placa (H1 y H2), el I2C por software (H3) y los
arreglos, algunos de lo publicado. **V9 sigue en curso.**

| qué | dónde |
|---|---|
| commits publicados | BasicPlus `c97a82b3`, `toolchain` `1281289`, `runtime` `42ec213` · el del traspaso, después |
| etiquetas | `v8.5` (anotada, «Micro32 Suite v8.5») en los tres |
| release | https://github.com/micro32-suite/BasicPlus/releases/tag/v8.5 («Micro32 Suite v8.5», Latest) |
| artefacto **único** | `Micro32-Suite-8.5-win.zip` — 36.549.747 B, `sha256 ada1e18c…10c9` |
| web | https://micro32-suite.github.io/BasicPlus/ y `/en/`, build `built` sobre `c97a82b3` |

**Verificado, no supuesto:** el ZIP **bajado de la release** es, byte a byte, el de `dist`; la web sirve lo de la 8.5 (las
portadas, el §13.1 de la guía del IDE y `pruebas.html`). Antes, la red y el pre-flight sin placas, en verde; el lote de las
once placas, con las imágenes de `dist/firmware` y los packs por el IDE del ZIP de prueba (`a0c7b1a9`); y Eduardo, con ese
ZIP, lo que estaba por ver (*«Las pruebas OK»*). Lo que salió, `#917`, a V9 con una nota (*«A V9, con una nota»*). Eduardo,
para publicar: *«OK, adelante»*.

---

## ABIERTAS

> **Desde el 6-dic-2026, sólo V9:** sus hitos, cada uno con sus fichas, y las sueltas, en el bloque de V9. Lo de V8
> hacia atrás, en `docs/HECHO_V8_FICHAS.md` (arriba, «El archivo»). Allí quedaron, sin cerrar, las que seguían
> abiertas, casi todas pasadas a V9 en noviembre. `#728` siguió aquí (es el H2), y dos volvieron el mismo día: `#723`,
> los streams, que es el H10, y `#490`, el bajo consumo, para V10. **Las demás, el 13-dic, a V10**, con los temas sin
> número que V8 había mandado a V9: el bloque de abajo.

### ═══ LO QUE V8 DEJÓ ABIERTO — A V10 (13-DIC-2026) ═══

> Lo que en noviembre V8 pasó a V9 y el 6-dic se archivó sin cerrar (arriba, «El archivo»): once fichas con su número
> y, en la lista «Lo que ya es de V8» de su bloque, ocho temas sin él. Así salieron del recuento; el 13-dic, al contar,
> aparecieron. Eduardo: *«Ahora lo que haremos es pasar esas pendientes de V8 a V10, salvo el tema de las UARTs.»* Las
> once, con su número de siempre; los ocho, con uno nuevo. Su historia, en el archivo: por su número, o en esa lista.
> Las UART que el silicio tiene y un programa no puede usar, en V9: `#1000`. Lo demás de aquella lista, hecho o ya
> registrado: la PIO (el H6), los streams (el H10), `#663` (quitada en V9), el depurador que despliega objetos
> (`#952`) y la prueba de resistencia (hecha en V8). Y dos que el archivo tiene sin cerrar y no son pendientes, sino
> decisiones de no hacerlo, que siguen así: `#460` (la herencia entre módulos, en suspenso) y `#488` (el AOT para el
> Xtensa de la S3: *«de momento no»*).

#### 🧊 `#584` — el `.mod` multifamilia: el mismo programa con las natives de varias familias, sólo dentro de un proyecto que dice cuáles (de V8, abierta el 27-sep · a V9 el 14-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** todo. Decidido (Eduardo, 14-nov: *«lo haremos solamente dentro de un proyecto con las opciones de
  las natives que queremos soportar»*). Hoy, un `.mod` llevado a otra familia corre con sus natives interpretadas.

#### 🧊 `#615` — la Pico sobre el backend común de FreeRTOS: `PrintBench`, un 10,8 % más lento, sin saber por qué (de V8, abierta el 1-oct · aparcada sin fecha · a V9 el 14-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** la causa, partiendo el código por la mitad (Eduardo, 30-sep). La herramienta para seguir,
  `BPVM_PICO_PLATFORM_COMUN` (apagada) y `pico/platform_pico_hw.c`.

#### 🧊 `#665` — la imagen de dos núcleos de la RP2350, más lenta que la de uno: en la Pico 2, lo que imprime mucho (de V8, abierta el 6-oct · a V9 el 15-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** por qué imprimir va tan lento con dos núcleos en la Pico 2: `PrintBench`, un 77 % más lento (el
  15-nov); en la Metro, casi a la par (+3,5 %). Va con `#719`.

#### 🧊 `#708` — el sonido de la C5 (de V8: del H4 de V8, el sonido; la C5, a V9 el 15-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** lo suyo, sin probar en la placa: el amplificador, por el expansor, y su ES8311 sin MCLK. La cintura
  del sonido ya es de la familia (6-dic, con la S31).

#### 🧊 `#710` — con el IDF 6.1, en las placas con PSRAM, el mínimo histórico de RAM interna baja de 34 a 56 KB desde el arranque (de V8, abierta el 19-oct · a V9 el 14-nov, con `#821` · 🧊 **para V10**, 13-dic)

- **Lo que queda:** de quién es esa RAM, con `#821`; sin efecto en las pruebas. Bajar a la SRAM la pila del hilo
  activo, mirado el 14-nov: no compensa (un techo del 4–7 %).

#### 🧊 `#719` — la división quirúrgica en la RP2350: lo más usado de la VM y de FreeRTOS, en la SRAM; el resto, en la flash (de V8, abierta el 22-oct · a V9 el 14-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** afinarla, y la Pico 2: lo grueso ya está en la Metro (su firmware M). Va con `#665`.

#### 🧊 `#738` — en la Metro, copiar y poner a cero las cadenas grandes sin pasar por la caché del XIP (de V8, abierta el 27-oct · medida y congelada el 4-nov · a V9 el 14-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** todo (el alias sin caché o el DMA). Eduardo, 4-nov: *«De momento los strings lo daría por
  terminado.»*

#### 🧊 `#782` — los recursos: lo grande (un texto, una tabla) fuera del bloque de datos del módulo, cargado al heap cuando se usa (de V8, abierta el 3-nov · decidida sin fecha · a V9 el 14-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** diseñarlos y hacerlos.

#### 🧊 `#819` — el programa de configuración del Bluetooth, en BasicPlus: los aparatos recordados y la búsqueda (de V8, abierta el 14-nov, el paso 6 de su H2 · a V9 el mismo día · 🧊 **para V10**, 13-dic)

- **Lo que queda:** todo; lo que necesita ya está (`Air.Bluetooth` y `/sys/bluetooth.json`). Mientras, se empareja con
  unas líneas de BP (`referencia.html` §14.19).

#### 🧊 `#821` — la S3: mientras se conectan el teclado y el ratón, la mínima de RAM interna baja a 7,9 KB (de V8, abierta el 14-nov · a V9 el mismo día, con `#710` · 🧊 **para V10**, 13-dic)

- **Lo que queda:** de quién es el pico (unos 28 KB): el controlador al arrancar, o los avisos que acumula mientras
  espera a los aparatos recordados. Sin fallos.

#### 🧊 `#825` — la P4 se colgó una vez en `GuiShot`: ni EXITED, ni tras el KILL, ni con el RESET (de V8, abierta el 15-nov · un error esporádico, una vez: apuntada por si vuelve · 🧊 **para V10**, 13-dic)

- **Lo que queda:** si vuelve, buscarlo; la tanda deja rastro (el PING antes del KILL y el log entero). La prueba
  larga, 200 parejas y 500 capturas, no lo repitió.

#### 🧊 `#992` — la C3, optimizada: su memoria, en dos regiones, y el hueco que deja la reserva del IDF (de V8, sin número: «la C3, optimizada» · a V9 el 14-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** todo. Eduardo, 14-nov: *«Hay que investigar si se puede controlar la reserva de memoria de idf
  para ver si podemos evitar ese hueco.»* O coser sus dos regiones (de 136 a unos 250 KB). Su heap de BP, 96 KB.

#### 🧊 `#993` — el DMA de la UART, donde la familia lo tenga (de V8, sin número · a V9 el 7-nov, con los streams · 🧊 **para V10**, 13-dic)

- **Lo que queda:** todo. Hoy, en todas, un anillo por interrupción, que basta para las velocidades de hoy; con el
  DMA, la CPU no atendería cada byte.

#### 🧊 `#994` — en las ESP32, enviar por el RMT: más puertos serie de los que tiene el silicio (de V8, sin número, dentro de «más puertos serie en las ESP32» · a V9 el 7-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** estudiarlo (Eduardo, 2-oct: *«El RMT para enviar se puede estudiar»*); el `Neopixel` de la
  familia ya va por él. Las UART que el silicio sí tiene, en V9: `#1000`.

#### 🧊 `#995` — el simulador con disfraces: lo que distingue a cada familia y sus tiempos; y pulsar en la GUI de la placa desde el cable (de V8, sin número · a V9 el 14-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** todo: un `--familia=` que imite a cada familia (el bloque de borrado, la GUI, el AOT); el disfraz
  de los tiempos (lo que cuestan en la placa un cerrojo, despertar una tarea o parar el mundo, como un retraso en el
  PC); y un verbo del cable que pulse en la GUI de la placa, para que la tanda conduzca allí las pruebas gráficas.

#### 🧊 `#996` — el micro simulado con periféricos: su `Uart`, a un puerto serie del PC, y una ventana del IDE para configurarlo (de V8, sin número · a V9 el 7 y el 14-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** todo. Hoy se configura con opciones de la línea de órdenes (`--mem`, `--flash`, `--sd`,
  `--board`…). Va con `#995`.

#### 🧊 `#997` — la robustez en campo: que el fallo de un run no tumbe la placa (de V8, sin número: su tabla de la robustez, a V9 el 18-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** terminar sólo el run que falla y que `io` siga; el MPU protegiendo la memoria del sistema; un
  contador de reinicios contra el bucle del autorun; un perro guardián del sistema para `io`; y el informe del *panic*
  de las ESP32 en el log. Hoy, un fallo fatal reinicia la placa, y el autorun no se lanza.

#### 🧊 `#998` — reservar sin el cerrojo de la VM: un trozo del almacén por run (de V8, sin número · a V9 el 14-nov · 🧊 **para V10**, 13-dic)

- **Lo que queda:** todo. Con un trozo propio por run (un pedazo del heap y sus números de handle, como el TLAB de
  Java), reservar sería sin cerrojo. Con dos núcleos, dos hilos que concatenan cadenas no escalaban (×0,65, 5-oct).

#### 🧊 `#999` — que el `read` con plazo de la UART ceda el hilo BP: con un run, mientras espera, los demás hilos se paran (de V8, sin número: «los builtins que esperan» · a V9 el 7-nov, con los streams · 🧊 **para V10**, 13-dic)

- **Lo que queda:** el `read` con plazo de `Uart.Port`. Los streams del H10 ya ceden el hilo (los del socket y los de
  la UART leen lo que dice `available()`). Con un run, lo que funciona hoy: mirar `available()` y, si no hay nada,
  `sleep`.

### ═══ V9 — DEL 21-NOV AL 20-DIC-2026 (PUBLICADA: LA 9.0) ═══

> Lo que se abre en V9, aquí, por hitos. Lo que V8 le pasaba (con la primera tanda de V9, `#845`–`#851`, cerrada el
> 22-nov), en el archivo (arriba, «El archivo»). Los hitos los nombra Eduardo; su tabla, en el registro de V9, arriba
> del todo.

#### 🧩 H1 — una IA trabaja con BasicPlus: lo que les falta a las herramientas (abierto el 22-nov; Eduardo: *«OK, puede ser el hito 1»*) · ✅ **CERRADO el 28-nov**

Eduardo, 22-nov: *«Le he pedido a Claude Code en otra sesión que probase a hacer una aplicación con BasicPlus para ver
cómo sería el desarrollo de una aplicación con la IA y que lo analizase. […] Lo que veas que se puede aprovechar
apúntalo como mejoras pendientes y le dedicamos un hito.»*

**El análisis** (otra sesión, en `C:\lenguajes\bp-analisis\temas\ia-herramientas\`; sólo lectura, sobre `pm@572cfd34` y el
ZIP de la 8.1): tres sondas en las que una IA que no conocía BasicPlus escribió, compiló, ejecutó y capturó programas con
sólo lo publicado —uno de consola de 66 líneas (a la 3ª vuelta), una GUI de 161 (a la 1ª, con la misma salida y el mismo
árbol de widgets en las dos VMs) y JC (10 vueltas sin la guía; con ella, a la primera)—; 16 hallazgos (H-001…H-016,
`hallazgos/README.md`) y su traspaso: 5 fallos (F-1…F-5) y 19 mejoras (M-1…M-19), cada una con su «hecho cuando»
(`especificacion/TRASPASO-CLAUDE-CODE.md`), más un borrador de la guía para IA (`especificacion/AGENTS-borrador.md`). Su
conclusión: en el PC una IA ya puede; con la placa o el micro simulado, no sin escribirse un cliente del cable (lo hizo, en
109 líneas); lo que falta es el último metro —el empaquetado, la documentación para máquinas, los diagnósticos y un
cliente del cable sin ventana—. Y la baza: la regla de oro (el PC ejecuta lo mismo que el micro, byte a byte) es el bucle
de comprobación que una IA necesita.

**Lo visto aquí** (22-nov, contra el código y el ZIP): se aprovecha casi todo, y va abajo en diez fichas. Con cuatro
matices: el clic perdido de F-1 no es la VM Java frente a la C, sino con ventana o sin ella (`#852`); «Run Window» del
IDE, que el análisis dejó por confirmar, no puede funcionar con sólo el ZIP (`#853`); `--interface` sí escribe —los
`.bpi`, que no son para leer— (`#858`); y para el cliente del cable ya está en el repositorio `wire_serie.py`, que el
análisis no conocía porque no va en el ZIP (`#857`). Y una ficha que ya era de V9 lo complementa: `#728`, la IA maneja
el IDE, que es el H2 (abajo).

| apartado | qué | ficha | del análisis | estado |
|---|---|---|---|---|
| **H1.1** | el clic inyectado tras `Gui.start()` se pierde sin ventana | `#852` | F-1 | ✅ 22-nov, `333c8f0d` |
| **H1.2** | lo que la documentación manda teclear, en el ZIP | `#853` | F-3, F-4, M-1, H-002 | ✅ 23-nov, `1ae25d98`: `bp` (*«Uno: `bp`, con órdenes»*), el ZIP con la VM-C y la documentación; probado por Eduardo (*«todo OK»*) |
| **H1.3** | la guía para IA, en el ZIP y en cada proyecto nuevo | `#854` | M-2 | ✅ 23-nov: `AGENTS.md` (*«Sólo inglés»*) con su `CLAUDE.md`, en el ZIP, en cada proyecto nuevo y en la carpeta de la IA; probada por una IA sin contexto (tres programas a la primera) |
| **H1.4** | las VMs, conducidas por un programa | `#855` | F-2, F-5, M-7, M-8 | ✅ cerrada el 27-nov (vista por Eduardo con el ZIP de prueba de la V8.5) · hecho el 23-nov (Eduardo: la salida estándar de las VMs, *«tal cual»*; la traza, *«Un traductor, en Java»*); la red, VERDE, también sin su filtro; visto por Eduardo en el IDE: la traza salía dos veces, arreglado (`bf659ec`); por decidir, lo de `ERROR DE LINK` |
| **H1.5** | los diagnósticos del compilador, para una máquina | `#856` | M-4, M-5, M-6 | ✅ 23-nov, `be0311be` (Eduardo: *«El fichero delante, siempre»*; *«Sólo los errores, y bp lo usa»*); y un fallo de paso: los errores de un módulo importado no salían; probado por Eduardo en el IDE (*«la primera parte salió bien»*) |
| **H1.6** | el cable, por línea de órdenes | `#857` | M-14, M-15 | ✅ 23-nov, `b79c4a13` (Eduardo: *«Java, en bp, sobre lo del IDE»*; *«Sacarla a una clase común»*; *«El mismo del IDE»*): `bp run --placa/--sim` y `bp placa`, probados en las cuatro placas y en el simulado; la subida del IDE, la misma, probada por Eduardo con la P4; sin `pack`, para más adelante (`#875`) |
| **H1.7** | lo que una IA lee | `#858` | M-3, M-10, M-11, M-18, M-19 | ✅ cerrada el 27-nov (vista por Eduardo con el ZIP de prueba de la V8.5) · hecho el 23-nov, a falta de verlo Eduardo: (a) `bp api` (`7cee427`; *«Si»*), (b) la documentación en Markdown y (d) `llms.txt`, sacados del HTML por `docs_md.py` (*«OK, sigue con b»*); (c) y (e), no; y una idea de Eduardo, `#879` |
| **H1.8** | probar un programa sin nadie delante | `#859` | M-12, M-13, H-011, H-012 | ✅ cerrada el 27-nov (vista por Eduardo con el ZIP de prueba de la V8.5) · (a) y (b), hechas el 23-nov, a falta de verlas Eduardo (*«1 y 2 si»*): `bp test`, `Assert` y `Gui.click`/`change`/`dumpTree`; (c), (d) y (e), aplazadas (*«3 lo aplazamos»*): `#880` |
| **H1.9** | los mensajes que enseñan | `#860` | M-9, M-16, M-17 | ✅ cerrada el 27-nov (vista por Eduardo con el ZIP de prueba de la V8.5) · hecho el 25-nov, a falta de verlo Eduardo: (a), (b) y (c), los errores de JC de una vez, diez como mucho (*«Una lista corta de no mas de 10 errores»*) |
| **H1.10** | las placas, descritas para leer | `#861` | su pregunta abierta | ✅ cerrada el 27-nov (las seis placas que faltaban, preguntadas en el lote de la V8.5) · hecho el 25-nov (`docs/PLACAS.md`, sacado de lo que contesta cada placa, con los enlaces: *«podemos incluir los enlaces de Internet de su documentación»*); a falta de preguntar a las placas que no estaban conectadas y de verlo Eduardo |

**El orden**, el del análisis, que es bueno: H1.1 lo primero (es un fallo, y silencioso); después lo barato que se nota
desde el primer día (H1.2, H1.3); lo que necesita cada vuelta de corrección (H1.4, H1.5); el cable (H1.6); y lo demás. Su
bloque 6: el adaptador MCP, al H2; y un servidor de lenguaje (LSP), que sirve a los editores más que a la IA, no entra; si
un día se pide.

**Se da por hecho** cuando una sesión nueva de IA, con sólo el ZIP nuevo, repita las tres sondas —y la que el análisis
dejó pendiente: un proyecto de varios módulos con `.bpbuild` y `.win`, hilos, `native` y hardware simulado— sin tropezar
con nada de lo de abajo, y llegue al micro simulado sin escribirse nada.

**Y en cada publicación** (Eduardo, 22-nov, a la propuesta: *«Me parece muy bien»*): la prueba, un paso fijo del
pre-flight de `PUBLICAR.md` (§1, «Una IA sin contexto prueba el ZIP»). Y de esta, la primera: *«Esta prueba es un primer
intento. Se han quedado muchas cosas sin probar, pero he preferido no recargar la prueba. Según vayamos avanzando
probaremos más cosas.»*

**Por decidir** (Eduardo), cada cosa al llegar a su ficha: el nombre de los lanzadores (`#853`); que el clic llegue
(`#852`); la forma de las pruebas y la API pública de la GUI (`#859`); y si compensa que el lector de JC siga tras un
error (`#860`: sí, hasta diez, 25-nov).

**La prueba de la base de datos** (Eduardo, 25-nov: *«Ahora añadiríamos una tercera prueba con una BD. En ella la IA añade
el pack de la BD y modifica la variable de entorno que indica la RAM para la BD»*; *«yo lo haría en la P4, puedes borrar la
zona de packs sin problema y como tiene una SD lo puedes probar con la BD en flash o en la SD»*), hecha el mismo día con el
IDE del ZIP de prueba y la P4 de Waveshare: la IA formateó la zona de packs (con el sí de la persona), puso `SQLite=8`,
reinició, grabó `Stdlib` y `SQLite` (565 KB con la poda) y ejecutó un proyecto suyo (SQL, ORM y DAO) con la base en la flash
y en la SD: los datos siguen entre ejecuciones (4 arranques, 56 lecturas) y los dos ficheros, bajados, están enteros
(`integrity_check`); una transacción de 100 lecturas, 1005 ms en la flash y 86 en la SD. Lo que encontró: `#896`, `#897`,
`#898` y, al arreglarlas, `#899`. La placa, como estaba (`SQLite=4` y el pack de la GUI).

**La prueba final** (25-nov por la tarde; la lanzó Eduardo, en una sesión nueva, con el ZIP de prueba y la P4 de Waveshare): los
seis puntos, hechos, en un cuarto de hora (su informe, `C:\tmp\prueba_Ia\v85\INFORME.md`). El inventario, en dos vueltas de
compilación; el termostato, a la primera; en JC, escrito como Java, seis vueltas; el proyecto de varios módulos, con su sensor
simulado, su hilo, sus `native` y su `.win`, en tres, con cuatro pruebas bien en las dos VMs; los pines, preguntados a la placa; y
la base de datos en la P4, con SQL y con el ORM, con los datos que siguen tras reiniciarla (el pack ya estaba: grabarlo no lo
hizo). *«Los mensajes del compilador son lo mejor: casi siempre dicen la forma correcta, y `bp api` evita inventarse métodos.»* Lo
que le costó: el formulario `.win`, `bpdevices` y el I2C de la placa. Lo que encontró, abajo: de `#903` a `#906` y `#908`; y al
comprobarlo, `#902` —la placa se reiniciaba—, `#907`, `#909`, `#910` y `#911`. Dos cosas las diagnosticó mal: el `/lib/I2c.mod`
«viejo» que borró y el escaneo que no veía a nadie eran lo mismo, una imagen anterior a la instalación (`#907`). **La red**, VERDE
(16:58, con todo): la paridad, 221 de 221; MOD8, 212 y los 9 de siempre; dos workers, 221; las pruebas de C, 117; el sim, 16; la
sombra, 15; el estrés; y los fragmentos de los documentos, 0 FALLO.

#### ✅ `#852` — H1.1: `Gui.__guiClick` desde `Main`, con el lazo de `Gui.start()` en marcha, se pierde sin ventana (abierta el 22-nov · F-1 del análisis · **CERRADA el 22-nov**, `333c8f0d`: el error que dice qué hacer)

El caso, `verificacion/sonda-gui/ClickT.bp` del análisis: el manejador del botón suscrito, `Gui.start()`, 100 ms, el clic
desde `Main`, 300 ms, `Gui.stop()` y `Gui.join()` (los casos C, D y E). **Medido aquí el 22-nov** (el C): miVM con su
ventana de Swing, `CLICK recibido` 3 de 3; miVM sin ventana (`-Djava.awt.headless=true`), nada, 6 de 6; la VM-C de host,
nada, 6 de 6; y según el análisis, el micro simulado, tampoco. Con el clic antes de `Gui.run()` (los casos A y B), llega
en todas. El análisis lo daba por la VM Java frente a la C; es con ventana o sin ella: en el PC, con el IDE, llega; en la
placa, no. Y se pierde sin decir nada. El mecanismo, sin mirar (acotar antes de tocar).
- **Cuál tiene razón:** decide Eduardo (lo natural: que llegue).
- **Hecho cuando:** `ClickT.bp` y `ClickE.bp`, los casos A–E, dan la misma salida en miVM con ventana y sin ella, en la
  VM-C y en el micro simulado; y el caso, en la red.
- **Acotada (22-nov, por la tarde): no es un fallo de una VM, es la regla del lazo sin pantalla.** `__guiRunOnce()`
  devuelve -1, «no queda nada, sal», cuando en su pasada no ha atendido nada y no quedan eventos de BP en la cola
  (`builtins.c`, `GUI_RUN_ONCE`; en miVM, `guiEventLoopOnce`, donde sin ventana el cierre llega en la primera pasada), y
  entonces el hilo de la GUI (`HiloGui`, en `Gui.bp`) acaba. Con ventana, o con el panel de una placa, no devuelve -1
  mientras siga abierta. Sin pantalla, pues, el lazo que arranca `Gui.start()` termina en cuanto no le queda trabajo, y un
  clic que llega después se queda en la cola sin que nadie lo atienda, y sin decir nada. **Medido** (`ClickF` y `ClickG`:
  el clic justo tras `start()` y 100 ms después): justo después, llega en todas (miVM sin ventana y la VM-C, 3 de 3; la
  P4, 2 de 2); 100 ms después, se pierde sin pantalla (miVM sin ventana y la VM-C, 0 de 3) y llega con ella (miVM con
  ventana, 3 de 3; la P4, 2 de 2). La paridad que importa, el PC con ventana frente a la placa, se cumple; lo distinto es
  el modo sin pantalla, que es el de las pruebas.
- **Y esa regla es a propósito** (`#324`, `#462`, `samples/GuiEvSpike.bp`): sin pantalla, `Gui.run()` atiende lo que hay
  en la cola y vuelve, y por eso un programa con GUI acaba en la red. Es el patrón de los cinco programas que inyectan
  clics (`GuiClickDemo`, `GuiEvSpike`, `GuiGcRootQ`, `GuiRotDemo` y `FormEv`): el clic y, después, `Gui.run()`
  («verificable headless»). Los ocho que usan `Gui.start()` llaman todos a `Gui.stop()`.
- **Las dos salidas, para Eduardo:** **A, que llegue**: con `start()`, el lazo vive hasta `stop()` también sin pantalla
  (`run()`, como hoy); pide distinguir «sin pantalla» de «la cerró el usuario», que hoy dan las dos -1; una prueba así
  depende de esperas (`sleep`), y sin pantalla un `start()` sin `stop()` ya no acaba. **B, la regla de hoy, pero no en
  silencio**: un clic inyectado con el lazo ya acabado da un error que dice qué hacer, y la guía enseña el patrón (el clic
  y `Gui.run()`), sin esperas y siempre igual. Recomendada, B.
- **22-nov, decidido** (Eduardo: *«OK, B»*): la regla de hoy, pero sin silencio. Con eso, el «hecho cuando» de arriba
  cambia: sin pantalla, el clic de después da el error, igual en las dos VMs; con pantalla, llega.
- **Hecho (22-nov, la segunda tanda de V9; `333c8f0d`; la red, VERDE: paridad 218, MOD8 210 + 8 SKIP, dos workers 218):** en `Gui.bp`, el hilo de la GUI apunta que su lazo acabó (`HiloGui.haAcabado`), y `__guiClick` y
  `__guiChange`, antes de inyectar, miran con `exigirLazo` que el lazo de `start()` no haya acabado; si acabó, un
  `RuntimeError` que dice qué hacer: «Gui.__guiClick: el lazo de la GUI acabó; sin pantalla, el clic va antes de
  Gui.run()». Corto a propósito: la VM-C guarda 90 bytes del mensaje de una excepción no atrapada (`exceptions.c`,
  `%.90s`), y es ese el que llega al IDE desde la placa (85 y 88 bytes; la primera versión, más larga, salía cortada antes
  de decir qué hacer). Antes de `start()` o de `run()` —o tras `join()`—, o con el lazo en marcha, el evento se encola
  como siempre. Por eso los dos dejan de ser un builtin a secas (el builtin, en `clicSintetico` y `cambioSintetico`); lo
  que ya estaba compilado lleva el builtin dentro y sigue como antes, sin la comprobación. La guía, en los dos idiomas
  (§18.4 y §24.1): qué hacen `run()` y `start()` sin pantalla, y dónde va un clic de prueba. Y en la red,
  `samples/GuiLazoAcabado.bp`: el patrón, el error y, tras `join()`, el patrón otra vez.
- **Verificado:** la misma salida en las dos VMs en `GuiLazoAcabado`, `ClickF` y `ClickG`; los cinco que inyectan clics
  (`GuiClickDemo`, `GuiEvSpike`, `GuiGcRootQ`, `GuiRotDemo` y `FormEv`), iguales en las dos y sin el error; los casos del
  análisis: en `ClickT`, A y B atienden el clic y C, D y E dan el error, en las dos, y `ClickE` (el clic antes de
  `start()`), 3 de 3 en las dos; la stdlib, rehecha con su proyecto (cambian `Gui.mod` y `Stdlib.mod`), y su pack, igual
  byte a byte a los 35 `.mod`; los fragmentos de las dos guías, 0 FALLO. En una placa con panel el lazo no acaba, y el
  clic de después llega (la P4, 2 de 2): allí la comprobación no salta.
- **En placa (22-nov, con `#781`):** la P4 lleva ya el `Stdlib.pack` nuevo, con este `Gui.mod`; su tanda, con la GUI
  (`GuiWinJson` IDÉNTICO, `GuiShot` sin petar), bien (`compat/informes/tanda_v9_22nov.md`).

#### ✅ `#853` — H1.2: lo que la documentación de la 8.1 manda teclear no está en su ZIP (abierta el 22-nov · F-3, F-4, M-1 y H-002 del análisis · **CERRADA el 23-nov**, `25bf267` y `6fa06ba` en `toolchain`, `1ae25d98`; probado por Eduardo con el IDE del ZIP de prueba: *«OK, probado el IDE con la VM-Java, la VM-C y con una placa, todo OK»*)

- **Los comandos:** nueve páginas de `docs/` (la chuleta, el manual, la referencia, JC y la base de datos; la chuleta,
  sólo en español) enseñan `java -jar basicplus-frontend.jar …` (19 veces) y `java -jar bpgenvm.jar …` (11); el ZIP trae
  `BpIde-8.1.jar`, `bpide.bat` y `bin/bpvm-sim.exe`. Funciona, sin estar dicho: el jar del IDE lleva los dos,
  `java -cp BpIde-8.1.jar basicplus.frontend.Main …` y `… edu.bpgenvm.Main …`.
- **La GUI:** `gui.html` §23.2 manda `bpgenvm-c MiApp.mod` y §23.5 `shot2png.py`; el ZIP no trae ninguno. Y «Run Window
  (VM-C)» del IDE busca, subiendo desde el `.bp`, una carpeta `bpgenvm-c` con `build/bpgenvm-c.exe` (`FrmMain.java:2395`):
  con sólo el ZIP no la encuentra nunca («compílala con `make LVGL=1`»).
- **Lo propuesto:** lanzadores (`.bat`, y `.sh`) del compilador y de la VM sobre el jar del IDE —y con ellos deja de
  importar H-002: `bpgenvm-1.0.jar` suelto pide `lib/pack-1.0.jar` al lado—; la VM-C de host con LVGL en `bin/`, y «Run
  Window» buscándola allí; el conversor de capturas (hoy `shot2png.py`, en Python, que el usuario del ZIP puede no tener);
  y la documentación diciendo esos nombres. **Los nombres** (`bpc` y `bpvm`, o uno solo, `bp build|run`): decide Eduardo.
- Es un fallo de lo publicado: entra en la próxima publicación (un parche antes, sólo si Eduardo lo pide).
- **Hecho cuando:** desde el ZIP recién descomprimido, los comandos de la chuleta compilan y ejecutan `samples/blink.bp`;
  «Run Window» ejecuta una GUI; y una captura pasa a PNG, por línea de órdenes, como dice la guía.
- **Decidido (Eduardo, 23-nov):** los nombres, *«Uno: `bp`, con órdenes»*; y lo de todas las opciones, *«`bp frontend …`
  y `bp vm …`»*.
- **Hecho** (`25bf267` y `6fa06ba` en `toolchain`; el ZIP y la documentación, en BasicPlus):
  - **`bp`** (`basicplus.bp.Bp`, en el jar del compilador y en el del IDE): `bp build`; `bp run [--c] [opciones de la
    VM]` (compila si hace falta, con la salida del compilador sólo si falla; sale con el código del programa, y con 2
    si no compila); `bp png` (`shot2png.py` en Java, `CapturaPng`); `bp frontend` y `bp vm` (el compilador y la VM Java
    con todas sus opciones); `bp help`. La stdlib, la del `BpVM.cfg` y, sin ninguno, la de la instalación (el respaldo
    de `#867`, ahora en `basicplus.bp.Instalacion`, para el IDE y para `bp`).
  - **El ZIP:** `bp.bat` (en UTF-8 mientras dura, y la página de la consola, como estaba) y `bp` para bash, de
    plantillas en `scripts/zip/`; en `bin/`, la VM-C con ventana (`make LVGL=1`, con el guardián del simulado); «Run
    Window», con ella y con la stdlib del cfg que manda para el fuente; y el empaquetador comprueba `bp run` con las dos
    VMs desde una carpeta sin cfg. Y una red de seguridad que no estaba: **un ZIP publicado no se pisa** (su `.sha256`
    en git); uno de prueba, con `MONTAR_ETIQUETA`.
  - **La documentación:** la chuleta, el manual, la referencia (§16, con `bp` delante y `bp frontend`/`bp vm`), JC, la
    base de datos, la guía gráfica (§23.2 y §23.5) y la del IDE, en las dos lenguas; los README (un paso 4, `bp run`);
    `SHOT_FORMAT.md` y `PUBLICAR.md` (la VM-C con ventana, y la etiqueta de prueba). `doc_frags`, 0 FALLO.
- **Probado** (el ZIP de prueba, `dist/Micro32-Suite-8.1-prueba-win`, desde una carpeta sin cfg; el de la 8.1, intacto):
  `bp build` y `bp run` de `blink` con las dos VMs, por `bp.bat` (PowerShell, y `cmd` en la página 850: vuelve a 850) y
  por `bp` (bash); los códigos (un error sin atrapar, 1; uno de compilación, 2); un proyecto; `bp frontend` y `bp vm`
  (también `-d` y `--escribir-jc`); `GuiShot` con `bp run --c --no-screen` y `bp png` (el PNG, idéntico al de
  `shot2png.py`, y mirado); 17 capturas de las placas, idénticas byte a byte; y «Run Window» por su comando, con la
  ventana sin enseñar: la VM-C de `bin/`, la stdlib de la instalación, código 0. La batería del IDE, igual.
- **Visto por Eduardo** (23-nov), con el IDE del ZIP de prueba: Run con la VM Java, Run Window con la VM-C y Run on
  Device con una placa, *«todo OK»*. `bp`, por `bp.bat` en PowerShell y en `cmd`, y por `bp` en bash (arriba).
- **Visto de paso, para `#855`:** cada VM añade a la salida sus propias líneas (`config: …`, `[miVM] …`, `[bpvm-c]
  dep …`), así que la de las dos no coincide aunque el programa imprima lo mismo; y la traza de la VM Java, por línea
  de órdenes, sale en crudo (`ThrowSinAtrapar+91`), sin la línea del fuente.

#### ✅ `#854` — H1.3: una guía para IA (`AGENTS.md`) en el ZIP y en cada proyecto nuevo (abierta el 22-nov · M-2 del análisis · **CERRADA el 23-nov**, `e250277` en `toolchain` y `97c683fa`, con la prueba de verdad de Eduardo: una IA sin contexto, tres programas que compilaron a la primera)

La chuleta en Markdown, los comandos de compilar y ejecutar (los de `#853`), dónde está la API (`bpstdlib/*.bp`) y los
ejemplos (`samples/`), y **las trampas** de quien viene de Java o de C# —las cuatro de la sonda 1: `length()` y no
`size()`; sin `Map<K,V>`, `Collections.stringMap()`; un número en un `Object`, en su caja, `Integer(5)`; las cadenas, sin
métodos, `upper(s)` y `strlen(s)`— y las de JC. En la primera línea, que no es el BASIC-PLUS de DEC ni Visual Basic. El
borrador, `especificacion/AGENTS-borrador.md`, con sólo hechos comprobados; se repasa contra el código al escribirla (lo
del clic cambia con `#852`, y los comandos con `#853`). En los dos idiomas, como el README. Y «New Project» del IDE la
deja en la carpeta del proyecto, donde una IA la encuentra sola.
- **Visto otra vez, en la prueba de verdad del H2.3** (22-nov): la IA sacó `List` de `samples/ListGets.bp` y probó
  `length()` a ciegas («No encontré ningún ejemplo de `length()` aplicado a una lista»): la primera trampa. Y el
  servidor de la IA del IDE (H2.3) le dice que la documentación está «en la carpeta docs de la instalación», sin la
  ruta. Propuesto: cuando esta guía exista, que esas instrucciones la nombren, con su ruta.
- **Hecho cuando:** está en la raíz del ZIP, y un proyecto creado con el IDE la lleva.
- **Decidido (Eduardo, 23-nov):** la lengua, *«Sólo inglés»* (una copia: la lee una IA). Y el formato, por la
  documentación de Claude Code («memory»): lee `AGENTS.md` sólo si no hay ningún `CLAUDE.md` en la carpeta de trabajo
  ni por encima, así que junto a la guía va un `CLAUDE.md` de una línea, `@AGENTS.md` (un proyecto dentro de
  `C:\lenguajes\pm` heredaría si no el `CLAUDE.md` del repositorio, la guía de quien DESARROLLA BasicPlus).
- **El borrador, comprobado** (`notas/V9_H1_ia.md`): las órdenes, ya las de `bp`; la tabla de trampas de BP, ejecutada
  en las dos VMs (también lo virtual: `a.habla()` por una referencia de la base llama al de la hija); la de JC, con el
  mismo programa traducido por el compilador y un `@Override` que no compila; la GUI, con una captura. **Corregido:** el
  `°` SÍ se pinta con la fuente por defecto (las tildes y la `ñ`, no); la chuleta va SÓLO en la web (criterio de
  Eduardo, 6-ago), así que la guía la nombra por su URL; y `docs/BpBuild.example`, que la referencia nombra, no iba en
  el ZIP (un resto de `#853`). Una fila que añadí sin comprobar (`catch (Exception e)` → `RuntimeError`), quitada:
  `Exception` existe.
- **Hecho** (`e250277` en `toolchain`; la plantilla y el ZIP, en BasicPlus): la guía, `scripts/zip/AGENTS.md`, con
  `@INSTALACION@` donde va la ruta de la instalación; en la raíz del ZIP, con las rutas relativas, y su `CLAUDE.md`; en
  cada proyecto nuevo y en la carpeta de la IA al encender su servidor (`GuiaIa`: la plantilla viaja en el jar, el pom
  la copia como el manual; lo que falte, sin pisar nada); y las instrucciones del servidor la nombran («ANTES DE
  ESCRIBIR BasicPlus, lee la guía para IA…»). Y `docs/BpBuild.example`, al ZIP.
- **Probado:** el ZIP de prueba lleva `AGENTS.md` (rutas relativas) y `CLAUDE.md`; un proyecto nuevo, los dos, con la
  ruta de la instalación y sin marcas por poner; con un `CLAUDE.md` propio, sólo `AGENTS.md`; otra vez, nada; las
  instrucciones, con la guía. La batería del IDE, igual.
- **La prueba de verdad, bien** (23-nov; el informe, `C:\tmp\prueba_Ia\v81\INFORME-prueba-IA-8.1.md`): Claude Code, sin
  conocer BasicPlus, con el ZIP de prueba, `bp` y el servidor del IDE, escribió tres programas (`Hola`, una lista de
  nombres y la misma en una GUI que se prueba sola: el árbol, un clic, la captura) que **compilaron a la primera**, sin
  leer el código del toolchain (el día antes, sin la guía, tuvo que leer `ServidorIa.java`); en la VM Java, la VM-C, la
  ventana de la VM-C, la Pico 2, el micro simulado y la P4, con la misma salida byte a byte. De la guía: *«La tabla de
  trampas … evitó errores»*, y la sección de la GUI basta para una prueba que se comprueba sola. Lo que echó en falta,
  añadido: el tamaño de la pantalla según dónde corre, cómo bajar la captura de una placa, y qué hacer con una librería
  de la placa anterior a la instalación (`#871`). Y sus otros hallazgos, en sus fichas: `#869`, `#871`, `#872`, `#873` y
  `#855`.
- **Decidido y hecho (Eduardo, 23-nov): `bp` también en la raíz del repositorio** (*«Sí, en la raíz del
  repositorio»*): en el repositorio, la raíz de la «instalación» es `C:\lenguajes\pm`, y la guía de un proyecto hecho
  con su IDE nombraba un `bp.bat` que no estaba. `bp.bat` y `bp`, como los del ZIP pero sobre el jar del compilador
  (`toolchain/lexer-java/target/basicplus-frontend.jar`, de nombre fijo); en `.gitattributes`, sus finales de línea
  (el `.bat` CRLF, el de bash LF); y en `CLAUDE.md`, una línea. Probados los dos (y la consola vuelve a 850).

#### ✅ `#855` — H1.4: las VMs, para que las conduzca un programa: sin ventana, la salida del programa sola, la traza con su línea y `--help` (abierta el 22-nov · F-2, F-5, M-7 y M-8 del análisis · hecha el 23-nov, con lo de «Hecho cuando» cumplido; vista por Eduardo el mismo día —la traza, dos veces en el IDE: arreglado, `bf659ec` en `toolchain`—; por decidir, lo de `ERROR DE LINK`)

- **(a) miVM sin ventana, `--no-screen`**, el nombre de la VM-C y del micro simulado: hoy, sólo
  `-Djava.awt.headless=true`; con escritorio, abre su ventana y `Gui.run()` espera a que la cierren, y un proceso
  automático se cuelga.
- **(b) La salida del programa, sola:** cada VM escribe en el stdout líneas suyas, y distintas —miVM
  `=== INICIANDO EJECUCIÓN DE LA VM ===` y `heapStart=…`; la VM-C `=== INICIANDO EJECUCION DE LA VM-C ===`—: sin
  filtrar, `miVM X.mod > a` y `VM-C X.mod > b` nunca dan el mismo fichero —tampoco el gesto de paridad de `CLAUDE.md`;
  la red sí las filtra (`compat.sh`, `mezcla.py`…)—. Una opción, o llevarlas al stderr: antes, contar los consumidores
  (la red, el IDE, la tanda). Es la regla de oro, al alcance del usuario.
- **(c) La traza de un error sin capturar, con fichero y línea:** hoy, en las dos y al stderr,
  `=== traza: Rompe+122 Rompe+39 ===`, con el `.dbg` al lado. El IDE ya la traduce (`TrazaError`, `#582`, `#788`); la
  VM-C es device puro, sin `.dbg`: la traducción, del lado del host, nunca en el firmware.
- **(d) `--help`:** miVM lo tiene; la VM-C de host y el micro simulado contestan `Argumento desconocido: --help`, y el
  compilador lo toma por un fichero («No se encuentra el archivo: …\--help»).
- **Hecho cuando:** miVM con `--no-screen` no abre ventana en un escritorio; con (b), los dos ficheros, idénticos sin
  filtrar en el corpus de paridad; `Rompe.bp` da fichero, línea y función en las dos VMs del PC; y `--help` imprime las
  opciones y sale con 0 en las cuatro herramientas.
- **Visto de paso** (23-nov, con `bp`, `#853`, y en la prueba de la IA del H1.3, su punto 6): la línea de la VM-C
  «[bpvm] pila: el main llegó a N de M B» sale partida entre la salida del programa, en los números («…llegó a 128 de
  La lista tiene 4 nombres: … 16384  4. Pedro / B»; y ayer, «[bpvmBlink terminado … ] hilos: …»), aunque `diag_stderr`
  la escribe en una sola llamada (`fprintf(stderr, "%s\n", …)`): hay que mirar quién la escribe a trozos. Con los dos
  flujos separados, salen limpias. Y la traza de la VM Java por línea de órdenes sale en crudo (`ThrowSinAtrapar+91`).
- **El análisis** (23-nov, `notas/V9_H1_ia.md`, «H1.4»): lo medido en las dos VMs, los lectores de sus líneas propias
  (siete filtros que las tiran; sólo `VmTestSupport`, las pruebas de miVM, las usa de marcas; nadie saca el estado de la
  del FIN) y la causa de la línea partida, medida (abajo).
- **Decidido (Eduardo, 23-nov):** (b) *«En las VM la salida estándar tal cual, y la salida de error también, sin
  cambios. Es el IDE el que puede añadir los mensajes de compilación, el Inicio y Fin de ejecución y la salida del
  programa. De esta forma la IA puede leer la salida del programa tal cual, sin mensajes adicionales.»* Precisado con
  él: las VMs dejan de escribir `=== INICIANDO…`, `=== FIN…`, `config:` y `heapStart=` en la salida estándar (sólo lo
  que imprime el programa); la de errores, *«Como hoy»* (sus diagnósticos, y el error sin atrapar con su traza; `config:`
  pasa ahí, como un diagnóstico más); el inicio y el fin, el IDE en su consola; `bp run` no añade nada. (c) *«Un
  traductor, en Java»*: uno, en la VM Java, con el fichero, la línea y la función; lo usan miVM (tiene el `.dbg`), `bp`
  (la de la VM-C, que sigue sin `.dbg`, como en la placa) y el IDE.
- **La línea partida, medida:** un programa de prueba con dos hilos como la VM-C de host (stdout y stderr sin búfer),
  a la misma tubería: 2600-2800 líneas partidas de 6000; con una sola escritura por línea en los dos lados, o con búfer
  y un `fflush` por línea, 0. Sin búfer, la C de Windows escribe un `fprintf` o un `fwrite` a trozos cuando la salida
  es una tubería (`bp`, el IDE, una IA), y la salida del programa la escribe otro hilo (`io`).
- **Hecho** (23-nov; `a3f9e8d` en `toolchain`, `8a57ccf` en `runtime`, y los `.dbg` de la stdlib):
  - (a) La VM Java, `--no-screen` (el modo sin pantalla de Java, puesto antes de cargar nada de AWT).
  - (b) Las dos VMs dejan de escribir en su salida estándar `=== INICIANDO …`, `=== FIN …`, `config:` y `heapStart=`;
    `config:` y `heapStart=` pasan a la de errores (`[miVM] …`), y también, en la VM-C, `GC DESACTIVADO`, `[packs] …` y
    el aviso de SMP; en la VM Java, `project:`. Las demos de la VM Java (`Main*`) ponen ellas las marcas de inicio y fin
    alrededor de `vm.run()` (`Demos.corre`): `VmTestSupport`, que las usa, no cambia. El inicio y el fin, el IDE: ya los
    pone en todos los caminos (`== ejecutando X ==` … `== fin ==`, `== ventana: X ==` … `== ventana cerrada (exit N) ==`).
  - (c) El traductor, `edu.bpgenvm.vm.debug.Traza` (de `TrazaError`, con la función): la VM Java lo usa al escribir su
    traza; `bp run --c` pasa por él la salida de errores de la VM-C (byte a byte; debajo de la traza, sus líneas); el
    IDE (`TrazaError`), por dentro. **Y un fallo de paso:** el `.dbg` sólo listaba las funciones con parámetros o
    locales (`ModWriter`: `if (!vars.isEmpty())`), y en una sin ninguna la búsqueda daba la ANTERIOR («IdeFalla.bp:11
    (paso)» en `Main`; y el depurador, parado en ella, habría enseñado las locales de la otra). Ahora las lista todas.
    Los `.mod`, iguales byte a byte (la stdlib rehecha: 35 de 35); sus 35 `.dbg`, al día (191 funciones más y 5
    cabeceras `vars`; nada quitado).
  - (d) `--help` (y `-h`) en la VM-C de host, el micro simulado y el compilador: a la salida estándar, con 0. Los usos,
    con las opciones de verdad (el del compilador no nombraba `--compile` ni `--backend`; el de la VM-C, 5 de sus 17).
  - La línea partida: la VM-C de host, con búfer y un `fflush` por línea (`bpvm_io.c`, en el camino del PC).
  - La guía para IA, el manual (la traza), la referencia §16 y el gesto de paridad de `CLAUDE.md` (sólo el stdout),
    al día.
- **Probado:** `hello`, `Rompe`, un método que lanza por una referencia de la base y un error dentro de la stdlib: la
  salida estándar de las dos VMs, idéntica byte a byte sin filtrar; la traza, «en Lanza.bp:20 (Perro.habla)»,
  «llamado desde Lanza.bp:25 (cuenta)»… y «en Core.bp:692 (List.fuera)», igual por `bp run` y `bp run --c`. La VM-C, 20
  vueltas de 2000 líneas a una tubería: antes 18 946 líneas partidas, ahora 0. `--help`, las cuatro con 0. La VM Java
  con `--no-screen`: `GuiShot` acaba solo (1 s), sin ventana. Las suites: miVM 69, el compilador 408; y
  `TrazaVmLocalSmoke`, con la función. **La red, VERDE** (20:43): paridad 219, MOD8 210 + los 9 SKIP declarados, dos
  workers 219, las pruebas de C 117/117, la cápsula, la norma 9/9, el sim 16/16, la sombra 15/15, el estrés, `packs-abi`
  y la stdlib embebida; las cuentas, las de la red anterior. **Y sin su filtro** (una copia de `compat.sh` que no quita
  las líneas de las VMs): la paridad, 219 de 219: las dos salidas estándar, iguales sin filtrar en todo el corpus. La
  batería del IDE (`ComandosSmoke`, `TrazaVmLocalSmoke`, `VmJavaRunnerSmoke`), bien.
- **`=== ERROR DE LINK: … ===`, por la salida de errores desde el 25-nov** (Eduardo, de lo que quedaba de la IA: *«hacemos
  todo lo que propones»*): en las dos VMs del PC, como lo demás que no imprime el programa. La red lo sigue comparando
  (`compat.sh`, `run_vm`; `mezcla.py`): `check-norma`, 9/9. Los rechazos de versión siguen por OUTPUT, que es también como
  salen en las placas.
- **Visto por Eduardo** (23-nov, en el IDE, con un programa que falla en un módulo importado): la traza, con su
  función, salía **dos veces** en la consola: la traducía la VM Java, desde (c), y el IDE también, con la que le llega
  en el EXITED (`TrazaDeLaVmLocal`); la de la VM, con `[vm]` delante. **Arreglo** (`bf659ec` en `toolchain`): la VM la
  traduce sólo sin nadie conectado (`bp run`, o lanzada a mano); con un cliente (el IDE), la traduce él, como antes de
  `#855`. Probado: en el IDE, una vez; con `bp run`, una vez; `TrazaVmLocalSmoke`, bien. Esa prueba no lo veía: mira
  la traza que pone el IDE, no la salida de errores de la VM.
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*).

#### ✅ `#856` — H1.5: los diagnósticos del compilador, para que los lea una máquina (abierta el 22-nov · M-4, M-5 y M-6 del análisis · **CERRADA el 23-nov**, `88041db` en `toolchain` y `be0311be`; probada por Eduardo en el IDE: el error de un módulo importado con su fichero delante, y el doble clic que lo abre, *«la primera parte salió bien»*)

- **(a) `fichero:línea:col: error: mensaje`:** hoy `[45:24] error semántico: …`, y el fichero sólo en la cabecera
  (`=== Procesando`).
- **(b) Un `--quiet` que lo sea:** hoy sólo apaga el AST y los tokens (`Main.java:446`); siguen la cabecera,
  `>>> compile`, `=== Procesando`, las interfaces cargadas y el resumen.
- **(c) La salida en UTF-8, como las VMs:** hoy, la de la plataforma; en Windows, cp1252, y «Diagnósticos» sale roto en
  una consola UTF-8 (el rodeo, `-Dfile.encoding=UTF-8`).
- **Cuidado:** el IDE lee esos errores para marcar el editor, la red y `compara_mods` los comparan, y los samples de
  error llevan su texto esperado: (a), mejor como una opción, o cambiándolo a la vez en todos sus lectores (contarlos
  antes: la lección de `#542`).
- **Hecho cuando:** en un proyecto de dos módulos, cada error dice su fichero; sin errores, `--quiet` no imprime nada; y
  los acentos se leen bien en una consola UTF-8, sin opciones de Java.
- **El análisis** (23-nov, `notas/V9_H1_ia.md`, «H1.5»), medido con dos módulos (`App` importa `Lib`). **Un fallo:** los
  errores SEMÁNTICOS de un módulo importado no se escriben: con el error en `Lib`, compilando `App` (fichero, proyecto,
  `bp build` o `bp run`) sólo sale «compilación abortada por errores semánticos en Lib.bp», sin el error
  (`printSemantics`, sólo para el módulo raíz). Los lectores del formato, contados: el IDE (`ERROR_RE`, que además pone
  cada error en el fichero de la pestaña activa), `doc_frags.py` y `samples_sweep.py`; no les afecta a `h13-errores.sh`
  ni a las pruebas del compilador. `--quiet` no lo usa nadie. La salida, en cp1252.
- **Decidido (Eduardo, 23-nov):** (a) *«El fichero delante, siempre»* (`App.bp:7:15: error semántico: …`, la forma de
  gcc; sus lectores, a la vez); (b) *«Sólo los errores, y bp lo usa»* (con `--quiet`, los errores y avisos y la línea
  «compilación abortada…»; si compila, nada; `bp build`, bien, sólo «compilado: out/X.mod»). El fallo y (c), sin
  decisión: los errores de todos los módulos, y la salida en UTF-8.
- **Hecho** (23-nov; `88041db` en `toolchain`):
  - **El fallo:** los diagnósticos semánticos de un módulo importado salen cuando no compila (sus errores, y con ellos
    sus avisos); si compila, no (sus avisos no se veían, y el de «no define main» lo da toda librería: con él, cada
    compilación correcta lo repetiría y `--quiet` no callaría nunca).
  - **(a)** Cada error y cada aviso (léxico, sintáctico o semántico), con su fichero delante: `App.bp:7:15: error
    semántico: …`; la ruta, desde donde se compila si está dentro, y si no entera. El texto de los diagnósticos (su
    `toString`) no cambia. Sus lectores, a la vez: el IDE (`ERROR_RE`; cada error en SU fichero —`CompileError` lleva su
    ruta—, el doble clic abre ese fichero, y la IA recibe la `ruta` en «compilar»), `doc_frags.py` (su `RE_ERR` y su
    `RE_POS`, la línea de cada error: sin ella, 10 FALLO), `samples_sweep.py` y lo que enseña `h13-errores.sh`. Y cuatro
    pruebas del compilador que capturaban su salida y buscaban `[L:C]` (en el recuento del análisis se dieron por pruebas
    de objetos: no lo eran).
  - **(b)** `--quiet`: por la salida estándar, sólo los diagnósticos y los avisos (un canal propio, `Main.diag()`, por
    el que van también los avisos que salían por la estándar: imports omitidos, la copia de un módulo de la stdlib, el
    proyecto, los packs…); lo demás se calla (`callaLoDemas`). La de errores, como siempre. `bp build` y `bp run`
    compilan así; `bp build`, si compila, sólo «compilado: out/X.mod».
  - **(c)** El compilador escribe en UTF-8 (`Main.main`, como la VM Java).
  - Su uso (`--help`), la guía para IA, la referencia §16 y la guía del IDE §4, en las dos lenguas.
- **Probado:** con dos módulos (fichero y proyecto): el error de `Lib`, que no salía, «src\Lib.bp:5:16: error semántico:
  identificador no resuelto: 'dos'»; el de `App`, «App.bp:7:15: …»; uno de sintaxis, «Sint.bp:4:3: error sintáctico:
  …». `--quiet`: con todo bien, 0 líneas en las dos salidas; con el error, el error, su aviso y «compilación abortada…».
  `bp build` y `bp run`, igual. Los bytes, UTF-8 («semántico», `c3 a1`). El IDE, con la ventana sin enseñar: «compilar»
  da el error de `Lib.bp` con su fichero, su ruta y su línea, y el de `App.bp` con el suyo. Las pruebas del compilador,
  408/408; `h13-errores`, 151/151; `doc_frags`, 0 FALLO (377 de BP y 80 de JC); `samples_sweep`, 416/416. **La red,
  VERDE** (20:55), con las cuentas de la anterior (paridad 219, MOD8 210 + 9 SKIP declarados, dos workers 219, las pruebas
  de C, la norma 9/9, el sim 16/16, la sombra 15/15…). La batería del IDE, bien.

#### ✅ `#857` — H1.6: el cable, por línea de órdenes, contra la placa y el micro simulado (abierta el 22-nov · M-14 y M-15 del análisis · **CERRADA el 23-nov**, `675f11e` en `toolchain` y `b79c4a13`, sin `pack` —`#875`—; la subida del IDE, ya en la clase común, probada por Eduardo con la P4: la primera vez, el programa y su dependencia; la segunda, nada)

Subir y ejecutar un `.mod` recogiendo su salida y su código de salida, listar, bajar un fichero (una captura), parar y
grabar un pack; contra la placa (serie o red) y contra el micro simulado, al que arranca y para él solo, como `SimRunner`
en el IDE. Hoy el único cliente que va en el ZIP es el IDE (`BpvmClient`); en el repositorio están
`bpgenvm-c/tools/wire_serie.py` (el de la tanda) y los smokes, fuera del ZIP; la sonda 2 se escribió uno de 109 líneas
(`verificacion/sonda-gui/bpwire.py`) y le bastó para subir, ejecutar y bajar una captura del micro simulado. Sobre qué
—`BpvmClient`, en Java, que el usuario del ZIP ya tiene, o `wire_serie.py`, en Python, el probado con las placas—, al
analizarla. Es el suelo del H2 (`#728`).
- **Hecho cuando:** un comando ejecuta un `.mod` en el micro simulado sin lanzar nada antes, imprime su salida y devuelve
  su código; otro baja un fichero; y lo mismo, contra una placa.
- **El análisis** (23-nov, `notas/V9_H1_ia.md`, «H1.6»): en el IDE, el cable (`BpvmClient`, `Backend`), la subida antes
  de ejecutar (`PicoExplorer.uploadAndRun`, unas 350 líneas atadas a la ventana; la regla de `#624`, ya en el compilador)
  y `SimRunner`; `wire_serie.py`, un cliente de diagnóstico en Python, sin la subida y fuera del ZIP.
- **Decidido (Eduardo, 23-nov):** *«Java, en bp, sobre lo del IDE»* (`bp run --placa=COM22 X.bp`, `bp run --sim X.bp`,
  `bp placa <puerto|ip|sim> ls|get|stop|pack`); la subida, *«Sacarla a una clase común»* (la misma lógica, sin cambiar lo
  que hace, para el IDE y `bp`: un sitio, la lección de `#463`); el micro simulado, *«El mismo del IDE»* (su
  configuración y su carpeta; si el IDE lo tiene en marcha, ése; si no, `bp` lo arranca y lo para al acabar).
- **Hecho** (23-nov; `675f11e` en `toolchain`):
  - **La subida, en una clase común** (`Despliegue`): lo que hacía `PicoExplorer.uploadAndRun` antes de ejecutar —el
    LIST, cada dependencia con su STAT por nombre y la regla de `#466` y `#624`, sus `.mdn`, los recursos, el principal y
    su `.mdn`, los huérfanos de un proyecto—, tal cual y sin la ventana: sus mensajes, a quien la llama. Con ella, lo que
    preparaba `FrmMain` (las dependencias, cuáles son de la stdlib, la carpeta del proyecto en la placa y sus recursos).
    El código movido, comparado con el de antes: sólo cambia a dónde van los mensajes. El IDE la usa como antes; `bp`, la
    misma.
  - **`bp run --placa=<COMx|IP> X` y `bp run --sim X`:** compila, sube lo que haga falta, ejecuta y sale con el código
    del programa. Por la salida estándar, sólo lo que imprime el programa (`#855`); por la de errores, lo demás: lo que
    sube, el micro simulado, y con una excepción la traza con sus nombres y la línea del fin. Un proyecto, con su
    carpeta en la placa y sus recursos; uno con `"out": "pack"`, su `.pack`. El argumento, detrás del programa. `--sim`
    es el micro simulado del IDE (`SimRunner`, con sus preferencias y su carpeta): si está en marcha, ése; si no, lo
    arranca y lo para al acabar.
  - **`bp placa <COMx|IP|sim> ls [ruta] | get <ruta> [fichero] | stop | info`.**
  - `bp` lo hace por reflexión sobre `PlacaCli`, del IDE (su jar no ve las clases del IDE). En el ZIP, `bp` va sobre el
    jar del IDE; en el repositorio, `bp.bat` y `bp` llevan los dos jars, y si falta el del IDE, `bp` lo dice y cómo
    construirlo.
  - **Los mensajes, para quien los lee** (cada uno, medido al probar): un puerto ocupado decía «open COM15: errno() ==
    16», y uno que no existe, «open COM99: null» (los da `BpvmClient`: también en el IDE); el micro simulado ocupado por
    otro cliente mandaba a pulsar «Arrancar» en el panel; en el bash de Git, `bp placa COM15 ls /app` no listaba nada,
    sin decir por qué (el bash cambia «/app» por «C:/Program Files/Git/app» antes de que llegue a `java`): ahora lo
    dice, con el remedio (`//app`, que vale también en cmd y PowerShell); el NOT_FOUND de un `get`, con su ruta; y del
    `info` salen las dos claves del cable (`type`, `id`).
  - La guía para IA (una sección nueva: la placa y el micro simulado sin el IDE), la referencia §16 y la guía gráfica
    §23.5 en las dos lenguas, la chuleta y `CLAUDE.md`.
- **Probado** (23-nov), con las cuatro placas conectadas —COM22, la Pico 2 (rp2350a); COM15, la P4; COM6, la C5; COM12,
  la DK2— y con el micro simulado, en el puerto 5199 y con otra carpeta de usuario:
  - `bp run --sim hello.bp`: rc=0 en un segundo, la salida idéntica a la del PC; el simulado arranca y se para solo.
    `Rompe`, con una excepción: rc=1, la traza «en Rompe.bp:8 (Main)» y la línea del fin con ella.
  - En las cuatro placas, `hello.bp`: rc=0, la salida idéntica a la del PC; Core, en su `pack:Stdlib`, no se sube.
    `Rompe` en la P4 y la DK2: rc=1 y su traza. El argumento, en la DK2: «hola mundo», y sin él, el valor por defecto.
  - `bp placa`: `info` en las cuatro; `ls` y `get` (lo bajado, igual a lo local); y `GuiShot` en la P4, ejecutado con
    `bp run --placa=COM15`, su captura bajada con `get` (8243 bytes) y pasada a PNG con `bp png`: la pantalla que es.
  - Un proyecto (`samples/sampleproject`, copiado): `bp run --sim App.bpbuild`, con su dependencia en `/app/proy` y su
    recurso.
  - El IDE, con la ventana sin enseñar, contra el micro simulado: «ejecutar_placa» de un fichero con una dependencia
    suya y otra de la stdlib (sube la suya; Core, idéntico, no); otra vez (no sube nada); un proyecto con su recurso (a
    `/app/proy`); otra vez (nada); y sin el recurso: el huérfano, borrado. Las pruebas del IDE `ComandosSmoke`,
    `TrazaVmLocalSmoke`, `BpvmBackendSmoke`, `StatModuleSmoke` y `SubidaSmoke` (con su segundo intento), bien.
  - Dos a la vez: con un `bp` ejecutando en una placa, o en el simulado, otro no puede usarla, y lo dice, sin estorbar
    al primero.
  - `doc_frags` de los documentos tocados, 0 FALLO. La red, no: no pasa ni por `bp` ni por el IDE, y del compilador y
    de las VMs no cambió nada.
- **De lo decidido, sin hacer: `bp placa … pack`** (grabar un pack). Escribe la flash de la placa, y su lógica está en
  el panel de Packs (podar y sellar para la placa, el pack que pide otro, los avisos de la stdlib). Eduardo, 23-nov:
  *«Sí que hará falta pero lo podemos dejar para más adelante»*, como comandos, desde el botón y por la IA: `#875`; y
  con él, las variables de entorno que piden la GUI y la BD: `#876`.
- **Visto de paso:** en la consola del IDE, una línea en blanco tras cada línea del micro simulado (`#874`; ya pasaba).

#### ✅ `#858` — H1.7: lo que una IA lee: la interfaz de un módulo en texto, la documentación en Markdown, `llms.txt`, la chuleta de JC y ejemplos en JC (abierta el 22-nov · M-3, M-10, M-11, M-18 y M-19 del análisis · el análisis, el 23-nov, en `notas/V9_H1_ia.md`; (a), (b) y (d), hechas el mismo día, `7cee427` en `toolchain` y lo de abajo; (c) y (e), no: Eduardo, *«OK»*; a falta de verlo Eduardo, y (d) en la web, al cerrar V9)

- **(a) La interfaz de un módulo, en texto:** el `.mod` la lleva dentro, y `--interface DIR` escribe los `.bpi`, que no
  son para leer; falta un volcado de sus clases, funciones y propiedades públicas: el índice de la API, sin leer los
  250 KB de la referencia.
  **Hecha** (23-nov, `7cee427`; Eduardo: *«Si»*): `bp api <Módulo>` la escribe en BP —el módulo sin los cuerpos, sus
  declaraciones públicas como se escriben—, sacada de su `.mod`, y encuentra el módulo como lo encontraría `import`
  (también `SQLite` y `Orm`, del pack, que no traen fuente en el ZIP); `bp api X.mod`, uno por su ruta; `bp api` a
  secas, los módulos que se pueden importar. Sin lo del sistema (`__nombre`, manual §3.2: 91 de las funciones de
  `Gui`); con `--todo`, también eso y lo protegido. La guía para IA la nombra delante de los fuentes; y la referencia
  §16, en las dos lenguas, la chuleta y `CLAUDE.md`.
  **De paso:** `bp` no tenía biblioteca de packs —el compilador sólo los busca en el BpVM.cfg de la carpeta de
  trabajo—, y desde otra carpeta, `bp build` de un programa con `import SQLite` lo omitía («no se localizó .bp ni .bpi
  para import 'SQLite'; se omitirá»). Ahora, la del IDE: la misma regla para los dos (`Instalacion.packsDir`).
- **(b) La chuleta y la guía gráfica, también en Markdown**, en el ZIP (la chuleta está sólo en inglés: aquí decía
  «sólo en español», mal). **Decidido** (Eduardo, 23-nov: *«si»*): un script saca el Markdown del HTML (un original:
  dicen lo mismo por construcción; en el HTML el código va troceado por el coloreado y un `grep` no lo encuentra), con su
  comprobación para la publicación; en `docs/` (la web lo sirve tal cual: `docs/.nojekyll`), con el nombre que propone
  `llms.txt` (`X.html.md`); las páginas del usuario, en inglés; y la de la chuleta, también en el ZIP (el HTML sigue
  sólo en la web, por el criterio del 6-ago).
  **Hecha** (23-nov; Eduardo: *«OK, sigue con b»*): `scripts/docs_md.py` saca de su HTML las nueve páginas de
  `docs/en/` y la chuleta (`X.html.md`, junto a cada una; 541 KB, el 45-70 % del HTML), con los mismos títulos y las
  mismas palabras que su HTML (sin el índice de la página); el código, sin el troceo del coloreado; las anclas de los
  títulos y los enlaces a los `.md`. `--comprobar`, en el pre-flight de `PUBLICAR.md`, y `montar-zip.sh` no monta el
  ZIP si no están al día; el ZIP los lleva (`docs/cheatsheet.html.md`, `docs/en/*.html.md`). La guía para IA manda a
  ellos (la chuleta, ya en la instalación).
- **(c) Una chuleta de una página para JC**, hermana de `cheatsheet.html`: la §17 de `jc.html` es casi el contenido.
  (No lo es: la §17 es lo que JC no tiene. Una hermana serían las secciones de la chuleta, en JC.) **Por ahora no**
  (Eduardo, 23-nov: *«OK»*; con su criterio de una documentación que se mantenga sola, `#879`): sería otra página
  a mano, y la guía para IA ya trae la tabla de JC; con la guía, la sonda de JC salió a la primera.
- **(d) `llms.txt` en la web**, que apunte a lo de (b): y es también lo que busca Eduardo, que lo encuentre quien lo
  necesite (`#851`). **Hecha** (Eduardo: *«OK»*): `docs/llms.txt`, lo escribe el script de (b), con la lista de
  páginas y sus descripciones de `seo_paginas.py` (se mantiene solo): qué es BasicPlus, la descarga, y las páginas en
  Markdown, con su dirección en la web. Sale a la web al cerrar V9.
- **(e) Ejemplos en JC:** hoy uno (`samplesJC/JsonDemo.jc`) frente a unos 380 en BP. El traductor los da
  (`--escribir-jc`), sin los comentarios: generados al empaquetar, no en el repositorio, y compilados en la red. Si
  compensa, al llegar. **No** (Eduardo: *«OK»*): la red ya traduce los ~310 del corpus y comprueba que imprimen lo
  mismo (`compat.sh check-jc`); en el ZIP saldrían sin comentarios, y el traductor ya va en él.
- **Hecho cuando:** un comando imprime la API pública de `Collections.mod`; (b) y (c) existen y dicen lo mismo que su
  `.html`; (d), en `micro32-suite.github.io/BasicPlus/`; y (e), si se hace, `samplesJC/` con lo que se traduce,
  compilando en la red.
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*).

#### ✅ `#859` — H1.8: probar un programa sin nadie delante, también una GUI (abierta el 22-nov · M-12, M-13, H-011 y H-012 del análisis · el análisis, el 23-nov, en `notas/V9_H1_ia.md`; (a) y (b), hechas el mismo día, `e527b00` en `toolchain` y su commit en BasicPlus, con la red VERDE, a falta de verlas Eduardo; (c), (d) y (e), aplazadas: `#880`)

- **(a) Una forma estándar de probar un programa:** la salida esperada (el programa imprime; se compara con un fichero)
  y el código de salida, en las dos VMs —la paridad de `compat/`, para el usuario—, y un módulo de aserciones mínimo, que
  la stdlib no tiene. Su forma: decide Eduardo.
  **Hecha** (23-nov; Eduardo: *«si»*): **`bp test`** —los programas de `tests/` (o los que se le den), en las dos VMs del
  PC, cada una en su proceso, sin pantalla y con un tiempo máximo (`--tiempo=N`, 60 s); bien si compila, acaba con 0 en
  las dos, imprime lo mismo en las dos y, con su `X.out` al lado, imprime eso (`--guarda` lo escribe); en un proyecto,
  lo compila antes, y cada prueba, en su carpeta de salida (así encuentra sus módulos); una línea por prueba, la que falla
  con su porqué; sale con 0 o 1— y el módulo **`Assert`** (stdlib no esencial, en el pack): `equals` (integer, long,
  double, string, boolean; con lo que se comprueba, por sobrecarga), `isTrue`, `isFalse`, `fail`; un fallo lanza
  `Assert.Failure` (un `RuntimeError`), y la traza dice la línea de la prueba. El ejemplo, `samples/pruebas` (un proyecto
  con dos pruebas, una de GUI); el barrido de ejemplos pasa `bp test` sobre él. La referencia (§13.20 y §16, en las dos
  lenguas), la guía para IA, la chuleta y `CLAUDE.md`.
- **(b) La GUI:** `Gui.__guiClick` y `Gui.__guiDumpTree`, hoy internos y fuera de `gui.html`, con nombre público y
  documentados, con lo que hacen frente a `start()` y `run()` (`#852`). Va con la inyección de eventos en la placa, de V9
  desde el 14-nov (un verbo del cable que pulse en la GUI de la placa).
  **Hecha** (23-nov; Eduardo: *«si»*): `Gui.click(w)`, `Gui.change(w)` (levanta el `onChange`; el valor, el que ponga el
  programa) y `Gui.dumpTree()`; los `__gui…` siguen. En la guía gráfica, la §24.1 y una §24.4, «Probar una GUI sin nadie
  delante», con la regla de `#852` y el ejemplo. La inyección desde fuera (un verbo del cable), no: es del simulador con
  disfraces. Una placa con la `Gui` de antes no conoce los nombres nuevos hasta grabarle el `Stdlib.pack`.
- **(c), (d) y (e)** —la captura de miVM, el `Button` con `setBounds` y la ruta relativa de `Gui.shot`—: **aplazadas**
  (Eduardo, 23-nov: *«3 lo aplazamos»*), con su análisis, en `#880`.
- **Hecho cuando:** un comando ejecuta las pruebas de un proyecto y sale con 0 o 1; la §24 de `gui.html` lista la API
  de prueba de la GUI y un ejemplo de GUI se prueba solo. (Lo de (c), (d) y (e), en `#880`.)
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*).

#### ✅ `#860` — H1.9: los mensajes que enseñan: el arreglo en los de BP, y en JC las costumbres de Java (abierta el 22-nov · M-9, M-16 y M-17 del análisis · hechas las tres el 25-nov, a falta de verlas Eduardo)

- **(a) BP:** tres mensajes que dicen el fallo y no el arreglo —una sobrecarga que no casa (listar las candidatas), un
  miembro protegido (sugerir el público) y «'string' no tiene miembros» (nombrar las funciones: `strlen`, `upper`…)—;
  el caso, `verificacion/sonda/Inventario.bp`, en su primera vuelta.
- **(b) JC, las costumbres de Java**, al nivel de los mensajes que ya hay para las de C# («en JC es 'base', como en C#»):
  `extends`, un constructor o un método sin `function`, `@Override`, `for (T x : c)`, `var x = 5`, `String`, `final`,
  `System.out.println`, `x++` dentro de una expresión y una lambda; el caso,
  `verificacion/sonda-jc/Inventario-como-en-java.jc`.
- **(c) JC, más de un error de sintaxis por pasada:** hoy el lector para en el primero; al menos uno por declaración. Si
  compensa: decide Eduardo.
- **Hecho cuando:** cada caso da un mensaje que dice cómo se escribe; y los samples de error, al día.
- **(a) y (b), hechas el 25-nov** (Eduardo: *«De la IA hacemos todo lo que propones»*). Las ayudas salen de lo que sabe el
  compilador (los símbolos de la clase, las firmas, los import), no de tablas por clase; sólo son tabla los nombres que
  otros lenguajes dan a los tipos y lo que se pone en vez de un método de cadena.
  - **En el análisis (BP y JC):** las firmas que hay cuando ninguna encaja, y la caja si con ella encajaría («Un número va
    en su caja, Integer(x)»; en JC, `new Integer(x)`); lo público de la clase en un miembro que no existe, y en uno
    protegido de una clase de otro módulo (que quien la usa no puede cambiar); la función que es, en una cadena
    (`s.length()` → `len(s)`), un número, un array o `Integer.parseInt`; el módulo en que está un nombre
    (`Collections.Map`), el `import` que falta, y el nombre del tipo aquí (`String`, `int`, `char`…).
  - **En el lector de JC:** las diez de la ficha y las que salieron al mirarlas: `implements`, la cabecera de un fichero de
    Java (`package`, `public class`), `import a.*`, `abstract`, `override`, `virtual`, `synchronized`, los genéricos
    propios, `throws`, `this(…)`, `int v[]`, `{1, 2}`, `<>`, `instanceof`, la asignación dentro de una expresión.
  - **En BP, lo de otro BASIC:** `sub`, `dim`, `let`, `int z`, `x++`, `"a" & "b"`, y un `=` donde va `:=` en una
    declaración o en un `for`, que ya no arrastra más errores.
  - **Visto de paso:** `final` en una variable se tomaba y no hacía nada, en los dos lenguajes: ahora es un error que dice
    `const`.
  - **Probado:** `MensajesQueEnsenanTest` (20; la suite, 439), `samples/errores/ComoSeEscribe.bp` (`h13-errores.sh`, 165
    comprobaciones), los 419 fuentes de `samples` con el compilador de antes y con éste (los `.mod`, idénticos) y la
    stdlib, idéntica. La guía de JC (§17.1 y §18.5) y el manual (§9.6), en las dos lenguas.
- **(c), hecha el 25-nov** (Eduardo: *«Siempre es mejor que de una lista de errores que los errores 1 a 1. Pero una lista
  corta de no mas de 10 errores.»*; `3b5c4bb`). El lector de JC lanzaba el error donde lo veía: ahora lo apunta y sigue, por
  la sentencia o la declaración siguiente o, si se sabe qué se quiso decir (`extends`, un método sin `function`,
  `for (T x : c)`, `super`, `x++` dentro de una expresión…), como si estuviera bien. Los del escáner, igual, por la línea
  siguiente. De una compilación se escriben los diez primeros, en BP y en JC (los dos igual: la lista corta vale para los
  dos), y se dice que hay más; `--max-errores=0` los da todos (el compilador, `bp build`, `run` y `test`). A quien traduce
  (`--escribir-bp`) le basta el primero, como siempre.
  - **Visto:** `Inventario-como-en-java.jc`, que pedía una vuelta por error, da sus diez primeros de una vez, cada uno con su
    arreglo, y ninguno de más.
  - **De paso, en BP:** una línea que empieza por un operador (`+ "b"`) decía «se esperaba una expresión»: ahora, que el
    operador va al final de la de arriba. Y el manual (§3.5) sólo contaba la mitad de la regla (los paréntesis): entera, en las
    dos lenguas.
  - **Probado:** `MensajesQueEnsenanTest` (27; la suite, 449), los 165 ejemplos de error, los `.mod` de los 420 fuentes de
    `samples` con el compilador de antes y con éste, y los 37 de la stdlib, idénticos.
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*).

#### ✅ `#861` — H1.10: las placas, descritas para leer: sus pines y sus periféricos (abierta el 22-nov · la pregunta abierta del análisis)

No hay, por placa, una descripción que se pueda leer de qué pines y periféricos tiene: `board.json` es sólo de las
RP2350 y sólo lleva `name`, `variant`, `ledPin`, `neopixelPin` y `psramCsPin`; la imagen sabe qué pines son del sistema
(`#574`, `#581`, `samples/PinesSistema.bp`), pero no está escrito en ningún sitio para leerlo. Sin ella, una IA —y una
persona— inventa números de pin. Por placa: los pines libres, los de cada bus (I2C, SPI, UART…) y los del sistema (la
flash, la PSRAM, la pantalla, el USB), en la referencia y en un fichero de la release, sacados de lo que sabe la imagen y
no copiados a mano. Va con el tema principal de V9, las librerías de dispositivos.
- **Los enlaces (Eduardo, 25-nov):** *«Para H1.10 de las placas que tenemos podemos incluir los enlaces de Internet de
  su documentación. Así la IA puede buscar los pines por ella misma.»* Por placa, los de su fabricante (su página, el
  pinout y el esquema), comprobados; lo que es de la placa y no nuestro se busca allí. De la imagen sale lo que sólo ella
  sabe: los pines del sistema y los de cada bus.
- **Hecho cuando:** cada una de las once placas, con su tabla, sus enlaces y su fichero; y lo que dicen casa con lo que
  contesta la placa.
- **Hecho el 25-nov:**
  - **`docs/PLACAS.md`** y `docs/en/PLACAS.md` (en Markdown: lo lee igual una persona que una IA), escritos por
    `scripts/placas_doc.py`; no se editan a mano. Por placa: los pines del programa, los analógicos, PWM, contador de
    pulsos y colector abierto, los buses con sus pines, los del sistema con su porqué, y los enlaces. Desde la referencia
    (§14.2 y §14.9), la portada, `llms.txt` y la guía para IA; y en el ZIP, por estar enlazado.
  - **De dónde sale:** `samples/PinesPlaca.bp` (en el corpus) se lo pregunta a la placa (`--lee <id> <COM>` guarda lo que
    contesta en `scripts/placas/<id>.txt`; `--mira`, comprueba que es lo que hay); los enlaces, en
    `scripts/placas/placas.json`; y por qué pines sale cada bus en la RP2350 y en las STM32 —en las ESP32, por
    cualquiera—, `scripts/placas_buses.py`, de los datos del fabricante (el SDK de la Pico y los datos abiertos de ST) y
    con las funciones alternas que pone nuestra imagen.
  - **Los enlaces**, comprobados uno a uno. `st.com` no contesta a una herramienta (sí a un navegador): para las dos placas
    de ST va también la página de Zephyr, que da sus pines en texto.
  - **Preguntadas:** la C5 y la P4 de Waveshare, la S3, y la Nucleo y la DK2 con su imagen nueva (al preguntarle a la DK2
    con la de antes salieron `#894` y `#895`). **Faltan** las demás, al conectarlas (el lote de la versión): la Pico 2, la
    Metro, la C3, la C6 y los dos kits de la P4. `placas_doc.py --comprobar` lo dice.
  - **La Pico 2 y la Metro, sin conectarlas** (Eduardo, 25-nov: *«La documentación de la Pico2 no se si en el documento del
    hardware de Raspberry Pi ya estaba. Se puede buscar sin problema. Y la de la Metro pues también en la wed
    "https://learn.adafruit.com/adafruit-metro-rp2350"»*): sus enlaces ya estaban; sus tablas salen del código de la imagen
    (`s_rp_caps_a` y `s_rp_caps_b`, y el GP47, de la PSRAM), dicho debajo, y siguen por preguntar: `--mira` dirá si contestan
    lo mismo. Los buses de la Metro son los que da la guía de Adafruit (I2C 20-21, SPI 30-31-28, la SD en 34-35-36). Y un
    enlace más para la Pico 2, en texto: sus pines en el SDK de Raspberry Pi (un PDF no lo lee cualquiera).
- **CERRADA el 27-nov:** en el lote de la V8.5, preguntadas las seis que faltaban (la Pico 2, la Metro, la C3, la C6 y los dos kits de la P4, con `placas_doc.py --lee`): `PLACAS`, con las once (`a0c7b1a9`).

#### 🧩 H2 — la IA maneja el IDE (`#728`) (abierto el 22-nov) · ✅ **CERRADO el 7-dic**

Del alcance de V9 (Eduardo, 21-nov): *«Además tenemos que hacer que la IA pueda manejar el IDE, para empezar lo que
hablamos en su día.»* Y el 22-nov, a si `#728` iba dentro del H1: *«lo puedes meter dentro o lo puedes poner como hito 2,
y sí, se complementan»*. Va aparte porque es uno de los temas de V9 y tiene su propio diseño: el H1 da las herramientas a
la IA que trabaja con sólo el ZIP; el H2, al IDE que tiene delante quien programa.

La ficha es `#728` (abierta el 24-oct; sigue en el bloque de V8, con su texto intacto). Lo que pide el diseño: las mismas
acciones que el menú, sin lógica nueva; las respuestas como datos, no capturas; sólo en local, apagada por defecto, dentro
del workspace y sin comandos arbitrarios; nunca tirar trabajo sin guardar; y quién manda si el IDE lo usan a la vez
Eduardo y la IA. La forma: MCP, que sirve a Claude y a otras IAs; con el IDE en Java 8, quizá un protocolo de órdenes
propio y un adaptador MCP aparte, que puede servir también las órdenes del cable del H1 (`#857`; el bloque 6 del análisis).

**La forma, decidida (22-nov):** Eduardo, *«Quizás sería mejor trabajar con comandos. Java tiene una clase para ello.
Sería transformar los eventos de los botones a comandos y luego es trivial llamar a un comando desde un botón. La ventaja
es que los comandos se pueden llamar desde casi cualquier sitio.»*; y a la propuesta, *«OK, me parece bien»*. Cada
acción del IDE, un **comando** nuestro (su nombre, su texto de un solo sitio, si se puede ahora y por qué no, sus
parámetros, y ejecutarlo, que devuelve un resultado en datos), con la `Action` de Swing como su cara en la ventana (el
menú y el botón, la misma; lo que falta, por sus diálogos; el resultado, como hoy). La IA, la otra cara: lista los
comandos y los llama. Los dos idiomas del IDE, después, pero el texto de cada comando, ya en un solo sitio. El análisis,
en `notas/V9_H2_comandos.md`: unas 30 acciones en `FrmMain` (las del menú y la barra, cada una con su lambda) y 18 en el
panel de la placa; 48 diálogos modales en `FrmMain`, que pasan a ser resultados; el depurador, ya separado
(`DebugSession`).

| apartado | qué | estado |
|---|---|---|
| **H2.1** | el análisis: el inventario de las acciones, el comando y sus reglas, y por dónde entra la IA (`#728` estaba «por analizar» desde el 24-oct) | ✅ 22-nov (`notas/V9_H2_comandos.md`) |
| **H2.2** | **los comandos**: la capa, y las acciones de `FrmMain` y del panel de la placa pasadas a comandos con su `Action`, sin cambiar nada de lo que se ve (lo prueba Eduardo en el IDE); por tandas: ficheros, compilar, ejecutar y parar primero | ✅ 22-nov, las cuatro tandas, cada una probada por Eduardo en el IDE: la primera (nuevo, abrir, guardar, compilar, ejecutar en el PC y parar), hecha el 22-nov (`1eb638e` en `toolchain`; `ComandosSmoke`, 15/15) y probada por Eduardo en el IDE (*«OK, el IDE funciona»*); la segunda, el resto de `FrmMain` salvo el depurador (el proyecto, construir, añadir a recursos, en la placa y con ventana, los DAO, traducir, la consola y la edición; y los que son su diálogo —las propiedades, el endpoint, el AOT, la gestión y el entorno de la placa, la ayuda y salir—, «sólo desde la ventana»), hecha el 22-nov (`8198d2b` en `toolchain`; `ComandosSmoke`, 19/19; y los 28 comandos llamados por su nombre con la ventana sin enseñar: compilar da los errores con fichero, línea y columna, y ejecutar, el código de salida y la salida del programa) y probada por Eduardo en el IDE (*«OK, funciona»*); de paso, el botón «DAO build» vuelve a nacer deshabilitado sin proyecto (`#395`: se miraba antes de crear el botón) y un error de compilación llega a la tabla a tiempo para el resultado; la tercera, el depurador (depurar en el PC y en la placa, continuar, los tres pasos, parar y el punto de parada, con sus atajos de siempre; las órdenes acaban en la próxima parada —dónde, con sus locales por nombre y la salida del programa desde la orden— o en el fin del programa, con su código), hecha el 22-nov (`a1ae7cb` en `toolchain`; por su nombre, con la ventana sin enseñar, en el PC y con el micro simulado como placa) y probada por Eduardo en el IDE (*«OK»*, con el arreglo de F10); de paso, `#862` (tras depurar en la placa, el IDE no dejaba ejecutar nada más), en el PC el Debug va al primer punto de parada como en la placa (Eduardo: *«Como en la placa»*; antes, sólo el primer Debug tras abrir el IDE) y la consola sale en orden; y F10, que no daba el paso (Eduardo, al probarla: *«Debug y F9 sí. Pero F10 no»*): la barra de menús de Swing se queda F10 («takeFocus», la enfoca) y la mira antes que los atajos de sus menús, así que nunca había llegado al «Step Over»; se le quita a la barra (el menú, con Alt) —probado entregándole F10, F11 y F5 a la barra como lo hace Swing: F10 da el paso— (`97624da` en `toolchain`); la cuarta, el panel de la placa, en dos: la 4a, la conexión (conectar y desconectar —con `tipo` serie, red, vm o simulado, y `donde`—, buscar en la red, el micro simulado y la VM Java —arrancar y parar— y la configuración del simulado, «sólo desde la ventana»; el resultado de conectar llega con el panel listo: el primer refresco y el INFO), hecha el 22-nov (`029eab0` en `toolchain`; por su nombre con el micro simulado) y probada por Eduardo en el IDE (*«OK, todo bien»*, con el arreglo de `#864`); y salieron `#863` y `#864`, la misma carrera del HELLO, cerradas; la 4b, los ficheros y la placa (refrescar, subir, ejecutar, bajar, borrar, guardar, el log y borrarlo, el reset y el INFO, con sus datos; Edit y la WiFi, «sólo desde la ventana»; el log y el INFO, en su diálogo de siempre), hecha el 22-nov (`87ba032` en `toolchain`; por su nombre con el micro simulado) y probada por Eduardo en el IDE (*«OK, funciona»*); y salió `#865` (Run on Device contra la VM Java). Con el «Clear» de la consola (el comando del menú, que vacía también la tabla de errores), **todas las acciones de la ventana son comandos: 53** (`ae2c235` en `toolchain`); sin comando, sólo los radios del backend del panel (una elección: el `tipo` de `placa_conectar`) y la «×» de las pestañas (`#866`: tira lo no guardado sin preguntar) |
| **H2.3** | **la IA llama a los comandos** (MCP por HTTP dentro del IDE, en `127.0.0.1`, apagado por defecto): compilar y ejecutar —en el PC, en el micro simulado y en la placa— con la consola y su código de salida | ✅ **cerrado el 22-nov** (Eduardo: *«Cierra el H2.3; #869 después»*), con la IA de verdad en la Pico 2 y en la VM-C. Empezado el 22-nov (Eduardo: *«H2.3. #865 se puede arreglar más adelante. Las pruebas las hacemos con las placas y con la VM-C»*). El análisis, en `notas/V9_H2_comandos.md`; decidido (Eduardo): la carpeta de la IA, *«La que elijo al encenderlo»*; la trampa de la pestaña abierta, *«Sí, dentro del H2.3»*; el interruptor, *«Un menú IA»*. Por tandas: (a) **las pestañas** —saben si tienen cambios («*»), guardar sólo lo modificado, lo que cambia fuera se relee y no se pisa, la «×» y salir preguntan (`#866`)—, hecha (`0038e24` en `toolchain`; por su nombre, con la ventana sin enseñar) y probada por Eduardo en el IDE (*«OK, todo funciona»*); (b) los tipos de los parámetros y las explicaciones para la IA, y (c) **el servidor MCP** (`ServidorIa`: 127.0.0.1, `/mcp`, JSON-RPC por POST; 43 herramientas, sin las «sólo desde la ventana»; sólo los parámetros documentados, las rutas dentro de la carpeta, «[ia] …» en la consola y un plazo de 300 s) con **el menú IA** (encenderlo eligiendo la carpeta; cómo conectar Claude Code), hechas (`8943239` en `toolchain`; por HTTP desde fuera, con la ventana sin enseñar: el PC y el micro simulado, y los rechazos). **La prueba de verdad, bien** (22-nov): Eduardo le pidió a Claude Code, en otra sesión, *«un pequeño programa en BasicPlus que imprima Hola y ejecutarlo en la Pico2 que está conectada»*; lo escribió, y por el servidor del IDE lo abrió en el editor, conectó el IDE a la Pico 2 por COM22 y lo lanzó con Run on Device: compilado, subido como `/app/Hola.mod` y ejecutado, «Hola» y `exit 0 (OK)`, con sus «[ia] …» en la consola. Lo que se vio: antes de usar el servidor, probó a hablar con la placa por COM22 directamente («no responde a comandos directos»); y en la consola del IDE, «no se localizó … 'Core'»: `#867`, cerrada (`0651fc0` en `toolchain`). Y de la batería de después, `#868` (refrescar justo tras un run chocaba con el refresco del IDE, y todo BUSY se contaba como un programa en marcha), cerrada (`f1a42b8`). **La segunda prueba de verdad, bien** (22-nov, con el IDE rehecho a las 16:54): *«haz un programa que añada varios nombres en una lista (3 o 4) y después los imprima»*; la IA lo escribió (`List`, sacado de `samples/ListGets.bp`, y `length()`, probado a ciegas: las trampas de `#854`), vio que el IDE ya no estaba conectado a la placa (se había reabierto), la conectó por COM22 y lo ejecutó en la Pico 2: los cuatro nombres y `exit 0`. **La tercera, bien, en la VM-C** (*«Ahora si lo puedes probar en la VM-C en vez de en la Pico2»*): arrancó el micro simulado, desconectó la Pico 2 y conectó el IDE al simulado; la misma salida. Lo que vio: el simulado se presenta como «bpvm-java v1» (`#869`), y en su `/app` hay un `Core.mod` viejo que tapa al de su stdlib (el IDE lo avisa: «⚠ OJO … la placa carga esa OTRA copia»; un resto del simulado de Eduardo, no un fallo). Con la placa y la VM-C, las del plan de Eduardo (*«las pruebas las hacemos con las placas y con la VM-C»*), probado por una IA de verdad; el PC (la VM Java), por HTTP |
| **H2.4** | **el depurador, por la IA**: los puntos de parada, el paso a paso y las variables | ✅ **CERRADO el 7-dic**, con el H2 (Eduardo: *«Lo importante de H2 es que la IA funcione»*): la IA depura en el PC, en el micro simulado y en la placa —para en un punto, lee las locales y las globales, y da los pasos de los depuradores de siempre—; lo de antes: **retomado el 7-dic** (Eduardo: *«continuamos, H2»*; a lo propuesto, *«Me parece bien»*): primero, la prueba —una IA depura con los comandos de hoy un programa con un fallo, en el micro simulado, en el PC y en la Pico 2— y, de ella, lo que falta de verdad; la lista de abajo, la de partida. **La prueba, hecha el 7-dic** (`notas/V9_H2_comandos.md`, «H2.4, la prueba»): los dos fallos de `Notas.bp`, encontrados en los tres; faltaron de verdad los objetos por dentro y las globales; y salieron dos fallos del depurador, `#944` y `#945`. **Decidido** (Eduardo, 7-dic: *«1) si 2) si 3) para mas adelante»*): en el H2.4, `#944`, `#945` y las globales en el resultado; los objetos por dentro, más adelante; lo que no hizo falta (la pila con nombres, «pausar», ver y quitar los puntos), fuera por ahora. **`#944` y `#945`, hechas el 7-dic** (`3dfbff4` de `toolchain`): los tres pasos, como en los depuradores de siempre, iguales en el PC, en el micro simulado y en la Pico 2; y, vistas al probar, cuatro diferencias entre el PC y la placa que ya estaban, `#946` a `#949`, por decidir. **Las globales en el resultado, hechas el 7-dic** (`bc68d95` de `toolchain`; Eduardo, a lo propuesto: *«OK»*): cada parada trae las del programa (`globales`: su módulo, su nombre, su tipo y su valor), en el PC y en la placa, y la ventana las enseña también en la placa, en la pestaña «Globales» (antes, «Propiedades del módulo», sólo en el PC y sólo las property públicas). El compilador apunta en el `.dbg` todas las de quien programa —las variables y las property del módulo, públicas o no, y las estáticas de sus clases—, sin cambiar el `.mod`; la VM-Java las da sin las de la stdlib y con el render de un local; en la placa, las lee el IDE, con su `.dbg` y `READ_INT`, sin tocar el firmware. Lo que queda distinto: en la placa, sólo las del módulo que se depura. Y, vista al probarlas, `#950`, hecha. Lo que quedaba, a las sueltas al cerrar el H2 (Eduardo, 7-dic): `#946` a `#949` (*«lo resolvemos como pendientes»*), los tipos «?» de la prueba, `#951` (*«ponlo como pendiente, lo resolvemos mas adelante»*; hecha el 7-dic), y los objetos por dentro, `#952` (*«a pendientes»*). Fuera por ahora (el uso dirá): la pila con nombres, «pausar», ver y quitar los puntos de parada, y parar en una excepción. Antes, **a V9, fuera de la V8.5** (Eduardo, 25-nov: *«H2.4 vs en V9 para v8.5 no»*); antes, aplazado a una segunda fase (Eduardo, 23-nov: *«el debug lo podemos aplazar para una segunda fase. Podemos avanzar en H1 y con lo que tengamos podemos probar que tal va y ver lo que necesitamos realmente»*). Analizado (`notas/V9_H2_comandos.md`, «H2.4, el análisis»): lo que le falta a una IA, del IDE solo —la pila con nombres y sus locales, «pausar», ver y quitar todos los puntos de parada, las globales en el resultado— a lo que toca las dos VMs, el protocolo y el compilador —un objeto por dentro (hoy `@12345`), parar en una excepción—; y el §6.4 del protocolo, que promete `EVAL` e `INSPECT`. Decidido: `EVAL`, *«No»*; la entrada del programa, *«Contesta quien lo lanzó»* (`#870`) |

**Para más adelante** (Eduardo, 23-nov, al cerrar el H1.6): los packs de la placa y sus variables de entorno, como los
otros comandos, desde su botón y por la IA: `#876` (el ENV: ✅ 25-nov) y `#875` (grabar, borrar y formatear, y `bp placa …
pack`: ✅ 25-nov). Y, al instalar el pack de la GUI o el de la BD, también sus variables: con los guiones, `#891` (✅ 25-nov).

**El orden:** el de los apartados; el H2 va antes que el H1 (Eduardo, 22-nov). Lo que el H1 pensaba darle (el cable por
línea de órdenes, `#857`) no hace falta para empezar: los comandos usan el `BpvmClient` del IDE.

**Se da por hecho** cuando una IA, por el adaptador, carga un fuente en el IDE, lo compila, lo ejecuta en el PC, en el
micro simulado y en una placa, y lee la consola con su código de salida; y después, depura: para en un punto, lee las
variables y sigue.

**Para cuando se retome** (Eduardo, 28-nov: *«Lo de la IA quedó bastante bien. Mas adelante lo retomaremos y terminamos
con los comandos de debug y en principio nada mas que yo recuerde»*): el H2.4. Y lo que salió en el rodaje (*«las cosas
nuevas necesitan un rodaje donde se ven cosas que salen en el día a dia y que en las pruebas a veces no se ven»*), al
grabar los packs de las once placas por la IA en el lote de la V8.5 (27-nov), tres detalles, ✅ **hechos el 7-dic**
(`202bee8` en `toolchain`; Eduardo, a lo propuesto: *«Me parece bien»*):
- `placa_conectar` a otro puerto, estando conectado a uno, contesta «ya conectado a COM4» con `ok: true` y no cambia: es
  verdad, pero una IA puede creer que está en la otra (desconectar antes, o que cambie, o que lo diga como un no).
  **Hecho:** un no que lo dice («ya conectado a COM4, no a COM5: para conectar allí, desconecta antes»), como en la
  ventana, donde conectado el botón sólo desconecta; la misma, o sin decir cuál, un sí. Y con `tipo` o `donde`, sin
  `conectar`, conecta: alternar desconectaba la de ahora;
- conectarse a una placa con un programa en marcha da la arquitectura vacía (`"arquitectura": ""`): el INFO contesta
  «ocupada» (`#825`, el PING de antes). **Hecho:** el resultado lo dice, y al parar el programa (`parar`) se le vuelven
  a pedir sus datos, como ya se hacía con el árbol (antes, vacía hasta reconectar: el código nativo no se ofrecía).
  Visto en la Pico 2 W; con el micro simulado no se da (no tiene autorun, y al irse el cliente para el programa);
- el IDE que se abre minimizado para la IA esconde sus preguntas (formatear la zona de packs): el guion espera y nadie lo
  ve en la barra de tareas. **Hecho:** antes de preguntar (los comandos que la IA pide con el sí de la persona, y lo de
  `--ia`), la ventana se restaura y se pone delante; `toFront` no la restauraba.

#### ✅ `#862` — tras depurar en la placa, el IDE no dejaba ejecutar nada más: nadie soltaba la sesión al acabar el programa (abierta y **CERRADA el 22-nov**, `a1ae7cb` en `toolchain`; salió al pasar el depurador a comandos, H2.2)

- **Lo que pasaba:** al depurar en la placa, la sesión de depuración se engancha al cliente del explorador, y al acabar
  el programa nadie la soltaba (`debug.detach()` sólo se llamaba si la placa no arrancaba el programa). Desde `#822`
  (14-nov), una sesión enganchada es «un programa en marcha»: el Run, el Debug, el Run on Device y el `run` de la línea
  de comandos decían «Ya hay un programa en marcha» hasta cerrar el IDE. **Está en lo publicado** (V8.0 y V8.1).
- **Medido** con el micro simulado del explorador (la VM-C, rol device, en el PC), la ventana del IDE construida sin
  enseñar y los comandos por su nombre: depurar en la placa hasta el fin, y 3 s después, el Run on Device: «Ya hay un
  programa en marcha».
- **Hecho:** al llegar el fin del programa depurado en la placa, se suelta la sesión. Con la VM local ya la soltaba
  `runOnVmRemote` al volver; el fin, a quien lo espera, cuando ya está suelta.
- **Probado:** lo mismo, y el Run on Device de después, exit 0, con la salida del programa.

#### ✅ `#863` — reconectar enseguida al micro simulado: a veces, «handshake con 127.0.0.1:5099 no completado» (abierta el 22-nov · salió al pasar la conexión del panel a comandos, H2.2 · **CERRADA el mismo día con `#864`: la misma carrera**, `717e090` en `toolchain`)

- **Lo visto:** con la ventana del IDE sin enseñar y los comandos por su nombre: arrancar el micro simulado (se
  conecta), dos órdenes que no tocan el cable, desconectar y volver a conectar enseguida: «no se pudo conectar a
  127.0.0.1:5099: handshake con 127.0.0.1:5099 no completado». **Una vez en unas siete reconexiones**; las demás, bien,
  también sin esperar nada (0, 3 y 8 s) y en tres vueltas más de la misma secuencia.
- **Lo que se sospechó, y no era:** que el simulador siguiera con la conexión anterior. Era el IDE: la carrera del
  HELLO de `#864`, que no sabe de transportes (aquí, por TCP).
- **Probado:** 20 reconexiones seguidas por los comandos: con el IDE de antes del arreglo, 1 mala («handshake no
  completado»); con el arreglo, 0.

#### ✅ `#864` — el Connect del IDE fallaba a veces, «handshake con COM15 no completado», con un HELLO que SÍ había contestado: una carrera en el `BpvmClient` (abierta el 22-nov · Eduardo, al probar la 4a del H2.2: *«Con la P4 me conecta a veces»* · **CERRADA el mismo día**, `717e090` en `toolchain`)

- **Lo visto** (la consola de Eduardo): la Pico 2 conecta; la P4, «[Placa ERROR] handshake con COM15 no completado»; a
  la siguiente, conecta. **Está en lo publicado:** medido con el IDE de V8.1 (la dist): 2 de 30 conexiones, una en la P4
  y otra en la Pico.
- **La sospecha, falsa:** que al abrir el puerto (DTR y RTS activos) la P4 se reiniciara y el HELLO se perdiera
  mientras arrancaba, como con `tanda.py` el 24-sep. Medido abriendo el puerto como el IDE, 120 veces, con su tiempo
  encendida tras cada una: nunca se reinició (crece seguido, unas 3,4 h).
- **Lo que era** (lo enseñó la secuencia de Eduardo, la Pico y después la P4): en los fallos, el diagnóstico del propio
  cliente decía «handshake con VM: bpvm-pico … protoVersion=1», el HELLO contestado. En el hilo que lee el cable, al
  llegar el HELLO_REPLY, `handleMessage` despertaba a quien lo esperaba (`fut.complete`) y DESPUÉS lo daba por hecho
  (`helloLatch.countDown`); el connect despertaba con lo primero y miraba `isHandshakeDone()` antes de lo segundo
  (`AbstractBpvmBackend.connect`). No sabe de transportes: es también `#863` (por TCP, el micro simulado).
- **Hecho:** el HELLO se da por hecho ANTES de despertar a quien lo espera.
- **Probado:** la secuencia de Eduardo (la Pico, soltarla, la P4), 60 vueltas, 120 conexiones: con el IDE de V8.1, 2
  carreras en 30; con el arreglo, 0 en 120. El micro simulado, `#863`. Y lo de los comandos, otra vez entero (las
  pruebas de las tandas, `VmJavaRunnerSmoke`, `ComandosSmoke`): igual que antes.

#### 🧩 H3 — el I2C y el SPI por software (abierto el 24-nov; Eduardo: *«Lo del I2C por software y el SPI por software lo damos de alta como hito 3»*) · ✅ **CERRADO el 5-dic**

Del alcance de V9 (*«De las que podamos hacemos una versión software para los micros con pocos puertos»*). Eduardo,
24-nov: *«Lo que quiero ahora es una Clase I2C por software que podamos utilizar en los programas para cuando no nos
queden suficientes buses I2C o los pines no coincidan. Y aquí viene lo que tenemos que decidir: si hacer una clase base
I2C y 2 clases SoftI2C y HardI2C que hereden de la primera. La clase I2C sería abstracta ( en el lenguaje no tenemos
clases abstractas pero como si lo fuera )»*; y *«La idea es que el bus ya sea por hardware o por software se puedan
intercambiar. En cada caso se utiliza un constructor diferente pero todo lo demás es común.»*

**El análisis** (`notas/V9_I2C_software.md`, con los prototipos), en tres vueltas: (1) la jerarquía en BP, probada en el PC
y en la Nucleo con un BME280: funciona, pero los errores no eran los mismos en los dos buses; (2) el software en C, como un
bus con otro número: *«No, no me gusta.»*; (3) el modelo de MicroPython, que trajo Eduardo (*«Te copio la ayuda de
Micropython por si te puede servir de modelo»*): dos clases con los mismos métodos y otro constructor; su bus por software
fue antes un número, `I2C(-1, …)`, y lo retiraron a favor de la clase. Es su diseño; la base, que Python no necesita, en BP
hace falta para decir qué recibe una librería.

**Decidido** (Eduardo, 24-nov):
- **Los nombres:** *«I2C para la clase base, HardI2C para la de hardware y SoftI2C para la de software.»*
- **Los módulos:** *«Las dos clases de software pueden ir con su propio módulo, y así se ahorra memoria (normalmente
  utilizarás las hardware y las de software solamente si no te queda otro remedio ).»* Y sus nombres (la tarde del 24-nov):
  *«Los nombres de los módulos y los de las clases que contienen es mejor que sean diferentes. En vez de softI2c puedes pone
  modSoftI2C y lo mismo para modSoftSpi»*; *«Son módulos opcionales, no se cargan por defecto.»* (`modSoftI2C` se llamó
  `SoftI2c` unas horas: los commits del día lo dicen así).
- **El colector abierto en la RP2350, emulado** (*«3) OK»*): cambia lo de V7/H4, que lo dejó en un error con nombre.
- **Otro hardware, si ayuda:** *«Aunque digamos software también se puede utilizar otro hardware a parte de los pines. Si
  es de ayuda se puede utilizar por ejemplo un Timer. En el caso de la Pico2 y la Metro podemos tener unas versiones
  específicas que aprovechen el PIO, pero lo dejaría para mas adelante.»*
- **La velocidad:** *«Lo normal es que las librerías de software sean mas lentas que las de hardware pero en muchos casos
  la velocidad no es crítica. Así que una versión SPI por software no nos va a servir para comunicar con una memoria o una
  pantalla pero nos puede servir perfectamente para comunicar con un sensor.»*

| apartado | qué | ficha | estado |
|---|---|---|---|
| **H3.1** | el I2C: la base `I2C`, `HardI2C` y, en su módulo, `SoftI2C` | `#881`, `#888`, `#889` | ✅ 24-nov: las dos VMs y, con un sensor, la Nucleo, la Metro y la S3 |
| **H3.2** | el colector abierto donde falta o falla: la RP2350, las ESP32 y el PC | `#882` | ✅ 24-nov: visto en la Nucleo, la Metro y la S3 |
| **H3.3** | las librerías de los dispositivos I2C, con el bus como objeto | `#883` | ✅ cerrada el 27-nov (visto en la Nucleo con el BME280) · hecho el 24-nov; `Bmp280`, probada en la Nucleo, la Metro y la S3; las otras tres, sin su chip |
| **H3.4** | el SPI: el análisis, y la base, la del periférico y la de software | `#884` | ✅ **cerrada el 5-dic**, `a1025540` · decidido y hecho el 29-nov (*«OK, adelante»*), visto en la Pico 2 con el BME688; el 5-dic, la Pico 2 con la imagen de hoy (la stdlib embebida nueva), `#920`, hecha, y el `Ad7177` con un `Spi.Device`, hecho y probado en el PC; y visto en la Nucleo con el BME688 (el 194 de una vez, a `#934`), y en la S31 (`#935` y `#937`, hechas). El `Ad7177` en una placa, a `#938` (🧊) |
| **H3.5** | la Pico 2 y la Metro, por la PIO | — | pasó al H6 (29-nov): `PioSPI`, hecho; `PioI2C`, hecho el 7-dic; el H6, cerrado el mismo día |

**Se da por hecho** cuando un programa con un sensor cambie de bus cambiando sólo el constructor, en las tres familias, y
lo mismo con el SPI.

#### ✅ `#881` — H3.1: el I2C: la base `I2C`, `HardI2C` (el periférico) y `modSoftI2C.SoftI2C` (por software) (abierta y **CERRADA el 24-nov** · Eduardo · `43718c20`; lo de las placas, 4b745f6 del runtime)

- **Lo que pone cada una:** `I2C`, como si fuera abstracta: `write`, `read` y `writeRead` los pone cada bus (en la base
  lanzan un error con su nombre), y, una vez para todos, `execute`, `release`, `scan`, `isPresent`, `readReg`, `readRegs` y
  `writeReg`. `HardI2C`, la `Bus` de antes; `Bus extends HardI2C` se queda, con su constructor y sus constantes: lo ya escrito
  no cambia, **ni recompilándolo**: siete programas compilados con la V8.1 publicada dan lo mismo byte a byte con el `I2c`
  nuevo, en las dos VMs (el octavo, de tres hilos, las mismas líneas). `SoftI2C`, en `modSoftI2C`: sus dos pines, sus reglas (las
  del C, con sus textos) y los bits, en BP.
- **En BP y no en C ni en `native`:** nada en las imágenes; y la clase lo tapa: si un día hace falta más velocidad, se
  cambia por dentro y ningún programa se entera. Medido en la Nucleo: 19–22 kHz (el periférico, 100): 500 lecturas de un
  registro, 965 ms frente a 293. En `native`, 1,5 veces más, y su código a la RAM ejecutable. Los bits, en funciones del
  módulo y no en métodos: el intérprete las lleva casi el doble de rápido (964 ms frente a 1781).
- **Lo que se iguala de paso en el periférico:** usarlo tras `release()` y una dirección de más de 7 bits eran −1 en
  silencio: error con nombre, en los dos; y soltarlo dos veces ya no es un error. Cuesta 13 µs por operación. Las funciones
  por número, como estaban.
- **Cuesta:** `I2c.mod`, de 7,8 a 12,4 KB (va en las imágenes: a la C3 le quedan 346 KB); `modSoftI2C.mod`, 8,3 KB, sólo para
  quien lo usa. `Stdlib.pack`, 37 módulos.
- **Probado:** `samples/I2cContrato.bp` (nuevo, en el corpus): la misma función, con los dos buses, y las dos actas
  comparadas línea a línea: en el PC, 32 iguales y ninguna distinta, en MOD9 y en MOD8; en la Nucleo, con el BME280, 39
  iguales —lo que va bien, nadie contesta, los errores— y una distinta, que era `#887`, del C (el tope de 20 ms, del
  periférico, no se compara). Dos hilos a la vez sobre el bus por software, 400 lecturas y ninguna mal; soltarlo con tres
  hilos usándolo: cada lectura acaba entera y los tres reciben el error; el sensor parado a media lectura, sujetando los
  datos, en cada uno de los bits: al abrir se recupera; sin resistencias, encima de un bus abierto, el mismo pin dos veces
  y un baudrate imposible: errores con nombre. La red, VERDE (paridad 220, MOD8 211 y los 9 de siempre, dos workers 220);
  los 419 ejemplos, compilados.
- **Lo que enseñó MOD8:** un método redefinido en OTRO módulo que recibe una clase (`execute(addr, t: I2c.Transaction)`) no
  se ve como redefinido (la firma dice `Transaction` en uno e `I2c.Transaction` en el otro): corría el de la base. En MOD9,
  bien. De ahí que `execute` esté en la base, sobre una operación interna con enteros y arrays.
- **En las placas (24-nov, tarde; Eduardo: *«Graba la nucleo, tienes la Metro conectada»*, *«prueba el sensor en la Metro»*, y
  la S3), con el BME280 en cada una y la `Stdlib.pack` nueva:** el contrato, con los casos de `#888`, 43 iguales y ninguna
  distinta en las tres. `Bmp280` con `HardI2C`, `Bus`, el número y `SoftI2C`: la misma temperatura y la misma presión. Dos
  hilos a la vez sobre `SoftI2C` —en la Metro y en la S3, con dos núcleos—, 400 lecturas y ninguna mal; soltarlo con tres
  hilos usándolo, cinco veces; los errores con nombre. 500 lecturas de un registro, por software y con el periférico: la
  Nucleo, 965 y 293 ms; la Metro, 1046 y 280; la S3, 2108 y 413 (unos 9 kHz). En la S3 los cables de SDA y SCL estaban
  cambiados: se vio en el acto, abriendo el de software en el otro orden. Salieron dos cosas del periférico: `#888` y `#889`.
- **Hecho cuando:** lo mismo que en la Nucleo, en una RP2350 y en una ESP32, con `#882`.

#### ✅ `#882` — H3.2: el colector abierto (`Gpio.Pin.OPEN_COLLECTOR`): emulado en la RP2350 y en el PC, y en las ESP32, que se lea (abierta el 24-nov · Eduardo: *«3) OK»* · **CERRADA el 24-nov**, `e619a20` del runtime)

- **Para qué:** un bus por software —I2C hoy; 1-Wire o un DHT mañana— baja una línea o la suelta, y la LEE.
- **Las ESP32 (las cinco), un fallo:** el pin se abre con `GPIO_MODE_OUTPUT_OD`, sólo salida, y `gpio_get_level` da siempre
  0 (IDF 6.1, `gpio.h`): leer un pin en colector abierto no vale. Con `GPIO_MODE_INPUT_OUTPUT_OD` (el de MicroPython), sí.
  Y lo mismo en `OUTPUT`: `Pin.value()` y `Pin.toggle()` de una salida leerían siempre 0. Del código y del IDF, por ver en
  una placa.
- **La RP2350:** su pad no lo tiene; se emula por la dirección (el pestillo a 0: de salida baja la línea, de entrada la
  suelta), como MicroPython. En V7/H4 se dejó en error («sin emular»); la palabra de Eduardo lo cambia. El perfil del PC,
  que es el de la RP2350A, igual.
- **Y nace suelto**, en las tres familias: hoy, en la STM32, un pin en colector abierto nace bajando la línea.
- **Hecho (24-nov):** el contrato, en `bpvm_gpio.h` (nace suelto y sin pull; `write(0)` baja y `write(1)` suelta; `read()`
  lee la línea, también la de una salida); las ESP32, con su entrada (`GPIO_MODE_INPUT_OUTPUT` y `…_OD`); la RP2350,
  emulado (una máscara de 48 bits: `write` mueve la dirección); la STM32, con el latch a 1 antes de configurarlo; y el
  perfil del PC, en las dos VMs (`Machine.openDrainPins()`, los 30). Las ocho imágenes compilan (la RP2350, las cinco ESP32
  y las dos STM32); **sin grabar**. `PinMapa` (en el corpus) y la referencia, al día.
- **Visto en las placas (24-nov, tarde), sin cables** —con las resistencias internas se distingue de una salida normal:
  suelto y con pull-down se lee 0; una salida a 1, 1—: nace suelto, baja, se suelta y se lee; también tras dejarlo abajo,
  y tras una salida a 0. La Nucleo, dos pines, 28 de 28; la Metro, tres (el 33 entre ellos: el segundo banco), 42 de 42;
  la S3, dos, 28 de 28.
- **Hecho cuando:** en las tres familias, un pin en colector abierto se suelta, se baja y se lee.

#### ✅ `#883` — H3.3: las librerías de los dispositivos I2C (`bpdevices`), con el bus como objeto (abierta el 24-nov · hecha el mismo día)

- `Bmp280`, `Bme688`, `Mcp9804` y `Pca9554` pedían un NÚMERO de bus y llamaban a las funciones de `I2c`: sólo valían con el
  periférico. Ahora, un constructor más, con un `I2c.I2C`; el del número se queda: se engancha a ese bus —ya abierto, o
  declarado en el ENV de la placa— la primera vez que lo usa, y sin abrir es un error con nombre (antes, −1 en silencio).
  Los registros se leen en una transacción, con repeated start. Las dos demos, al día; el comentario de `Bme688` («pasar un
  array a un método de una clase de otro módulo revienta en el micro»), fuera: el 24-nov, en la Nucleo, va.
- **Probado:** `Bmp280` en la Nucleo, con un `HardI2C`, un `Bus`, el número y un `SoftI2C`: la misma temperatura y la misma
  presión (19,9 grados y 1012,3 hPa). `Bme688`, su paridad en las dos VMs. `Mcp9804` y `Pca9554`, compiladas, sin su chip.
- **CERRADA el 27-nov:** visto en la Nucleo con el BME280 (`HardI2C`, el bus, número y `SoftI2C`, lo mismo), y Eduardo conforme (*«Las pruebas OK»*).

#### ✅ `#884` — H3.4: el SPI por software: la base, la del periférico y la de software (abierta el 24-nov · analizada el mismo día · **decidida y hecha el 29-nov**, vista en la Pico 2 con un BME688 · el `Ad7177` con un `Spi.Device`, hecho el 5-dic · vista en la Nucleo el 5-dic, y en la S31 el mismo día, `a1025540` · **CERRADA** el 5-dic: el `Ad7177` en una placa, a `#938`)

- Para un sensor, no para una memoria ni una pantalla (Eduardo, arriba). El análisis, en `notas/V9_SPI_software.md`: con los
  nombres del I2C, `SPI`, `HardSPI` (la `Bus` de hoy) y `SoftSPI` (en `modSoftSpi`); y la diferencia: en el SPI, lo que de verdad
  se cambia sin tocar una librería es `Spi.Device` (el bus, su CS, su velocidad y su modo), que hoy lleva el NÚMERO del bus:
  un constructor más, con un `Spi.SPI`. Nada nuevo en C. Se prueba con un sensor de verdad por SPI (sin ACK, no se sabe si
  llegó): hace falta uno conectado.
- **El banco** (Eduardo, 29-nov: *«tengo una Pico2 conectada, y conectada a ella un BME688 por SPI. En principio los
  pines son 2, 3, 4 y 5 ( el SPI0 )»*): los de `samples/Bme688SpiId.bp`. La Pico 2 llevaba una imagen anterior a la 8.5 (el
  `bp` de ahora no le podía ejecutar nada): la de hoy, grabada (*«OK, adelante»*), sus particiones (la placa propuso 1 MB
  para ficheros y 1 MB para packs; *«si»*) y el `Stdlib.pack`. El id, 0x61 con el periférico, y una medida completa.
- **Decidido** (Eduardo: *«OK, adelante»*): (1) los nombres, como el I2C: `Spi.SPI`, `Spi.HardSPI` (`Spi.Bus`, el de
  siempre, hereda de él) y `modSoftSpi.SoftSPI(sck, mosi, miso, baudrate, mode)`; (2) el dispositivo lo da el bus,
  `bus.openDevice(cs, baudrate, mode)`, y no un constructor más de `Spi.Device`: con dos, el de siempre cambiaría de nombre
  y lo ya compilado no enlazaría (lo del H3: el símbolo lleva la firma); (3) el `Ad7177`, con un `Spi.Device` (por
  hacer; hecho el 5-dic, abajo).
- **Hecho:** en `Spi.bp`, la base `SPI` (como si fuera abstracta; `release()` una vez; `openDevice`), `HardSPI` (lo de
  `Bus`, con sus intrínsecos de siempre) y `Bus extends HardSPI` con su único constructor; por dentro, un `BusDevice`
  —un `Spi.Device` que lleva el bus en vez del número— y lo del cable con enteros y arrays (`__devOpen`, `__devXfer`,
  `__devRun`: MOD8 no deja redefinir en otro módulo un método que recibe una clase); `Spi.Device` por número, igual (un
  bus negativo ya no se engancha: es el de `BusDevice`); la `Transaction`, con lo que reúne y reparte a la vista de los
  buses. `modSoftSpi.SoftSPI`, en su módulo y en el `Stdlib.pack`: los bits en una función del módulo, los modos 0 a 3, un
  cerrojo por operación, los errores con los textos del periférico, y en el PC una línea por operación. Nada nuevo en C.
  Una sonda: en MOD8 un método SÍ puede devolver y construir una clase declarada después (el comentario de `Spi.bp` que
  decía que no, de V7, ya no vale).
- **Probado:** `samples/SpiContrato.bp` (al corpus de la red): la misma secuencia con los dos buses —el bus sin CS, el id,
  la calibración, un registro escrito y releído en su página, `transfer`, transacciones, los modos 0 y 3, los errores,
  soltarlo y usarlo—; en el PC, las dos VMs igual, en MOD9 y en MOD8 (40 de 40 iguales); en la Pico 2 con el BME688, 40 de
  40 iguales, dos veces seguidas. La primera vez salieron 3 distintas, y no eran del bus: el sample de las medidas deja el
  sensor en la página baja de su memoria, y el contrato la cambiaba a mitad de la primera secuencia; ahora cada secuencia
  empieza en la alta (y sale `#920`). Los once samples de `Spi`, compilados con la stdlib de antes y con la nueva, y en las
  dos VMs con las dos: la misma salida (`BusDosHilos`, de tres hilos, en otro orden, igual en las dos VMs).
- **Medido en la Pico 2** (`scratchpad`, `SpiVelPico`): 500 lecturas de un registro (con el CS), 140 ms con el periférico
  a 1 MHz y 768 por software (las 500, bien); 2560 bytes en los dos sentidos, 27 ms y 1169 (unos 17 kHz). Los modos 0 y 3,
  lo mismo. Para un sensor, de sobra.
- **La red** (29-nov): VERDE. La paridad, 222 (con el contrato); MOD8, 213 y los 9 de siempre; dos workers, 222; las
  pruebas de C, 117 de 117 (`test-cola` cupo en su tope, con el equipo tranquilo: lo de `#918`).
- **Falta:** verlo en las otras familias (la Nucleo tuvo el BME688 por SPI: `Bme688SpiId_Nucleo.bp`); el `Ad7177`, con un
  `Spi.Device` (con el mismo cuidado: un constructor más le cambiaría el nombre al de siempre); y grabar las imágenes con la
  stdlib embebida nueva (la de hoy de la Pico 2 lleva el `Spi` de antes; con el pack no se usa).
- **El constructor, medido** (5-dic, al retomar el H3): lo de arriba —«un constructor más le cambia el nombre al de
  siempre», y el porqué del (2) de «Decidido»— no se cumple en MOD9, el de siempre: la referencia lleva la firma
  (`ctor(<params>)`) y se enlaza tarde. Un programa compilado contra una clase con un constructor, con la librería
  ya con dos (el nuevo, con una clase de parámetro), enlaza y da lo mismo en las dos VMs, con el nuevo detrás y con
  el nuevo delante (el de `Bmp280`, en `#883`, va delante). En MOD8 (la stdlib y los dos, compilados en MOD8) no
  carga, con los dos órdenes y en las dos VMs: «'Lib' … no es la interfaz con la que se compilo 'App' …: recompila».
  Un error con su nombre, no un enlace equivocado.
- **La Pico 2, con la imagen de hoy** (5-dic; Eduardo: *«Tienes la Pico2 conectada»*): la de la RP2350, con la stdlib
  embebida de `#931`, y su `Stdlib.pack` nuevo. Con el BME688, `#920`, hecha. El contrato: 27 iguales y 13 distintas, y
  las 13 son el mismo error en dos idiomas: la placa habla inglés (el H8.4), el del periférico sale de la tabla de la
  VM y el de software, de `modSoftSpi`, en español (`#927`). Lo del sensor, igual en los dos buses: el id, la
  calibración, un registro escrito y releído, las transacciones y los modos 0 y 3. `PioSpiContrato`, lo mismo (27 y
  13). En el PC, con la VM-C en español, 40, 34 y 40 iguales (los del SPI, el I2C y la PIO); en inglés, 13, 14 y 13
  distintas. Ninguno escribe FALLO: ni la red, en español, ni la tanda, que compara con el PC en el mismo idioma, lo
  verían. Que comparen el código del error: con el paso 2 de `#931`. **Hecho** el 15-dic, con la 6c de `#931`
  (`4455c24` de `runtime`): por el código y los números; en inglés, 0 distintas, y una distinta, FALLO.
- **El `Ad7177`, con un `Spi.Device`** (5-dic): un constructor más, `Adc(dev, sync)`, detrás del de siempre. Con él,
  el CS, la velocidad y el modo son del dispositivo, que baja el CS en cada operación, y `enabled()` y `disabled()` no
  hacen nada; cada acceso a un registro va entero en una operación (el byte de comunicaciones y sus datos), y el
  reset, en una. Con el número, lo de siempre. `bpdevices/Ad7177.mod`, recompilado (lo de antes daba el mismo, salvo
  las huellas de `Spi` y `Core`); `samples/AdcIdDevice.bp`, nuevo: el id con un `HardSPI` (y, en un comentario, con un
  `SoftSPI`); la referencia (§14.22), en los dos idiomas. **Probado en el PC**, en las dos VMs: con un `HardSPI`, con
  un `SoftSPI` y con el número, los mismos bytes por el cable (el reset, el id, un registro escrito, el estado y los
  datos); en MOD8, lo mismo; `adcid`, `adcpower` y `adctemp`, con `bp` y la librería nueva, la salida de antes; y el
  `AdcId.mod` compilado contra la de antes, con la nueva, también. En una placa, no: falta el chip.
- **La Nucleo** (5-dic; Eduardo movió allí el BME688): el SPI 1 en PA5, PA7 y PA6 (D13, D11 y D12), y el CS en PD14,
  el D10 (Eduardo: *«En D10»*; las tres muestras de la Nucleo —`Bme688SpiId_Nucleo`, `Bme688Spi_Nucleo` y
  `SpiContrato`— lo esperaban en PB6, un pin libre cualquiera: cambiadas). El id, 97, y tras las medidas, 97 (`#920`,
  también aquí); las medidas, bien; el contrato, 27 iguales y 13 distintas, las 13 del idioma, como en la Pico 2, en
  tres vueltas de cuatro. En la primera, el id por el periférico salió una vez 194, un bit corrido: `#934`. Para dar
  con el cableado (los cables estaban en la columna de dentro del CN7), un barrido de los pines de la placa, cada uno
  como entrada con pull-down y con pull-up: el que lee 1 con el pull-down lo sube la placa del sensor.
- **Los modos** (Eduardo, 5-dic: *«El SPI tiene 4 modos de funcionar…»*): el número, de 0 a 3, en todas partes con el
  bit 1 como nivel del reloj en reposo y el bit 0 como flanco de lectura (la STM32, la Pico, las ESP32 y `modSoftSpi`);
  fuera de 0..3, error. En una placa, vistos el 0 y el 3: el BME688 sólo habla ésos, y el `Ad7177` usa el 3. El 1 y el
  2, sin ver: falta un chip que los use (el MAX31865, el 1 y el 3) o un analizador lógico.
- **Visto de paso:** el gas del BME688, en el tope. Tras la primera medida, el ADC del gas da 1023 en la escala 13
  (5684,85 Ω, el mínimo de esa escala) en todas, las dos veces. Los bytes son los mismos en cada vuelta, así que el bus
  no es; si es el sensor o el driver, sin mirar (de la Pico 2, con el mismo driver, no hay lecturas apuntadas).
- **La S31** (5-dic; Eduardo movió allí el BME688): el SPI 2 por la matriz de GPIO, en la regleta H4 (los únicos
  pines libres de la placa): SCK 48, MOSI 50, MISO 49 y el CS en el 51. Las muestras de las ESP32
  (`Bme688SpiId_Esp32` y `Bme688Spi_Esp32`) eligen los pines por el micro, y `SpiContrato`, también. Primero, 255 en
  todo; con el MOSI y el MISO cambiados (Eduardo: *«La solución última fué cambiar los pines MOSI x MISO y
  funcionó»*), el id, 97, y tras las medidas, 97 (`#920`); las medidas, bien (el gas, en el tope, como en la
  Nucleo). En el modo 3, la primera transferencia tras abrir el bus llegaba un bit corrida: `#935`, hecha. El
  contrato, 26 iguales y 14 distintas; la de más, «write 0», -1 por el periférico: `#937`, hecha; y con ella, 27 y
  13, las 13 del idioma, como en la Pico 2 y en la Nucleo, dos vueltas. De paso, la UART 1 de la misma regleta,
  contra el FTDI del PC: `#936`, hecha.
- **Cerrada, el 5-dic** (Eduardo, a cerrarla con el `Ad7177` aparte: *«Ad7177 ahora no podemos probarlo, quizás mas
  adelante pero no se si en v9»*): lo de una ESP32, visto (arriba); el `Ad7177` en una placa, a `#938`, aplazada
  (y cerrada sin probarlo el 16-dic).
  `#934` (el bit corrido de una vez en la Nucleo) queda abierta, suelta: apuntada por si vuelve.

#### ✅ `#890` — `scan()` e `isPresent()` no ven un dispositivo I2C que no contesta a una lectura (abierta el 24-nov · vista al hacer `#888` · Eduardo: *«1) si»* · hecha el mismo día)

- Las dos leen un byte (lo que había en todas las familias), y hay sensores que no contestan a una lectura si no tienen una
  medida hecha (los de Sensirion —SHT3x, SCD4x…—, según sus hojas de datos; ninguno aquí para probarlo): quien comprueba su
  cableado con `scan()` no lo encuentra.
- **Hecho:** las dos, y `I2c.scan(bus)`, con el sondeo de `#888` —una escritura de 0 bytes, igual ya en todas las familias—,
  como Arduino y MicroPython. Sólo cambia `I2c.mod`. En el PC cambian sus líneas (`write … bytes=[]` en vez de
  `read … count=1`). El contrato del H3, en las dos VMs, igual; las referencias, al día. Por ver en las placas, al grabarlas
  con lo del SPI.
- **CERRADA el 27-nov:** visto en la Nucleo y, en el lote de la V8.5, en la S3 con el BME280: `scan()` da `[0x76]`, por el periférico y por software (`a0c7b1a9`).

#### ✅ `#889` — un dispositivo I2C que se quedó a media lectura (la placa se reinició en medio) dejaba el bus del periférico sin contestar al abrirlo (abierta y **CERRADA el 24-nov** · vista en la Nucleo al repetir el contrato · 4b745f6 del runtime)

- **Qué pasaba:** el dispositivo sujeta los datos esperando sus relojes y el periférico no puede ni hacer su START. Medido en
  la Nucleo, con el BME280 parado en cada bit de una lectura: −1 en las primeras operaciones (de 1 a 7, hasta 600 ms) —un
  programa que mira si está el sensor dice que no—; y tras la lectura de 0 bytes de `#888`, en todas. `SoftI2C` lo sacaba
  al abrir; el periférico, no: «se intercambian» tampoco en eso. Le pasa a cualquier placa que se reinicie en mitad de una
  lectura: un watchdog, un pico de tensión.
- **Hecho:** lo mismo que `SoftI2C`, en el común (`i2c.c`, al abrir la cintura), para las tres familias: con los dos pines en
  colector abierto, y sólo si los datos están abajo, hasta 9 relojes (acaba su byte y no recibe su ACK) y un STOP; y después
  se abre el periférico. Se dice en el log. Con los datos arriba no se mueve una línea. Cerrar y volver a abrir un bus
  también lo saca.
- **Probado:** `test_bus`, con un dispositivo de mentira (en rojo sin el arreglo); y en la Nucleo, la Metro y la S3, el sensor
  parado en cada uno de los bits: la primera operación ya contesta, en los nueve casos de las tres.

#### ✅ `#888` — I2C con 0 bytes, el sondeo de una dirección (`#534`): cada familia hacía una cosa, y LEER 0 bytes dejaba el bus inservible (abierta y **CERRADA el 24-nov** · la cazó el contrato del H3 en la Metro; desde V7 · 4b745f6 del runtime)

- **Lo prometido** (la decisión de `#534`, y la referencia): «`count` 0 es válido: una transacción vacía, que sirve para
  sondear una dirección». **Lo que había:** escribir 0 bytes, en la RP2350 siempre 0, haya alguien o no (su periférico no
  sabe: el START y el STOP van pegados a un dato, y el SDK ni mira el bus); en las ESP32 siempre −1 (el IDF la rechaza;
  del código); en la STM32, bien. Leer 0 bytes, en la STM32 dejaba el bus muerto —todo −1 hasta reabrirlo— y en `SoftI2C` lo
  siguiente era basura (el id, 3 en vez de 96): al que contesta a una lectura le toca ya sacar su primer bit y, si es un 0,
  sujeta los datos y no hay STOP que valga.
- **Hecho:** 0 bytes, al escribir y al leer, es el sondeo: START, la dirección en ESCRITURA, su ACK y STOP. La regla, en el
  común (`i2c.c`); la RP2350, en los dos pines del bus, en colector abierto (como MicroPython); las ESP32, con
  `i2c_master_probe`; la STM32, su escritura de 0 bytes. `SoftI2C`, igual. Y una escritura en la que el dispositivo deja de
  contestar a la mitad es −1 en todas (el SDK de la RP2350 devolvía los bytes que sí). En el PC, las líneas de siempre.
- **Lo que enseñó la Metro con el sensor puesto:** la primera versión del sondeo dejaba el periférico de la RP2350 sin contestar
  (todo −1 después), y sin un dispositivo que contestara no se veía. Era el ORDEN en que se le quitan y se le devuelven
  los pines: el reloj, el primero las dos veces; al revés, toma la ida por un START y la vuelta no es un STOP, y da el bus
  por ocupado. Cambiado sólo eso, bien.
- **Probado:** `test_bus` (saboteado, en rojo); los casos nuevos de `samples/I2cContrato.bp`: en el PC, 34 iguales; en la
  Nucleo, la Metro y la S3, con el sensor, 43 y ninguna distinta; y tras leer 0 bytes, en los dos buses, todo sigue bien.

#### ✅ `#887` — STM32: el error de una `I2c.Transaction` de más de 256 bytes salía torcido: «ld bytes supera el máximo de 300 bytes» (abierta el 24-nov · la cazó el contrato del H3 en la Nucleo; desde V7 · **CERRADA el 24-nov**, `e619a20` del runtime)

- El total se escribía con `PRId64`, y la `printf` de la newlib-nano de la STM32 no lleva los de 64 bits: pintaba «ld» y
  desplazaba el resto. Era el único que quedaba en el código de las placas (el resto va por `bpvm_format_i64`). Arreglado
  (`builtins.c`); el texto, el de siempre. Visto en la Nucleo, grabada el 24-nov: el contrato, ninguna distinta.

#### ✅ `#886` — un módulo que se llama `Main` con una `function Main()` se ejecuta DOS veces, sin un aviso (abierta el 24-nov · vista de paso, con un programa de prueba · hecha el 25-nov —*«sobre los bugs, si los arreglamos»*— y **CERRADA** el mismo día, `c5897c4` de toolchain, con la red)

- La función con el nombre del módulo es su inicializador (corre al cargarlo: la gramática, «INICIALIZADOR DE MÓDULO»), y
  además `Main` es el programa: las dos VMs la corren dos veces, igual. Nadie lo avisa, y `Main` es un nombre natural para
  el primer programa de alguien (o de una IA). Propuesto: un aviso del compilador en ese caso; o que, siendo el principal,
  corra una vez.
- **Decidido (Eduardo, 25-nov: *«OK, me parece bien»*): una vez.** La función que es el programa (`main` o `Main`) no es el
  inicializador del módulo, aunque se llame como él (`SemanticAnalyzer.declarePass`); importado, su `Main` es una función
  normal, como en cualquier módulo. `ModuloMainTest`, cuatro casos (también que el inicializador de los demás corre como
  siempre); la suite del compilador, 419. El manual y la gramática lo dicen.
- **La red del 25-nov** (con lo de `#855`, `#860`, `#861` y `#880`), VERDE: la paridad, 221 de 221; MOD8, 212 y los 9 de
  siempre; dos workers, 221; las pruebas de C, 117.

#### ✅ `#885` — STM32: el I2C del periférico va siempre a 100 kHz, se pida lo que se pida (abierta el 24-nov · medida al hacer el H3 · hecha el 25-nov —*«sobre los bugs, si los arreglamos»*— y **CERRADA** el mismo día, medida en la Nucleo con el sensor, `41321ab` del runtime)

- `gpio_stm32.c` pone un `TIMINGR` fijo (el de CubeMX) e ignora la velocidad: en la Nucleo, a 400 kHz tarda lo mismo que
  a 100 (500 lecturas de un registro, 255 ms). Sabido desde antes (el comentario de `stm32_i2c_abrir`; `V7_IDEAS` §H6),
  sin ficha. Una velocidad que se pide, se acepta y no se cumple, en silencio.
- **Hecho:** el registro se calcula para la velocidad pedida (`stm32/port/i2c_timing.h`, puro: lo prueba el PC en `test-bus`,
  contra lo que pide la norma en cada modo): de ~20 kHz a 1 MHz (por encima de 400 kHz, con el Fast-mode Plus); nunca pasa de
  la pedida, y para 100 kHz da, bit a bit, el valor de antes. Las dos imágenes STM32, compiladas.
- **Medido el 25-nov en la Nucleo** (Eduardo: *«graba»*), con el BME280 en el I2C 2: 500 lecturas de 24 registros, antes y
  después. Antes, 1307–1314 ms se pidiera lo que se pidiera; después, 100 kHz, 1306 ms; 400 kHz, 389; 1 MHz, 202; y 50 kHz,
  2544 (lo que no son bits del cable, unos 0,15 ms por lectura, lo pone el programa). 2000 lecturas, ninguna mal. El
  contrato del H3, 43 iguales y ninguna distinta.

#### 🧩 H4 — Mono, la 2ª parte (`#745`) (abierto el 28-nov; Eduardo: *«Al #745 lo ponemos como H4 y lo empezamos ahora»*) · ✅ **CERRADO el 28-nov**

Del alcance de V9 (*«También tenemos la 2ª parte de las pruebas de Mono»*): los temas de la tabla de H8 que quedaron en
V8 (se revisaron del 1 al 11), del 12, el `switch`, al 22, los genéricos. El método, el de V8 (`V8_IDEAS`, «H8, tema a
tema»): la cuenta de cada tema con el lote del traductor; lo que pueden el traductor y `CsSystem`, con su caso en
`compat/csharp/casos`; y del lenguaje, sólo los ajustes pequeños que decida Eduardo. Con qué ánimo (28-nov): *«el H4 es
un poco por compromiso. Ya que habiamos empezado en V8, pues lo acabamos. Y si de paso podemos mejorar algún punto pues
mejor.»* O sea, por tema, la cuenta y lo barato; lo grande del lenguaje (`struct`, los delegados, los genéricos, la
sobrecarga de operadores) se queda fuera. El detalle de cada tema y sus herramientas (el censo y los scripts, sacados de
la carpeta temporal), en `notas/V9_H4_mono.md`.

**El punto de partida** (28-nov, el lote con el traductor de la V8.5): de las 2322 pruebas válidas, 848 funcionan y 6
fallan, las de siempre (su `Main` devuelve otra cosa).

| tema | válidas | funcionan | qué se hizo | estado |
|---|---|---|---|---|
| **12, el `switch`** | 22 | **19** (eran 16) | (1) `case null` en un `switch` de cadenas (Eduardo: *«1) OK»*): el lenguaje ya lo hacía, desde `#774`, sin decirlo en ningún sitio; ahora lo dicen el manual y JC, en los dos idiomas, el compilador da por error el repetido, y lo prueban el compilador (`SwitchSujetoTest`), las dos VMs (`SwitchTipos`) y el AOT (`NatSwitch`; `test-aotswitch`, 49); el traductor lo pasa; (2) el `switch` sobre un `T?`, en el traductor (Eduardo: *«en el traductor se puede poner if i==null ... else switch i.getInteger ...»*): el null, delante, con un `if` —lo de su `case null` o, si no lo hay, lo del `default`— y, si no, el `switch` sobre su valor (su caso, `SwitchNull`). Las 3 que quedan, fuera: un `goto` y las fechas de .NET (`gtest-335`), y dos que convierten un entero en un enum (`#522`) | ✅ 28-nov |
| **13, los bucles** | 11 | 11 | nada: ya iban todas | ✅ 28-nov, sin cambios (Eduardo: *«OK, cierra el 13»*) |
| **14, los inicializadores** | 14 | **9** (eran 6) | en el traductor (Eduardo: *«OK, adelante»*): los de una colección (`List`, `ArrayList`, una `Hashtable` con `{ k, v }`); los anidados, sobre el miembro que ya hay (una propiedad, leída una vez, como en C#); uno detrás de otro, en el orden de C# (lo ya adelantado no estorba a lo que viene detrás); en el valor de un campo o de una propiedad automática, por una función privada de la clase, escrita delante; y en la declaración de un `for` o un `using`, con su sentencia (su caso, `Inicializadores`). Las 4 que quedan piden `struct`; 1, fuera | ✅ 28-nov |
| **15, las tuplas** | 10 | **3** (eran 0) | en el traductor, a las de JC (Eduardo: *«Lo hacemos»*): el tipo, sin los nombres; la tupla escrita, con el tipo de cada elemento —JC sólo la lee tras un `return`: en otro sitio, una función del módulo que la devuelve—; desempaquetar, y las variables que declara, delante; con una escrita a la derecha, temporales y asignaciones, como C# (`(x, y) = (y, x)` intercambia); leer un elemento, desempaquetando delante a una temporal; y `ValueTuple.Create` (su caso, `Tuplas`). Las 4 que quedan piden patrones, `ref`/`out` o los genéricos de .NET; 3, fuera | ✅ 28-nov |
| **16, los operadores propios** | 48 | **34** (eran 0) | la sobrecarga de los que hay, no operadores nuevos; por el traductor (Eduardo: *«OK, haz el tema 16 por el traductor»*): en el lenguaje tampoco tocaría las VMs, pero sería añadir algo a JC que Java no tiene. Cada operador, una función estática de su clase con el nombre de .NET (`op_Addition`; una conversión, con sus tipos de C#, `op_Implicit_Euro_int`); cada uso, su llamada: de dos operandos y de uno, las conversiones implícitas y los casts (también con otro cast detrás, que Roslyn no cuelga del suyo: visto con una sonda), `+=`, `++`, `&&` y `||` con su `true` y su `false`, `if`, `while` y `?:` con su `true`, y `??` con una conversión (su caso, `Operadores`). Las 8 que quedan piden `T?`, `++` o `+=` con conversiones por dentro, o un indexador | ✅ 28-nov |
| **17, los indexadores** | 48 | **25** (eran 19) | en el traductor (Eduardo: *«OK, tema 17 solo en el traductor»*), lo que faltaba (`Indexadores.cs`): con parámetros opcionales, `params` o nombres, por la llamada y con todos sus valores (`t.set(2, 1, 3, 9)`; su declaración, sin ninguno); dos que en JC tienen la misma firma (`this[T]` y `this[object]`: el segundo, `get_2`); y uno explícito de una interfaz, solo (con el nombre del de la interfaz) o junto a uno de la clase (la interfaz cambia el suyo, `I_get`, y las clases que lo implementan con uno normal le reenvían). Su caso, `MasIndexadores`. De las 9 que lo esperaban, 8; `gtest-124` pide además `default(T)`, fuera | ✅ 28-nov |
| **18, `??` y `?.`** | 24 | **9** (eran 0) | por el traductor, y no al lenguaje (Eduardo, 28-nov: *«A mi el operador ? no me gusta. Si lo hace el traductor por mi bien pero al lenguaje no se lo añadimos.»*; y: *«Se puede utilizar un operador terciario que verfique que no es null»*, que es lo que se escribe): `x?.W`, `(x != null ? W : null)`, con `x` en una temporal si calcula algo y lo que da un número en su caja; uno detrás de otro, anidados; como sentencia, un `if`; detrás del `?`, lo del programa (también una extensión e `?[i]`) y lo de .NET que el traductor sabe; y nada de dentro se adelanta, que iría antes de mirar el null (`Interrogacion.cs`; su caso, `Interrogacion`). Dos arreglos de paso: el `ToString()` de una cadena null no lanzaba (`CsSystem.String_ToString`), y un array donde va un `object` se escribía (en JC no es un objeto: rechazado) | ✅ 28-nov |
| **19, los patrones** | 8 | **1** (eran 0) | `e is T x` por el traductor (Eduardo: *«OK, el tema 19 por el traductor»*; `Patrones.cs`): `x`, declarada delante con lo que vale (`T x = (e is T ? (T) e : null)`, un número con su caja) y en su sitio la prueba; en un while o un for, en cada vuelta; el mismo nombre en dos ramas, en JC con otro (`s_p1`); `e` que calcula, a una temporal (su caso, `Patrones`). De las 4 que lo esperaban, 1: las otras 3 preguntan `o is string` con `o` un object, y en JC `string` no es una clase (tras `is` no se puede escribir: lo dijo una sonda); eso sería del lenguaje. El `switch` con patrones y los demás, fuera | ✅ 28-nov |
| **20, los `struct`** | 117 | 23 | los tipos por valor: se copian al asignarlos, pasarlos o devolverlos, y nunca son null. En todo Mono, 88 pruebas sólo esperan esto. **Aplazado**, para mirarlo más despacio (Eduardo, 28-nov: *«Lo del struct es delicado. Yo lo veo útil para interactuar con C o con un dispositivo. Igual se podía crear una clase struct con algunos métodos especiales y por dentro utilizar un array de bytes. Pero yo lo aplazaría de momento.»*): su entrada, en `PENDIENTES.md` («No hay `struct`»), con las dos caras —la forma en bytes, para C y los dispositivos, y la copia de C#— | ⏸️ aplazado el 28-nov |
| **21, los delegados y los eventos** | 205 | 0 | un método guardado como un valor —en una variable, pasado, llamado después—, con su lista (`+=`, `-=`), a la que se llama allí mismo; un evento, uno que fuera de su clase sólo admite eso. Lo de BP no vale: su `event` tiene un suscriptor y `raise` encola, y `obj::metodo` no es un valor. En todo Mono, 127 pruebas sólo esperan esto: unas 64 a tiro por el traductor, con clases como Java antes de las lambdas; 37 piden además delegados genéricos (`Func`, `Action`) y 26, lambdas. **Aplazado** (Eduardo, 28-nov: *«Aplazalo, de momento, es algo complicado. Si mi memoria no me falla en Módula 2 y en Turbo Pascal se podian declarar variables de tipo función. En cierto modo los eventos ya son eso pero nuestros eventos están fijados a unos parámetros concretos. Es un tema interesante pero hay que pensarlo un poco mas.»*): su entrada, en `PENDIENTES.md` («No hay variables de tipo función»); la propuesta, en `notas/V9_H4_mono.md` | ⏸️ aplazado el 28-nov |
| **22, los genéricos** | 910 | **204** (eran 184) | por el traductor (Eduardo: *«OK, por el traductor»*). Los de C# iban desde V8 (`#793`: `T` borrada, los números en su caja y el cast al salir); faltaban tres piezas. (1) **Varias restricciones** (`where T : J, I`): `T` es la primera, como en Java, y lo de las demás, con su cast (`((I) t).M()`); el objeto de un miembro de una interfaz, también si la primera la implementa: C# lo llama por ella, con sus valores por defecto (`gtest-630`, que en la primera vuelta no compilaba en JC). (2) **El método puente** (`Puentes.cs`): lo que implementa o redefine con un tipo concreto lo que se declaró con `T` (`int Saca ()` y `T Saca ()`) lleva el suyo con otro nombre (`Numeros_Saca`) y un puente con la firma de la interfaz o del padre, que le reenvía, con las cajas (JC no acepta otro tipo de retorno: lo dijo una sonda); sólo los métodos. (3) **`Dictionary<K, V>`**, en `CsSystem`: sobre dos listas, como la `Hashtable` (el `Map` de BP ordena sus llaves, y C# lo recorre en el orden en que entran), con el indexador, `Add`, `ContainsKey`, `ContainsValue`, `Remove`, `Count`, `Keys`, `Values`, el inicializador, el `foreach` con sus pares y `KeyNotFoundException`. Sus casos, `VariasRestricciones`, `Puentes` y `Diccionarios`. De las 20: 6 por las restricciones, 6 por el puente, 2 por los dos y 6 por `Dictionary`. Lo que queda: lo aplazado (`struct`, 48; los delegados, 47), lo de .NET (`IEnumerable<T>`…) y, fuera por el diseño de `#793`, lo que pide saber `T` al ejecutar | ✅ 28-nov |

**El lote, con lo del tema 12** (28-nov): 852 funcionan (eran 848: las tres del tema y `test-49`, de los enums, que tenía
`case null`), fallan las mismas 6 y ninguna de las que funcionaban ha dejado de hacerlo; los casos del traductor, 53 bien;
la suite del compilador, 464. La red, tras el cambio del compilador: la paridad, 221 de 221; MOD8, 212 y los 9 de
siempre; dos workers, 221; las pruebas de C, 116 de 117, por un sabotaje de `test-cola` que no llegó a arrancar (`#918`).
Con los temas 14 y 15 (28-nov): 857 y después 860, sin perder ninguna; los casos del traductor, 55 bien. Con el 16: 905, sin perder ninguna; las 8 que en el primer lote se traducían mal (no compilaban en JC), arregladas o rechazadas con su motivo; los casos, 56. Con el 17: 913; una que funcionaba dejó de traducirse (`test-named-01`: un nombre en su orden, en un indexador sin `get`) y volvió con el arreglo; los casos, 57. Con el 18: 922; las dos que la primera vuelta tradujo y fallaban, una arreglada y otra rechazada; los casos, 58. Con el 19: 923; los casos, 59. Con el 22: 943; la primera vuelta, 942, y `gtest-630`, que no compilaba en JC (arreglada); ninguna perdida; los casos, 62. Con lo del `bool`: 943, sin cambiar ningún veredicto (las pruebas se comprueban solas); los casos, 63.

**Cerrado el 28-nov** (Eduardo: *«Si cierra H4. Y también arregla lo del bool»*). Del 12 al 22, todos los temas, vistos: casi todo por el traductor y `CsSystem`, y del lenguaje, sólo `case null` (dicho y probado, que ya lo hacía); el 13, sin cambios, y el 20 (`struct`) y el 21 (los delegados), aplazados a `PENDIENTES` («No hay `struct`», «No hay variables de tipo función»). En el lote de Mono, de 848 a 943, sin perder ninguna; los casos del traductor, de 53 a 63. Al cerrarlo, lo que se vio con el 22: un `bool` como texto (la suma de cadenas, `WriteLine`, un formato, `$"…"`, un `bool?`) salía «true» y en C# es «True»; ahora, como C# (su caso, `Booleanos`). Los commits: `af984542` (12 y 13; y `eccf96c` en `toolchain`), `9bb87cca` (14 y 15), `86d66b56` (16), `e513c52d` (17), `a0469545` (18), `0cb0cfe2` (19), `d81a8e8f` (20, aplazado), `1a061204` (21, aplazado), `7bcb5815` (22) y `cd46dd42` (el `bool`).

#### 🧩 H5 — la UART del PC (abierto el 28-nov; Eduardo: *«Para H5 ( o el que corresponda ) hacemos un UART para PC»*) · ✅ **CERRADO el 5-dic**

Eduardo, 28-nov: *«Para H5 ( o el que corresponda ) hacemos un UART para PC . Con la misma interfaz que la clase UART por
hardware pero con diferente constructor. Yo haría algo similar a lo que hicimos con el I2C, una clase base y dos
subclases que heredan de ella.»* O sea, la forma del H3: una base; la de la UART del micro (su número y sus pines, la
`Uart.Port` de hoy) y la del PC (el nombre del puerto: `COM40`, `/dev/ttyUSB0`), con los mismos métodos; se cambia el
constructor y nada más. Es lo que ya estaba dicho para V9 (`#723` y «La UART, de Eduardo (7-nov)»: una interfaz y la clase
del micro y la del PC, casi iguales), con la forma del I2C.

- **Lo que hay hoy:** en el PC, las dos VMs SIMULAN la UART —escriben `[uart] write …` en la salida y leen ceros—, y la
  red de paridad cuenta con eso.
- **El banco de pruebas** (28-nov): el par de puertos virtuales del PC de Eduardo, com0com 2.2.2.0, **COM40 ↔ COM41**:
  probado en los dos sentidos (una línea y 4 KiB con los 256 valores; desde Python y desde .NET), a la velocidad de un
  cable y con las líneas de control cruzadas, como un null-modem. La VM en un extremo y, en el otro, un programa de prueba
  u otra VM.
- **Por analizar, al empezarlo:** los nombres (como `I2C`, `HardI2C` y `SoftI2C`); qué hace la del PC en una placa y la
  del micro en el PC; la cascada, Java y después C; lo que pide a las dos VMs —abrir un puerto del sistema, leer con
  plazo, soltarlo— y qué pasa con la simulación de hoy; y cómo encaja con los streams (`#723`), que el plan del 14-nov
  ponía debajo de los dispositivos.

**Analizado y decidido el 28-nov** (`notas/V9_H5_uart_pc.md`). Eduardo, al empezarlo: *«Aquí sería interesante ver como
está hecha la de Java ( creo que es una interfaz que la implementan diferentes librerias ) . Lo que me interesa de la
versión de Java es que creo que utiliza un InputStream y un OutputStream, así que ahí tenemos un ejemplo real de streams.
Es por si sirve de inspiración, na hace copiarlo al pie de la letra.»* Lo de Java, mirado en la purejavacomm del IDE (con
`javap`): la API de `javax.comm`, que traen varias librerías (la de Sun, RXTX, purejavacomm), cada una en su paquete;
`CommPort` y `SerialPort` son clases abstractas, la interfaz es `CommDriver` (el enchufe de cada librería), y el puerto da
un `InputStream` y un `OutputStream`. Lo que enseña para los streams (`#723`): el puerto no es un stream, da dos; la
espera es del puerto; el plazo vencido no puede ser «se acabó» (purejavacomm devuelve -1, y el IDE lo envuelve:
`SerialBlockingInputStream`); y `read` devuelve lo que hay (`SerialLoQueHay`, `#618`). Decidido (Eduardo: *«OK»*): (1)
el H5 sin los streams: las clases con los métodos de hoy, y los streams después, encima de la base; (2) los nombres,
`UART`, `HardUART` y `PcUART`; (3) `PcUART` en una placa (y en el micro simulado), un error, y `HardUART` en el PC, la
simulación de hoy; (4) en Java, purejavacomm, la del IDE, que pasa a miVM; (5) Linux, después de Windows. De los plazos
(Eduardo: *«Normalmente se establece una propiedad timeout de escritura y otra de lectura, si se pasa el límite se dispara
un error ( diría que así es como lo tiene la librería Serial de C# ). Personalmente lo encentro bastante molesto así que
suelo utilizar IsAvaible() o similar antes de leer para no bloquear el hilo de ejecución.»*): el plazo no lanza —`read`
devuelve los que ha leído—, `available()` no bloquea y, con plazo 0, `read` no espera, como ya hacía `Uart.Port`. Y
`PcUART`, en su módulo, `modPcUart`, como `modSoftI2C` (Eduardo: *«No tenemos un módulo IO?»*: `IO` va embebido en las
imágenes y lo importa cualquier programa con ficheros, y para heredar de `Uart.UART` importaría `Uart`, 3–4 KB más en la
C3 y la C6; *«OK»*).

- **Hecho** (28-nov): en `Uart`, la base `UART` (como si fuera abstracta, como `I2c.I2C`: `release()` y el destructor, una
  vez, y cada una suelta lo suyo), `HardUART` (lo de `Port`) y `Port extends HardUART` (un solo constructor: lo ya
  compilado enlaza). `modPcUart.PcUART`, con dos constructores (8N1, y con el formato), lo que se valida en BP y los textos
  de los errores (todos en menos de 90 bytes). Cinco builtins, 340–344 (`BUILTINS.md`), que devuelven números —un puerto,
  lo hecho, o de -1 a -5—: los textos, en BP, iguales en las dos VMs y fuera de las placas. miVM: `PuertosPc`, con
  purejavacomm (lee lo que hay; DTR y RTS a 1), y la dependencia, en su `pom`. VM-C: `uart_pc_host.c`, con Win32
  (`CreateFile`, `SetCommState`, `SetCommTimeouts`, `ReadFile`, `WriteFile`, `ClearCommError`) y termios en Linux
  (`TIOCEXCL`, que se quita al cerrar, y un `flock`; `poll`; `FIONREAD`), que sólo registra el `main` del PC; la fachada, en
  `uart.c`; y lo que quede abierto, cerrado al final del RUN, y dicho. La pila del `switch` de builtins en la Pico, la
  misma (2128 B, con `-fstack-usage`). La documentación: la referencia §14.5 y §14.5.1, en las dos lenguas, y sus Markdown.
- **Probado:** `samples/UartPcPar.bp` (abre los dos extremos del par; fuera de la red): un byte, una línea y 4 KiB con los
  256 valores en los dos sentidos; `available()`; plazo 0; plazo sin nada; menos de lo pedido; y los errores (no existe,
  ocupado, un formato no válido, usarla tras `release()`, abrirla otra vez). En Windows, con COM40 ↔ COM41: las dos VMs,
  igual byte a byte, en MOD9 y en MOD8. En Linux (la Ubuntu de WSL, con dos pseudoterminales unidos por un puente de
  Python, como com0com): la VM-C, lo mismo salvo el nombre del puerto y el fin de línea; salió que `TIOCEXCL` se queda en
  el terminal mientras otro lo tenga abierto, y no se podía volver a abrir (arreglado). Los once samples de `Uart.Port`,
  compilados con la stdlib de antes y con la nueva, y en las dos VMs con las dos: la misma salida (en `BusDosHilos`, de
  tres hilos, una línea cambia de sitio, igual en las dos VMs: es de orden libre).
- **La red** (28-nov, tarde): VERDE salvo las pruebas de C, 116 de 117, por `test-cola`, que acabó por el tope de tiempo
  con el equipo cargado; sola, PASS (`#918`). La paridad, 221; MOD8, 212 y los 9 de siempre; dos workers, 221.
- **Falta:** la VM-Java en Linux (pide un JDK en la Ubuntu de WSL); ver en una placa que `PcUART` da su error (con las
  imágenes nuevas, en un lote); y `#919`, la VM-C del PC en Linux, que no compila ni lee rutas del PC tal cual.
  **1-dic** (`#921`): `#919`, hecha y cerrada (`d069c1e` de `runtime`); y la Ubuntu de WSL ya tiene JDK (el OpenJDK 8),
  con la VM-Java corriendo programas desde el IDE y con `bp`. Falta aún `UartPcPar` en la VM-Java de Linux; para un
  puerto de verdad, el cable USB-TTL de Eduardo ya llega a la Ubuntu (`ttyUSB0`, por `usbipd`).
- **Para qué** (Eduardo, al acabar el día): *«la importancia de poder utilizar un puerto serie es que podemos comunicar
  con las placas, podemos utilizar un adaptador USB-TTL o un adaptador USB-RS485 y comunicar con otros dispositivos, etc.
  Así que nos da mucho juego.»* Visto para después: un USB-RS485 que lleve el sentido de la línea por RTS (los hay; casi
  todos lo hacen solos) pediría poder mover RTS, que hoy va fijo a 1.
- **Visto en las placas** (5-dic, tras el descanso; Eduardo: *«continuamos, H5»*; a grabarlas, *«Sí, las dos»*): la S31
  y la Nucleo, con las imágenes de hoy —la stdlib embebida de `#931`— y el `Stdlib.pack` nuevo (en la Nucleo, su zona
  de packs formateada: *«Sí, formatéala»*). `samples/UartPcPlaca.bp` (nuevo; para una placa o el micro simulado, con
  nombres de puerto que no existen en un PC: allí no abre nada): los dos constructores dan «PcUART: en una placa no
  hay puertos del PC (usa Uart.HardUART)»; lo que la clase valida en BP, el mismo error que en el PC; y cien intentos
  seguidos y el GC, sin nada que soltar. 6 de 6 en el micro simulado, en la S31 y en la Nucleo, a mano y en la tanda
  (`compat/informes/tanda_931_5dic.md`, por sus comprobaciones).
- **Y con un puerto de verdad** (el FTDI del PC de Eduardo, con TX y RX unidos, COM18): `samples/UartPcBucle.bp`
  (nuevo; fuera de la red, como `UartPcPar`): un byte, una línea y 4 KiB con los 256 valores, `available()`, los plazos,
  los errores (ocupado; usarlo tras `release()`) y otras velocidades y formatos (9600 8N1, 57600 8E1, 230400 8O2, 115200
  7E1 y 921600 8N1 con 4 KiB). Las dos VMs de Windows, igual byte a byte, en MOD9 y en MOD8, y dos veces seguidas.
- **CERRADO el 5-dic** (Eduardo: *«OK, cierra H5»*): lo que faltaba, hecho —la VM-Java en Linux (5-dic, por la
  mañana), `#919` (1-dic) y verlo en una placa (arriba)—. Fuera del hito, para después: mover RTS (arriba); en el IDE,
  conectar con una placa detrás de un pseudoterminal (`#933`, hecha el 7-dic); y, de las notas («cuando se quiera»),
  el PC hablando con un programa de la placa por un adaptador USB-serie.

#### 🧩 H6 — la PIO del RP2350, `modPio` (abierto el 29-nov; Eduardo: *«OK, H6»*) · ✅ **CERRADO el 7-dic**

Eduardo, 29-nov: *«Estoy pensando en hacer una librería para la PIO de la Pico. Sería un módulo ModPIO . A parte de la
clase PIO tendríamos un PioSPI, un PioI2C y un PioUart. Como ya tenemos conectado el sensor SPI podríamos intentarlo con la
PIO a ver que tal.»* Y con la documentación de MicroPython (*«Si te sirve puedes mirar la documentación de Micropython»*:
`rp2.PIO`, `rp2.StateMachine`, `rp2.asm_pio`). El planteamiento de base, el del 2-oct (`V7_IDEAS` §H10): sin ensamblador
—el programa se escribe con métodos, uno por instrucción—, en su módulo y, en el PC, sólo se escribe el programa. El
análisis y las fases, en `notas/V9_H6_pio.md`.

- **El modelo** (Eduardo: *«La Pico tiene pocos periféricos y de ahí la necesidad de la PIO. Tenemos 2 I2C y supongamos
  que necesitamos 4, o lo mismo con el SPI tenemos 2 y necesitamos 4. Hemos de poder seleccionar una máquina o las 2, y
  dentro de cada máquina mas de un programa ( cortos porque no hay mucho espacio )»*, la «máquina», la PIO; y a la forma
  propuesta: *«Si, lo has entendido perfectamente»*): `modPio.PIO(n)`, la PIO que se elige (el RP2350 tiene 3, con 32
  instrucciones que comparten sus 4 máquinas), con lo que lleva cargado y lo que le queda; `modPio.Program`, un programa
  —el writer: se escribe una vez y lo corren varias máquinas, cargado una vez en cada PIO—; `pio.stateMachine(programa)`,
  una máquina suya que lo corre; y `PioSPI`, `PioI2C` y `PioUART`, los buses, que reciben la PIO. Cambia lo del 2-oct en
  una cosa: ahora hay clase de programa (entonces se descartó la de MicroPython, una subclase con `this.` delante de cada
  instrucción; un `Program` con los métodos del writer no lo pide). El módulo, `modPio`, y no `RP2350` (la regla del
  24-nov: los opcionales, `modX`).
- **Lo que cabe** (medido con `pioasm`): el I2C de los ejemplos de la Pico, 18 instrucciones; el SPI, 2 (modos 1 y 3, 3);
  la UART, 4 para enviar y 4 para recibir: los cuatro, 28 de las 32 de una PIO. Con 4 I2C y 4 SPI, los 2 y 2 del
  periférico y otros 2 y 2 en la PIO 0: sus 4 máquinas y 20 de sus 32 instrucciones.
- **La fase 1, el writer, hecha** (29-nov): `modPio.Program(nombre)`, con `addJump`, `addWait`, `addIn`, `addOut`,
  `addPush`, `addPull`, `addMov`, `addIrq`, `addSet`, `addNop` y `addWord`; `addLabel`, `addWrapTarget` y `addWrap`;
  `.side()` y `.delay()` sobre la última; `setSideset`; y `getInstructions()`, `getWrapTarget()` y `getWrap()`. Los
  operandos, con nombre (`X`, `PINS`, `NONE`…; `PIN` vale para `JMP` y para `WAIT`), y cada instrucción los pasa a su
  código. Las comprobaciones de `pioasm`, con su nombre (también la de un side-set obligatorio que falta). Su prueba,
  `samples/PioCodigos.bp`, al corpus: el `ws2812` de la SDK, `spi_cpha0`, `spi_cpha1`, `uart_tx` y `uart_rx` de los
  ejemplos, el parpadeo de MicroPython y uno con todas las instrucciones y operandos dan los códigos y el wrap de
  `pioasm` (el del build de la Pico); y 19 cosas que `pioasm` rechaza, su error. En las dos VMs igual, en MOD9 y en MOD8.
- **La fase 2, la PIO y la máquina, hecha** (29-nov; *«OK»*): `modPio.PIO(n)` (`stateMachine(programa)` y
  `stateMachine(i, programa)`, `freeInstructions()` y `freeMachines()`) y `modPio.StateMachine`: la configuración antes de
  arrancarla (`setFreq`, `setOutPins`, `setSetPins`, `setInBase`, `setSidesetBase`, `setJmpPin`, `setOutShift`,
  `setInShift`, `setFifoJoin`) y `active`, `isActive`, `restart`, `exec`, `put`, `get`, `rxLevel`, `txLevel`, `transfer` y
  `release` (también su destructor). Cada programa, una vez en cada PIO, con cuántas máquinas lo usan.
  - **Sus trece primitivas (345–357), en `modPio.bp` y no en `Core`** (Eduardo: *«La PIO es exclusivo de la Pico, yo no
    pondría en la Core que es para todos. Yo lo pondría todo en modPio»*): `gen_builtins.py` las lee de ahí (`PROPIAS`),
    con sus ids detrás de los de `Core.bp`. Lo que lo trajo: con ellas en `Core.bp`, `Core.mod` salía con las mismas 263
    líneas de interfaz en otro orden —el `HashMap` de sus nombres (`Symbol.Scope`) crecía: de 379 a 392, con el umbral en
    384— y cambiaban los 40 módulos de la stdlib. Así, `Core` no cambia. (El orden de una interfaz depende del tamaño de
    ese mapa en cualquier módulo: no se ha tocado; a `Core` le caben 5 nombres más.)
  - **Números, no textos** (los pone `modPio.bp`); `put` y `get` esperan cediendo el turno, y `rxLevel()` y `txLevel()`
    dicen cuántas hay, para no esperar (sin plazos que lancen); `transfer`, una palabra por cada una en C, en tramos de 32,
    con un plazo de 100 ms sin avanzar: «la máquina no contesta». Los pines de OUT, SET y el side-set se toman al
    arrancarla, con la marca de un bus en la HAL (`BPVM_GPIO_TIPO_PIO`): «PIO 0, máquina 1: el pin 2 es del SPI 0» al
    pedirlos, «el pin 6 es de la PIO 0» a quien los pida después, y al reset al soltarla. La frecuencia, contra el reloj
    del sistema: de 2289 Hz a 150 MHz.
  - **El reparto:** la fachada, `bpgenvm-c/src/pio.c`, de todas las familias; el backend, `pico/pio_bp.c` con la SDK
    (compartido con el NeoPixel de la placa: `pio_claim_unused_sm`, `pio_can_add_program`; la SDK reubica los saltos); en
    el PC, `src/pio_host.c` y `PioSim` de miVM, las líneas `[pio] …` con lo leído a 0 (también en el micro simulado); en
    otra familia, «esta placa no tiene PIO».
  - **Las pruebas:** `samples/PioMaquinas.bp`, al corpus (el PC: 16 errores con nombre; igual en las dos VMs, en MOD9 y en
    MOD8, y por `bp run`); y `samples/PioPlaca.bp`, en la Pico 2 W: **19 de 19** —el eco por las FIFO, `transfer` de 3
    bytes por arriba y de 100 palabras en 4 tramos, una máquina que no contesta, el GP15 que sale y vuelve por la PIO, sus
    pines en la HAL, un programa para dos máquinas, `exec`, `restart` y la frecuencia más baja—, dos veces seguidas; y
    tras parar desde fuera un programa que tenía una máquina con su pin, la PIO entera y el pin libre. La pila de
    `bpvm_call_builtin`, la misma (2128 B, con la orden del firmware). Las cinco ESP32 y las dos STM32, compiladas (sin
    grabar). La red, VERDE (21:23): la paridad 224, MOD8 215 (los 9 SKIP de siempre), dos workers 224, las pruebas de C 117 de 117 (`check-builtins`: «345 builtins en Core.bp (8 alias) y 13 en modPio.bp»), el micro simulado 16 de 16, la sombra 15 de 15 y el estrés.
  - **Queda de la fase 2:** los pines del 32 al 47 (el RP2350B pide la base 16 de la PIO): todavía no, la máquina no
    arranca y lo dice al diagnóstico (al cerrar el H6, a las sueltas: `#953`). Y en la Pico 2, la zona de packs con
    160 KB libres (dos `Stdlib` borrados): la próxima vez, formatearla.
- **La fase 3, los buses: `PioSPI`, hecho** (29-nov; Eduardo: *«OK, fase 3»* y, a la propuesta, *«OK»*):
  `modPio.PioSPI(pio, sck, mosi, miso, baudrate, mode)`, un `Spi.SPI` como `HardSPI` y `SoftSPI` —sólo cambia el
  constructor, que recibe la PIO—, con `write`, `read`, `transfer` y `openDevice` (el CS, por GPIO). Gasta una máquina;
  su programa, el de la SDK (`spi_cpha0`, 2 instrucciones; `spi_cpha1`, 3), escrito con el writer, y CPOL con el
  side-set al revés (la SDK invierte la salida del pin): cuatro programas (`modPio.__spiPrograma`, con los códigos de
  `pioasm`), cada uno cargado una vez en su PIO. 4 ciclos de la PIO por bit (hasta 37,5 MHz). Un dispositivo con otra
  velocidad le cambia el divisor; con otro modo, la máquina cambia de programa. Los bytes, por `transfer`, en tramos de
  64. MISO, de entrada por la HAL (en el RP2350, un pad sin configurar se lee 0).
  - **Lo que le faltaba a la PIO:** el estado de los pines al arrancar, como MicroPython (`out_init`, `set_init`,
    `sideset_init`): `Program.setOutInit`, `setSetInit` y `setSidesetInit`, con `modPio.OUT_LOW`, `OUT_HIGH`, `IN_LOW` e
    `IN_HIGH` (ya no hace falta el `set pindirs` del principio); y, interno (`StateMachine.__syncBypass`), MISO sin el
    sincronizador de la entrada, como la SDK. La configuración de una máquina, de 20 a 24 enteros; en el PC, la línea
    `start` dice `init=…` y `bypass=…`. Al arrancar, los pines de IN y JMP, con la entrada pasando.
  - **Las pruebas:** `samples/PioSpiContrato.bp`, al corpus: la secuencia de `SpiContrato`, copiada sin tocarla, con
    `HardSPI` y con `PioSPI`; en la Pico 2 W con el BME688, **40 de 40** (el id, la calibración, un registro escrito y
    releído, el modo 3 y los errores), dos veces seguidas. `PioCodigos`, con los cuatro programas y tres errores de los
    `set…Init`; `PioMaquinas`, con el estado de los pines y dos errores; `PioPlaca`, 22 de 22 (el espejo sin `set
    pindirs`, un pin a 1 que lee otra máquina, y libre al soltarlo). Medido (500 lecturas de un registro; 2560 bytes): el
    registro, 0,98 ms (`HardSPI`, 0,25; `SoftSPI`, 1,49); los bytes, 35 ms a 1 MHz y 16 a 10 MHz (`HardSPI`, 26 y 4;
    `SoftSPI`, 1176): a 10 MHz, 500 de 500 en los modos 0 y 3. Las cinco ESP32 y las dos STM32, compiladas. La red, VERDE: la paridad 225, MOD8 216 (los 9 SKIP de siempre), dos workers 225, las pruebas de C 117 de 117, el micro simulado 16 de 16, la sombra 15 de 15 y el estrés.
  - **Visto de paso, la errata RP2350-E9:** un pin que estaba a 1 y vuelve al reset (de entrada, con su pull-down) se
    queda a unos 2,2 V y se lee 1. La prueba no lo da por 0: mira que queda libre.
  - **La zona de packs de la Pico 2, formateada** (Eduardo: *«OK»*; le quedaban 160 KB, con dos `Stdlib` borrados, y el
    nuevo no cabía): grabado el `Stdlib.pack` nuevo, y quitado de `/lib` el `modPio.mod` que se subió para probar antes.
    Con el del pack, otra vez 40 de 40 y 22 de 22.
- **La fase 3, `PioUART`, hecha** (6-dic, `ef3127a` de `runtime` y `ad358f9` de `toolchain`; Eduardo: *«Para esta
  tarde podemos probar la PIOUART en la Pico2»*):
  `modPio.PioUART(pio, tx, rx, baudrate, dataBits, stopBits, parity)`, una `Uart.UART` como `HardUART` y `PcUART` —sólo
  cambia el constructor, que recibe la PIO—, con `write`, `read`, `available` y `release`; sólo 8N1 (otro formato, su
  error). Dos máquinas, una por sentido (con `tx` o `rx` a -1, una sola), con los programas de la SDK (`uart_tx`, 4
  instrucciones, y `uart_rx`, 9, con la comprobación del bit de parada), escritos con el writer y cargados una vez en
  su PIO; 8 ciclos por bit. El pin de RX, de entrada y con pull-up, por la HAL.
  - **Lo que el BP solo no hace, cuatro primitivas (359–362, en `modPio.bp`):** recibir por interrupción, a un búfer
    de 512 —el anillo de las UART del micro (`#473`), con su clave aparte; en la Pico, 6 ranuras: las 2 UART y 4
    PioUART—, y un `write` que vuelve cuando sus bytes han salido por el pin, así que el fin del programa o un
    `release` no cortan los últimos. En la placa, un manejador por PIO en su IRQ 0; en el PC, las líneas `[pio] uart …`,
    sin nada que leer.
  - **Las pruebas:** `samples/PioUart.bp`, al corpus (el PC: lo que haría la placa y 19 errores con nombre, igual en las
    dos VMs); y `samples/PioUartPlaca.bp`, en la Pico 2 W contra un eco en el PC por un FTDI (el cable del banco: el TX
    de la PioUART en el GP1 y su RX en el GP0): **9 de 9** —una línea, los 256 valores, `available()`, `read` con plazo
    0 y con un plazo que vence, 8 KiB seguidos con 384 en vuelo, y soltarla y abrirla otra vez—, a 9600, 115200 y
    921600, dos veces seguidas cada una; el eco devolvió los 8492 bytes de cada pasada, ni uno más. Y aparte: 600 bytes
    escritos justo antes de acabar el programa, sin soltarla, llegan los 600; y con el búfer lleno, esperan 511, y se
    leen.
  - **Las otras familias**, compiladas con lo común nuevo (las ranuras del búfer en `uart.c`, los builtins): las seis
    ESP32 y las dos STM32, sin un error. Sin grabar: la PIO sólo está en la Pico.
  - **Visto de paso, en `PioSPI` y en `PioUART`:** al acabar el programa, sus máquinas morían antes que ellas (los
    objetos vivos se destruyen del más nuevo al más viejo) y su destructor tocaba una máquina ya suelta: «el destructor
    de modPio.PioSPI lanzó…», y el pin de MISO, sin soltar. Arreglado con sus máquinas como campos `owner`: mueren con
    ellas y antes que su destructor, que ya no las tiene (null) y no toca una muerta.
  - **Sin ver:** el aviso de los bytes que no caben en el búfer, que nombra a la PioUART, va al log de la placa, y con
    `log=0` (lo de serie) no se apunta, como el de la HardUART. Y al hacerla, `#942`: la HardUART de la Pico y la de las
    ESP32 pueden cortar lo último que escribieron al soltarla.
- **La fase 3, `PioI2C`, hecha** (7-dic, `e8414bb` de `runtime` y `32cb544` de `toolchain`; Eduardo: *«He conectado el
  BME280 en GP0 y GP1. Lo puedes probar con el I2C0 para verficar que todo funciona y cuando lo tengas listo por el
  PIOI2C»*): `modPio.PioI2C(pio, sda, scl)` y con el baudrate (100 kHz por omisión, hasta 1 MHz), un `I2c.I2C` como
  `HardI2C` y `SoftI2C` —sólo cambia el constructor, que recibe la PIO—, con sus límites (3 mensajes, 256 bytes) y los
  textos de `SoftI2C`; una operación a la vez. Una máquina, con el programa `i2c` de la SDK (18 instrucciones), escrito
  con el writer y cargado una vez en su PIO; 32 ciclos por bit. La SDK pide SCL = SDA + 1; aquí vale cualquier
  distancia (con otra, otro programa).
  - **Lo que le faltaba a la PIO:** la configuración de una máquina, de 24 a 26 enteros: la entrada de su programa (la
    máquina arranca ahí, y `restart` vuelve ahí) y los pines en colector abierto (como `i2c_program_init` de la SDK: su
    pull-up, y la salida al revés y a 0). Una de 24, la de un `modPio` de antes, vale.
  - **La transacción, en C (el builtin 363, en `modPio.bp`):** la de `pio_i2c.c` de la SDK, entera, sin volver a BP:
    START; por mensaje, su dirección y sus bytes, con un repeated START entre dos; y STOP. Cada byte vuelve por la FIFO
    de recibir. Un NAK en cualquier byte que se escribe, -1, como el periférico y `SoftI2C` (la SDK deja pasar el del
    último); una máquina que no avanza en 100 ms (un dispositivo que sujeta el reloj), su error. Tras los dos, la
    máquina vuelve a su entrada y suelta el bus con un STOP. En el PC, una línea `[pio] i2c …` por transacción y lo
    leído, 0.
  - **Las pruebas:** `samples/PioI2c.bp` y `samples/PioI2cContrato.bp` (la secuencia de `I2cContrato`, copiada por un
    script sin tocarla, con `HardI2C` y con `PioI2C`: en el PC, 34 iguales), al corpus, iguales en las dos VMs, en MOD9
    y en MOD8; `PioCodigos`, con el `i2c` y las órdenes de `pioasm`. En la Pico 2 W con el BME280 en GP0 y GP1 (antes,
    el I2C 0 del periférico en esos pines, bien): el contrato, 29 iguales y 14 que sólo cambian de idioma, las mismas
    que el periférico frente a `SoftI2C`, caso a caso; y `samples/PioI2cPlaca.bp` (no va en la red), **23 de 23**: el
    id y la calibración por los dos buses, una medida a 100 kHz, 400 kHz y 1 MHz, el scan, una dirección que no
    contesta y el bus sigue bien, 250 bytes en una transacción (el periférico no: pasa de 20 ms) y 256, dos hilos con
    el mismo bus, la última máquina de otra PIO, y el periférico, que vuelve a tomar los pines. Dos veces seguidas
    cada una. Medido (500 lecturas de un registro): 1,17 ms a 100 kHz y 0,88 a 400 kHz (el periférico, 0,68; por
    software, 2,7); el builtin solo, 0,42 ms, casi todo el bus: lo de más es el `writeRead` de BP (sus comprobaciones,
    el cerrojo y el `try`).
  - **La pila** de `bpvm_call_builtin`, la misma (2128 B, con la orden del firmware). La zona de packs de la Pico 2,
    formateada otra vez (Eduardo: *«Formatear y grabar»*: el `Stdlib.pack` nuevo no cabía) y el pack, grabado. Las
    seis ESP32 y las dos STM32, compiladas, sin grabar. La red (15:50), sin rojos nuevos: la paridad 229, MOD8 220 (los
    9 SKIP de siempre), dos workers 227 (los dos de `#941`), las pruebas de C 117 de 118 (`test-cola`, el tope de
    `#918`: sola, bien, en 279 s), el micro simulado 16 de 16, la sombra 15 de 15 y el estrés.
- **La documentación, hecha** (7-dic; Eduardo: *«OK, haz la documentación»*): `referencia.html`, §14.5b, en los dos
  idiomas —qué es la PIO; los tres buses, con un ejemplo (un BME280 por `PioI2C`), lo que gasta cada uno, lo medido y
  sus pines; y un programa propio, con el parpadeo de los ejemplos de MicroPython, y los métodos de `Program`, `PIO` y
  `StateMachine`—; y, en el I2C, el SPI, la UART y el NeoPixel, la referencia a ella. Los dos ejemplos, compilados por
  `doc_frags` y corridos en las dos VMs y en la Pico 2 W (el del bus, con el BME280: su temperatura).
- **Cerrado el 7-dic** (Eduardo: *«Los pines a pendientes y cerramos H6»*): los pines del 32 al 47, a las sueltas,
  `#953`.

#### 🧩 H7 — el IDE en dos idiomas (abierto el 2-dic; Eduardo: *«Date un hito, el siguiente»*) · ✅ **CERRADO el 5-dic**

Eduardo, 21-nov: *«En el IDE me gustaría poner todos los textos como resources y poder cambiar fácilmente entre inglés y
español. En un futuro podemos añadir algún idioma adicional pero no en V9.»* Y el 2-dic: *«El IDE, pongamos los textos en
resources y hagamos que se pueda cambiar de idioma. Es grande pero es bastante sistemático»*. El análisis, en
`notas/V9_H7_idiomas.md`.

- **El censo** (2-dic, `notas/V9_H7_idiomas/censo.py`): unos 1 300–1 500 textos distintos que ve el usuario —la
  ventana, ~280; la consola del IDE, ~400; los comandos (la etiqueta del botón, su globo, que es también lo que lee la IA
  por MCP, sus parámetros y sus resultados), ~490; otros, ~100; y parte de ~500 sin clasificar—, muchos en trozos de una
  frase: del orden de mil claves. No se traducen las trazas de diagnóstico, `bp` ni lo que dicen el compilador y las VMs.
  Más que los «unos doscientos» del 21-nov, contados por encima.
- **El mecanismo, la convención de Swing** (Eduardo, 2-dic, al leer lo propuesto —dos ficheros para todo el IDE, con
  claves inventadas—: *«Una clave en la forma 'miclave.text' '=' y su valor. Luego los ficheros de resources se suelen
  llamar igual que el formulario. Hay uno por defecto ej. 'miform.properties' y luego uno por cada idioma
  'miform_en.properties' 'miform_es.properties'»*): cada clase con textos —los formularios y las demás, unas 30— con sus
  ficheros, que se llaman como ella, con las carpetas de Maven (Eduardo, 2-dic, con las de uno de sus proyectos: *«Y
  luego hay que seguir las convenciones de Maven, el código fuente de Java y los ficheros de resources van en diferentes
  carpetas»*): el código en `src/main/java/com/mycompany/bpide/` y sus textos en un paquete `resources` bajo el suyo,
  `src/main/resources/com/mycompany/bpide/resources/` (`FrmMain.properties`, `FrmMain_en`, `FrmMain_es`); las claves,
  `componente.propiedad` (`jMenu1.text`, `….toolTipText`) y los mensajes, `nombre.text`, con
  sus huecos (`{0}`), que pone el IDE sin `MessageFormat`; el idioma, en el menú y en las preferencias, se fija al
  arrancar, antes de la ventana (`Locale.setDefault`), y Java escoge el fichero —y sus propios diálogos, Sí/No y el de
  abrir ficheros, también cambian: Java 8 los trae en español—; el cambio, al reiniciar el IDE.
- **Decidido** (Eduardo, 2-dic): el de por defecto, el inglés (*«Si, por defecto en inglés»*), y `_en`, sin nada
  propio; el idioma, el del sistema al arrancar (*«El Idioma lo puede leer del SO al arrancar el programa. Si es 'es-xx'
  en español, si es 'en-xx' en inglés y si no es ninguno de los 2 por defecto»*); los ficheros, en UTF-8 (*«La
  codificación UTF-8»*), que el IDE lee así (Java 8 los leería en ISO-8859-1). Y para cambiarlo a mano, en el menú: se
  guarda en las preferencias y vale al volver a abrir el IDE.
- **Lo que va a la IA, siempre en inglés** (Eduardo, 2-dic, en lugar de lo propuesto —en el idioma del IDE—: *«Lo que
  va a la IA yo lo dejaría siempre en inglés, así no tendrá lidiar con diferentes idiomas»*): las explicaciones de los
  comandos y de sus parámetros (lo que lee al conectarse), sus títulos, lo que contestan los comandos cuando los llama
  ella y los mensajes del servidor para la IA; y la guía para la IA, la que deja el IDE en su carpeta y `AGENTS.md` del
  ZIP (*«Si, la guía para la IA puede ir en inglés perfectamente»*: ya lo estaba, desde el 23-nov); y decirle en qué idioma le llega cada cosa
  (*«A la IA igual le iría bien saber si los mensajes están en un idioma para no tener que investigar»*: lo que no es del
  IDE —el compilador, las VMs, `bp`— sigue en español: `#924` y `#925`). El mecanismo propuesto, aceptado *«de
  momento»* (2-dic): lo sólo de la IA, en el fichero por defecto (el inglés) y sin `_es`; un resultado lleva su clave y
  sus datos, y lo escribe quien lo recibe. Lo que ve la persona sigue en el idioma del IDE: la ventana, la consola
  (también sus líneas «[ia]») y la pregunta de antes de lo que no se deshace. Por ver en H7.3: un mismo resultado va a
  los dos (la IA lo recibe; desde la ventana, sale en un diálogo).
- **Propuesto, sin decir todavía:** el alcance (la ventana, la consola y los comandos) y la ayuda (F1) en su idioma:
  se verán en su fase. Y una prueba: las mismas claves y los mismos huecos en cada idioma. Por fases: H7.1, el mecanismo
  y la ventana; H7.2, la consola; H7.3, los comandos; H7.4, la ayuda y el censo final.
- **H7.1, la prueba** (Eduardo, 2-dic: *«Haz una pequeña prueba, por ejemplo traduciendo los botones del formulario
  principal y ver como funciona. Si todo va bién luego puedes continuar con el resto»*): hecha el 2-dic (`3c8d949` en
  `toolchain`). `Textos` —los ficheros de cada clase, en UTF-8; los huecos; una clave que falta, a la vista: `‹clave›`—;
  el idioma, del sistema o de Ayuda → Idioma, fijado al arrancar (y con él, los diálogos de Java: Sí/No, abrir un
  fichero); `TextosSmoke`; y los 18 botones de la barra de `FrmMain` —con sus globos, y esos mismos comandos en los
  menús—, el menú de la ayuda y el del idioma. Probado sin enseñar la ventana con el sistema en español, en inglés y en
  alemán, y eligiendo el idioma contrario al del sistema. Visto de paso: al tamaño con que se abre el IDE (1100 px), la
  barra ya no cabía en la 8.5 (pedía 1178 px: se corta por la derecha); ahora pide 1203 en inglés y 1283 en español.
  Maximizada cabe. A falta de que la vea Eduardo.
- **H7.1, la ventana principal** (Eduardo, 2-dic, tras la prueba: *«OK, sigue»*): hecha el 2-dic, entera en los dos
  idiomas salvo lo de su fase (la consola, H7.2; lo de los comandos para la IA, sus resultados incluidos, H7.3).
  `2974ad5` en `toolchain`: `FrmMain` —lo que genera NetBeans, con su i18n (el `.form` guarda la clave); los demás
  comandos de los menús; los menús hechos en el código; el marco (título, pestaña sin fichero, barra de estado) y sus
  diálogos— y la tabla de errores (`ErrorTableModel`). `8e63a63`: el panel de la placa (`PicoExplorer`: etiquetas,
  botones, globos, el árbol, su barra de estado y sus diálogos) y el menú Guiones (`Guiones`). Por el camino: las
  pestañas Errores y Variables, por su componente (`findTabByTitlePrefix`, fuera); y un texto pedido al cargarse una
  clase saldría en el idioma del sistema —`LA_IA_PIDE` y las columnas `static` de la tabla de errores, fuera; `Textos`
  no guarda lo leído hasta fijar el idioma, y `TextosSmoke` busca campos `static` que pidan un texto—. Probado:
  `TextosSmoke`, `ComandosSmoke`, `GuiaIaSmoke`, `GuionSmoke`, `EntornoSmoke` y `PacksSmoke`, bien; la ventana sin
  enseñarla, en los dos idiomas.
- **H7.1, las demás ventanas y diálogos** (Eduardo, 2-dic: *«OK, sigue»*): hechas el 2-dic (`d422bc1` en `toolchain`):
  «Gestión de placa» (`FrmBoard`, `BoardMgrPanel`, `PacksPanel` y lo que se ve de `PacksPlaca`: sus botones, el resumen
  de la zona y el avance), el entorno (`EnvDialog` y los botones de `EntornoPlaca`), la WiFi, los datos que pide un
  programa, las propiedades del proyecto, el editor de un fichero de la placa, el micro simulado (los nombres de sus
  placas de ejemplo, un array `static`: ahora se hacen al abrirlo) y el marco del diálogo de antes de lo que no se
  deshace (`Comandos`). El estado de un pack y su CRC se comparaban con el texto que se ve («borrado», «MAL»): ahora con
  el de su clave; y `PacksSmoke`, en el idioma en que corra (pasa en los dos). En el censo quedan 3 textos de ventana,
  a propósito: las pestañas Info y Packs del `.form` de `FrmBoard` (no se ven: el código pone en su sitio los dos
  paneles) y el título `prompt()`, el nombre de la función. **H7.1, hecho**, a falta de que lo vea Eduardo.
- **H7.2, la consola** (2-dic): hecha. `d2f918b` en `toolchain`, lo que escribe la ventana principal (compilar,
  construir, ejecutar en el PC, con ventana y en la placa, depurar, parar, subir, traducir, los DAO, el AOT, la IA; y el
  proyecto nuevo que crea el IDE: su main —«hola desde …»— y los comentarios de su `.bpbuild`); `0f62265`, la consola
  de la placa (su ayuda —`help` y `help error`, un texto de varias líneas—, lo que contestan sus órdenes, cuyos nombres
  no cambian, parar, subir, ejecutar, el micro simulado y el texto del INFO, con sus etiquetas alineadas en el código);
  `422a1a6`, lo demás (el AOT, la subida a la placa —la misma de `bp`, que la dice en el idioma del sistema—, los packs,
  la carpeta del programa, el entorno, un programa abortado). Las etiquetas (`[ide]`, `[ia]`, `[Placa]`…) y los «== … ==»,
  dentro del texto e iguales en los dos idiomas. `SubidaSmoke` miraba la pista en español: ahora la de su clave (pasa
  contra el micro simulado con el sistema en español y en inglés). Fuera, a propósito: las trazas a la salida de errores
  y las líneas técnicas sin frase. **Para el H7.3**, porque van a la persona y a la IA a la vez: `VersionPlaca` (el aviso
  de otra versión: barra de estado, resultado de conectar y `bp`; `VersionSmoke` compara frases exactas), los resultados
  de los comandos y sus preguntas; y `FrmMain.resultadoDeLaPlaca` mira `estado.startsWith("error:")`, una cadena interna
  del panel que no se traduce.
- **H7.3, los comandos** (2-dic): hecho. `b12cf78` en `toolchain`, el mecanismo —`Textos.Texto`, un texto por decir:
  su clave y sus datos, que escribe quien lo recibe (la persona, en el idioma del IDE; la IA, en inglés); un `Resultado`
  lo lleva, y el servidor para la IA se lo da en inglés— y el servidor para la IA; `918fcc2`, los comandos de la
  ventana principal; `4a75927`, los del panel de la placa; `ff3923a`, el entorno; `ebe9232`, los packs; `1a80a9f`, los
  guiones; `b3027f6`, la versión de la placa y los backends (su nombre y su saludo, y el aviso de otra versión, el de
  `#907`); `2d4e908`, los fallos del IDE que acaban en un resultado (el cable, el RUN, arrancar el micro simulado o la
  VM Java). Lo sólo de la IA —la explicación de cada comando y la de sus parámetros, unos 110 textos—, en claves `.ia`,
  sólo en el fichero de por defecto. Lo que da forma a un texto: `Textos.Fallo` (una excepción del IDE con su texto por
  decir, que `PicoExplorer.motivo()` reconoce), `Textos.junta` (varios en uno: una lista de errores) y `Textos.tal` (uno
  ya escrito en los dos idiomas: lo que contestó un paso de un guion). La pregunta de antes de lo que no se deshace y
  quién la pide («la consola», «el guion X (línea N)»), en el idioma del IDE: es para la persona. Dos cosas de
  `Comandos` que la persona leía con lo escrito para la IA: «necesita», ya sin la descripción del parámetro (la IA la
  tiene en el esquema de la herramienta), y la orden `comandos` de la consola, con los nombres de los parámetros. Y la
  guía para la IA (`scripts/zip/AGENTS.md`), con lo que le llega en cada idioma. Probado: todas las pruebas del IDE
  (`TextosSmoke`, `ComandosSmoke`, `GuionSmoke`, `EntornoSmoke`, `PacksSmoke`, `CarpetaDelProgramaSmoke`, `GuiaIaSmoke`,
  `VersionSmoke`, `ConsolaArgsSmoke` y `SubidaSmoke` contra el micro simulado) con el IDE en español y en inglés —las
  que miraban una frase en español, ahora con su clave—; y, por el servidor, lo que recibe la IA del panel de la placa
  contra el micro simulado, en inglés con el IDE en español. Sigue en español lo que no es del IDE (el compilador, las
  VMs —«VM error [NOT_FOUND]: no existe»—, lo que dice la placa, `bp`: `#924` y `#925`), las trazas de diagnóstico, el
  mensaje de una excepción de fuera (Java, gcc) y la descripción de cada guion (su primer comentario, tal cual está
  escrito).
- **H7.4, la ayuda y el censo final** (2-dic): hecho, `a438119` en `toolchain`. F1 abre la documentación en el idioma
  del IDE —en inglés, `docs/en/index.html` (sin ella, la de siempre); si no está la carpeta, la web en su idioma— (en
  `TextosSmoke`, con las dos portadas, con sólo la española y sin ninguna). El censo final sacó lo que quedaba: lo que
  se le cuenta a la IA que abrió el IDE con `--ia` (en inglés; en la consola, en el idioma del IDE), lo que el esquema
  de las herramientas añade a una ruta, los avisos del AOT (y el camino de su ajuste, que no era «Ajustes → AOT» sino
  Proyecto → AOT (toolchain)…), qué hacer si falta el micro simulado, el aviso de otra ABI de helpers, la conexión
  perdida y dos motivos de la subida. Queda, a propósito: las trazas de diagnóstico, «Español» en el menú del idioma, lo
  que reconoce por su texto un mensaje de la VM o de la placa («presente pero no exporta», «sin zona de packs») y el «la
  descarga llegó dañada» del cable, que llega como un error de la VM (`VM error [BAD_TRANSFER]`, como los suyos:
  `#924`). La ventana, pintada sin enseñarla en los dos idiomas. **Las cuatro fases, hechas**: queda que Eduardo vea el
  IDE en inglés (Ayuda → Idioma, al volver a abrirlo) para cerrar el hito.
- **Trampas vistas:** las pestañas «Errores» y «Variables» se buscan por el texto de su título (`findTabByTitlePrefix`);
  lo que genera NetBeans: sólo 8 textos (`FrmMain.form`: File, Load, Save, Exit, Edit, Run y las pestañas Consola y
  Errores; `FrmBoard.form`, ninguno; lo demás de la ventana se construye en el código), con el i18n del propio NetBeans
  —el `.form` guarda la clave, y abrirlo en el diseñador no la pierde—; las frases partidas con `+` (el orden de las
  palabras cambia de un idioma a otro: una frase, una clave); los plurales.
- **Cerrado el 5-dic** (Eduardo, tras abrir el IDE en inglés —Ayuda → Idioma— y mirarlo: *«OK, el IDE en inglés es
  correcto»*): las cuatro fases, vistas. Se queda como estaba lo dejado a propósito en el H7.4; lo de `#924`, las
  frases del compilador y de las VMs, es el H8. Otro idioma, después de V9 (Eduardo, 21-nov).

#### 🧩 H8 — los mensajes del compilador y de las VMs, en dos idiomas (abierto el 2-dic; Eduardo: *«OK, un hito H8»*) · ✅ **CERRADO el 5-dic**

- **De dónde sale** (`#924`): tras el H7 el IDE habla en inglés y en español, pero lo que dicen el compilador y las VMs
  sigue sólo en español. Eduardo, 2-dic: *«Los mensajes deberían hacerse con resources igual que los formularios. En
  este caso el fichero/los ficheros de mensajes pueden tener el nombre que queramos y se cargan al arrancar.»*
- **En las placas** (Eduardo, 2-dic): *«En la VM-C de los micros los mensajes no se cargan en RAM, directamente de la
  flash.»* Y el idioma, al grabar: *«Suponiendo que en los micros el sistema embebido OS + VM tuviese un idioma, sería
  en el momento de grabar en el que se elegiría el idioma. ¿Donde va? No lo se pero en flash. En la zona de packs no es
  buena idea porque a veces hay que formatearla y se pueden perder los mensajes.»* Dónde, en la flash de cada familia:
  por analizar en su fase.
- **El censo**, en `#924`: el compilador, unas 2 190 frases; la VM-Java, 830; la VM-C, 1 190 en `src/` y 380 en los
  firmwares (casi todo log).
- **Lo propuesto** (2-dic): un fichero de mensajes por pieza, con el nombre que se quiera (`Compilador.properties` y
  `Compilador_es.properties`), que se carga al arrancar; los mensajes de las excepciones que ve el programa —que compara
  la paridad: el mismo texto en las dos VMs—, en un fichero que comparten las dos (la VM-Java lo lee; la VM-C genera de
  él su tabla, como `gen_builtins.py`); y lo que va a la IA, en inglés también aquí, como en el H7: el compilador da
  cada error con su clave y sus datos, y el IDE lo escribe en su idioma en la tabla y en inglés para la IA (hoy el IDE
  reconoce un error buscando en su línea «error sintáctico»: cambia con él).
- **Las fases**, de lo barato a lo caro (Java → C → placa): **H8.1**, el compilador y el IDE; **H8.2**, la VM-Java;
  **H8.3**, la VM-C del PC, con el fichero compartido y la paridad; **H8.4**, los firmwares (dónde va en la flash, y el
  idioma elegido al grabar); **H8.5**, `bp` (`#925`, su idioma).
- **Fuera, de momento** (Eduardo, 2-dic: *«Lo podemos dejar para mas adelante, de momento no lo tocamos, pero
  apuntalo como pendiente»*): las trazas de diagnóstico y el log de la placa (`#926`).
- **H8.1, la prueba** (2-dic): hecha, `6e26109` en `toolchain`: los errores del analizador léxico, de punta a punta.
  `edu.bpgenvm.util.Mensajes` en la VM-Java (la usa el compilador y la usará la VM en el H8.2): los ficheros con el
  nombre que se quiera, en UTF-8, y el Mensaje por decir; el idioma, el de `-Dbasicplus.idioma` (las pruebas: el
  español, fijado en el surefire), el que fije quien lo usa (el IDE, el suyo) o el del sistema. En el compilador, sus
  ficheros en `src/main/resources/basicplus/frontend/mensajes/` (`Lexico`, `Compilador`); cada diagnóstico, con su
  Mensaje, y `Main.setOyente`: el IDE recibe cada uno con su clave y la línea tal cual, y de él saca el error de la
  tabla (el tipo y la categoría, en su idioma; en los datos, sus nombres de siempre) y el mensaje para la IA, en
  inglés. Probado: con el IDE en español, la tabla en español y la IA, «empty hexadecimal literal after '0x'»; con el
  IDE en inglés, los dos en inglés; las 467 pruebas del compilador, los 165 ejemplos de error y las del IDE en los dos
  idiomas, bien. Sigue: los errores sintácticos (BP y JC), los semánticos y lo demás que escribe el compilador.
- **H8.1, el compilador** (2-dic, Eduardo: *«si, sigue»*): hecho, en `toolchain` (`a34fb48`, `1495b8f`, `5608fa1`,
  `7739a24`, `0832ee1`, `bdb465d`, `65b5579`). Sus ficheros, en `mensajes/`: `Sintaxis` y `SintaxisJc`, `LexicoJc`,
  `Semantica` (392 claves: los errores y avisos del análisis; sus pistas —el final de un mensaje: «: en BP es
  'string'», «; las que hay: …»— son también un Mensaje y van en el mismo idioma), `Compilador` (lo que dice al
  compilar: el uso, la línea de órdenes, el progreso, los resúmenes y el sello), `Interfaz` (el .bpi), `Proyecto`
  (el .bpbuild), `Dao`, `Packs`, `Traductor`, `Emisor` y `Aot`. Lo que sale por la consola o en una excepción, en el
  idioma de ahora (`M.t`); los diagnósticos, por decir. No cambia con el idioma lo que el compilador mete en lo que
  produce: el .mod, el C del AOT (con los avisos que da la placa) y el .bp de un DAO (si no, al cambiar de idioma
  dejaría de estar «al día»), ni el manifest de un pack. Se queda en español, a propósito: los volcados de --tokens
  y --ast, lo de --comprobar-jc/bp, las herramientas de los motores (NpackBuild, MdnInspect…), lo interno de
  `Symbol`, `ModWriter` (en miVM: con el H8.2) y `bp` (H8.5, `#925`). **Probado:** en español, la salida del
  compilador igual byte a byte en los 886 fuentes del corpus (los samples, los de la VM-C y los casos de JC), antes y
  después de cada paso, y la del AOT (con el C que genera); las 467 pruebas; en inglés, ninguna clave que falte; las
  pruebas del IDE en los dos idiomas; y, con el IDE en español, la tabla en español y la IA, «the type 'string' has
  no members: it is written len(s)». Los scripts que leen el texto del compilador (`h13-errores.sh`,
  `doc_frags.py`, `samples_sweep.py`) lo fijan en español (`-Dbasicplus.idioma=es`); la guía para la IA dice que el
  compilador habla el idioma del sistema (en el IDE, el del IDE) y que sus errores le llegan en inglés.
- **Queda del H8.1:** lo que le llega a la IA de una excepción del compilador que no es un diagnóstico (un pack que
  no se graba, un proyecto que no se lee) va en el idioma del IDE; para que le llegue en inglés, que la excepción
  lleve su Mensaje, como `Textos.Fallo` en el IDE. Y verlo Eduardo (el IDE en inglés, con un error).
- **H8.2, la VM-Java** (3-dic, Eduardo: *«Continuamos, H8.2»*; ante el punto de la paridad, *«Java primero»*):
  hecho, `3bbf4c5` en `toolchain`. Dos ficheros en `miVM/src/main/resources/edu/bpgenvm/mensajes/`: **`Vm`**,
  lo que dicen las DOS VMs con el mismo texto —las excepciones que lanza la VM y ve el programa (197 claves de
  `VirtualMachine`, con sus trozos: los pines de un bus, «el array tx», el overlay, el heap descarrilado), el
  Bluetooth simulado, el UTF-8 mal formado, el WAV, la línea del hilo que muere sin atrapar su excepción (`#607`),
  la carga y el enlace (`ModuleManager`, `ModFormat`, `EnlaceTardio`) y «=== ERROR DE LINK: … ===»—, el fichero
  del que la VM-C generará su tabla en el H8.3; y **`MiVm`**, lo de la VM-Java sola: su línea de órdenes, el texto
  de las respuestas de error de su servidor de depuración (el código, el de siempre), BpVM.cfg y .bpproject, el
  informe de la excepción no atrapada y, del generador, la firma que no cabe. El IDE arranca la VM (otro proceso)
  con su idioma (`-Dbasicplus.idioma`); las pruebas de miVM, en español, como las del compilador. **Probado:** los
  225 programas del corpus de paridad en la VM-Java, antes y después, en español: la misma salida, los mismos
  errores y los mismos códigos, byte a byte; en inglés, ninguna clave que falte; las 75 pruebas de miVM, las 467
  del compilador y las del IDE en los dos idiomas. Se quedan como están: las trazas (`[miVM]`, `[gc]`,
  `[DebugServer]`…) y las líneas de la simulación de los buses («[gpio] read pin=3 (sim → siempre 0 en PC)»), que
  van por la salida del programa y la paridad compara (`#926`). **Mientras llega el H8.3:** con el sistema en
  inglés, la VM-Java dice en inglés lo que la VM-C (las placas, el micro simulado) dice en español; en español,
  igual que siempre. La red de paridad fijará el español en las dos VMs en el H8.3, cuando la VM-C tenga idioma.
  **Lo que no es de la VM sigue en español:** los mensajes de la stdlib, que está escrita en BP (unos 74 `throw`:
  «List: índice fuera de rango 3», «Map.put con una clave null», «SPI 0: ya se soltó con release()»), y el del
  método privado de un null,
  que el compilador mete en el programa (como todo lo que va en el .mod, no depende del idioma). Para traducirlos
  haría falta que un programa BP pudiera pedir un mensaje por su clave: por decidir (`#927`, desde el 3-dic).
- **H8.3, la VM-C del PC** (3-dic, Eduardo: *«OK, sigue»*): hecho, `17ce026` en `runtime`, y `984f2a8` y `de73430`
  en `toolchain`. Lo que dice la VM-C —las excepciones que ve el programa, la carga y el enlace, los errores que manda
  al IDE por el cable, la ayuda de su línea de órdenes y la del micro simulado— sale de una tabla que genera
  `scripts/gen_mensajes.py` de dos ficheros: `mensajes/Vm` (en miVM), el de las dos VMs, y `bpgenvm-c/mensajes/VmC`,
  lo de la VM-C sola. 575 claves (Vm 247, VmC 328), en inglés y en español. La tabla (`src/bpvm_mensajes_tabla.c`) no
  se toca a mano: un texto se cambia en su fichero y se vuelve a generar; la red mira que esté al día (un frente
  nuevo, «mensajes»; a mano, `compat.sh check-mensajes`). En C, `bpvm_msg(id)` y `bpvm_msgf(…)`, con `{0}`… como en
  la VM-Java y su propio formateador. Para que un texto sea el mismo en las dos VMs, la VM-Java cambió unos pocos: los
  de los pines y los buses llevan el micro («host» en el PC; en la VM-C, el de su placa) y quién abrió el bus; y lo
  que la VM-C no dice (la carga de un pack, el sandbox de las rutas, la ABI de un .mod) pasó a `MiVm`. **El idioma:**
  en la biblioteca, el español (las placas, hasta el H8.4); `bpgenvm-c` y `bpvm-sim`, el del sistema o el de
  `--idioma=es|en`; el IDE y `bp` les pasan el suyo, como a la VM-Java; y el IDE reconoce en los dos idiomas los dos
  mensajes de la VM que mira (el módulo que no exporta lo que se le pide; la placa sin zona de packs). Lo de «mientras
  llega el H8.3» ya no pasa: en el PC, las dos VMs hablan el mismo idioma. **La red**, con el español fijado en las
  dos VMs (`-Dbasicplus.idioma=es` y `--idioma=es`): `compat.sh`, sus scripts de Python, los smokes del micro
  simulado, `h13-errores.sh`, `h13-lista.sh`, `make test-guilleno`; y `tanda.py`, cuyo oráculo es la VM-C del PC (las
  placas hablan español). **Probado:** los 225 programas del corpus de paridad en la VM-C, antes y después, en
  español: la misma salida, los mismos errores y los mismos códigos, byte a byte (salvo AirWifi, por la carrera de
  siempre de sus líneas de log); en inglés, la salida de la VM-C igual a la de la VM-Java en inglés: la paridad, en
  los dos idiomas. La ayuda, igual que antes con la línea nueva de `--idioma`. Las pruebas de miVM, del compilador y
  del IDE. La red entera, verde salvo `test-cola`, cortada por su tope ya en los sabotajes (`#918`; sola, PASS en
  266 s). **La pila**, medida con la orden del firmware de la Pico (`-fstack-usage`), antes y después: los marcos del
  bucle del intérprete y del despacho de las primitivas, iguales; en los caminos de error, el formateador
  (`bpvm_msgv`, 312 B) en lugar de `vsnprintf`, y unas funciones de la carga y el enlace, de 8 a 80 B más
  (`bpvm_link_desde`, 256 → 336, al cargar). **En las placas:** las imágenes llevan la tabla, los dos idiomas, en la
  flash (`const`: lo he mirado en cada imagen), y hablan español hasta el H8.4. Compiladas todas, sin grabar: la Pico,
  34 KB más frente al HEAD, y en RAM sólo los 4 B del idioma; la Metro (la imagen M, que guarda en la SRAM las
  constantes del intérprete y de las primitivas) libera 9 KB de SRAM, sus frases en español, ahora en la tabla, en la
  flash; las ESP32, de 36 a 46 KB más frente a las del 29-nov (la C5 se queda con un 9 % libre en su partición de
  2 MB; las demás, del 27 % al 77 %); las dos STM32, bien.
- **Queda para el H8.4:** dónde va la tabla en la flash de cada familia, el idioma elegido al grabar, y quitar de la
  de las placas lo que sólo dice el PC (la ayuda de la línea de órdenes y la del micro simulado); los textos de `src/`
  que sólo dicen las placas, todavía en español (la tarjeta SD, el cargador de los motores —con
  `bpvm_npack_por_que_falta`, que reconoce un texto con `strstr`—, `gui_pack.c`, `bpvm_mdn_scan.c`, el plan del
  arranque de `bpvm_mem.c`, con su tope de 64 B, la BIOS, `bpvm_boot2.c`, la SD por SPI y por SDMMC, los recursos de
  SQLite) y los de los firmwares; y, al grabarlas, el banco de pruebas frente a la 8.5: el bucle del intérprete ha
  cambiado de tamaño (824 B menos) y en la Pico el XIP es una lotería (`#734`). **Para `#926`:** las trazas, el log,
  los fallos del FS que van al log y las líneas «sim: …» del micro simulado. **Se quedan como están**, a propósito:
  los formatos que leen el IDE o las herramientas («=== traza: … ===», «=== RuntimeError: … ===», «load_mod», «No
  space in heap», «OK», «IO error», «stack overflow», «bulk underrun») y los nombres que son datos (el teclado y el
  ratón simulados del Bluetooth, «la red del PC»).
- **Mis tropiezos:** el include de la tabla en `heap.c` cayó dentro de un `#ifdef BPVM_GUI` (detrás del último
  include del fichero): el PC lo define y compilaba; la Pico, no. Lo cazó la medida de la pila con la orden del
  firmware, antes de compilar las placas. Y el texto que el servidor del IDE da a la IA al conectarse seguía diciendo
  que los mensajes del compilador y de las VMs le llegan en español, desde el H8.1: corregido, con la guía.
- **H8.4, decidido** (3-dic, tras el H8.3; Eduardo, ante cómo hacerlo: *«Si solamente es para los mensajes de error
  solo se necesitan de cuanto en cuanto, cuando se produzca un error. No hace falta que estén en memoria»*). Es lo que
  ya hace el H8.3 en las placas: la tabla, en la flash, dentro de la imagen, y leída en su sitio sólo cuando hay un
  error (en estos micros la flash se lee como la memoria: nada se carga); en RAM, los 4 B del idioma. Y la imagen no
  se formatea nunca: no hace falta otro sitio en la flash. **El idioma, una clave del ENV** (`idioma=es|en`): está en
  la flash, fuera de la zona de packs (ni formatear los packs ni grabar un firmware la tocan), y se pone al instalar
  la placa, como las demás. **Por defecto, el inglés** (Eduardo: *«El idioma por defecto sería el inglés, pero si,
  sería una buena opción»*): una placa sin la clave habla inglés; también las ya instaladas, al grabarles el H8.4, si
  su ENV no dice otra cosa. Una imagen por familia, con los dos idiomas: uno solo ahorraría unos 25 KB, a costa de dos
  imágenes por familia o de un fichero aparte que puede faltar o ser de otra versión. **Queda, para hacerlo:** leer la
  clave al arrancar; lo que sólo dicen las placas; quitar de ellas lo que sólo usa el PC; el micro simulado, que es
  una placa (su ENV); `tanda.py` y lo que compara las placas con el PC, con el idioma de cada placa; y probarlo en las
  placas. **Los módulos** (la stdlib, escrita en BP), aparte: `#927`.
- **H8.4, hecho a falta de las placas** (3-dic, Eduardo: *«OK, si a todo lo de H8.4»*): `9e5f173` en `runtime` y `f3055f0`
  en `toolchain`. Sin grabar ninguna placa.
  - **El idioma, al arrancar:** `bpvm_boot2_claves`, en `bpvm_boot2_repartir`, antes que la memoria y que nada, lee
    `idioma=es|en` del ENV; sin la clave, el inglés; con otro valor, también, y lo dice el log (puede ser una errata).
    Entra con un reset, como `stack=` y `quantum=`. Lo que registran las familias después, en sus ganchos de
    `bpvm_boot2_subir` (el porqué de no tener SD, de quién es el I2C del táctil), ya va en el idioma de la placa; y los
    punteros que se guardan valen siempre: la tabla está en la flash.
  - **Lo que sólo dicen las placas, a la tabla:** 109 claves más en `mensajes/VmC` (575 → 684), censados los 74 `.c`
    de los firmwares. Lo que ve el programa: el sonido que la placa no tiene (con los porqués de la línea `audio`), el
    NeoPixel que no se deja iniciar, el Bluetooth que no enciende o no busca (con el enlace de la P4 con su C6) y de
    quién es el bus del táctil que declara la imagen. Y lo que ve el IDE: SD_INFO y SD_MOUNT (los peldaños de la
    tarjeta por SPI y por SDMMC, la línea `sd` del ENV, el montaje FAT), por qué una placa arranca a medias o sin VM
    (`#691`: en STATE, en el panel y en el NOT_READY de un RUN), un ENV que no se deja tocar, los errores del cable
    que dice cada familia en su REPL y por qué no carga el motor de un pack, con el aviso del «casi».
    `bpvm_npack_por_que_falta` ya no busca un trozo del aviso con `strstr` (el aviso va en el idioma de la placa): lo
    guarda como dato, de qué pack es y por qué. `gui_pack.c` es generado: cambió su generador (`gen_gui_pack.py`).
  - **Se quedan**, a propósito: lo que sólo va al log o al diagnóstico (`log_printf`, `bpvm_diag`, `net_logf`, el
    `ESP_LOG` del IDF: la línea del plan de la memoria, la arena de la BIOS, el escáner de los `.mdn`, la WiFi que no
    conecta, la vigilancia del zócalo de la SD), que es de `#926`; y lo que es un dato: las causas del reset,
    «USB-Serial-JTAG (FALLO AL INSTALAR)», los errores de la STM32 que ya iban en inglés («line too long», «bad JSON»,
    «missing type») y «bulk underrun», que leen las herramientas.
  - **Lo que sólo dice el PC, fuera de las placas:** las 55 claves de la línea de órdenes de la VM-C (`cli.*`) y de la
    del micro simulado (`sim.*`) van al final de la tabla, dentro de un `#if BPVM_MSG_PC` (lo escribe
    `gen_mensajes.py`); la de las placas acaba en `BPVM_M__N_PLACA`. Mirado en las diez imágenes (con la M de la
    Metro): ninguna lleva esos textos, y todas, la tabla.
  - **El micro simulado, como una placa:** habla el idioma de su ENV (sin la clave, el inglés); `--idioma=`, para las
    pruebas, manda; y el IDE (y con él `bp run --sim`) ya no se lo pasa. Su tarjeta (`--sd=`) dice sus porqués desde
    la tabla (`sim.sd*`, sólo en el PC). Su RESET no vuelve a leer el ENV (no lo hacía con ninguna clave del
    arranque): un `idioma` nuevo entra al arrancarlo otra vez.
  - **Las pruebas de las placas, con el idioma de cada una:** `tanda.py` le pregunta a cada placa su `idioma`
    (`ENV_GET`) y hace su oráculo, la VM-C del PC, en el mismo; y reconoce el módulo que falta en los dos idiomas.
    `compat/placas_v9.py`, igual con lo que espera, y el aviso de la sombra, en los dos. `tanda.py`, probada contra el
    micro simulado en los dos idiomas, con un control negativo. Los lectores de lo que dicen las placas (el IDE, el
    compilador, las herramientas, la red), mirados con cada trozo fijo de la tabla: los del IDE ya entendían los dos
    idiomas; los demás, fijados en español o falsos positivos.
  - **Dicho:** en la referencia (en la tabla del ENV, «El idioma», en las dos lenguas), en `bpvm_env.h`, en la guía
    para la IA (la del ZIP y la del IDE) y en lo que el servidor del IDE le dice al conectarse: las placas y el micro
    simulado hablan el idioma de su `idioma`, y sin la clave, inglés.
  - **Probado:** las pruebas de C (las que miran textos de la VM, con el español fijado; la del arranque, con la clave:
    sin ella, `es`, `ES`, `en`, `fr`, un valor que no cabe, y el arranque que la lee); la red entera, verde salvo cinco
    pruebas de C que miraban textos de la VM en español sin fijar el idioma; fijado, las pruebas de C enteras, 117 de
    117, y `test-cola` (`#918`), verde. Compiladas las nueve imágenes, sin grabar; frente a las del H8.3: la Pico,
    784 B más de `text`; la Nucleo, 1,9 KB, y la DK2, 1,4 KB; los `.bin` de las ESP32, de 512 B menos (la C5, que se
    queda con un 9 % libre) a 1,3 KB más (la S3). En RAM, unos 40 B (el aviso del «casi», como dato); el porqué de una
    placa sin SD pasa de `.data` a `.bss`: la misma RAM, sin su texto inicial en la flash. La pila, medida con la
    orden del firmware de la Pico (`-fstack-usage`), antes y
    después: los marcos que cambian, de 4 a 24 B más (el que más, `envia`, la respuesta de la SD), y
    `bpvm_npack_por_que_falta`, 200 B menos; los de `pico/` (el REPL, el `main`, el gestor), iguales.
  - **Visto en la red:** `#928`, nueva: en inglés, la división por cero y las conversiones estrechas de una native (su
    texto lo escribe el AOT en el C, en español) no dicen lo mismo que el intérprete.
  - **Probado en las placas** (4-dic; Eduardo: *«Te dejo 3 placas conectadas pero estaré en remoto hasta la
    tarde»*): la Nucleo, la Metro y la P4, con la imagen de hoy; en cada una, sin la clave, con `es` y con `fr` (la
    Nucleo, también con `en`). Lo que dice la placa (el ENV, el porqué de la SD, el aviso del «casi» de la P4) y
    `ErroresConTipo` frente a la VM-C del PC en el mismo idioma: 47 de 48 líneas iguales (la otra, `lastModified`,
    es de la plataforma: «no implementado en esta plataforma»); con `fr`, inglés, y lo dice el log («env:
    idioma=fr no vale (es o en): habla inglés»). La tanda de V9 (`tanda_v9.json`) en las tres, con el idioma de cada
    una: idénticas salvo `MachineId` y `GuiShot` (su criterio, que no pete) y la GUI donde no hay pantalla
    (`compat/informes/lote_v9_h84_4dic.md`). Y el ENV de cada una, como estaba: ninguna llevaba la clave, y hablan
    inglés.
  - **El banco frente a la 8.5** (4-dic, las dos medidas el mismo día;
    `compat/informes/rendimiento_<placa>_v8.5_hoy.md`): la P4, igual (de −2 % a 0); la Metro, de un 1 a un 2 % más
    rápida (`VivoLargo` dura sus 30 s), salvo `PrintBench`, +10 %: imprimir sus 2000 líneas, de 608,5 a 672,5 ms (su
    cálculo, igual; en la P4, que imprime por la UART, igual). El camino de un print es el mismo código que en la 8.5
    (lo que cambia es el texto de los errores); lo que se ha movido es el sitio de las cosas (la tabla del H8.3, la
    PIO del H6, la stdlib embebida). El test de desplazamiento lo da por la lotería de M (`#734`, la nota del 4-dic):
    el mismo fuente de la 8.5, compilado en otra carpeta, de 608 a 762 ms (la publicada, de 611 a 617).
  - **Por el camino:** la P4 con la imagen de hoy mueve su zona de packs una página de 64 KB: el SQLite y el Gui,
    regrabados (sellados para la dirección nueva), y antes visto su «casi» en los dos idiomas. Y `wire_serie pack <f>
    <arch>` no sellaba desde el H8.1 (a PackTool le faltaban las clases de miVM): arreglado, `d5f3bc1` de `runtime`.
  - **Sus placas, como están** (Eduardo, 4-dic: *«A mi me da igual, puede ser el español o en inglés. Yo lo dejaría
    como está»*): sin la clave, hablan inglés. El H8.4, **cerrado**.
- **H8.5, `bp`** (4-dic, analizado; Eduardo, en remoto): en `#925`, con sus opciones y lo propuesto. **Decidido** el
  mismo día (Eduardo: *«El idioma del PC por defecto»*): lo propuesto, (a), con `--idioma=`. **Hecho** el mismo día
  (`094a12a` en `toolchain`; el detalle y la prueba, en `#925`): `bp` en el idioma del sistema, `bp --idioma=es|en`
  para fijarlo; en español, los mismos bytes que antes. Con él, **las cinco fases del H8, hechas**: lo que queda va
  aparte (`#926`, más adelante; `#927`, aplazado, y lo de `#928` que va con él), y el hito, a falta de verlo Eduardo.
- **Cerrado el 5-dic** (Eduardo, con el IDE en inglés: *«OK, las VMs salen en el idioma del IDE»*; y de los errores del
  compilador, *«Si, los errores salen en el idioma del IDE»*): las cinco fases, hechas y vistas. Fuera del hito:
  `#926` (las trazas y el log, más adelante), `#927` (los módulos, aplazado; con él, las estrechas de `#928`) y `#929`
  (se decide con `#931`, los códigos de error). `#924`, de la que salió, cerrada con él.

#### 🧩 H9 — la ESP32-S31: su imagen (abierto el 4-dic; Eduardo: *«He recibido la ESP32-S31 así que vamos a jugar un poco con ella. Abre un hito e intentamos construir nuestro firmware»*) · ✅ **CERRADO el 8-dic**

- **La placa:** la Waveshare ESP32-S31-Touch-LCD-4.3C (el módulo ESP32-S31-WROOM-3-N16R16), en el COM23: un CH343
  (USB 1A86:55D3) a la UART0. Lo que dice ella (4-dic, esptool y su arranque): ESP32-S31 de la revisión v0.0, con
  Wi-Fi 6, Bluetooth 5.4 (LE), 802.15.4, dos núcleos y el LP, y un cristal de 40 MHz; 16 MB de flash (QIO, 80 MHz);
  16 MB de PSRAM octal (AP; la demo, a 250 MHz); la CPU a 320 MHz; la consola de la demo, en la UART0 (GPIO 58 y 59),
  la del CH343. La demo de fábrica (`esp-brookesia`) está compilada con el IDF 6.1, el nuestro.
- **El IDF 6.1 la conoce, en vista previa** (`PREVIEW_TARGETS`: `idf.py --preview set-target esp32s31`), con lo que
  nos hace falta: la WiFi y el Bluetooth (sus bibliotecas), la PSRAM (octal: a 200 MHz por defecto, hasta 250), la
  pantalla RGB, la SDMMC y el USB-Serial-JTAG; y su esptool (5.6), también.
- **Un solo puerto:** el USB-C va al CH343, y el USB del chip sale por un conector MX1.25 (J3, el «USB Host»). Como en
  la P4: el cable del IDE por la UART0, y la consola apagada.
- **El plan, por etapas** (como la C5: primero la imagen sin pantalla, y la pantalla después, en el pack): 1) que
  arranque y conteste al IDE —el arranque de la familia (`esp32/common`), el cable por la UART0, la PSRAM, la WiFi y el
  Bluetooth, y la GUI por el pack—; 2) la tanda y el banco; 3) la pantalla (RGB de 16 bits, 800×480) y el táctil
  (GT911); 4) la SD, el sonido (ES8389) y lo demás de la placa. Eduardo, al ver la 1) (4-dic): *«Esta placa la
  probaremos a fondo: la pantalla, la SD, el sonido, y los puertos ( I2C, SPI, etc)»*.
- **La copia de fábrica** (4-dic, antes de grabar nada): sus 16 MB de flash, en
  `C:\tmp\s31_fabrica\s31_fabrica_16MB.bin` (fuera del repositorio; SHA-256 `f5838f5a…`), comprobada por trozos contra
  la placa: igual, menos la `nvs`, que la demo reescribe al arrancar. Con ella, la demo de Waveshare vuelve entera
  (`write-flash 0x0`).
- **1) Hecha el 4-dic: la imagen arranca y contesta.** El proyecto `esp32s31/` de `runtime`, el camino de la C5 (la
  familia activada, no construida): su `chip_cfg.h` y su `s31_board_id.c`, la consola apagada, dos núcleos a 320 MHz, la
  PSRAM octal a 200 MHz (la VM, allí), la WiFi y el Bluetooth como la C5, y la GUI por el pack. Dos cosas por el camino:
  - **La tabla de particiones, la de la P4** (app de 6 MB; `bpenv`; y `bpdata`, unos 10 MB para el FS y los packs, con
    el reparto en el ENV): con la de la S3 (app de 2 MB), la imagen —2 047 840 bytes— dejaba un 2 % libre. Decidido
    antes de aprovisionar la placa: cambiarla después mueve `bpenv` y `bpdata`.
  - **El cable, mudo:** la rama de «cualquier otro silicio» de `esp32/common/wire_v1.c` dejaba la UART0 con
    `UART_PIN_NO_CHANGE`, y con la consola apagada el IDF no la enruta: la placa arrancaba y no contestaba al HELLO (el
    fallo de la P4, `#138`, en la rama que ninguna placa usaba desde que la C3 pasó al USB nativo). Ahora, sus pines
    escritos (`U0TXD_GPIO_NUM` y `U0RXD_GPIO_NUM`); la S3 y la P4 tienen su rama y no cambian (compiladas las dos).

  En la placa: aprovisionada con `part apply` (el FS, 5 MB, y los packs, 5 MB: el reparto por defecto); `hello.bp` por
  `bp run --placa=COM23`, lo mismo que en el PC; y la tanda de V9 (`compat/informes/tanda_v9_s31_4dic.md`): siete
  idénticos, `MachineId` no peta, y los dos de GUI, saltados (aún sin pantalla).
- **Lo que dice su INFO** (4-dic): la receta del AOT, `RV32IMAFC_ILP32F` (la de la P4); dos runs; 16 233 472 bytes de
  heap para la VM, en la PSRAM; 52 pines para el programa (de 62: los dos del cable y los que el IDF se reserva, por ver
  cuáles); 6 canales de PWM (`#667`); 16 pines de ADC, en dos unidades; las UART 1 y 2, los I2C 0 y 1, los SPI 2 y 3; y
  la CPU, fija a 320 MHz (como la P4: la tabla de frecuencias de `gpio_esp32.c` no tiene la S31 todavía).
- **2) La tanda de V7, y un fallo de la S31: los nativos que se colgaban** (4-dic). La primera pasada
  (`compat/informes/tanda_v7_s31_4dic_antes.md`), de 50: 35 idénticas, `MachineId` no peta, dos con sus aserciones
  bien, los tres de KILL paran, los cuatro de GUI saltados (aún sin pantalla), `NatEstrecha` difiere —`#928`: con la
  placa en inglés, el texto de una conversión estrecha del AOT sale en español; no es de la placa— y **cuatro nativos
  colgados**: `NatDosRuns`, `NatPuente`, `NatNombres` y `DblNat` (un panic y la placa se reinicia; para la tanda, sin
  EXITED).
  - **Acotado** (Eduardo: *«Ninguna función nativa funciona en la S31 o solamente las funciones de esos 4 test ? Mi
    teoría: o es que el juego de instrucciones es ligeramente distinto o alguna diferencia en la memoria»*): los mismos
    cuatro, con el mismo código, idénticos en la P4; con una imagen de diagnóstico (la consola en la UART0; fuera del
    repositorio), el volcado del panic; y seis nativos en tres vueltas seguidas: se colgaba el tercero tras cada
    reinicio, 6 de 18, siempre los mismos. No era la ISA: era la memoria.
  - **La causa, las cachés de la S31:** una de instrucciones por núcleo y una de datos que escribe en diferido,
    separadas (la P4 y la C5 tienen una compartida), y la SRAM interna sin caché delante. El `.mdn` fundido en el
    `.mod` se copia, como datos, a la arena de la VM —en la PSRAM— y se ejecutaba desde allí sin sincronizar: la CPU
    podía ejecutar lo que hubiera antes en esas líneas. (La idea de Eduardo de copiarlo a un array fijo, global del
    módulo, no lo evitaba: ese array va al bloque de datos del módulo, en la PSRAM también, junto a la arena.)
  - **El arreglo** (Eduardo, 4-dic, a sincronizar: *«Si»*): un gancho del cargador de `.mdn`
    (`bpvm_mdn_set_codigo_nuevo`, en `mdn_loader.h`) que la cintura de las ESP32 registra en los RISC-V: antes de
    registrar los thunks, `esp_cache_msync` —baja lo escrito a la PSRAM e invalida esas líneas en las cachés de datos
    y de instrucciones, las de los dos núcleos— y `fence.i`. Donde la RAM no va detrás de una caché (la C3, la C6), el
    IDF contesta que no hay nada que hacer. Por el camino: el `.mdn` del FS tenía su propia sincronización, y la
    segunda llamada —invalidar las instrucciones— el IDF 6.1 la rechazaba siempre: quitada (lo hace el gancho), y su
    buffer, en líneas de caché enteras.
  - **Probado:** los 6×3, 18 de 18 idénticos y sin un reinicio; la tanda de V7 otra vez
    (`compat/informes/tanda_v7_s31_4dic.md`): 39 idénticas —los cuatro colgados, ahora bien— y lo demás, como en la
    primera; compiladas la S3, la C3, la C5, la C6 y la P4; la VM-C del PC con las pruebas del cargador; y la red,
    verde salvo `test-cola`, por su tope de tiempo (`#918`; sola, verde). **Y en la P4 y la C5**, grabadas con la
    imagen nueva (el gancho también corre en ellas, y el IDF dice qué hacer en cada una): los 6×3, 18 de 18 idénticos
    en cada una, con sus nativos (7, 4, 6, 3, 4 y 3 thunks, los mismos que en la S31); y la tanda de V7
    (`compat/informes/tanda_v7_p4c5_4dic.md`), todos los nativos idénticos en las dos. Lo demás de esa tanda, ajeno al
    arreglo: `NatEstrecha` difiere en las dos (`#928`); `PinesPantalla` falla en la P4 por el idioma (`#929`); y en
    la C5 las cuatro de GUI, SALTADAS —hasta el 27-nov, idénticas—: sus packs `Gui` y `DriverSpi` no cargan,
    «relocated for ANOTHER address» (su log, con `log=1`): están sellados para la imagen del 26-nov, y la de hoy,
    con lo del H8, mueve la zona de packs y su bloque de RAM 64 KB. Se regraban desde el IDE (con el OK de Eduardo).
  - **La otra opción, para más adelante** (Eduardo, 4-dic: *«La otra opción es reservar una memoria en la SRAM.
    Tendríamos que hacer un censo de RAM pero entiendo que la S31 con PSRAM no debería tener problemas de SRAM.»*): el
    código nativo, en la SRAM interna en vez de en la arena de la PSRAM. En la S31 no haría falta sincronizar (su SRAM
    no va detrás de caché); en la P4 sí (la suya, sí). Lo que gane en velocidad, por medir. Con un censo de RAM antes.
    Desde el 8-dic, con su ficha (`#960`): SQLite lee más despacio en la S31 que en la P4, y es su código.
- **El rendimiento, medido el 8-dic** (los pasos 12 y 13 de la fila): cada variante, una imagen grabada y la batería de
  rendimiento dos veces; los informes, `compat/informes/rendimiento_s31_*.md` y `rendimiento_p4_idf61_idf611.md`.
  - **El IDF 6.1.1:** la S31, un 30 % más rápida que con el 6.1 en todo lo que interpreta; sin las Zc, lo mismo: es el
    IDF. La P4, un 3-4 % más lenta (por debajo del umbral), y su arranque, de 0,48 a 0,73 s.
  - **La S31 frente a la P4,** las dos con el 6.1.1: al interpretar, un 76-78 % del tiempo de la P4; al asignar memoria
    (`AllocBench`), 2 824 ms frente a 1 289. Su caché de instrucciones es de 16 KB, fija en el IDF, y sin L2 detrás (la
    P4 tiene una de 256 KB): lo que no cabe va a la flash en cada fallo. Los dos núcleos, con un programa de dos hilos
    (`smp_fib_bench`): ×1,98; uno de un hilo usa uno.
  - **Las variantes,** frente a la imagen normal con el 6.1.1 (la SRAM, la que gastan):

    | la imagen | interpretar | `AllocBench` | la pantalla | SRAM |
    |---|--:|--:|--:|--:|
    | la flash en QIO | −1 a −3 % | −28 % | −20 % | 0 |
    | en la IRAM, el asignador, el GC y los handles | −2 a −5 % | −45 % | | 13,7 KB |
    | además, el intérprete, las cadenas y el scheduler | −1 a −5 % | −64 % | | 48 KB |
    | además, los builtins | ±2 % | −64 % | | 113 KB |
    | **la definitiva: QIO y la segunda, sólo su código** | −2 a −5 % | −51 % | −22 % | 10 KB |

    La pantalla, con `GuiFlushBench`: entera, de 36,5 a 28,3 ms con la definitiva, y un cambio de etiqueta, de 5,8 a
    3,0 ms (sólo con QIO, ya −48 %). El intérprete en la IRAM casi no gana al interpretar (lo mismo que sin él).
  - **QIO:** el chip de la flash del módulo (fabricante 0x46) trae el bit QE puesto de fábrica; la cabecera de la imagen
    sigue diciendo «dio» (la ROM carga así el bootloader, y éste pasa a QIO).
  - **La RAM interna,** con la WiFi, el Bluetooth y la GUI a la vez (`S31Todo`): el mínimo libre, 77 KB con la imagen
    normal y 66,7 KB con la definitiva.
- **La instalación, el 8-dic** (el paso 15 de la fila): la placa, en todo lo que se publica.
  - **Los guiones** ponen, además de `SQLite=4`, las seis líneas de lo que lleva soldado (`sd`, `audio`, `led`,
    `rs485`, `can` y `conector`): como los de la C5 y la C6, que ponen las de su panel, dejan la placa entera. Ninguna
    la necesita la GUI; sin ellas, la tarjeta y el sonido no van, y los pines de lo soldado son del programa.
  - **La imagen del ZIP,** juntada con el esptool 5.6 del IDF 6.1.1 (`merge-bin` con su `flash_args`): 2 014 656
    bytes, y la app, idéntica a `bpvm_esp32s31.bin`. La cabecera dice `dio`; el bootloader pasa a QIO.
  - **`tanda.py`:** la imagen de la placa (`imageCrc` del HELLO) y la compilada en el PC dan el mismo CRC, `11e8aa2e`.
- **Lo que gasta, el 8-dic** (el paso 17 de la fila): en `MEMORIA.md`, «La S31 (8-dic, el H9)», con `log=1` en su ENV
  mientras se medía. La WiFi, conectada en todas las medidas (la enciende el arranque); las series del NeoPixel y del
  PWM, sin medir (sus programas usan los GPIO 1, 2 y 3: el SCL del I2C de la placa y las interrupciones del táctil y
  del reloj).
- **El Bluetooth en la P4, el 8-dic** (el paso 18 de la fila; Eduardo: *«2) si»*): con `radio=c6` en su ENV —que se
  queda: la C6, en reset hasta que la pidan—, `S31BtApaga` acaba en su `turnOn`: no enciende si la WiFi no se ha
  encendido antes desde el arranque. Un fallo de lo publicado, del 11-nov: `#962`.
- **Cerrado el 8-dic** (Eduardo: *«No lo arregles ahora, apúntalo. Terminemos con H9 primero»*): lo que salió por el
  camino, a las sueltas: `#956` (el ratón), `#957` (SQLite en la flash interna), `#958` (el modo RS485), `#959` (las
  demás ESP32 con el 6.1.1 y QIO, y los packs de la GUI de la C5), `#960` (el código nativo en la SRAM), `#961` (las
  tablas de la PIO) y `#962` (el Bluetooth de la P4 sin la WiFi); y a V10, el CAN (`#939`) y la CPU de la S31, fija a
  320 MHz, con el bajo consumo (`#490`).

#### 🧩 H10 — los streams (`#723`) (abierto el 6-dic; Eduardo: *«Y si los streams contituyen un hito por si mismos»*) · ✅ **CERRADO el 10-dic**

- **Qué es:** en cada canal (`File`, `Uart`, `Socket`…), un `InputStream` y un `OutputStream` de bytes, con un buffer
  que se puede fijar y `flush()`; encima, un `TextReader` o un `TextWriter`, en UTF-8 (otras codificaciones, después);
  y lo que cambie en las clases de dispositivos al tenerlos. El modelo es de Eduardo (24-oct, `V8_IDEAS` §E8), con
  diez preguntas, cada una con su propuesta: *«Lo que aporta los streams es separar la lectur/escritura de la
  codificación […] En esto seguimos el sistema de Java, un poco mas sencillo.»*
- **Su historia**, en el archivo (`docs/HECHO_V8_FICHAS.md`, `#723`): abierta el 23-oct, en V8; a V9 el 7-nov (*«será
  un tema importante»*); el 14-nov, una interfaz común por bus, sus clases y, dentro, los streams (*«Para SPI también
  algo similar»*). Archivada con lo de V8 el 6-dic y de vuelta el mismo día (*«Y los streams?»*), ya como hito.
- **Lo hecho antes, sin streams:** la interfaz común y sus clases. `Uart.UART`, con `HardUART` y `PcUART` (H5) y
  `PioUART` (H6); `I2c.I2C` y `Spi.SPI`, con las del periférico y las de software (H3), y `PioSPI` (H6). Lo mínimo de
  un `Reader` ya está en `Net.Tcp.recvStr` (`#711`): los bytes de un carácter a medias esperan al paquete siguiente.
- **Lo que trae, además:** que un `read` de `Uart` que espera ceda el hilo (`PENDIENTES`, «Para V9»); y la idea del
  28-nov, leer y escribir números en un `byte[]`, como `DataInputStream` y `DataOutputStream` (`PENDIENTES`, «Idea»).
- **Lo primero:** el diseño, con las preguntas de §E8, antes de una línea de código. **El 10-dic, Eduardo:** *«Vamos
  a empezar H10. Necesitamos una clase base InputStream y otra OutputStream . Despues la podemos aplicar a Socket para
  ver que tal funciona.»*; y a las preguntas, *«Creo que te estás complicando. Hacemos una primera versión sobre
  canales tcp/ip ( Socket ) y luego la podemos extender a archivos y otros dispositivos.»*
- **La primera versión, hecha** (10-dic, `ed2c1fd` en `toolchain` y `f19c760` en `runtime`), a falta de verla
  Eduardo:
  - **En `IO`, `InputStream` y `OutputStream`**, clases base, como `Uart.UART`: el buffer (256 bytes si no se fija;
    `setBufferSize`), la espera y los errores, en ellas; cada canal pone sus ganchos (`readRaw_`, `writeRaw_`,
    `flushRaw_` y `closeRaw_`). `read()`, un byte o -1 al final; `read(buf)` y `read(buf, off, n)`, cuántos (los que
    haya) o -1. Si no ha llegado nada, esperan, cediendo el hilo (`sleep(1)`: hasta un tick, 10 ms en las ESP32);
    `available()`, lo que se lee sin esperar. `write` de un byte, de un array o de un tramo; lo que no cabe en el
    buffer, directo al canal, detrás de lo pendiente. `close()` manda lo pendiente; usar uno cerrado, un error. Un
    tramo fuera del array, un `IndexError` (se comprueba sin sumar `off + n`: con un `off` enorme, la suma da la
    vuelta y el error salía de más abajo, de `move`).
  - **En `Net`, los de un socket:** `Tcp.getInputStream()` y `getOutputStream()`, uno de cada por conexión; cerrar uno
    cierra la conexión, como en Java; `Tcp.close()` —y su destructor— manda antes lo pendiente; y `connect`, con la
    conexión abierta, cierra antes la de antes (si no, un stream suyo escribiría en la nueva). Las clases de los
    streams van detrás de `Tcp`: en MOD8, una clase sólo usa los miembros de una ya declarada.
  - **En las VMs, dos primitivas** (`__tcpRead` y `__tcpWrite`, 364 y 365; `BUILTINS.md`): con el array del programa
    y un desplazamiento, y el final de la conexión, -1 (con `tcpRecv`, una excepción sin código). En `Net.bp`, no en
    `Core` (sus 40 módulos cambiarían). Los firmwares, sin tocar: sus backends ya distinguían el final; hasta que se
    graben, una placa dice «builtin 364 no soportado».
  - **Las pruebas:** `samples/StreamsMemoria.bp` (las clases base con dos canales en memoria, sin red; en el corpus) y
    `bpgenvm-c/samples/TcpStreamTest.bp` (contra el eco de `test_net.c`, que ahora cierra tras un 0x04 y cuenta lo que
    recibió: el eco, el -1 del final, lo que manda `close()` y lo que manda el destructor de una conexión sin cerrar;
    en `make test-net`). Las dos VMs, igual byte a byte, en MOD9 y en MOD8.
  - **Lo que cuesta:** `IO.mod`, de 7 066 a 13 385 bytes (va en las tres imágenes y en el `Stdlib.pack`), y `Net.mod`,
    de 2 791 a 4 718. Un programa que importa `IO`, en la VM-C del PC: 18 símbolos más (589 B de nombres y 228 de
    arena); en la placa el código va desde el pack.
  - **Lo siguiente** (Eduardo: *«luego la podemos extender a archivos y otros dispositivos»*): los ficheros
    (`IO.File`), la UART (hecha el mismo día: abajo) y los demás canales; y el `TextReader` y el `TextWriter`.
  - **Sin un `read` que espere a tener los `n`** (el `readNBytes` de Java). Eduardo, 10-dic: *«De momento no, se
    puede hacer uno en BP si alguien lo necesita. Yo no utilizo algo así porque puede bloquear el programa.»*
- **La UART, hecha** (10-dic, `0dccde9` en `runtime`: la stdlib de las imágenes), a falta de verla Eduardo. Eduardo:
  *«Lo siguiente sería añadirlo a UART. Funcionaría practicamente igual que con TCP/IP.»*
  - **`getInputStream()` y `getOutputStream()`, en `Uart.UART`:** valen para todas (`HardUART`, `PcUART`, `PioUART`
    y una propia). Sin primitivas ni tocar las VMs: dos clases en `Uart.bp`, `UartInputStream` y `UartOutputStream`,
    sobre su `read`, su `write` y su `available`, en tramos de 64 (la UART trabaja con `integer[]`, un byte en cada
    uno). Como en el socket: uno de cada, el mismo cada vez; cerrar uno suelta la UART; y `release()` —y el
    destructor, que lo llama— manda antes lo pendiente y deja cerrados sus streams. Una UART no tiene final: `read()`
    espera, cediendo el hilo (lo que pedía `PENDIENTES`, «Para V9»; el `read` con plazo de la UART, como antes).
  - **Lee sólo lo que dice `available()`, con plazo 0:** así no espera nunca dentro del `read` de la UART, sea cual
    sea (también una propia). Al hacerlo lo justifiqué con que el `read` de las ESP32 esperaba con plazo 0 a tener
    todo lo pedido; eso lo arregló `#936` el 5-dic (lo vi al ir a la placa, el mismo día: corregido en la referencia,
    en `Uart.bp` y en la prueba). Y lo que quede en la FIFO al soltarla, en la Pico y las ESP32, es lo de `#942`.
  - **Las pruebas:** `samples/StreamsUart.bp`, en el corpus: una UART en memoria cuyo `available` dice 0 una de cada
    tres veces y que da por mal pedido leer más de lo dicho o con plazo; con `release`, cerrar un stream, los errores
    y el destructor. Y `samples/UartPcStreams.bp`, con dos puertos del PC emparejados (COM40 y COM41): 4 KiB de uno a
    otro, 300 bytes de uno en uno, `release`, cerrar un stream y el destructor; no va en la red, que no tiene el par.
    Las dos VMs, igual byte a byte; la del corpus, también en MOD8.
  - **Lo que cuesta:** `Uart.mod`, de 6 945 a 9 239 bytes (en las tres imágenes y en el `Stdlib.pack`). Y un programa
    que importa `Uart` carga también `IO`: en la VM-C del PC, de 202 a 252 símbolos (1 447 B más de nombres: un trozo
    más de 2 KB) y de 352 a 1 052 B de arena. En la placa, sin medir (en la C6, `IO` eran 3,0 KB de RAM del sistema
    el 8-oct, antes de los streams: `MEMORIA.md` §4).
  - **En el PC, una `HardUART`** es la simulada, que no recibe nada: su stream de lectura espera siempre y escribe la
    línea de la simulación en cada vuelta. Para un puerto de verdad, `PcUART`.
  - **De paso, `#977`** (en las sueltas): en MOD8, el destructor de una clase que no es `public` no corre. Viene de
    antes (la 8.1, igual); las clases de `StreamsUart`, `public`.
- **El alcance en V9** (Eduardo, 10-dic): *«Si lo de la UART funciona yo creo que para la V9 sería suficiente y la
  extensión a los archivos lo podemos dejar para V10.»* Los ficheros, a V10.
- **En las placas** (10-dic; Eduardo: *«Tienes 3 placas conectadas, puedes instalar nuevas imágenes y hacer las
  pruebas que necesites.»*): la Pico 2, la S31 y la P4, con la imagen de `0dccde9` y el `Stdlib.pack` de hoy (con
  `packdel` y `pack`; en la P4 había dos `Stdlib` vivos y servía el último, como manda `bpvm_pack.c`); `/lib`, vacío.
  El `nm` de las ESP32, sin sorpresas: crecen el código y las constantes de la flash, y la RAM no se mueve (el
  `packRamBase`, el mismo antes y después, en las tres).
  - `StreamsMemoria` y `StreamsUart`, en las tres: igual que en el PC, byte a byte.
  - **El socket, en la S31 por la WiFi:** una copia de `TcpStreamTest` (en el scratchpad: enciende la WiFi y va a la
    IP del PC) contra un eco en Python con el protocolo del de `test_net.c`: igual que en el PC. En la P4, sin probar:
    no tiene `/sys/wifi.json`.
  - **La UART de verdad** (10-dic, tarde; el cable USB-TTL del PC, contra un eco en la VM-Java): una copia de
    `UartPcStreams` con un solo puerto (en el scratchpad), en la S31 (la UART 1, en el 48 y el 49 de su regleta H4) y
    en la Pico 2 (la UART 0, en el GP0 y el GP1): sus casos, como en el PC, y el eco, los 4 428 bytes enviados, dos
    veces en cada una. Antes, dos arreglos, los dos en `fb4eb54` de `runtime`: `#942` (`release()` y el destructor
    cortaban lo que quedaba en la FIFO) y `#978` (en la Pico, un `0xFF` fantasma al abrirla).
- **El cierre** (Eduardo, 10-dic: *«OK, entonces esta tarde hacemos las pruebas que faltan y cerramos H10»*), con la
  UART de verdad (la prueba, preparada y ensayada en el PC con COM40 y COM41). Y a lo propuesto, *«OK»*: a V10, en una
  ficha, los ficheros, el `TextReader` y el `TextWriter`, los demás canales y la idea de los `Data…Stream`; y si la
  prueba confirma `#942` (lo que manda `release()`, y el destructor, se corta en la FIFO), se arregla antes de cerrar.
- **CERRADO el 10-dic** (tarde; Eduardo: *«Esta tarde las pruebas que faltan y cerramos H10 y #942»*), con la UART de
  verdad y los dos arreglos (arriba, «En las placas»). A V10, en `#979`: los ficheros, el `TextReader` y el
  `TextWriter`, los demás canales y los `Data…Stream`. En las sueltas, `#977`.

#### ✅ `#880` — lo aplazado del H1.8: la captura de la VM Java, el botón con tamaño puesto a mano y la ruta relativa de `Gui.shot` (abierta el 23-nov · Eduardo, al decidir `#859`: *«3 lo aplazamos»* · hecha el 25-nov, a falta de verla Eduardo)

El análisis, el del 23-nov (`notas/V9_H1_ia.md`, «H1.8»):
- **(c) La captura de la VM Java** (`Gui.shot` en miVM), frente a la de LVGL (las de la sonda del análisis): el fondo,
  negro (la de LVGL, claro); el `Chart`, un rectángulo vacío; el `Led`, sin pintar; el botón sin su color; los textos
  de los botones, a la izquierda. El fondo es un fallo pequeño del código de la captura (`GuiBackend.shot` rellena de
  negro y pinta encima); lo demás es la vista previa de Swing, «una aproximación» (§25), que no lo dice. Propuesto: el
  fondo, arreglarlo; y decir en la §23.5 y la §25 qué no pinta, y que la captura que vale es la de LVGL.
- **(d) Un `Button` con `setBounds` no centra su texto:** un fallo; `Button(parent, text)` crea su `Label` sin alinearlo
  (con el tamaño del propio botón no se nota). Propuesto: centrarlo en el constructor, una línea en `Gui.bp`. Cambia el
  volcado del árbol de los ejemplos con botones con texto (su etiqueta, `align=4`; en las dos VMs igual), y con él el
  `tests/PruebaGui.out` de `samples/pruebas` (`bp test --guarda`); en una placa, con su pack nuevo.
- **(e) `Gui.shot("X.shot")`, con una ruta relativa,** en la placa y en el micro simulado cae en la raíz, no junto al
  `.mod`: lo decidido en `#823` (se queda; se recomienda `/data`). Propuesto: decirlo en la §23.5.
- **Visto de paso, al hacer `#859`:** un `Label` no tiene cómo leer su texto (sólo `setText`): una prueba de GUI
  compara el árbol (`Gui.dumpTree()`) o lo que hicieron los manejadores.
- **Hecho cuando:** (c), (d) y (e), hechos o dichos, como decida Eduardo.
- **Hecho el 25-nov** (Eduardo, 25-nov: *«De la IA hacemos todo lo que propones»*):
  - **(c)** El negro no era de la captura: la raíz de la ventana era un panel negro y opaco (se veía negra también la
    ventana). La raíz, del color del tema claro de LVGL, el de las placas (`GuiBackend.screenActive`). Y lo que no pinta
    la vista previa (`Chart`, `Led`), dicho en la §23.5 y la §25, en las dos lenguas.
  - **(d)** `Button(parent, text)` centra su etiqueta (`Gui.bp`). En la VM Java no bastaba: lo de dentro de un botón lo
    coloca Swing (`OverlayLayout`), a la izquierda; ahora, donde dice su `align` (`GuiBackend.enBoton`). Mirado en las
    capturas de las dos VMs, con el botón del tamaño de su texto y con el suyo puesto. `Gui.mod` (51708 → 51746), el
    único módulo que cambia; el `Stdlib.pack`, rehecho; `tests/PruebaGui.out` y los árboles de la §24.4, con `align=4`.
  - **(e)** Dicho en la §23.5: una ruta relativa, desde la raíz; para dejarlo en otro sitio, la ruta entera.
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*).

#### 🧊 `#879` — los comentarios de documentación (`/** … */`, como Javadoc): la documentación de la API, sacada del código, que se mantiene sola (abierta el 23-nov · idea de Eduardo, al hablar del H1.7 · por analizar, al acabar (a) y (b) de `#858` · 🧊 **para V10**, Eduardo, 9-dic: *«#879 pasa a V10»*)

Eduardo, 23-nov, a la propuesta de la chuleta de JC, `llms.txt` y los ejemplos en JC (`#858`): *«En Java con /*** se
puede comentar una función y con la herramienta adecuado se puede generar documentación de forma automática, que se
mantiene sola.»*
- **Lo que hay:** BP y JC ya aceptan `/* … */` (`Lexer`, `JcLexer`): un `/** … */` delante de una declaración compila
  hoy; sería una convención, como en Java, sin sintaxis nueva. En la stdlib (con `sqlite/` y `bpdevices`), 1500
  declaraciones públicas: 598 con un `//` justo encima, y 121 de ésos mezclan la explicación con las notas internas
  (las fichas, los hitos, las fechas): `Map.put`, «Inserta o actualiza.» y debajo la historia de `#774`. Por eso la
  marca explícita: lo de `/** */`, para quien usa la librería; los `//`, para nosotros.
- **Quién lo leería:** `bp api` (`#858`, encima de cada declaración: del fuente, que va en el ZIP; los de `SQLite` y
  `Orm`, que no van, tendrían que ir), el IDE (al pasar el ratón), una página de la API generada (la referencia
  §13-§14 sigue: agrupa y explica; ésta sería el índice entero, como Javadoc frente al tutorial) y el traductor a JC
  (hoy los comentarios no viajan; éstos podrían).
- **Lo que cuesta:** que el compilador guarde el `/** */` de cada declaración pública (hoy el lector los salta), y
  escribirlos, módulo a módulo, al ir mejorando las librerías (las de dispositivos de V9 nacerían con ellos).
- **Por decidir (Eduardo):** el idioma (los comentarios de la stdlib, en español; la documentación, en los dos; la
  guía para IA, en inglés); y si entra en V9.
- **Hecho cuando:** por decidir, con su análisis.
- **A V10** (Eduardo, 9-dic, al repasar las sueltas que esperaban su decisión: *«#879 pasa a V10»*). Lo de arriba
  sigue valiendo; el idioma, por decidir.

#### ✅ `#878` — lo que el IDE dice que es el dispositivo al conectarse: «bpvm-java v1» para el micro simulado, y «bpvm-pico wire-v1» para cualquier placa por serie, también una ESP32 (abierta el 23-nov · vista al probar el H1 con Eduardo · pendiente)

- **Lo que pasa:** al conectarse, cada transporte devuelve una etiqueta fija (`helloLabel`): `BpvmBackend` (por TCP:
  la VM Java y el micro simulado), «bpvm-java v1 @ …»; `SerialBackend`, «bpvm-pico wire-v1 @ …»; `RedBackend`, «bpvm
  wire-v1 por la red @ …». La persona la ve en la barra del panel, y la IA en lo que devuelven `micro_simulado` y
  `placa_conectar` («hola»), al lado del nombre bueno («backend»: «Micro simulado (VM-C)»). Una IA puede creerse que
  el micro simulado es la VM Java, o que la P4 es una Pico.
- **El arreglo, por decidir:** la etiqueta, con el nombre del backend (ya distingue la VM Java del micro simulado), o
  con lo que dice la placa de sí misma (su `boardName`, en el INFO).
- **Hecho cuando:** conectado al micro simulado, a la P4 por serie y a la VM Java, lo que se dice de cada uno es lo que
  es. **Hecho el 25-nov, con `#869`.**
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*).

#### ✅ `#877` — un programa que se llama como un módulo de la stdlib no se sube al ejecutarlo en el PC: con `App`, «falta el modulo 'App'» (abierta el 23-nov · vista por Eduardo al probar el H1 · hecha el mismo día, a falta de verla Eduardo)

- **Lo que pasaba:** al ejecutar en el PC, el IDE sube a la carpeta del programa lo que hay en su `out/`, menos lo que
  se llama como un módulo de la stdlib (`uploadAppArtifacts`, con `stdlibBasenames`): eso lo resuelve la VM con su
  `--stdlibDir`, y el filtro es para las copias viejas de la stdlib en `out/`. En la stdlib hay un `App` (el de
  `App.projectPath()`, desde junio, H19): un programa que se llama `App` no se subía, y la VM no lo encontraba. Lo vio
  Eduardo con el programa de la prueba (`App.bp`; el nombre lo puse yo). Por el código, igual el proyecto de ejemplo,
  `samples/sampleproject`, cuyo principal se llama `App`. A la placa sí sube (`Despliegue` sube siempre el principal),
  y con `bp run`, que no sube nada, va.
- **Hecho** (`bf659ec` en `toolchain`): el principal sube siempre.
- **Probado:** `App.bp` (con su `Lib`) y una copia de `samples/sampleproject`, en el PC, con la ventana sin enseñar:
  suben y corren.
- **Queda, por decidir (Eduardo):** un módulo del usuario que no es el principal y se llama como uno de la stdlib
  (`Log`, `Json`…): en el PC sigue sin subirse, y a la placa se toma por el de la stdlib (`Despliegue.deLaStdlib`
  también decide por el nombre), así que se usaría el de la stdlib. ¿Un aviso del compilador, o un error, cuando un
  módulo se llama como uno de la stdlib?
  - **Eduardo, 25-nov:** *«Dos módulos pueden llamarse igual pero ser de diferentes dominios. Pusimos un comando que no
    recuerdo equivalente al "package" de Java.»* Es `library`: `library "mio"` y `module Log` es `mio.Log`, y no choca. Un
    error del compilador, pues, no. Lo que se ha visto al mirarlo (medido, 25-nov):
  - **con `library`:** va por todos los caminos desde `#901`. Dos cosas no: (a) `import Util` a secas no encuentra el de la
    misma library, que es lo que dice el manual (§10.3); no lo ha hecho nunca (V5 a V8.1, probado): hay que escribir
    `import mio.Util`; (b) dos import que acaban igual (`Log` y `mio.Log`) en el mismo módulo son un error («el alias de import
    'Log' colisiona…»), y no hay otra forma de nombrarlos;
  - **sin `library`** en ninguno de los dos, el nombre entero es el mismo, y manda el del programa: el compilador lo dice
    («'Log' se toma de … y NO de la stdlib») y las dos VMs del PC, también («tapa al de /lib»). Donde no es así es al subirlo
    desde el IDE o con `bp run` a una placa, al simulado o a la VM local: la subida decide por el nombre y deja fuera el del
    programa (en el simulado: «lib 'Log' presente pero no exporta 'Log.hola()s'»).
  - **Decidido (Eduardo, 25-nov): nada en el compilador.** *«Es verdad que puede ser ambiguo. Debería ser el programador el que
    lo resolviera, indicando la librería (y añadiéndola si fuese necesario). También puede indicar que proviene de un pack
    concreto. Lo correcto es que todos los módulos pertenezcan a una library, y la convención es la misma que la de Java:
    dominio de la empresa (en orden invertido) '.' nombre del proyecto '.' ... nombre del módulo. Yo no haría nada, si no hay
    library es como si no existiera esa parte.»* Hecho: el manual (§10.1 y §10.3), que decía «misma library» y ponía de ejemplo
    dos import que chocan, dice eso; la guía de JC y la guía para IA, también (`library` es el `package` de Java); y el lector
    de JC, a un `package es.prueba;`, contesta «en JC es library, con su nombre entre comillas: library "es.prueba";» y sigue.
    La subida de un módulo sin `library` que se llama como uno de la stdlib se queda como está, dicho en el §10.1: ponerle
    una.
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*). Con el proyecto de ejemplo del ZIP; con el del repositorio salió otra cosa, `#917`.

#### ✅ `#876` — las variables de entorno de la placa, como comandos, desde su botón y por la IA (abierta el 23-nov · Eduardo, al cerrar el H1.6 · **CERRADA el 25-nov**, `337286b` en `toolchain` y `520b6fa2`; instalar la GUI o la BD con sus variables, a `#875` y de ella a `#891`)

- **Hecha (25-nov).** Eduardo: *«Lo que hacemos ahora es crear las acciones en el IDE para gestionar el enviroment. Despues
  ajustamos los botones para que utilicen las acciones y por último habilitamos que la IA pueda utilizar las acciones. Es lo
  mismo que ya hemos hecho pero aplicado a las variables de entorno. Y cuando terminemos, hacemos lo mismo con los Packs.»*
  - **Las acciones:** `EntornoPlaca`, la lógica sin ventana y tres comandos: `entorno_listar`, `entorno_poner` y
    `entorno_borrar`. Un cambio dice lo que había, no escribe si ya valía eso y lee de la placa lo que quedó. Lo que no se
    deja, sin tocarla: las de las particiones (tampoco en mayúsculas, que se colaban por el diálogo: la placa no las
    distingue) y lo que no guardaría bien (una clave con espacios o «=», un valor vacío o de varias líneas, más de 63 o de
    191 bytes: el cable decía «falta value»).
  - **Los botones:** el diálogo (`EnvDialog`, el de la barra y el de «Gestión de placa») ya no habla con la placa: sus
    botones y la casilla de la PSRAM llaman a los comandos, y la tabla enseña lo que leen ellos (si la IA cambia una con el
    diálogo abierto, se ve). Usa la conexión de ahora, no la del momento en que se abrió. Se ve como siempre.
  - **La IA:** las tres, como las demás herramientas de la placa (sin preguntar en cada una: *«como los otros»*); lo dicen
    la pregunta con la que la persona la autoriza («ver y cambiar las variables de entorno de esas placas»), las
    instrucciones del servidor, la guía para IA y la guía del IDE (§9.3 y §13).
  - **Probado:** `EntornoSmoke` (nuevo, contra el micro simulado: las reglas, un valor con comillas y acentos, el diálogo
    sin enseñarlo y la IA por su servidor) y el IDE entero sin ventana, con la VM Java (que no tiene: lo dice). Y con Eduardo,
    en la Metro: la IA de verdad (esta sesión, con el IDE abierto con `--ia` y su sí) la conectó, listó, puso `log=1`,
    reinició, reconectó y vio que valía —el log de la placa guardó el programa—, la cambió y la borró con el diálogo
    abierto, y se vio en la tabla; y él, los botones (*«Todo OK.»*) y el diálogo abierto desde «Gestión de placa»
    (*«Verificado»*). Al acabar, sus cuatro variables de siempre.
- **Lo que había:** el ENV se ve y se cambia en el diálogo «Variables de entorno…» (`entorno_placa`, `EnvDialog`; sólo
  desde la ventana: la IA no lo ve), con `ENV_LS`, `ENV_SET` y `ENV_DEL`. Y quien graba el pack de la GUI o el de la BD
  tiene que escribir antes, a mano, sus variables (`INSTALAR_FIRMWARE.md`, «Cómo se graban», el paso 1): el bloque de
  RAM de los motores (`packRam=<KB>` o `SQLite=<MB>`: la C5, 512; la C6, 136; la DK2, 768; la P4, `SQLite=4`); en la
  C5 y la C6, las líneas del panel (`spi2=`, `lcd=`, `touch=`…); en la P4 de Waveshare, `display=st7701`; y después,
  `reset`, porque el ENV se lee al arrancar. Si falta alguna, se sabe al ejecutar («GUI: el pack de la GUI esta, pero
  su motor no cargo: falta packRam= en el ENV»).
- **Decidido (Eduardo, 23-nov):** *«Lo mismo pasa con las variables de entorno. Cuando se instala el pack de LVGL o el
  de BD además hay que crear las variables de entorno correspondientes»*. (a) El ENV, como los otros: sus acciones
  (listar, poner, borrar), comandos que se llaman desde el botón y por la IA: esta ficha. (b) Instalar el pack de la GUI o
  el de la BD crea también sus variables: con los packs, en `#875`.
- **Hecho cuando:** desde el botón, como hoy, y por la IA, se listan, se ponen y se borran variables del ENV de una placa.

#### ✅ `#892` — en la C3, la C5 y la C6 el IDE graba el motor de la P4, o ninguno: elige el motor de un pack por la arquitectura («riscv», que son dos), no por la receta que publica la placa (abierta el 25-nov · vista con los guiones (`#891`) en la C5 · **de antes: está en la V7.0, la V8.0 y la V8.1 publicadas** · arreglada el mismo día; lo publicado, por decidir)

- **Lo visto:** tras `gui-esp32c5`, «GUI: el pack de la GUI esta, pero su motor no cargo: otra convencion de coma flotante», y el
  `DriverSpi` grabado sin motor (8 KB; con él, 16).
- **La causa:** al grabar un pack, el IDE elegía la familia con `NpackReloc.porTargetAot(archName(arch))`. El 243 del INFO es
  «riscv» en la P4 (RISC-V con FPU, `ilp32f`) y en la C3, la C5 y la C6 (sin ella, `ilp32`), y «riscv» es el destino de la
  P4. De `Gui.pack`, que lleva los tres motores, grababa el de la P4, que la placa rechaza; de `GuiMini.pack` y
  `DriverSpi.pack`, que sólo llevan el de la C3, la C5 y la C6, ninguno (lo avisa en la consola). Comprobado sin placa con
  el jar de la V8.1 publicada. El AOT del IDE sí mira la receta, desde `#441`.
- **Por qué no se vio:** los packs de la C5 y la C6 se grababan con `wire_serie.py pack … riscv-imc`, no con el IDE.
- **El arreglo:** `PacksPlaca.destino`: por la receta (`aotReceta` del INFO), y sin ella (una imagen de antes de V7) por la
  arquitectura, como siempre. También para `bp placa … pack`.
- **Probado:** `PacksSmoke` (el motor que toca a cada receta, y los que lleva cada pack de la instalación); y en las placas, con
  los guiones: la C5 (`DriverSpi`, 16 KB; `GuiShot`, bien, y su captura), la P4 y la DK2.
- **Por decidir (Eduardo):** si se publica un parche de la V8.1 (sólo el IDE) o va con V9.
- **CERRADA el 27-nov:** en el lote de la V8.5, por el camino del IDE (sus guiones): en la C6, el `GuiMini` con el motor RV32IMC (411 128 bytes, sellado; el de la P4, 771 416), y en la C5, el `Gui` y el `DriverSpi` podados para ella; las dos, con la GUI en la tanda (`a0c7b1a9`).

#### ✅ `#891` — los guiones: los comandos del IDE, uno por línea en un fichero, que lanza la persona o la IA; y con ellos, instalar la GUI o la BD con sus variables de entorno (abierta el 25-nov · idea de Eduardo · lo de las variables, de `#876` y `#875` · **CERRADA el 25-nov**, `d7917fc` y `ed90f51` en `toolchain`, `94f689f2` y `f77fc584`; probada con Eduardo en la Metro, la C5, la P4 y la DK2, *«2) Cierra»*)

- **La idea (Eduardo, 25-nov**, a si instalar la GUI o la BD pone también sus variables): *«2) También. Un matiz sobre 2, a mi
  me recuerda a un pequeño programa o un script. Estoy pensando si con todos los comandos que estamos proporcionando a la IA,
  se podrían poner en un script, por si queremos automatizar una tarea, ya sea que la ejecute un usuario o una IA.»*
- **Decidido (Eduardo, 25-nov)**, sobre el análisis (`notas/V9_guiones.md`): la forma, un fichero con los comandos, *«1) si»*;
  una variable que ya está con otro valor, *«2) Añadir una opción sobreescribir ( rewrite o abreviado rw ) para que no pregunte
  cada vez»*; ver el guion antes de que empiece, *«3) Lo mismo, una opción de mostrar pero por defecto no»*; y los de la
  instalación, *«4) en una instalación lo seguro es borrar todo y empezar de cero, así el resultado es predecible»*.
- **Hecho (25-nov; `d7917fc` en `toolchain`):**
  - **Un guion** (`Guion`): un fichero `.guion` de texto, un comando por línea con sus parámetros (`entorno_poner clave=log
    valor=1`; un valor con espacios, entre comillas; un parámetro de sí o no, a secas; uno repetido, una lista; `//`, un
    comentario). Se mira entero antes de empezar (un comando que no hay, o un parámetro que no vale: todos los errores, con su
    línea, y no se hace nada), se hace línea a línea y para en la primera que falla. Sin variables, condiciones ni bucles.
  - **Quien lo lanza** (`Guiones`): la persona, con el menú Guiones («Ejecutar un guion…», con las dos opciones sin marcar, y
    «Parar el guion») o en la consola (`guion nombre=bd-metro rw mostrar`); y la IA, con `guion`, `guiones_listar` y
    `guion_parar`. Cada línea es una llamada por su nombre, con los límites de las de la IA: lo que no se deshace se pregunta
    siempre, diciendo qué línea lo pide; y lanzado por ella, las rutas que lleve, dentro de su carpeta.
  - **`rw` y `mostrar`**, como se decidieron: `entorno_poner` (por su nombre: la IA, un guion o la consola) pregunta antes de
    cambiar una que ya está con otro valor; con `rw`, en la línea o para todo el guion, no. `entorno_borrar` de una que no
    está, bien («nada que borrar»). Y `placa_comprobar`, para la primera línea: si la placa no es ésa, no se toca nada.
  - **La consola** admite los comandos del IDE tal como irían en un guion (`comandos` los lista), y escribe con esa forma lo que
    hace la IA: se copia y ya es un guion. Dentro de un guion, compilar y ejecutar no la vacían.
  - **Los de la instalación** (`guiones/`, nueve): la GUI en la C5, la C6, las dos P4 y la DK2; la BD en la Metro y la DK2; y
    las dos en las P4. Comprueban la placa, formatean (lo primero: con un «No», no se ha tocado nada), ponen las variables
    (con `rw`), reinician y graban. Los valores, los de `INSTALAR_FIRMWARE` (que gana la tabla de la BD);
    `scripts/guiones_doc.py`, en `montar-zip.sh`, mira que sean los mismos.
  - **Probado:** `GuionSmoke` (nuevo: con los comandos de la placa de verdad contra el micro simulado), `EntornoSmoke`,
    `PacksSmoke` y `ComandosSmoke`; y el IDE entero sin ventana: el menú, la consola y un guion que formatea, reinicia, graba,
    compila y ejecuta en el PC y en el simulado. `doc_frags`, 0 FALLO.
  - **Con Eduardo, en las placas:** la Metro, `bd-metro`, lanzado por él desde el menú (8 pasos, 41 s; SQLite y `modSoftI2C`,
    bien) y por la IA, con su «No» (parado, sin tocar nada); las preguntas de `mostrar` y de cambiar una variable, en la
    pantalla (*«1) si»*, se leen bien); y por la IA, con su «Sí» a cada una: la C5, `gui-esp32c5` (29 s), donde salió `#892`; la
    P4 de Waveshare, `gui-bd-esp32p4-waveshare` (186 s: el cable), y la DK2, `gui-stm32-dk2` (105 s). En las tres, `GuiShot` y
    su captura; en la P4, además, SQLite. El de la C5, con la `Stdlib` también, como la llevaba la suya (y la tabla de
    `INSTALAR_FIRMWARE`). Sin probar en su placa: los de la C6, los del kit de la P4, `gui-esp32p4-waveshare` y `bd-stm32-dk2`.
  - **En las pruebas finales de la 9.0** (19-dic, el IDE del ZIP de prueba, por la IA): `gui-esp32c6` en la C6 (9
    pasos), los dos del kit de la P4 en la P4X (`#1013`) y `bd-stm32-dk2` en la DK2 (6 pasos en 93 s: Stdlib y
    SQLite, 784 KB de los 1536 de su zona; `SqlDemo`, como en el micro simulado); y después, `gui-stm32-dk2`, para
    dejarla como estaba; y `gui-esp32p4-waveshare` en la P4 de Waveshare (8 pasos en 150 s). Con eso, los once de
    `guiones/`, corridos en una placa suya; también los dos de la S31, del H9, por primera vez en ella (13 y 14
    pasos). Cada placa, con el que la deja como estaba.
- **Instalar la GUI o la BD con sus variables (de `#876`; Eduardo, 23-nov):** *«Cuando se instala el pack de LVGL o el de BD
  además hay que crear las variables de entorno correspondientes»*. Es poner las que falten, reiniciar (la placa aparta el
  bloque de RAM de los motores al arrancar, y el motor se sella para él) y grabar los packs, en su orden: un guion por placa,
  con los valores de `INSTALAR_FIRMWARE`. Cuidado: lo que se da al bloque se le quita a la VM (la C3 y la C6 van justas,
  `MEMORIA.md`), y en la P4 un ENV que dejaba a la VM sin sus 2 MB la reiniciaba en bucle (`#686`): los valores, los probados.
- **Hecho cuando:** un guion lo lanza la persona desde el IDE, y la IA; e instalar la GUI en la C5 (o la BD en la P4) deja la
  placa lista para `GuiDemo` (o `SqlDemo`) sin escribir nada a mano.

#### ✅ `#875` — los packs de la placa, como comandos (grabar, borrar, formatear la zona), y `bp placa … pack` (abierta el 23-nov · lo que quedó de `#857` · Eduardo, 25-nov, *«Y cuando terminemos, hacemos lo mismo con los Packs»* · **CERRADA el 25-nov**, `9628545` y `d7639b5` en `toolchain` y `8247f1fc`; probada por Eduardo en la Metro, *«Probado, todo OK»*; instalar la GUI o la BD con sus variables, a `#891`)

- **Hecha el 25-nov**, en los tres pasos del Entorno (`#876`):
  - **Las acciones:** `PacksPlaca`, la lógica sin ventana (grabar —avisar, podar, sellar y mandar— y retirar) y cinco
    comandos: `packs_listar`, `pack_ficheros`, `pack_grabar` (uno de la instalación por su nombre, o un `.pack`),
    `pack_borrar` (por su nombre, o por su offset si hay varios activos con él) y `packs_formatear`. Los que cambian la zona
    acaban cuando el IDE ha acabado con la placa (si tenía motores cargados se reinicia, `#671`: la espera y la reconecta) y
    devuelven la zona como queda; `pack_grabar`, además, los avisos y los que ya había activos con ese nombre.
  - **Los botones:** el panel de packs de «Gestión de placa» ya no habla con la placa: los llama, y enseña lo que ellos
    leen (si la IA graba uno con la ventana abierta, se ve, con su avance). Se ve como siempre. Y si la placa se reinicia
    —lo pida la ventana, la IA o un pack—, la ventana se engancha sola al volver.
  - **La IA:** las cinco. Grabar y retirar uno, sin preguntar en cada una, como el Entorno; **formatear se le pregunta cada
    vez a la persona** (Eduardo, 25-nov: *«1) si»*), con la placa, los packs que se pierden y «No» por defecto
    (`Comandos.pregunta`: lo hace el comando llamado por su nombre, y con un no, no se hace). Lo dicen la pregunta que la
    autoriza, las instrucciones del servidor, la guía para IA y la guía del IDE (§10.3 y §13).
  - **`bp`** (decidido en `#857`): `bp placa <destino> packs` y `bp placa <destino> pack <fichero.pack | nombre>`, sobre la
    misma lógica (`PlacaCli`; la referencia, §16).
  - **De paso, `placa_reiniciar` con `reconectar`:** espera a que la placa vuelva y se conecta otra vez (la IA tuvo que
    hacerlo a mano con el Entorno). Y «ha vuelto» es cuando el IDE ha acabado lo suyo (el árbol y el INFO), como al conectar
    (`#868`).
  - **Probado:** `PacksSmoke` (nuevo, contra el micro simulado: listar, grabar, los ficheros, dos con el mismo nombre,
    retirar, los errores, un motor en una placa sin él, la pregunta con un no y con un sí, el panel sin enseñarlo y la IA por
    su servidor), `EntornoSmoke` y `ComandosSmoke`; el IDE entero sin ventana, con el micro simulado y con la Metro (en ella,
    sólo leer y `placa_reiniciar` con `reconectar`: vuelve en 3 s, y la ventana se engancha); y `bp placa sim packs | pack`.
  - **Con Eduardo, en la Metro** (la IA de verdad: el IDE abierto con `--ia` y su sí): grabó la `Stdlib` de la instalación y
    retiró la anterior; como tenía SQLite cargado, la placa se reinició las dos veces y el IDE volvió solo (8 y 5 s). Pidió
    formatear: salió la pregunta y, con su «Sí», formateó. Grabó otra vez `Stdlib` y `SQLite` (su motor, sellado para la
    Metro), y un programa que usa SQLite y `modSoftI2C` va. Y él, los botones: *«Probado, todo OK»*. De paso, la zona de la
    Metro, con 3648 KB libres (llevaba nueve retirados).
  - **De paso, «Gestión de placa» se abre más grande** (*«la ventana de packs mas grande estaría bien»*): a 760×520 no se veía
    ninguno de los botones de los packs; y la fecha, entera.
- **Lo que había:** el panel de Packs, dentro de «Gestión de placa» (`gestion_placa`, sólo desde la ventana): Refrescar,
  «Copiar pack a la placa…», Borrar y «Formatear zona…», cada uno con su diálogo. Al grabar, el IDE prepara el pack
  para esa placa (`PackBurn.podar` se queda con el motor de su familia y `PackBurn.sellar` lo sella para el sitio que
  ella le da) y avisa si declara un pack que la placa no tiene (`requires-pack=`) o si usa módulos de la stdlib que ni
  lleva ni tiene la placa (`#623`); si la placa se reinicia para cargar los de ahora, la reconecta (`#671`). Nada de
  eso es un comando: ni la IA ni `bp` pueden grabar un pack.
- **Decidido (Eduardo, 23-nov):** *«Sí que hará falta pero lo podemos dejar para más adelante»*; y la forma, *«Yo lo
  haría como los otros, crear las acciones y que se puedan llamar tanto desde un botón como por la IA»*. Cada acción
  del panel, un comando (como las del H2.2), con su lógica fuera de la ventana, como la subida (`Despliegue`, `#857`),
  para que la use también `bp placa <destino> pack …` (decidido en `#857`).
- **Cuidado:** escribe la flash de la placa, y formatear borra la zona entera. El comando acaba cuando la placa ha
  vuelto y el IDE la ha reconectado (como en `#868`). Si la IA graba o formatea con la confirmación de quien usa el IDE
  (`#873`: la IA pide, la persona autoriza): decidido el 25-nov, sólo formatear.
- **Hecho cuando:** desde el botón, como hoy; la IA graba un pack en una placa y en el micro simulado, y lo ve en la
  lista; y `bp placa COM22 pack X.pack`, lo mismo.

#### ✅ `#874` — la consola del IDE, con una línea en blanco tras cada línea del micro simulado (abierta el 23-nov · vista al probar `#857` · hecha el mismo día, a falta de verla Eduardo)

- **Lo que pasa:** `SimRunner` acaba sus líneas en «\n» (`say`) y la consola del panel de la placa (el `outputSink` de
  `FrmMain`) les pone otro: tras cada `[sim] …`, una en blanco. Ya pasaba antes de `#857`, que no lo tocó.
- **El arreglo:** que `SimRunner` no lo ponga. Lo leen dos: la consola del IDE, que pone el suyo, y `bp`, que lo quita.
- **Hecho** (Eduardo, 23-nov, tras verlas en todas sus pruebas: *«Puedes hacer las líneas en blanco»*; `bf659ec` en
  `toolchain`): las líneas de `SimRunner`, sin su «\n»; y otras tres del panel que también lo llevaban (`[sim ERROR]`,
  `[vm-java ERROR]` y la de aplicar la configuración). Probado: con el micro simulado arrancado, vaciado y con un
  programa, ninguna de sus 8 líneas seguida de una en blanco.
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*).

#### ✅ `#873` — el servidor de la IA sólo se enciende desde la ventana (abierta el 23-nov · la prueba de la IA del H1.3, su punto 3 · decidida y hecha el mismo día · **CERRADA el 23-nov**, `6e3807d`, `7554040` y `4a91387` en `toolchain`, `8cf65b28`, `1494257c` y `046cdd0f`; probada por Eduardo: la IA abrió el IDE con su carpeta, la pregunta salió en la pantalla, y con su sí la IA lo manejó, *«Todo OK»*)

- **Lo visto:** la IA puede lanzar `bpide.bat`, pero tiene que pedirle a la persona que encienda el servidor (menú IA) y
  elija la carpeta; mientras, su cliente MCP da `ECONNREFUSED`.
- **Propuesto por la IA:** `bpide.bat --ia[=puerto] --ia-carpeta=<ruta>` (siempre en `127.0.0.1`), o recordar en las
  preferencias «encender el servidor de la IA al arrancar». Va contra lo decidido en el H2.3 —*apagado por defecto; se
  enciende desde la ventana*—, así que **lo decide Eduardo**.
- **Eduardo, pensándolo** (23-nov): *«El problema no es solo el permiso, también está la carpeta de trabajo.»* La carpeta
  es lo que decide qué puede tocar la IA (lo de fuera se rechaza) y dónde se deja su guía (`#854`); al encenderlo desde la
  ventana se elige cada vez, y la última no tiene por qué ser la buena para el trabajo siguiente.
- **Decidido (Eduardo, 23-nov):** *«añadir un parámetro al ejecutar el IDE que indique al IDE que lo primero que ha de
  hacer es preguntar al usuario si autoriza a la IA manejar el IDE. La carpeta de trabajo se la puede pasar la IA.»* Lo
  del H2.3 se queda: apagado por defecto, y lo enciende la persona desde la ventana; la IA sólo lo pide.
- **Hecho** (`6e3807d` y `7554040` en `toolchain`): `bpide.bat --ia=<carpeta>`, o `--ia` a secas (la carpeta, la elige la persona,
  como en el menú). Con la ventana ya a la vista, la pregunta: lo que podrá hacer la IA y la carpeta (si es demasiado
  amplia, lo avisa); por defecto, «No». Con un sí, el servidor se enciende como desde el menú IA (la guía en la carpeta,
  la consola, la carpeta recordada); con un no, el IDE sigue sin él; una carpeta que no existe, un aviso, y sigue
  apagado. Cómo acabó, en una línea `[ia] …` en la salida estándar del IDE (en UTF-8, por las rutas; su texto, en
  ASCII: una consola de Windows que no esté en UTF-8 lo desfiguraría): la lee la IA que lo lanzó, que si no sólo vería
  que el servidor no contesta. Lo que no entiende, a la salida de errores. La guía para IA dice cómo
  conectarse y qué hacer si el servidor no contesta; y la guía del IDE, en un §13 nuevo, el menú IA (el H2.3 se cerró
  sin documentarlo) y el parámetro, en las dos lenguas.
- **Probado** con la ventana sin enseñar, otra carpeta de usuario y el puerto 7399, sin la pregunta (un diálogo saldría
  en la pantalla): los argumentos; la carpeta (la que existe, una relativa, una con «..», la que no existe, un fichero,
  una imposible); tras un no, apagado y sin guía; tras un sí, en marcha con esa carpeta, la guía en ella, la carpeta
  recordada, `initialize` por HTTP la nombra, 43 herramientas; un puerto ocupado, su aviso y apagado; y la línea, con
  acentos, en la salida estándar. **Falta:** la pregunta en la pantalla, y una IA de verdad que abra el IDE.
- **`bpide.bat` en el repositorio** (Eduardo, a ponerlo en la raíz como `bp`: *«si»*): ya estaba; se dijo que no sin
  haberlo mirado. Es el lanzador del IDE del repositorio desde V6 (`#467`), con `cd /d C:\lenguajes\pm` para que el IDE
  vea el `BpVM.cfg`, los packs y la VM-C del repositorio (los busca en su carpeta de trabajo: `VmConfig.loadDefault`,
  `IdePrefs`, `AotBuild`). Lo que no hacía era pasarle los argumentos al IDE: ahora sí (`%*`). Por ese `cd`, una carpeta
  relativa sería desde la raíz del repositorio: la guía para IA pide la ruta absoluta.
- **Visto al probarlo:** desde Git Bash, un `.bat` con espacios en su ruta y un argumento con espacios no arranca (las
  comillas de `cmd /c`); con sólo uno de los dos, o desde PowerShell, sí. Con el ZIP descomprimido en una carpeta con
  espacios, una IA que lo lance desde bash tropezaría: la guía lo dice.

#### ✅ `#872` — el INFO de las ESP32: «Pila VM: 25 KB sin usar de 16 KB» (abierta el 23-nov · la prueba de la IA del H1.3, su punto 5 · **CERRADA el 23-nov**, `54ae845` en `toolchain` y `56c5624a`; vista en la P4, en las pruebas de Eduardo: «Pila VM : 23 KB sin usar (marca de agua)»)

- **Lo que pasa:** el IDE escribía «sin usar de 16 KB» con el 16 a mano: el tamaño de `vm_task` en la Pico. En las ESP32,
  `vmTaskStackFreeBytes` es la marca de la pila de la tarea del REPL (en la P4, `wire_uart`), de otro tamaño
  (`repl_esp32.c`), y en la P4 salía más sin usar que el total.
- **Hecho** (`54ae845` en `toolchain`, con `#871`): sin el total, «Pila VM: 25 KB sin usar (marca de agua)». Si hiciera falta el
  total, que lo mande cada placa en su INFO.

#### ✅ `#871` — el micro simulado arrastra lo de antes (su FS, su flash y su zona de packs persisten): un parámetro para vaciarlo y que arranque como la primera vez (abierta el 23-nov · la prueba de la IA del H1.3, sus puntos 1 y 2 · hecha el mismo día; vista por Eduardo, que vio que borraba de más —su configuración—: arreglado, `bf659ec` en `toolchain`, a falta de verlo Eduardo)

- **Lo visto** (el informe de la IA, `C:\tmp\prueba_Ia\v81\INFORME-prueba-IA-8.1.md`): `NombresGui.bp`, con
  `Gui.__guiClick`, va en el PC, en la VM-C y en la P4, y falla en la Pico 2 y en el micro simulado: «lib 'Gui' presente
  pero no exporta 'Gui.__guiClick(LGui/Component;)V' (…; version vieja?)». El IDE no subió `Gui.mod`: «versión 7 =
  mínima 7, otra compilación (CRC distinto): vale».
- **Lo que pasa, comprobado:** `#852` (22-nov) convirtió `__guiClick`, que era `inline CALL_BUILTIN 152` (no exporta
  nada: se copia en quien la llama), en una función de verdad, exportada; la stdlib sigue en la versión 7. La regla de
  subida (`#624`, la de Eduardo, «la de Java»: vale la versión mínima, y lo que falte lo dice el enlace con su nombre) da
  por buena una `Gui` de la versión 7 sin esa exportación. La Pico 2 tiene el `Stdlib.pack` de antes (ESTADO, 22-nov: no
  cabe sin formatear su zona); la P4, el nuevo. Y el micro simulado guarda su FS y su zona de packs entre arranques (como
  una placa: `#809`, la librería sólo la primera vez): en su `/app` había `Core`, `Gui`, `Json`… de una versión anterior
  que tapaban a los de la librería. La placa sí manda la huella de la interfaz (`ifaceCrc`) en su `STAT`, y la regla no
  la mira.
- **Decidido (Eduardo, 23-nov):** la regla se queda (*«Yo mantendría lo que tenemos, para los usuarios es útil no tener
  que subir librerías cada vez»*); y *«Lo que se puede es añadir un parámetro para vaciar la VM y que arranque como si
  fuese la primera vez»*.
- **Hecho** (`54ae845` en `toolchain`): `micro_simulado` con `de_cero: true` —para el simulado si estaba en marcha, borra su
  flash, su FS y su zona de packs (nada más de su carpeta) y lo arranca: zona virgen, la librería de esta instalación—;
  en la ventana, «Vaciarlo (como la primera vez)…» en el diálogo del engranaje, con su confirmación y sólo con el
  simulado parado (`SimRunner.vacia`). Y `SimRunner.stop` espera a que el proceso acabe de verdad: sin eso, vaciarlo
  justo después fallaba en Windows («el proceso no tiene acceso al archivo»).
- **Probado** (la ventana sin enseñar, en el puerto 5199 y con su `user.home`): con tres ficheros viejos en `/app`,
  `de_cero` lo deja vacío; y en el simulado recién vaciado, `Trampas.bp` encuentra `Collections`, `Core` y `Str` en
  `pack:Stdlib`, idénticos a los de la instalación, y acaba bien.
- **Visto por Eduardo** (23-nov, con su micro simulado, que tenía en `/app` un `Core` viejo, «la placa carga esa OTRA
  copia», y su zona de packs vacía): vaciado, `Core` sale del pack de la librería de esta instalación. Pero:
  - **Borraba de más:** con su flash (`micro.flash`, el ENV: las particiones, `part.fs.size`), arrancaba sin
    configurar, en el estado 0, y el IDE pedía la gestión de placa (Eduardo: *«Me parece que hemos borrado demasiado,
    quizás destruir la partición no entraba»*). Mi prueba no lo vio: con la ventana sin enseñar, apago la pregunta que
    hace el IDE al conectarse a una placa (su diálogo saldría en la pantalla), y era justo lo que lo enseñaba. Después,
    su flash volvía a tener sus particiones (el FS de 7,5 MB de antes: la gestión de placa).
  - **Sus textos:** *«En vez de "Se borran su FS..." pon "Se borra todos los archivos, ..." FS la gente no tiene porque
    saber lo que es»*; y el botón, en gris con el simulado en marcha, sin decir por qué más que en el tooltip:
    *«Está como desactivado»*.
- **Arreglado** (`bf659ec` en `toolchain`): se vacían sus archivos y su zona de packs; su flash, su configuración, se
  queda. «Se borran todos sus archivos y su zona de packs (…); su configuración, las particiones, se queda»; el aviso
  del final, sin la cuenta de los ficheros del PC (decía «Vaciado: 3 fichero(s)»: los suyos, no los de la placa); y
  junto al botón en gris, «Páralo antes de vaciarlo». El comando (`de_cero`), la guía para IA y la guía del IDE (§6.1,
  en las dos lenguas: no lo contaba), igual. **Probado:** el simulado con la flash de Eduardo (estado 3) y un programa
  en `/app`, con `de_cero`: sigue en el estado 3, su flash idéntica, `/app` vacío y `Core` del pack de la librería;
  esta vez, con la pregunta del IDE al conectarse en su sitio (el estado, leído sin el diálogo).
- **En la guía para IA** (`#854`): qué hacer con «… no exporta …» (en una placa, grabar los packs de la instalación; en el
  simulado, `de_cero`).
- **Para publicar V9:** con la regla que se queda, una placa con los packs de V8 y un programa que use lo que cambió de
  interfaz en V9 (como `__guiClick`) falla así; lo que lo evita es grabar los packs de V9 (`INSTALAR_FIRMWARE`).
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*).

#### ✅ `#894` — las STM32 dan por buenos pines que su encapsulado no tiene (abierta el 25-nov · vista al preguntar a la DK2 sus pines, `#861` · de antes: desde la tabla de capacidades de V7 · hecha y **CERRADA** el mismo día, `ad7a6d5` del runtime)

- `Machine.pins()` daba los 128 de los puertos A a H. El encapsulado de las dos (LQFP144 de las «Q», con la fuente conmutada
  en pines que en otras son GPIO) no saca `PB12`, `PC4`, `PC5` ni `PG11`; y en la DK2, tampoco `PE1`, `PF3`–`PF15`,
  `PG2`–`PG8` ni casi todo el puerto H: un programa podía pedirlos, sin error y sin efecto. Estaba dicho en el código (*«la
  máscara de pines bondeados por paquete»*, por hacer).
- **Hecho:** la máscara de cada encapsulado, de los datos abiertos de ST (`STM32_open_pin_data`: el XML de
  `STM32U575ZITxQ` y el de `STM32U5G9ZJTxQ`), en `gpio_stm32.c`: los que no están, «no existe». 111 pines en la Nucleo y 97
  en la DK2 —de los que cada una quita los del cable y los de su pantalla—. Los `PI0`–`PI3` de la U5G9 no: la numeración
  acaba en el puerto H.
- **Visto el 25-nov en las dos**, grabadas (*«graba»*; *«la discovery la puedes grabar cuando quieras»*): contestan los suyos
  (`scripts/placas/nucleo.txt` y `dk2.txt`), y la DK2 pinta su pantalla.

#### ✅ `#895` — en las STM32 `Pulse.Counter` no funciona: «stm32u5g9 no tiene contador de pulsos», con el contador hecho (abierta el 25-nov · vista con `#861`, comprobada en la DK2 · de antes: está en la V7.0, la V8.0 y la V8.1 · hecha y **CERRADA** el mismo día, `ad7a6d5` del runtime)

- Desde V7 el pin se comprueba contra la tabla de capacidades, y la de las STM32 no marcaba el de su contador (`PC6` en la
  Nucleo, `PB7` en la DK2; `c21bfa7` y `947aa59`, de V3).
- **Hecho:** la marca (`stm32_caps_pulsos`, de la tabla del contador). Grabadas las dos: el contador se crea y arranca, y
  cuenta 0 (sin puente).
- **Visto el 25-nov en la DK2** (Eduardo movió el puente de una prueba anterior a `PB8`–`PB7`: *«a ver ahora»*):
  `PulseDemo_Dk2` cuenta 999, 500 y 201 de los 1000, 500 y 200 esperados. La Nucleo, el mismo código con su pin.

#### ✅ `#896` — un micro simulado recién hecho no tiene la base de datos: «falta el modulo 'SQLite'» (abierta el 25-nov · la prueba de la base de datos · de antes: está en la V8.1 · hecha y **CERRADA** el mismo día, `3b5c4bb` de `toolchain`)

- Al hacerlo, el IDE le graba los packs de la instalación enteros: `Gui.pack` (2,2 MB) y `SQLite.pack` (1,1 MB) no caben en su
  zona, de 1 MB. Los motores no le hacen falta (los lleva su ejecutable), pero `SQLite.mod` y `Orm.mod` van en el pack.
- Lo explicó Eduardo: *«El pack de la BD grabado en placa no ocupa 1,2 M. Tiene 2 imágenes, una para ARM y otra para RISC-V
  y solamente graba la que toca.»* En una placa se poda al grabarlo; aquí, no.
- **Hecho:** se podan como para una placa (`PackBurn.podar`): los cinco ocupan 296 KB. **Probado** con `bp run --sim` en uno
  recién hecho: el proyecto de la prueba (SQL, ORM y DAO) y la GUI (`GuiShot`). A uno hecho antes le falta: se le graba una vez
  (`bp placa sim pack SQLite`, 24 KB; probado), y está dicho en la guía de la BD, en las dos lenguas.

#### ✅ `#897` — un proyecto que nombra en `sources` el DAO que aún no se ha generado no se puede abrir para generarlo (abierta el 25-nov · la prueba de la base de datos · hecha y **CERRADA** el mismo día, `3b5c4bb` de `toolchain`)

- `BpBuild.load` daba «'sources' apunta a './JardinDao.bp' y ahí no hay ningún fichero», también con `--dao` y al abrirlo en
  el IDE: había que quitarlo de la lista, generarlo y volverlo a poner.
- **Hecho:** el proyecto se abre (`XDao.bp` con `X.bp` o `X.jc` a su lado) y, hasta que se genera, el build dice que falta y quién
  lo genera. Otro fichero que falte sigue siendo un error al abrirlo. La guía de la BD (§5), en las dos lenguas.
- **Y del mismo camino:**
  - los DAO de unas entidades escritas en JC: el generador sólo leía `.bp` y decía «no hay ninguna entidad»;
  - los avisos del proyecto (la `database` que no está, o la que está en `resources/` y se machacaría en cada Run), que sólo
    enseñaba `bp frontend --project`: también `bp build` y el IDE, al abrirlo;
  - `bp build` de un proyecto decía «compilado: out\J.mod» aunque fuera una librería, que no lo tiene, o un pack: dice lo
    que queda;
  - el IDE y `bp run --placa` buscaban el `.pack` por el nombre del main («no se encontró Hola.pack»); se llama como el
    proyecto, o como diga su `pack.name`;
  - de un proyecto con `sources`, el aviso «no define 'main'» salía de cada módulo en cada build: sólo del que es su main (`34f6875`).
- **Probado:** `ProyectoDaoTest` (3) y por el camino del usuario (`bp build`, `--dao`, `bp run --sim` y el IDE): en BP, en JC y
  un pack con otro nombre que su main.

#### ✅ `#898` — con un proyecto abierto y ninguna pestaña, Compilar y Ejecutar dicen «Editor vacío» (abierta el 25-nov · la prueba de la base de datos: la IA abre el proyecto y lo ejecuta, sin abrir un fichero · hecha y **CERRADA** el mismo día, `3b5c4bb` de `toolchain`)

- Lo que se compila es el proyecto (su main), no la pestaña. **Hecho:** sin pestaña, no hay nada que mirar ni que guardar; con una
  abierta, como siempre. Probado sin ventana: compilar, ejecutar (VM Java) y ejecutar en el micro simulado.

#### ✅ `#899` — el segundo Run on Device de un programa que sale en pack lo borra de la placa, y falla: «fichero no existe» (abierta el 25-nov · al probar `#897` · de antes: está en la V7.0, la V8.0 y la V8.1 · hecha y **CERRADA** el mismo día, `3b5c4bb` de `toolchain`)

- La subida retira de la placa un `.mdn` de una tanda anterior (desde el 25-ago, el nativo va dentro del `.mod`), y su nombre
  lo saca cambiando `.mod` por `.mdn`: con un `.pack` no cambia nada, el nombre es el del propio pack y, si ya estaba en la
  placa, lo borraba después de subirlo. Una vez sí y otra no (medido en el IDE: 4 vueltas, las pares fallan), también con
  `bp run --placa`.
- **Hecho:** sólo con un `.mod`. **Probado:** las 4 vueltas, y `bp run --sim`, 3; `SubidaSmoke` lo sube dos veces y mira que está
  (con la `Despliegue` de antes, la segunda falla).

#### ✅ `#900` — con las VMs del ZIP, `bp test` de una GUI falla siempre: «la VM Java y la VM-C no imprimen lo mismo» (abierta el 25-nov · al ensayar la prueba final con el ZIP · hecha y **CERRADA** el mismo día, `7b1178c` del runtime y `b65f0fe` de `toolchain`)

- Hasta la del ejemplo (`samples/pruebas`): la VM-C del ZIP lleva la ventana, y sus 19 avisos («[gui] sin pantalla…») iban por
  la salida estándar, que desde `#855` es sólo del programa. La red no lo ve: usa una VM-C sin ventana.
- **Hecho:** por el `stderr` (`bpvm_diag`). Y el montaje del ZIP pasa las pruebas de ejemplo con las dos VMs del propio ZIP.
- **Del mismo ensayo** (el punto 4: un proyecto de varios módulos con un `.win`, un hilo, una `native` y un sensor simulado, que
  acaba igual en las dos VMs):
  - `bp run` de un proyecto que sale en pack ejecutaba su `.mod`, y no encontraba sus recursos, que en el PC sólo están en el
    pack (Eduardo, `#808`: *«Si hay que subir resources la única manera es hacer un pack de aplicación que los incluya. Eso se
    queda así.»*): ejecuta el pack, como el IDE. La referencia (§16) y la guía para IA lo dicen.
  - un `.pack` con una ruta de más de 127 caracteres, en la VM-C del PC: «no se puede abrir». Hasta 1024 (en una placa, como
    estaba).
  - dos mensajes más de `#860`: «se esperaban 2 (addr: integer, reg: integer), se pasaron 3», y «no se puede llamar a
    'fmtDouble': no hay ninguna función con ese nombre».
  - la guía para IA nombra la guía de las bases de datos y la del IDE, y cómo lee un recurso una prueba.
- **Probado:** con una copia del ZIP y sus dos VMs: las pruebas del ejemplo y las del proyecto, bien; el proyecto, igual en las
  dos (10 líneas); el pack, desde una ruta larga. La suite, 450; los 165 ejemplos de error, los fragmentos de los documentos
  y los `.mod` de los 420 fuentes, como antes. **La red**, VERDE (12:30, con todo lo del día): la paridad, 221 de 221; MOD8,
  212 y los 9 de siempre; dos workers, 221; las pruebas de C, 117; el sim, 16; la sombra, 15; el estrés.

#### ✅ `#901` — un programa con `library` no se ejecuta ni desde el IDE ni con `bp run`: «no se encontró Prog.mod» (abierta el 25-nov · al mirar lo de `#877` tras lo que recordó Eduardo · de antes: está en lo publicado · hecha y **CERRADA** el mismo día, `34f6875` de `toolchain`)

- Su `.mod` es `com.ejemplo.Prog.mod`, y `Main.nombreDelModulo` —el de los Run, el depurador y `bp`— se saltaba la línea
  `library`. Por la VM a mano (`bp vm …`) y en un pack, iba (`#365`).
- **Hecho:** el nombre, con su `library`; y el del main de un proyecto, del fuente (`BpBuild.modDelMain`). **Probado** con un
  proyecto `library "mio"` que tiene su propio módulo `Log` (`import mio.Log`): `bp run`, `--c`, `--sim`, Run, y Run on
  Device en el simulado, dos veces; usa el suyo, y el `Log` de la stdlib sigue en su sitio. `ProyectoDaoTest`.

#### ✅ `#902` — las ESP32 de dos núcleos: tras una operación del I2C que nadie contesta, la siguiente podía darse por hecha sin estarlo, y la placa se reiniciaba (abierta el 25-nov · al repetir el punto 5 de la prueba final con la imagen nueva en la P4 · de antes: también en lo publicado · hecha el mismo día, `394dfb7` del runtime, medida en la P4 y, su táctil y su sonido a la vez, vistos por Eduardo: *«1) todo OK»*; falta la S3)

- **Qué pasa:** una operación que nadie contesta acaba en su STOP, y el IDF (6.1) vuelve en cuanto el bus queda libre: ni espera
  la interrupción de ese STOP, que se levanta un poco después, ni la limpia. Queda pendiente, y salta al poner las suyas la
  operación SIGUIENTE; con dos núcleos, si su manejador corre en el otro, llega después de que el IDF vacíe su cola, y la nueva la
  toma por su final. Se da por hecha sin estarlo: un sondeo dice que sí a una dirección vacía, y una lectura vuelve al instante;
  al acabar de verdad, el manejador escribe lo leído en la pila de quien ya se fue (*Load access fault*: «causa del reset =
  panic/exception»).
- **Medido en la P4**, con el códec del sonido (0x18) en el I2C de la placa, y el mismo programa antes y después: 400 sondeos de
  una dirección vacía, 10 decían que sí; 200 lecturas tras un «no», la placa se reiniciaba sin acabar; 12 escaneos, de 3 a 6
  dispositivos (son 3). Después: 0, 200 bien y 3 en los 12; y con la GUI y su táctil en marcha, 160 escaneos (18 000 sondeos),
  ninguno de más. La imagen de antes (la de V8 en adelante), con un byte de lectura en vez del sondeo, también veía uno de más
  (62).
- **Hecho**, sin tocar el IDF: tras un fallo, se espera a que acabe el STOP —y el tiempo de un bit— y se limpia lo pendiente
  (`esp32_i2c_tras_un_no`, `gpio_esp32.c`), con el turno del bus tomado. El táctil y el códec de la P4 hablaban por el mismo bus
  del IDF sin turno: ahora lo piden (`pant_touch`: si está tomado, repite lo último leído). Las cinco imágenes, compiladas.
- **Dos hilos y la GUI con su táctil, por el mismo bus** (25-nov, en la P4): 16 000 vueltas —un sondeo de nadie, una lectura y un
  sondeo del códec—, ninguna mal. Y `samples/SoundDemo.bp`, para verlo con el dedo: se fabrica su WAV, y su deslizador cambia el
  volumen mientras suena (el táctil y el códec, a la vez por el I2C); en las dos VMs del PC, en silencio, igual.
- **Falta:** en la S3, los 400 sondeos de una dirección vacía (sin nada conectado) y, con un sensor, las lecturas.
- **CERRADA el 27-nov:** vista en la S3, en el lote de la V8.5, con el BME280: 0 de 400 sondeos falsos (sin nada conectado y con el sensor), y 0 mal en 200 lecturas seguidas y en 200 detrás de un «no», dos veces, sin reiniciarse (`a0c7b1a9`).

#### ✅ `#903` — un dispositivo de `bpdevices` (o un módulo de `"dependencies"`) se compila y no se ejecuta en el PC: «falta el modulo 'Mcp9804'» (abierta el 25-nov · la prueba final, su punto 4 · de antes: también en lo publicado, en el Run del IDE · hecha y **CERRADA** el mismo día, `936b3ef` de `toolchain`)

- El compilador lo encuentra (`devicesDir`, `dependencies`) y las VMs del PC no: buscan en la carpeta del programa, en la stdlib y
  en los packs (`#493`). A una placa sí llega (el IDE lo sube con el programa) y en un pack también. No se veía porque las pruebas
  de esas librerías se hacían en placa.
- **Hecho:** al compilar bien, el compilador deja junto al programa la copia de lo que usa de fuera, y de lo que eso importa
  (`Main.traeLosDeFuera`); si el original cambia, manda el original y la copia se rehace; uno del proyecto con ese nombre es suyo.
  La referencia lo dice (§14.22 y §17.5). **Probado:** `LosDeFueraTest`; en las dos VMs, `bp run`, y el proyecto de la prueba con
  su comprobación contra el driver en `tests/`, 5 de 5 con `bp test`. De 420 fuentes, los `.mod`, idénticos; en los 10 que usan un
  dispositivo, además, el suyo. De paso, los cinco `.mod` de `bpdevices`, al día.

#### ✅ `#904` — los mensajes que enseñan, segunda vuelta: lo que no dijo cómo se escribe en la prueba final, y lo que salió al barrer lo demás (abierta el 25-nov · hecha y **CERRADA** el mismo día, `936b3ef` de `toolchain`)

- **De la prueba:** `>>` (en BP, `shr`), `RuntimeException` (`RuntimeError`), una estática llamada sin su clase, y el `main` dentro
  de una clase. Al leer el informe se barrieron 69 construcciones de Java, C# y otros BASIC en BP y 90 en JC, y las que se
  callaban, también: en BP, `<<`, `>>=`, `&&`, `||`, `!`, `%`, `~`, `? :`, `new X()`, `(integer) x`, `is`, `'…'`, `$"…"`, `#`, `'` y
  `REM`, `else if`, el `for` de C, `select case`, `s[0]`, `nil`, `println`, `System.currentTimeMillis()` y las excepciones de Java y
  C#; en JC, `synchronized`, `lock`, `as`, `>>>`, el nombre de un bucle delante y el `catch` de varias. Cada uno, un solo error
  (el operador ajeno se lee como el de BP, y no vienen otros detrás).
- `bp run` de un programa que usa un módulo de un pack (`SQLite`) lo dice antes de que falle: que las VMs del PC no lo cargan, y
  `bp run --sim`.
- **Probado:** `MensajesQueEnsenanTest` (8 más); la suite, 463; los 165 ejemplos de error, como antes.

#### ✅ `#905` — un formulario `.win` sale corrido, con barras de desplazamiento y lo de abajo y la derecha cortado: también el ejemplo de la guía (abierta el 25-nov · la prueba final, su punto 4 · de antes: desde que hay formularios · hecha y **CERRADA** el mismo día, `Gui.mod`)

- La ventana (`Gui.Window`) es un panel del tema de LVGL, con su borde y su margen por dentro, y `load()` daba a la raíz del
  formulario el tamaño de la pantalla entera, en su esquina: no cabía. La IA lo arregló a ojo, encogiendo la raíz tras mirar tres
  capturas. Sin mirar el píxel no se ve: el árbol está bien.
- **Hecho** (`Gui.bp`): la raíz sin medidas ni sitio, centrada en la ventana, la cubre entera, y la ventana no se desplaza. Cambia
  su línea en el volcado (`align=4`). **Probado:** la captura del ejemplo de la guía, antes y después, y en las dos VMs la misma
  salida. El `Stdlib.pack`, rehecho; en una placa, con él.

#### ✅ `#906` — con `--no-screen`, `Gui.shot` captura en la VM-C y en la VM Java lanza «sin pantalla»: el mismo programa, distinto (abierta el 25-nov · la prueba final, su punto 2 · hecha y **CERRADA** el mismo día, `936b3ef` de `toolchain`)

- Una prueba con captura no podía pasar en `bp test`. **Hecho:** con `--no-screen`, la VM Java pinta su pantalla fuera, como la
  VM-C; un *headless* a secas (el arnés de paridad, frente a una VM-C sin LVGL) sigue sin pantalla. **Probado:** `GuiShot` y el
  formulario, la misma salida en las dos, y sus capturas, miradas.

#### ✅ `#907` — una placa con la imagen de otra versión que la instalación: los módulos que la imagen repone en `/lib` tapan a los del `Stdlib.pack`, y nada lo dice (abierta el 25-nov · la prueba final, su punto 5 · la ayuda, `936b3ef` de `toolchain` · la versión al conectar, `e000dbe` del runtime y `21d005a` de `toolchain` · **CERRADA** el mismo día)

- **Lo que pasó:** la P4 llevaba la imagen del 22-nov (la `I2c` de V8) y el `Stdlib.pack` de hoy. El programa de la IA no enlazó
  («lib 'I2c' presente pero no exporta 'I2c.__cls_new_HardI2C(iiii)'»); la guía decía que era un pack viejo, y el pack era de hoy.
  Encontró y borró `/lib/I2c.mod`, y fue; al reiniciar, la imagen lo repuso (`bpvm_mods`: lo suyo, en cada arranque). Con el `I2c`
  nuevo del pack y la imagen vieja, el escaneo daba 0: el sondeo nuevo necesita la imagen nueva (`#888`). La regla de subida
  (`#624`) se queda como está (*«Yo mantendría lo que tenemos»*, 23-nov).
- **Hecho:** si un programa no enlaza con una librería de la placa en otra compilación, el IDE y `bp` dicen de dónde la carga y qué
  hacer (`Despliegue.pista`): la de un pack, regrabar el pack; la de `/lib`, borrarla y, si vuelve, grabar la imagen de esta
  instalación. La guía para IA e `INSTALAR_FIRMWARE`, igual. `SubidaSmoke`. La P4, grabada con la imagen de hoy (Eduardo: *«Puedes
  grabar la imagen en la P4»*): `/lib/I2c.mod` fuera, «lo sirve el pack», y el punto 5 va.
- **La versión, al conectar** (Eduardo: *«2)OK»*; hasta hoy nadie la podía saber: la ABI del Info es la 9 de V7 a V9). El HELLO
  de la imagen lleva `version`, del común, así que la dicen las cuatro familias y el micro simulado: la de
  `include/bpvm_version.h` del runtime, que es la del pom del IDE (la red mira que sean la misma, y al montar el ZIP, que las
  imágenes lleven ésa: `check_mods_embebidos.py`). El IDE y `bp` la dicen al conectar («conectado a COM15 — bpvm-esp32p4, imagen
  8.5»), en el Info y en `bp placa … info`, y avisan si no es la de la instalación, con qué hacer. Una imagen que no la dice es
  «anterior a la 8.5»; la VM-Java no la dice (va con el IDE). Entre dos versiones, las dos dicen la última publicada.
- **Probado:** la P4, con la imagen de esta tarde (avisa) y con la nueva (la dice, y no avisa); el micro simulado publicado de la
  V8.1 (avisa) y el de hoy; `VersionSmoke` y los demás del IDE; y las nueve imágenes publicadas (señaladas) frente a la Pico 2 y
  la P4 de hoy (bien). Las demás se rehacen al congelar.

#### ✅ `#908` — la documentación que le faltó o le engañó a la IA de la prueba final (abierta el 25-nov · hecha y **CERRADA** el mismo día)

- **Mal dicho:** en la guía para IA, que no hay mapa genérico (lo hay desde V8: `Collections.Map<string, Item>`) y el remedio de
  «presente pero no exporta» (`#907`); en la de las bases de datos, que sólo la VM-C del PC no lleva SQLite (ninguna de las dos).
- **Lo que no estaba:** las librerías de `bpdevices`, en ningún sitio (la referencia, §14.22); las claves del `.win` (la guía de la
  GUI, §22.7); el bus que es de la placa (`PLACAS`: el I2C 0 de las P4, el de la C5 y el I2C 2 de la DK2); que una clase sólo usa lo
  público de su módulo (la chuleta y la guía); lo que hay en `Thread`; y que `^` es la potencia, no el *xor*.
- **La guía vieja:** la carpeta de la prueba tenía la de un ZIP anterior, y la IA trabajó media prueba con ella (el IDE la pone al
  día al abrirse, `#893`). La copia que deja el IDE dice ahora, bajo el título, cuál es la de ahora. `GuiaIaSmoke`.

#### ✅ `#909` — un `Panel` se desplaza aunque su `scrollDir` sea `NONE`, y lo que cabe dentro es menos de lo que mide (abierta el 25-nov · vista al mirar `#905` · de siempre · el tamaño, hecho el mismo día, `f0f2ec5` de `toolchain` · el desplazamiento, hecho el 26-nov, `afee60f` del runtime · a falta de verlo Eduardo)

- La guía (§19.4) y `Gui.bp` dicen que el desplazamiento es opcional y por defecto `NONE`, y `scrollDir` da 0; pero en LVGL un
  objeto nace desplazable en las dos direcciones, con sus barras si no cabe, y nadie se lo quita. Hacerlo verdad puede romper a
  quien hoy se desplaza por un panel que no cabe (también lo hace la rueda del ratón, §22.6); dejarlo, pide decirlo: que nazca
  `BOTH`. Recomendado: lo segundo.
- **Es un problema de tamaño** (Eduardo, 25-nov: *«Sospecho que aquí hay un problema de tamaño. Los paneles tienen un borde aunque
  no se vea y lo que pueden contener siempre es menor que el tamaño del panel. Swing es diferente en este sentido. Pero habría que
  verificarlo antes de hacer cambios»*). **Medido, sin cambiar nada**, en los píxeles de las capturas: en LVGL un panel nace con el
  estilo `card` del tema, un borde de 2 px (gris claro sobre casi blanco) y un margen por dentro que depende del ancho de la
  pantalla. La VM-C y la P4, píxel a píxel igual; la VM Java, sin ninguno de los dos:

  | un panel de 200 × 100 | dónde sale un hijo en (0, 0) | lo que cabe |
  |---|---|---|
  | VM Java (Swing) | en su esquina | 200 × 100 |
  | LVGL, pantalla de 320 de ancho (la C5, la C6…) | a 15 px (borde 2 + margen 13) | 170 × 70 |
  | LVGL, de 480 (la P4 de Waveshare) | a 18 px (2 + 16) | 164 × 64 |
  | LVGL, de 800 (la DK2, el kit de la P4) | a 22 px (2 + 20) | 156 × 56 |

  Así que en el PC y en la placa no sale en el mismo sitio, ni en dos placas de distinto ancho; y el desplazamiento viene de ahí:
  un hijo tan grande como el panel no cabe, y salen las barras; con uno de lo que cabe, no. La página de una pestaña, sin borde,
  con el mismo margen (16 en la P4). Lo mismo que le pasó a la ventana de `#905`, que se arregló en un solo sitio (`Window.load`).
- **Decidido: B** (Eduardo, 25-nov: *«3) b»*). Las dos salidas que se le dieron: **A**, en LVGL el panel (y la página de una pestaña) nace sin margen y sin borde que ocupe: (0, 0) es su esquina
  y cabe lo que mide, en el PC y en todas las placas igual; lo que hoy está dentro de un panel se mueve en las placas 15, 18 o 22 px
  hacia su esquina, que es donde ya sale en el PC. **B**, que la VM Java ponga el borde y el margen de LVGL: en las placas no cambia
  nada, pero lo que cabe sigue dependiendo del ancho de la pantalla. Recomendado: A (con sus notas de la versión: cambia el aspecto
  en las placas; pide grabar el `Gui.pack`), y el desplazamiento, después, con lo que quede.
- **Hecho, B** (`GuiBackend`, en miVM): un panel de la VM Java tiene el borde y el margen de LVGL, se pinta como el suyo (blanco, las
  esquinas redondeadas, el borde encima de los hijos), y las x, y y los `align` de sus hijos se cuentan desde lo de dentro; la página de
  una pestaña, el margen. Los números, los del tema de LVGL, y por el ancho de fábrica (medido: al girar la pantalla no cambian).
  De paso, la casilla y el deslizador, sin fondo propio, como en LVGL: el suyo, gris, se veía sobre el panel, que ahora es blanco.
  En las placas y en la VM-C no cambia nada. `GuiPanelTest` (6): los píxeles de la captura. **Comprobado** frente a la VM-C con LVGL, a
  480 de ancho: las mismas cajas en los ocho casos de la medida, un hijo alineado y un formulario `.win` entero, y el mismo volcado.
  La guía de la GUI (§19.4), en los dos idiomas, y la de IA. En la pestaña quedan los 25 px de cabecera de Swing (65 en LVGL) y los
  2 de su marco: no se han tocado.
- **El desplazamiento, decidido** (Eduardo, 25-nov: *«No recuerdo en LVGL pero los scrolls es responsabilidad del programador
  auorizarlos o no. En general en un dispositivo no son muy prácticos.»*): no se desplaza nada si el programa no lo pide. Las dos
  salidas que se le dieron: (i) que naciera `BOTH`, que es lo que hace en la placa, y decirlo; (ii) ésta. En LVGL es al revés: todo
  nace desplazable y el programador lo quita. Por hacer, lo primero del 26-nov, antes del ZIP: en `gui.c`, la pantalla, los paneles
  (también la ventana) y las páginas de pestaña nacen con lo que dice su `scrollDir` (`NONE`); la lista, el campo de texto y la tabla
  conservan el suyo, que es parte de lo que son. Va en el `Gui.pack` y el `GuiMini.pack` (se regraban); la guía, §19.4.
- **El desplazamiento, hecho** (26-nov): en `gui.c`, `aplica_desplazamiento`, lo que dice el `scrollDir` del nodo, al crear la
  pantalla, un panel y la página de una pestaña, y al cambiarlo. Los cuatro motores de LVGL, recompilados (48 B más), y el `Gui.pack` y
  el `GuiMini.pack`, rehechos; en el modelo y en la VM Java no cambia nada (el volcado, igual). **Probado** con capturas, en la VM-C
  con su ventana y en la P4 con el `Gui.pack` nuevo: sin pedirlo, ni el panel ni la pantalla tienen barras, aunque algo no quepa; con
  `scrollDir`, vuelven las dos. La guía (§19.4 y la rueda, §22.6), en los dos idiomas.
- **CERRADA el 27-nov:** vista por Eduardo: la captura de la VM Java (`GuiShot`), como en la placa (*«Las pruebas OK»*); el desplazamiento, en la P4 el 26-nov.

#### ✅ `#910` — el ZIP de prueba de la V8.5 llevaba las nueve imágenes de la V8.1, y nadie lo dijo (abierta el 25-nov · al ir a grabar la P4 · hecha y **CERRADA** el mismo día, `394dfb7` del runtime)

- `dist/firmware` no se toca hasta publicar, y `montar-zip.sh` copia lo que haya: en uno de prueba era de esperar, pero en uno de
  verdad no lo habría visto nadie (la red mira los fuentes generados, no las imágenes). **Hecho:** `check_mods_embebidos.py
  --imagenes` mira si cada imagen lleva byte a byte los módulos de `bpstdlib` que repone; al montar, en uno de prueba se dice y en
  uno de verdad no se publica. Con las de la V8.1, las nueve: «no lleva la de hoy de I2c.mod»; con la P4 y la Pico 2 de hoy, bien.

#### ✅ `#911` — `Mcp9804`: por debajo de cero, la temperatura salía en positivo (abierta el 25-nov · al leer la librería para documentarla · de antes: también en lo publicado · hecha y **CERRADA** el mismo día)

- El ejemplo de la hoja de datos del fabricante da 256 menos lo leído, y es al revés: −10 °C salían 10. **Probado** con un bus que
  contesta como el sensor, en las dos VMs: −0,0625, −10,5 y −40 (antes, 0,0625, 10,5 y 40).

#### ✅ `#916` — en la P4, la pantalla parpadea cada vez que se escribe en la flash (abierta el 26-nov · vista por Eduardo en la estación de la prueba de la IA · de siempre · hecha y **CERRADA** el mismo día, `9fa56d2` del runtime)

- **Lo visto:** la estación que hizo la IA en su prueba de la V8.5 parpadeaba más o menos cada minuto: cuando medía.
- **Acotado** en la P4 con un programa de cuatro fases de 20 s, Eduardo mirando: nada, la gráfica entera redibujada cada 3 s, un
  fichero de 4 KB escrito cada 3 s y un INSERT de SQLite cada 3 s. *«la 3 parpadea»*, *«la 4 mas todavía»*: la flash, no el dibujo.
- **La causa** (una hipótesis, *«Es una hipótesis»*, probada antes de tocar el repositorio): mientras se borra o se escribe la flash
  el IDF apaga la caché, y con ella las interrupciones que no están marcadas para correr así; la del puente DSI y la del DW-GDMA, que
  relanzan cada refresco de la pantalla, no lo estaban. La de Eduardo, los dos CS del bus a la vez, no cabe en la P4: la flash y la
  PSRAM van por controladores distintos (`FLASH_SPI0/1` y `PSRAM_MSPI0/1`, en el IDF).
- **Hecho:** `CONFIG_LCD_DSI_ISR_CACHE_SAFE=y` en `esp32p4/sdkconfig.defaults` (y en la `sdkconfig`); vale para la P4X, que parte de
  ella. **Probado** con una variante compilada aparte, la misma prueba: *«4 no parpadea»*, *«la 3 tampoco»*; y la imagen del
  repositorio, en la placa.

#### ✅ `#913` — dos grabaciones de packs a la vez se estropean las dos, y el IDE deja empezar la segunda (abierta el 26-nov · la prueba de la IA de la V8.5 · hecha y **CERRADA** el mismo día, `e1b94fa` de `toolchain`)

- La IA lanzó el guion de la placa; su llamada se le cortó por tiempo (`#914`) mientras el IDE seguía grabando, y lanzó ella otra
  grabación del mismo pack: las dos, por el mismo cable, y la placa rechazó las dos («sesión de burn inválida (begin/data/end
  desordenados)»). La guía para IA promete que a lo que llega a destiempo el IDE contesta «ocupada».
- **Hecho** (`PacksPlaca.cambiando`): grabar, retirar o formatear, uno cada vez; lo que llega mientras contesta «la placa está ocupada:
  grabando el pack Stdlib.pack (desde las 19:10:44). En la zona de packs, una cosa cada vez: cuando acabe, «packs_listar» lo dirá (sigue
  en marcha aunque a quien la pidió se le haya cortado la espera)». Listar, sí. **Probado** con el IDE sin ventana y el micro simulado, y
  en `PacksSmoke` (su paso 12).

#### ✅ `#914` — una orden larga del IDE (un guion, grabar el pack de la GUI) se le corta a la IA por tiempo, a los 60 s, y el IDE sigue (abierta el 26-nov · la prueba de la IA de la V8.5 · hecha y **CERRADA** el mismo día, con `#913`)

- *«The operation timed out»*, a los 63 s del guion y a los 61 del `pack_grabar` del pack de la GUI: el cliente de la IA deja de
  esperar; el IDE no se entera y la orden sigue. La primera vez la IA creyó que había acabado (`#913`); la segunda, esperó.
- **Hecho:** la guía para IA lo dice (sigue en marcha; `packs_listar` dice cuándo ha acabado; no lances otra), y con `#913`, el
  «ocupada» dice qué está en marcha. El plazo es del cliente de la IA, no del IDE.

#### ✅ `#915` — `bp placa COMx info` contra una placa en blanco se queda esperando, sin decir nada (abierta el 26-nov · la prueba de la IA de la V8.5 · hecha y **CERRADA** el mismo día, `e1b94fa` de `toolchain`)

- Con la P4 recién borrada, la orden de la IA se quedó colgada hasta que la paró la persona, y se quedó con el puerto; la IA no vio que
  la placa no tenía la imagen (*«Le he tenido que decir que la placa está vacia»*). Por reproducir, con la placa en blanco.
- **Reproducido sin la placa:** un puerto callado (el COM1) da «handshake no completado» a los 6 s; una placa de mentira que repite lo de
  la ROM de una ESP32 en blanco («invalid header: 0xffffffff»), colgado. La espera del saludo se alargaba mientras llegaran bytes
  (`esperarPorActividad`, `#454`), y la ROM no calla.
- **Hecho:** el saludo, con tope (10 s); y al conectar, desde el IDE o con `bp`, lo que pasa: «no contesta como una placa de BasicPlus:
  llega otra cosa («invalid header: 0xffffffff»). Si la placa es nueva o la has borrado, grábale la imagen de BasicPlus
  (docs/INSTALAR_FIRMWARE.md)», o, si calla, «no contesta: ¿es el puerto de la placa?…». La guía para IA lo dice, y la del IDE (§13),
  el orden: primero el servidor, después la IA, y «con BasicPlus». **Probado:** la placa de mentira (11 s, y el mensaje), el COM1 y la
  P4 de verdad, que conecta como antes; en `LatidoSmoke`.

#### ✅ `#917` — un módulo importado cuyo `.mod` de `out/` es de un formato anterior se da por al día por la fecha, y el programa no enlaza (abierta el 27-nov · vista por Eduardo al probar `#877` con el proyecto de ejemplo del repositorio · de antes: en lo publicado · **a V9**, Eduardo: *«A V9, con una nota»* · **hecha y CERRADA el 6-dic**, `fd1e9a2e`)

- **Lo visto:** Run de `samples/sampleproject` (el del repositorio): «ERROR DE LINK: lib 'Util' presente pero no exporta
  'Util.greet(s)s' (la usa 'App'; version vieja?)». Su `out/` (ignorado por git) guardaba un `Util.mod` del 23-jul, MOD6, y
  `src/Util.bp` es del 19-may.
- **La causa:** al compilar un proyecto, un módulo importado cuyo `.mod` no es más viejo que su `.bp` no se recompila (el atajo de
  `compileFull` para `depth > 0`, «(.mod fresco, skip)», `Main.java:956`): se mira la fecha, no el formato. Para el `.bpi`, sí
  (`isBpiOutdated`). Igual en el IDE y con `bp build`; con el `out/` borrado, compila los dos en MOD9 y va.
- **A quién le pasa:** a quien actualice con proyectos compilados por una versión de otro formato; el ZIP no trae `out/`.
- **Para V9:** en el atajo, un `.mod` de un formato que no es el que se emite (MOD9, o MOD8 con `--formato=8`) no está al día. En las
  notas de la V8.5: si un proyecto de una versión anterior da un error de enlace, se borra su `out/`.
- **Hecho** (6-dic, `fd1e9a2e`; Eduardo: *«Ahora, algún pendiente que no sea demasiado complicado»*): en el compilador,
  `isModOutdated`, al lado de `isBpiOutdated`: un `.mod` de outDir con su fuente está obsoleto por la fecha o por el
  formato (su marca, los cuatro primeros bytes, no es la que escribe el build). En los tres sitios que sólo miraban la
  fecha: el atajo de `compileFull`, `ensureFullModForImport` y el impl de un `import Iface:Impl`. Y la interfaz de un
  `.mod` así sale de su fuente, no de su sección embebida: si no, los que lo importan se sellarían con la de ese `.mod`
  y, al recompilarlo, «la interfaz cambió entre la pasada y la emisión». Lo dice una línea: «-- Util.mod es MOD6 y este
  build emite MOD9: la interfaz de 'Util' sale de su fuente --». Sin fuente, sólo la fecha (no hay con qué rehacerlo, y
  la VM carga también MOD7 y MOD8); los de un `from`, como antes: los gestiona el usuario.
- **Visto** (6-dic), con una copia del proyecto de ejemplo y su `out/` de antes (el del repositorio se queda como está,
  con su `Util.mod` MOD6: es la reproducción). Con el compilador de antes, el error de enlace en las dos VMs; con el
  nuevo, `Util` recompilado a MOD9 y el programa, igual en las dos; la segunda vez, al día, sin recompilar. Igual con
  `--formato=8` (a MOD8) y con el compilador del jar del IDE. La prueba, `ModDeOtroFormatoTest`: de MOD8 a MOD9, de
  MOD9 a MOD8, y sin fuente no se toca; las 470 del compilador, bien. La red, con los dos rojos de la de antes (la de
  las 14:56: `test-cola`, `#918`; la de dos workers, `#941`) y ninguno más: MOD9, 227 de 227; MOD8, 218 y sus 9 SKIP.
- **La nota de la 8.5** («borra su carpeta `out/`», en `RELEASES.md` y en `PENDIENTES.md`, «Para V9») vale para la
  8.5, que la prometía: *«Lo arreglaremos en la próxima versión.»* Con las notas de V9, se quita.

#### ✅ `#1005` — la documentación de V9, al día: todos los documentos repasados, en los dos idiomas (abierta el 17-dic · Eduardo: *«continuamos, la documentación. […] lo que creo que haría falta es repasar que esté completa y al día. No hace falta documentos nuevos, simplemente mantener al día lo que hay»* · **hecha y CERRADA** el mismo día: el último, `682c4ec6`)

- **El repaso** (17-dic). Las herramientas de siempre (`doc_frags.py`, `enlaces_docs.py`, `docs_md.py`,
  `seo_paginas.py`, `guiones_doc.py` y `placas_doc.py`), bien, salvo la descripción de `basedatos` en la tabla de
  `seo_paginas.py` (la página, con la S31 puesta a mano el 8-dic). La API de `bp api`, frente a la de la 8.1 y la 8.5
  y frente a los docs. Y siete lectores, uno por documento largo, que sólo leen; cada hallazgo, comprobado a mano: unos
  140. La lista, por documento, en `notas/V9_documentacion.md`.
- **Lo que hay:** los nombres del IDE desde el H7 (la guía española, con los ingleses de antes; la inglesa, con los
  españoles); la S31 y la P4X, que faltan en muchas listas; lo que V9 dejó falso (la UART, la PIO, las rutas relativas
  de `#981`, `#665`, `#997` y `#584` todavía «para V9», la línea `[ia]`, el `exit … en 94 ms`…); lo falso de antes
  (`now()`, `pathJoin`, el `stackBase` del `BpVM.cfg`, F5 y F11, los comentarios `/* */`…); unas 110 citas en español
  en las páginas inglesas; y lo que no estaba: en los créditos, SQLite, sqlite-jdbc, JNA, SLF4J, FatFs y LZ4; la API
  de antes sin documentar; las opciones de las VMs; `imagen=P`; `PENDIENTES` «Para V9»; y en el protocolo del cable,
  las familias ENV, PACK, PART, STATE y SD y la depuración de la placa, por dirección.
- **Decidido** (Eduardo, 17-dic, a lo propuesto): primero la lectura y después los arreglos, documento a documento y en
  los dos idiomas a la vez; la API de antes, también; lo de `bp api` (unos 150 ayudantes internos a la vista), a
  `V10_IDEAS.md`. Y, vista la lista: los fallos de código que salieron, cada uno con su ficha y arreglados antes de
  publicar (`#1006`–`#1011`, y `#1012`, visto al arreglar); en los docs, el IDE con los nombres de su idioma, sin glosa;
  macOS, fuera (nunca se ha probado: Windows y Linux); y el protocolo del cable, completo ahora, sacado del código. La
  WiFi de la S31, probada (Eduardo: *«primero la wifi y después el bluetooth»*). Las citas de la stdlib se quedan en
  español: V9 no la traduce (`#927`, para V10). Lo de publicar (las notas, el nombre del ZIP, la insignia de las placas
  probadas, «Qué trae v8.0» en la portada), al publicar.
- **Hecho cuando:** cada documento, al día en los dos idiomas; las herramientas de los docs, bien; y `CLAUDE.md`, al
  día.
- **Hecho** (17-dic): los documentos, uno a uno y en los dos idiomas, cada cambio comprobado a mano (las citas
  inglesas, contra los textos de las VMs, el compilador y el IDE; la API, con `bp api`). El manual, `6733ad10` y
  `ae393e3c` (la `const` sin tipo); `CLAUDE.md` y lo de abrir, `7f6ec4d6`; JC y la base de datos, `7756cdd8`; la
  portada, los README, `INSTALAR_FIRMWARE`, `PENDIENTES` y `PUBLICAR`, `31ba0c14` (y el README de `bpgenvm-c`, runtime
  `b2785e2`); la GUI, los créditos y la chuleta, `95bcb715`; la guía del IDE, `QUICKSTART` y `AGENTS.md`, `8acca84f`;
  «BasicPlus desde dentro», `ae393e3c`; la referencia, `e76fb88e`; el protocolo del cable, sacado del código,
  `69278bb6` (58 peticiones y 12 mensajes; las 66 órdenes de su tabla, en el código); `Overlay.isLoaded` y la cabecera
  de `Compress.bp`, `35833e3f`; y las copias que lleva el IDE, toolchain `977d2a9` (`af9597d2`). Las herramientas,
  después: `doc_frags`, 911 bloques en 29 documentos, 0 FALLO (y los 80 módulos JC); `enlaces_docs`, los tres rotos de
  siempre, de `V4_IDEAS.md`; `seo_paginas`, `guiones_doc` y `placas_doc`, al día.
- **`opcodes.html`**, visto: sus 104 opcodes, con el nombre y el número de `OPCODES.md`; la portada lo da por
  «parcial: los opcodes de V1» y la página avisa de que su C es el boceto del AOT de V3, no el de hoy (los dos, desde
  el 12-sep). Sólo exageraba su descripción para el buscador («qué hace cada instrucción»): ya no.
- **Decidido** (Eduardo, 17-dic): las capturas del IDE de `docs/img/` (de junio, del IDE de antes del H7, las mismas
  en las dos guías), *«Rehacerlas, por idioma»*: cada guía, con el IDE en su idioma; y la copia `manual.html` que
  llevaba el jar del IDE, que nadie leía desde `#363` (la Ayuda abre los `docs/` de la instalación), *«Quitarla»*:
  hecho, toolchain `a7745a7`. Y para las pruebas finales: la tabla de los guiones dice «los dos kits» de la P4X sin
  haberlo probado en una P4X (a `#1013`).
- **Las capturas** (17-dic), hechas, `682c4ec6`: las siete, del IDE de hoy por sus propios comandos (un arnés que hace
  lo que haría la persona) y capturadas desde fuera, en español (`docs/img/`) y en inglés (`docs/img/en/`, nueva: la
  guía inglesa, `README.md` y la cabecera de las páginas inglesas); el INFO, de la Metro, enchufada por Eduardo
  (*«Enchufo la Metro»*). Con ellas, los textos que las describen, en las dos guías: el §8, sin «la captura es
  anterior a V7» (47 GPIO y 7 canales ADC: el GP47, el CS de la PSRAM, es del sistema, `#689`). Y dos restos, arreglados
  al verlos: el mensaje inglés del `=` que no asigna ponía `@BD{ clave = valor }` (toolchain `b37a6b8`), y el
  comentario del proyecto de ejemplo decía que se compila con `lexer-java --project` (hoy, `bp build`).
- **La herramienta** (17-dic, por la noche; Eduardo: *«ok»*), `ef81a0c4`: el arnés de las capturas, que estaba en el
  scratchpad, de comando: `scripts/capturas_ide/capturas.py --placa COM4` rehace las catorce. Arranca el IDE de verdad,
  en cada idioma con una carpeta de usuario nueva, y le da sus propias órdenes (`Escenas.java`); las capturas, desde
  fuera (`ventanas.ps1`). Los recortes, con la geometría que da el propio IDE; espera a cada ventana y a cada
  respuesta; la que se captura, delante y activa de verdad, la de Windows (Java daba por activa una ventana que salía
  con el título en gris); y si algo no sale, para y lo dice. Probada de punta a punta: las catorce, como las de
  `682c4ec6`, salvo dos que entonces salieron con la ventana equivocada activa (GuiColorDemo en español, con el menú en
  gris, y el INFO en inglés, con el título en gris), cambiadas por las suyas. En `PUBLICAR.md` §1, su paso. Lo que
  vio al probarla, `#1014`.

#### ✅ `#1013` — los guiones del kit de la P4 en una P4X: `INSTALAR_FIRMWARE` dice «los dos kits» y en la P4X no se han corrido (abierta el 17-dic, de `#1005`; para las pruebas finales · **CERRADA** el 19-dic: los dos, corridos en la P4X)

- **Hoy:** las dos tablas de los guiones de `INSTALAR_FIRMWARE.md` (en los dos idiomas: sin y con la interfaz
  gráfica) dan `gui-esp32p4-kit` y `gui-bd-esp32p4-kit` para «los dos kits», el EV y el de la P4X (`31ba0c14`); en la
  P4X no se han corrido.
- **Hecho cuando:** los dos, corridos en la P4X de principio a fin; o, si no valen allí, la tabla corregida.
- **Corridos los dos, de principio a fin** (19-dic, en las pruebas finales de la 9.0, con el IDE del ZIP de prueba):
  `gui-esp32p4-kit` por la mañana (8 pasos, con la imagen y el ZIP de entonces) y `gui-bd-esp32p4-kit` por la tarde
  (9 pasos en 28 s, con los de `#1026`): la zona de packs, formateada; el entorno, como lo quiere el kit; y Stdlib, el
  `SQLite.pack` nuevo y Gui, grabados y podados para ella. Valen para los dos kits, como dice la tabla.

#### ✅ `#1014` — el árbol del proyecto no enseña lo que acaba de compilar «Ejecutar»: «Salida» se queda como estaba (abierta el 17-dic, de `#1005` · **hecha y CERRADA** el 18-dic: toolchain `dccd0e7`)

- **Hoy:** con un proyecto abierto, *Compilar*, *Ejecutar* y *Ejecutar en la placa* lo construyen en `out/`
  (`FrmMain.java:3935` y `:4128`), pero no refrescan el árbol; *Construir*, sí (`:1294`, desde H3: que el `.pack`
  salga en «Salida»). Con el proyecto recién abierto y sin `out/`, después de ejecutarlo en el micro simulado,
  «Salida» sigue vacía, y `out/App.mod` y `out/Util.mod` están en el disco. Lo vio la herramienta de las capturas de
  `#1005`: sin *Construir* antes, la del proyecto salía con «Salida» vacía.
- **Hecho cuando:** después de compilar o ejecutar un proyecto, «Salida» enseña lo que hay en `out/`, como después de
  *Construir*.
- **Decidido** (Eduardo, 18-dic, a lo propuesto: *«OK»*): no son tres órdenes, son seis: también *Ejecutar con
  ventana (VM-C)*, *Depurar* y *Depurar en la placa* construyen en `out/` sin refrescar el árbol. Las seis, como
  *Construir*: al acabar de compilar, bien o mal, y antes de ejecutar (un programa que no acaba, una GUI, no lo deja
  sin refrescar), con el mismo refresco: rehace el árbol y lo despliega entero.
- **Hecho** (18-dic), toolchain `dccd0e7`: así, en `FrmMain`; en las dos de la placa, después del AOT y antes de
  subir. Probado con el IDE de verdad, en una carpeta de usuario nueva y con el proyecto de ejemplo copiado sin
  `out/`: las seis, de «Salida» vacía a `App.mod` y `Util.mod` (las dos de la placa, en el micro simulado); con el IDE
  de antes, las seis la dejaban vacía con `out/` llena; y con un error en `App.bp`, el árbol se rehace (vacío, como
  `out/`). En `scripts/capturas_ide/capturas.py`, fuera el *Construir* que lo esquivaba. Visto de paso, `#1018`.

#### ✅ `#1015` — un ciclo entre las clases de dos módulos: el manual (§10.6) dice que compila con un aviso, y hoy el compilador para con dos errores, y el segundo se llama a sí mismo «bug del compilador» (abierta el 18-dic, de `#1010` · **hecha y CERRADA** el 18-dic: toolchain `861f5d4`)

- **Hoy:** con el ejemplo del manual (`TA.Nodo.vecino: TB.Hoja` y `TB.Hoja.duenyo: TA.Nodo`, cada módulo importa el
  otro), compilar `TA.bp` sale con 2 y tres líneas: «omitidas en interfaz (1): class Nodo.property vecino: tipo no
  exportable: <error>»; «la interfaz de 'TA' PIERDE … porque su tipo no resuelve» (un error desde `#458`, 30-ago);
  y «la interfaz de 'TA' cambió entre la pasada de interfaz (crc …) y la emisión (crc …): bug del compilador» (desde
  el sello de MOD8, V7). El manual (§10.6, «El límite: las DEFINICIONES no pueden ser circulares», en los dos
  idiomas, del 2-ago, V4/H12) cuenta lo de antes: *«El compilador no aborta: avisa y deja fuera de la interfaz el
  miembro que no puede resolver»*.
- **Eduardo** (18-dic): *«Lo de #1015 pues depende. Si es una recursividad controlada y limitada sería correcto, sino
  es un error de programación. Si el compilador lo detecta se puede mostrar un aviso y que el programador decida.»*
- **Lo analizado** (18-dic), con trece casos de dos y tres módulos, compilados por cada módulo de entrada: la regla
  de hoy es más estricta que la del manual. Las llamadas entre los módulos del ciclo compilan y funcionan (Par e
  Impar); los tipos, no: la interfaz de uno se hace sin la del otro (el corte que evita la recursión), y si nombra un
  tipo de ése, lo pierde. Basta con una dirección, y cuál de las dos interfaces se corta depende del módulo de entrada
  (`PA.Nodo.vecino: PB.Hoja`, y `PB` sólo llama a `PA`: compila entrando por `PB`; por `PA`, no). Lo que salía, una
  cascada que no decía la causa («PIERDE… si el tipo es de Core», «'==' incompatible: 'TA.Nodo' vs 'Nodo'», «el tipo
  'MB.Hoja' no tiene miembros», el «cambió… bug del compilador»); y con una herencia que daba la vuelta entre dos
  módulos (`HA.A extends HB.B` y `HB.B extends HA.A`), sólo el «cambió»: los `.mod` salían, y la VM paraba al
  enlazar («ciclo de herencia en 'HA.A'»). Que el ciclo compilara (rehacer la interfaz cortada en cuanto existe la
  otra, y que un módulo reconozca su clase cuando le vuelve por la del otro) toca las pasadas y los sellos.
- **Decidido** (Eduardo, 18-dic, a lo propuesto: *«B»*): en V9, lo pequeño, sin cambiar qué compila y qué no: un error
  honesto, uno solo, que diga el ciclo, qué lo causa y cómo romperlo, sin «bug del compilador»; en la herencia, «ciclo
  de herencia»; y el manual, con la regla real. Que el ciclo compile, a V10: `#1016`.
- **Hecho** (18-dic), toolchain `861f5d4`: un error con el ciclo (`TA → TB → TA`), el tipo del otro módulo que nombra
  la interfaz, lo que pierde y dónde se explica cómo romperlo; el build se para ahí, sin cascada y sin `.mod`. La
  herencia que cruza el ciclo y vuelve, «ciclo de herencia entre módulos», en su sitio (`HA.bp:3:10`), como dentro de
  un módulo. Lo que compilaba, igual, ya sin el aviso «sin interfaz para import» del módulo cortado; y si un ciclo en
  una sola dirección compila, un aviso: su clase (o su base), cuando le vuelve por la interfaz del otro, no es la suya.
  El «cambió», si saliera en un ciclo, lo dice; y el traductor a JC da el error del ciclo, no «los imports no se
  cargan». En los dos idiomas. Lo que lleva la interfaz, medido: lo público y, de las clases públicas, lo que necesita
  quien herede de ellas, también lo protegido y las properties privadas; los métodos `private`, no. Su prueba,
  `CicloImportsTest` (siete casos), e `InterfazFueraTest` (`#1010`), con un tipo que no existe en vez del ciclo; las
  502, bien. Con el compilador de antes y el de hoy, 819 fuentes (los 824 `.mod` de las 760 que compilan, iguales
  byte a byte; de las 59 que no, lo mismo dicho, y ninguna con un ciclo) y la stdlib (sus 40 `.mod`, iguales). En el
  manual (§10.6, en los dos idiomas), la regla real, los errores que se ven, el aviso de una sola dirección y, para
  romper el ciclo, invertir una dependencia con un ejemplo que compila (una interfaz en el módulo de abajo;
  `doc_frags`, 0 FALLO). Visto al probarlo, `#1017`.

#### 🧊 `#1016` — para V10: que un ciclo de imports compile aunque las interfaces de sus módulos se nombren (abierta el 18-dic, de `#1015`; Eduardo, a lo propuesto: *«B»*, con esto a V10)

- **Hoy** (`#1015`): en un ciclo de imports, la interfaz de un módulo no puede nombrar tipos de otro módulo del ciclo,
  ni en una sola dirección; el compilador lo dice con un error y se para.
- **Lo que haría falta** (visto en `#1015`): rehacer la interfaz cortada en cuanto existe la otra, con sus sellos; que
  un módulo reconozca su clase cuando le vuelve por la interfaz del otro (hoy es una referencia sin resolver: sin sus
  miembros, y `==` con la suya no casa); y que dé igual el módulo de entrada. Y mirar los enums que se nombran entre
  módulos del ciclo (`exigirEnumsResueltos`).

#### ✅ `#1018` — *Ejecutar con ventana (VM-C)* copia la stdlib a la `out/` del proyecto: el `App` del proyecto de ejemplo, sin `library`, choca con el de la stdlib y se ejecuta el de ésta; y las copias acaban en el pack del proyecto (abierta el 18-dic, de `#1014` · **hecha y CERRADA** el 18-dic: toolchain `880c116` y `a833490`)

- **Hoy:** para correr el programa en la VM-C con su ventana, el IDE copia a la `out/` del proyecto los `.mod` de la
  stdlib (los cuarenta) y los recursos, y la VM-C corre allí (`FrmMain`, `ejecutarEnVentana`, sus pasos 1 y 2); la
  copia pisa lo que haya, y se queda. Medido el 18-dic, con el IDE de hoy:
  - con el proyecto de ejemplo, cuyo principal se llama `App`, sin `library`, como uno de la stdlib: compila su
    `App.mod` (con su `Main`) y `Util.mod`; después, el `App.mod` de `out/` es el de la stdlib (el mismo sha1), la VM-C
    lo ejecuta, el programa no imprime nada, y el IDE dice «la ventana se cerró y el programa acabó bien»;
  - con su copia con `library "com.example.sampleproject"` en sus dos módulos: el programa corre («hello,
    BasicPlus!», «5 squared = 25»), y en `out/` se quedan las cuarenta copias, que «Salida» enseña (`#1014`);
  - y las copias acaban en el pack del proyecto: el pack de un programa lleva todo `.mod` de `out/`, y el de `out/`
    manda (`PackStep.buildPack`). Con esa copia con `library` y `"out": "pack"`: limpio, `App`, `Util` y `Core`; con
    las copias en `out/`, 42 módulos y 352 KB. Sin `library`, el build falla: «'App.mod' va SIN SELLAR … y la stdlib
    lo tiene sellado».

  Está en la 8.5 publicada (la misma copia en `v8.5`; su ZIP trae el `App.mod` de la stdlib y el proyecto de
  ejemplo). La copia es de antes de `--libdir` (V7, `#493`): con él, la VM-C busca cada módulo junto al programa y,
  si no está, en `/lib`, y si uno de junto al programa tapa a otro distinto de `/lib`, lo dice. A mano, con los `.mod`
  del ejemplo solos y `--libdir=bpstdlib`, el programa corre; con el `Core.mod` de la 8.5 al lado, «aviso: 'Core'
  cargado desde /app, tapa al de /lib», y corre. Al subir a una placa, en cambio, se saltan las copias de la stdlib y
  el principal sube siempre (`#877`).
- **Eduardo, 18-dic** (a lo propuesto, que borraba de `out/` lo que se llamara como un módulo de la stdlib): *«Ya lo
  hemos visto otras veces. Si hay problemas de conflictos de nombre lo que hay que hacer es utilizar los nombres
  completos que han de ser únicos.»* Es lo de `#877` (25-nov) y el manual, §10.1: uno sin `library` que se llame como
  uno de la stdlib tiene su mismo nombre entero, y según dónde corra el programa se usa uno u otro: se le pone una.
  Nada que decida por el nombre corto.
- **Hecho cuando:** el proyecto de ejemplo, con sus nombres completos; y *Ejecutar con ventana*, sin copiar la stdlib
  a `out/`.
- **Decidido** (Eduardo, 18-dic, a lo propuesto: *«OK»*): (1) el proyecto de ejemplo, con sus nombres completos:
  `library "com.example.sampleproject"` en sus dos módulos; (2) la stdlib, a la VM-C con `--libdir`, sin copiarla a
  `out/`; (3) las copias que ya haya en `out/` (de la 8.5, o de este IDE hasta hoy), sin código: se dice en las notas
  de V9.
- **Hecho** (18-dic), toolchain `880c116`: *Ejecutar con ventana* pasa la stdlib a la VM-C con `--libdir`, como
  `bp run --c`: la misma de la que copiaba (la del `BpVM.cfg` del fuente, o la del repositorio); la consola dice de
  dónde («[vmc] la stdlib, de … (--libdir)»), o que no la hay. El proyecto de ejemplo, con su `library` en `App.bp` y
  `Util.bp` (`import com.example.sampleproject.Util`), y su `App.bpproject`, con el `.mod` nuevo. Probado: `bp build`,
  `bp run` en las dos VMs (la misma salida) y `bp vm App.bpproject`; con el IDE de verdad, *Ejecutar con ventana* con
  la VM-C a la vista: el ejemplo nuevo y el de antes, sin `library`, imprimen las dos líneas del programa, `Core` sale
  de `/lib`, y en `out/` sólo quedan los módulos del programa («Salida», dos); y las seis órdenes de `#1014`, con el
  ejemplo nuevo. Las capturas con sus ficheros (`ide-proyecto` y `BpIde_VM_GuiColorDemo`, que los enseña en el árbol
  de la placa; en los dos idiomas), rehechas con el arnés; las demás que hace, sin cambio de contenido (el puerto
  enchufado, el cursor), como estaban. De paso, en el ejemplo: su `leeme.txt` decía «Run on Device» y `/app/<ruta>`
  (es *Ejecutar en la placa*, y `/app/sampleproject/<ruta>`), y los comentarios de su `.bpbuild` y su `.bpproject`,
  `lexer-java --project` y `bpgenvm` (hoy, `bp build` y `bp vm`). Y en el IDE, el comentario de la subida (`#877`),
  que ponía de ejemplo al principal del ejemplo y hablaba de las copias de `out/` (toolchain `a833490`).
- **Para las notas de V9** (al actualizar desde la 8.5): *Ejecutar con ventana* ya no copia la stdlib a la `out/` del
  proyecto. Quien la usara con la 8.5 tiene allí copias de los `.mod` de la stdlib: se borran a mano (o la `out/`
  entera, que se rehace al compilar); mientras estén, «Salida» las enseña y el pack del proyecto las lleva.

#### ✅ `#1017` — llamar a un método de la propia clase sin `this.`: pasa el análisis, y el build acaba con «Función no encontrada: doble», sin fichero ni línea (abierta el 18-dic, de `#1015` · **hecha y CERRADA** el 18-dic: toolchain `9a4788e`)

- **Hoy:** dentro de un método, `return doble(3)`, con `doble` un método de la misma clase (público, protegido o
  `private`), pasa el análisis, y el build acaba con «error: Función no encontrada: doble», sin fichero ni línea y sin
  `.mod`; con `this.doble(3)`, compila y funciona en las dos VMs. En un solo módulo, sin ciclos. El manual escribe
  siempre `this.` (§9.2), y no dice si hace falta. Visto al probar los métodos `private` de `#1015`.
- **Hecho cuando:** la llamada sin `this.` funciona, o es un error del análisis, en su línea, que dice que hace falta;
  y el manual lo dice. Cuál de las dos, por decidir.
- **Decidido** (Eduardo, 18-dic): *«#1017 tiene que funcionar. Es funcionamiento básico de la encapsulación de clases.
  A demás los métodos no estáticos por defecto se llaman así mientras que los estáticos se llaman poniendo delante el
  nombre de la clase.»* Dónde: *«Lo normal es que se resuelva en la parte semántica.»* A lo propuesto (el análisis
  reescribe `doble(3)` como `this.doble(3)`, y lo demás sigue igual): *«El arreglo de la 1017 es correcto, es lo mas
  sencillo (y en informática casi siempre lo mas sencillo es lo mejor)»*. Y el orden: *«Las búsquedas siempre van de
  dentro hacia afuera: primero en local, despues en la clase y por último en el módulo. Para buscar en otro sitio o en
  otro orden entonces hay que poner 'this.' o lo que corresponda.»*; *«Con las propiedades pasa lo mismo, primero las
  propiedades de la clase y despues las del módulo.»*
- **Visto** (18-dic): JC, igual (`doble(doble(n))` en un `.jc`, el mismo error). El análisis ya encuentra el método
  (`lookupInstance`), pero lo mira el último —el módulo, lo local y la clase—, y el emisor lo toma por una función del
  módulo. Un nombre suelto (un campo) ya va de dentro hacia fuera (`analyzeIdentifier`). Con el orden de dentro hacia
  fuera cambia de sentido una llamada de la stdlib: en `Gpio`, `Pin.release()` llama a la función del módulo con
  `release(this.num)`, que tendrá que ser `Gpio.release(this.num)`; en los demás `.bp` del repositorio (566, con un
  censo aproximado), ninguna. Y en BP no se llama a una variable: lo local que no es una función no tapa la búsqueda.
- **El nombre del módulo** (18-dic): para `Gpio`, la del módulo con su nombre, `Gpio.release(this.num)`, que hasta hoy
  no compilaba: dentro de un módulo, su nombre sólo nombraba sus tipos (BUG-2). Eduardo, a lo propuesto: *«En general
  no es buena práctica llamar a distintas cosas por el mismo nombre así que los programadores intentamos evitarlo. Pero
  a veces por descuido o por que no hay mas remedio ocurre. Y si el nombre del módulo debería poder utilizarse dentro
  del módulo.»*
- **Hecho** (18-dic), toolchain `9a4788e`: una llamada a secas desde un método de cada objeto, un constructor o el `get`
  y el `set` de una property, con el nombre de un método de la clase —propio o heredado, de cualquier visibilidad; un
  constructor no cuenta: `Base(x)` construye o convierte—, la reescribe el análisis como `this.nombre(…)`, y sigue como
  siempre: la llamada es la misma (virtual si el método lo es; la `private`, directa). El traductor a JC la escribe como
  estaba (la marca `implicito` del `this`), y la ida y vuelta da EQUIVALENTE. Lo que no es de la clase, como antes. Las
  properties ya iban así (probado: la de la clase tapa a la del módulo). Desde un estático, un método de cada objeto a
  secas dice por qué no: «no se puede llamar a 'doble': es de cada objeto, y Calc.tres es de la clase: no hay un objeto
  con el que llamarlo» (antes, «no hay ninguna función con ese nombre»: un resto de lo que se cierra, arreglado). Y el
  nombre del módulo, dentro de él, nombra lo suyo como desde fuera: funciones, properties, constantes, variables
  (también un elemento y `+=`), enums y clases, y los estáticos de éstas, con las reglas del nombre a secas (desde una
  clase, sólo lo `public`; en un `case` de un `parallel`, sin las variables del módulo); lo que no tiene, «el módulo 'M'
  no tiene 'x'». Sólo si nada de dentro se llama como el módulo; el bytecode, el del nombre a secas. En los dos idiomas.
  En `bpstdlib/Gpio.bp`, `Pin.release()` llama a la del módulo con `Gpio.release(this.num)`: los 40 `.mod` de la stdlib,
  iguales byte a byte (ni packs ni placas). Su prueba, `BusquedaDeNombresTest` (seis casos: el método sin `this.`
  —propio, heredado, `private`, redefinido, recursivo y desde el constructor; un local que se llama igual no lo tapa—,
  el nombre del propio módulo, JC, los errores en los dos idiomas y la ida y vuelta a JC), con su control: sin el
  arreglo, fallan tres; sin la marca del traductor, la de JC. Las 508, bien. Con el compilador de antes y el de hoy, 819
  fuentes: los 824 `.mod` de las 760 que compilan, iguales byte a byte; de las 59 que no, lo mismo dicho. Al corpus de
  la red, `samples/BusquedaDeNombres.bp` (paridad, MOD8 y JC); a los de error,
  `samples/errores/BusquedaDeNombresMal.bp`, con sus tres mensajes en `h13-errores.sh` (las 181, bien). En el manual
  (§9.2 y §10.5, en los dos idiomas), cómo se llama a un método de la clase, el orden de la búsqueda, los estáticos y el
  nombre del propio módulo, con un ejemplo que compila (`doc_frags`, 0 FALLO). La red, VERDE (27:20): la paridad, una
  más en cada pasada (MOD9 249, MOD8 239, dos workers 249, en inglés 248 y en JC 247), sin SKIP nuevos.

#### ✅ `#1006` — un DAO generado no compila si su entidad tiene una property `boolean` (abierta el 17-dic, de `#1005` · **hecha y CERRADA** el 18-dic: toolchain `b5b0904`, runtime `03ee70b`)

- **Hoy:** `DaoGen` lee un `boolean` con `getInt` y lo escribe con `Str.longToString` (`DaoGen.java:392` y `:407`):
  el DAO da «no se puede asignar 'integer' a 'boolean'» y, dos veces, «argumento 1: 'boolean' no asignable a 'long'».
  Y el mensaje del propio generador dice que `boolean` se lleva a una columna. Reproducido con `bp build`.
- **El arreglo, pensado:** leer con `q.getInt(i) != 0` y escribir con `iif(e.ok, "1", "0")` (`iif`, de V8): sin tocar
  la stdlib. Y, del mismo generador, su cabecera dice «lo genera `DAO build`», el nombre de antes del H7 (en el IDE
  español, *Generar DAO*).
- **Hecho cuando:** un `boolean` va y vuelve de su columna (0/1) en un DAO generado, con su prueba.
- **Decidido** (Eduardo, 18-dic, a lo propuesto: *«Si»*): con `#1012`, todo en el generador (ni `Orm` ni el pack de
  SQLite): cada tipo con su conversión, y dos clases de clave, la entera (la pone la base) y la de texto (la pone
  quien inserta; a *«¿admitimos la clave de texto?»*, sí).
- **Hecho** (18-dic), toolchain `b5b0904`: al probarlo, era más ancho que el `boolean`: tampoco compilaba el DAO de un
  `word`, un `byte`, un `int16`, un `int8` o un `float` (los leía sin convertir), ni el de una clave `integer` o
  `string`. Ahora cada tipo se lee con su conversión, que comprueba el rango (un 300 de la base en un `byte`, un
  error), y un `boolean` va como 1 o 0. Una clave `double`, `float` o `boolean`, un error al generar que dice por
  qué. Y una entidad con sólo la clave, que daba un SQL vacío: `DEFAULT VALUES` y `SET clave = clave`. En español,
  «Generar DAO» en el generado, en el compilador y en la consola del IDE. Sus pruebas: en el compilador,
  `ProyectoDaoTest` (el DAO de cada tipo y de cada clase de clave compila; control: con el `boolean` de antes,
  falla); y de punta a punta contra SQLite, `SqlDao` en `test-sqltexto` (runtime `03ee70b`, en la red): 41
  comprobaciones, sin FALLO ni fugas, también en el micro simulado. La guía (`basedatos.html`, en los dos idiomas),
  con los tipos y las dos claves; y `samples/ModeloDao.bp`, regenerado (GenDemo, bien en el micro simulado).

#### ✅ `#1012` — el `delete(e)` de un DAO generado borra por la columna `id`, aunque la clave de la entidad tenga otra (abierta el 17-dic, de `#1005`: lo vio el que arreglaba `basedatos.html`; va con `#1006`, el mismo generador · **hecha y CERRADA** el 18-dic, con `#1006`)

- **Hoy:** el `delete(e)` generado llama a `this.deleteById(e.<clave>)` (`DaoGen.java:555`), y `Orm.Dao.deleteById`
  borra `WHERE id = …` siempre (`Orm.bp:396`); `loadById` y `update` sí usan la columna de la clave. Con
  `@BD{ pk, columna = "codigo" }`, el borrado no borra (o, si la tabla tiene otra columna `id`, borra la que no es).
  Visto en el código y en el DAO generado; sin correrlo todavía: las VMs del PC no cargan el pack, y el micro
  simulado de `bpgenvm-c/build/` está compilado sin el motor («falta el codigo nativo del pack 'SQLI'»). El del
  ZIP sí lo lleva (`make LVGL=1 SQLITE=1 sim`, comprobado el 17-dic en el de la 8.5): ahí se prueba. (Y el de
  `bpgenvm-c/build/`, desde el 17-dic por la noche, también: rehecho así para las capturas de `#1005`.)
- **Hecho cuando:** el `delete(e)` generado borra por la columna de su clave (y con una clave `string`), con su
  prueba en el micro simulado con SQLite (`bp run --sim`).
- **Hecho** (18-dic), con `#1006` (toolchain `b5b0904`): cada DAO generado lleva su `deleteById`, con la columna de su
  clave: con una entera sustituye al de `Orm.Dao`; con una de texto va al lado (`deleteById(string)`), y `delete(e)`
  deja la clave a `""`. Probado en el micro simulado (`bp run --sim`) y en la red (`SqlDao`, runtime `03ee70b`): la
  clave en la columna `codigo` borra su fila y deja la otra. Control: con el `deleteById` de antes, «no such column:
  id» y la prueba en rojo. El de `Orm.Dao` sigue borrando por `id` (el pack, sin tocar): la guía lo dice, para el
  DAO escrito a mano.

#### ✅ `#1007` — `Pulse.Counter` admite un pin par en el PC y en la Pico no (abierta el 17-dic, de `#1005` · **hecha y CERRADA** el 18-dic: runtime `4bb6772`, toolchain `f4e8234`)

- **Hoy:** la Pico sólo cuenta en el canal B de un slice, los pines impares (`pico/main.c:795`). Pero la tabla de
  capacidades de la RP2350 y la del PC marcan el contador en todos (`pico/main.c:1080`, `bpvm_machine.c:137`):
  `Machine.pulsePins()` da los 30 (48 en la Metro), `PLACAS.md` dice «todos los del programa», y en el PC, en las dos
  VMs, `Pulse.Counter(12)` va. Lo que se depura en el PC falla después en la Pico («Pulse.Counter: pin 12 no es
  contador válido»). Desde V7.

  Medido el 18-dic: en el PC, en las dos VMs, `Machine.pulsePins()` da 30 y `Pulse.Counter(12)` cuenta (el simulado);
  en la Metro (la 8.5), `pulsePins()` da 47, y `Pulse.Counter(12)`, «RuntimeError 0: Pulse.Counter: pin 12 no es
  contador válido» (sin código: lo lanza `Pulse.bp` al ver el -1 de la Pico); el 13 y el 41, bien. Hay una
  comprobación común (`gpio.c`, `bpvm_gpio_reclamar`, y su espejo en miVM), con un error con código («el pin {0} de
  {1} no puede contar pulsos», 70040), que mira la tabla antes de tocar el slice: con la tabla bien, ése es el error en
  los tres. La red: `samples/StubParidad.bp` cuenta en el 14.
- **Hecho cuando:** las tablas, sólo los impares; el PC rechaza un par como la Pico, en las dos VMs; y `PLACAS.md`, al
  día.
- **Decidido** (Eduardo, 18-dic, a lo propuesto: *«1 y 2 OK»*, y *«Puedes grabar la metro»*): el contador, sólo en los
  impares, en las tres tablas (la del RP2350, A y B; la del PC en la VM-C y en la VM-Java), con el error común de los
  pines (70040) en los tres sitios; `StubParidad`, al 15; la imagen, a la Metro, y su INFO, releído para `PLACAS.md`. Y
  con ella, `#1019`.
- **Hecho** (18-dic; runtime `4bb6772`, toolchain `f4e8234`): las tres tablas, el contador sólo en los impares (con un
  aserto de su tamaño); en la VM-Java, `hostPinMask`, y las listas de `Machine`, sacadas de ella, como en la VM-C. Un
  par da el error común de los pines (70040): «el pin 12 de host no puede contar pulsos» en el PC, en las dos VMs, y
  «the rp2350b pin 12 cannot count pulses» en la Metro (habla inglés). La Metro, grabada con la imagen nueva:
  `pulsePins()`, 23; el 13 y el 41, bien; SQLite y los packs, bien. `StubParidad`, al 15. La red, en verde salvo la
  cápsula V6: su `StubParidad` (el MOD7 congelado cuenta en el 14) se para ahí, en las dos VMs; su `.out`, al día con
  las VMs de hoy (java == c), cortado donde se para, como el de `GuiWinJson` en `#774`; la cápsula, 59 de 59.
  `PLACAS.md` (es y en), con la Metro releída (`--lee` y `--mira`); la referencia (§14.6), sin el «…, GP29».
- **La Pico 2** (18-dic, a la tarde; Eduardo: *«ya tienes la pico2 conectada»*): grabada con la imagen de la RP2350, la
  misma que la de la Metro (rehecha desde `4bb6772`: sólo cambia la hora de compilación). Su tabla, releída (`--lee
  pico2 COM11`): el contador, en los impares; `Machine.pulsePins()`, 15; el 12, «the rp2350a pin 12 cannot count
  pulses» (70040), y el 13, bien; el 41, «the pin 41 does not exist on rp2350a» (70034). Sus packs (la Stdlib),
  intactos. `PLACAS.md` (es y en), al día.

#### ✅ `#1019` — la Metro no da PWM del pin 30 en adelante, y su tabla, `Machine.pwmPins()` y `PLACAS.md` dicen que sí (abierta el 18-dic, de `#1007` · **hecha y CERRADA** el 18-dic: runtime `4bb6772`)

- **Hoy:** `pico_pwm_init_impl` (`pico/main.c`) devuelve -1 a todo pin de más de 29 (`if (pin < 0 || pin > 29)`, el
  último GPIO del RP2350A); la tabla del RP2350B marca el PWM en sus 48, y `Machine.pwmPins()` y `PLACAS.md` (la
  Metro) lo repiten. El SDK sí los lleva: del 32 al 47, los slices 8 a 11 (`PWM_GPIO_SLICE_NUM`); el contador, sin ese
  tope, cuenta en el 41. Medido el 18-dic en la Metro (la 8.5): `Machine.pwmPins()`, 47; `Pwm.Slice(28, 1000)`, bien;
  `Pwm.Slice(41, 1000)`, «RuntimeError 0: Pwm.Slice: pin 41 inválido» (sin código).
- **Hecho cuando:** `Pwm.Slice` va en los pines de la Metro del 30 en adelante. Decidido (Eduardo, 18-dic: *«1 y 2
  OK»*): con `#1007`, en la misma imagen; el tope, el del micro (`NUM_BANK0_GPIOS`), como el del contador.
- **Hecho** (18-dic, runtime `4bb6772`): el tope, el del micro. En la Metro, grabada con la imagen nueva:
  `Pwm.Slice(41, 1000)`, bien (antes, «pin 41 inválido»); el 28, bien.
- **La onda** (18-dic, a la tarde, con un cable del A0 al A1 de la Metro: el PWM en el 42, el slice 9; en el 41, sus
  flancos con un `Pulse.Counter` y el % de 20000 lecturas en alto con un `Gpio.Pin`): a 1000 Hz, 999 flancos en un
  segundo; a 200, 200; a 440, 439; al 50 %, un 48 % de lecturas en alto (la lectura se queda unos dos puntos corta en
  todos los casos). Bien.

#### 🧊 `#1020` — en la Pico, un slice lo pueden pedir a la vez un PWM y contadores de varios pines, y nadie lo arbitra: el último que lo pide lo reconfigura, sin error (abierta el 18-dic, de `#1007` · 🧊 **para V10**)

- **Hoy:** en el RP2350 cada slice lleva dos canales (el pin par, el A; el impar, el B), y los GPIO del 0 al 31 dan
  dos vueltas a los ocho primeros: el 3 y el 19 son el mismo canal B del slice 1. Un slice trabaja en un modo (sacar
  PWM o contar) y con una frecuencia. Ni `pico_pwm_init_impl` ni `pico_pulse_init_impl` miran si el slice ya es de
  otro (`s_slice_uso` sólo sirve para soltarlo, `#667`): el último lo reconfigura. `Pulse.bp` y `Pwm.bp` lo avisan en
  sus comentarios; el código, no. En el PC, las dos VMs no saben de slices. Medido el 18-dic en la Metro (la 8.5):
  `Pwm.Slice(2, 1000)` y, con él, `Pulse.Counter(3)` (el mismo slice, a contar): bien, sin error; y
  `Pulse.Counter(19)` con el del 3 (el mismo canal): bien, sin error. Leído, sin medir (haría falta un osciloscopio):
  dos `Pwm.Slice` del mismo slice a frecuencias distintas, el segundo cambia la del primero.
- Leído el 18-dic, sin medir (con `#1024`): crear el segundo `Pwm.Slice` de un slice hace algo más que cambiar la
  frecuencia. `pico_pwm_init_impl` llama a `pwm_init` del SDK, que pone a 0 el nivel de los DOS canales del slice y
  lo deja parado: el primero se queda con el duty a 0 hasta que se le vuelva a dar. Y `start()` y `stop()` son del
  slice entero (`pwm_set_enabled`): los de uno arrancan y paran los dos. Documentado en la referencia (§14.7).
- **Decidido** (Eduardo, 18-dic: *«3 a V10»*): para V10. Arreglarlo es un cambio de verdad: la Pico, que lo arbitre; y
  el PC, que sepa de slices, en las dos VMs.

#### ✅ `#1021` — en la Pico, `Pwm.Slice.setFreq` no conserva el duty cuando la frecuencia nueva lleva otro `wrap`: un zumbador al 50 % que pasa de 440 a 880 Hz se queda callado (abierta el 18-dic, de `#1019` · **hecha y CERRADA** el 18-dic: runtime `dd5ca58`)

- **Hoy:** la referencia (§14.7, `setFreq`) dice «El duty actual se preserva»; en la ESP32 (el LEDC, con sus 13 bits
  fijos) y en la STM32 (sólo cambia el prescaler), es así. En la Pico, `pico_pwm_calc_div_wrap` (`pico/main.c`) toma
  el `wrap` 999 mientras el divisor cabe en 256 (a 150 MHz, de unos 586 Hz a 150 kHz), y fuera de ahí lo dobla (1999,
  3999…) o lo parte; `pico_pwm_set_freq_impl` pone el divisor y el `wrap` nuevos, y el nivel de los dos canales del
  slice se queda en las cuentas del `wrap` de antes. Leído, sin medir: de 440 Hz al 50 % (`wrap` 1999, nivel 1000) a
  880 Hz (`wrap` 999), el pin, fijo en alto; de 1000 Hz al 50 % a 200 Hz (`wrap` 3999, nivel 500), un 12,5 %. Los
  samples (`PwmTest`, `PulseDemo`…) llaman a `setDuty` tras cada `setFreq`, y no se ve.
- **Para medirlo** (Eduardo, 18-dic: a la tarde): un cable del A0 (GP41) al A1 (GP42) de la Metro; el PWM en el 42 a
  200 Hz al 50 %, `setFreq(1000)` sin `setDuty`, y los flancos, contados en el 41: si es lo leído, ninguno. La misma
  prueba ve la onda de `#1019`.
- **Medido** (18-dic, a la tarde, con el cable; el duty, el % de 20000 lecturas del 41 en alto, que se queda unos dos
  puntos corto): de 1000 Hz al 50 % a 200 Hz sin `setDuty`, 200 flancos —el contador no lo ve— y un 11 % (leído en el
  código: 12,5 %); de 200 Hz al 50 % a 1000 Hz, un flanco y el 100 %: fijo en alto; con el 42 al 30 % y el 43 (el otro
  canal del slice 9) al 70 %, el `setFreq(200)` del 43 deja el 42 en un 7 % (leído: 7,5 %); y de 440 Hz al 50 % a
  880, un flanco y el 100 %: el zumbador, callado. Es lo leído, en los dos canales.
- **Al lado, medido en la misma prueba:** por debajo de unos 9,2 Hz (el `wrap` 65535), `setDuty(100)` da un 0 %: el
  nivel, 65536, no cabe en sus 16 bits (a 5 Hz, ninguna lectura en alto); y por debajo de 8,94 Hz (el divisor, en su
  tope), la frecuencia se queda en 8,94 Hz sin aviso: a 5 Hz, 17 flancos en 2 s; a 1 Hz, 26 en 3 s.
- **Hecho cuando:** en la Pico, `setFreq` conserva el duty de los dos canales del slice, medido con el cable.
- **Decidido** (Eduardo, 18-dic: *«OK #1021»*, a lo propuesto): en `setFreq`, el nivel de los dos canales, llevado a
  los pasos del `wrap` nuevo, redondeado y sin estado (lo que el slice estaba dando); y el `wrap`, como mucho 65534,
  para que quepa el 100 %. Lo de por debajo de 8,94 Hz, a `#1022` (🧊 V10).
- **Hecho** (18-dic, runtime `dd5ca58`): `pico/main.c`, `pico_pwm_reescala` y `PICO_PWM_WRAP_MAX`. La Metro, grabada
  con la imagen nueva y medida con el cable: donde daba un 11 % y un 100 %, el 48 % de todas (el 50 %, con la lectura
  dos puntos corta); el otro canal, el 28 % (su 30 %); de 440 a 880 Hz, 879 flancos y el 48 %; el 100 % y el 0 % se
  quedan al cambiar la frecuencia; y a 5 Hz, `setDuty(100)`, el 100 %: 20000 lecturas en alto de 20000, en cuanto
  acaba el periodo en curso (el nivel nuevo entra cuando el contador da la vuelta: a 8,94 Hz, hasta 112 ms). La prueba
  del cable de la mañana, `setFreq(1000)` sin `setDuty`: 996 flancos (antes, uno). Por encima de unos 300 kHz el
  `wrap` tiene pocos pasos (63 a 2 MHz): pasar por ahí y volver deja lo que daba allí (del 50 %, un 50,8 %). La Pico 2,
  grabada también con la imagen de `dd5ca58` (Eduardo: *«si, graba la pico»*): arranca, su tabla y sus errores, como
  antes; sus packs, intactos.

#### 🧊 `#1022` — `Pwm.Slice` fuera del rango de su placa sale a otra frecuencia, sin avisar: por debajo de 8,94 Hz, la Pico da 8,94 Hz (abierta el 18-dic, de `#1021` · 🧊 **para V10**)

- **Hoy:** el PWM de cada familia tiene un rango, y fuera de él sale otra frecuencia sin error. En la Pico (medido el
  18-dic en la Metro, con el cable de `#1021`), el divisor (hasta 256) y el `wrap` (hasta 65534) dan un mínimo de
  8,94 Hz a 150 MHz, y por debajo se queda ahí: a 5 Hz, 17 flancos en 2 s; a 1 Hz, 26 en 3 s. Leído, sin medir: la
  STM32 deja el `ARR` en 999 y calcula el prescaler, de 16 bits, que por debajo de unos 2,4 Hz se desborda (a 1 Hz
  saldrían unos 5,5 Hz, ni siquiera el mínimo); y la ESP32 no mira lo que devuelve `ledc_set_freq`. La referencia
  (§14.7) no da el rango, y la cabecera de `Pwm.bp` dice que por debajo de 10 Hz «la resolución del duty se degrada».
- **Decidido** (Eduardo, 18-dic): para V10, como idea: *«utilizar un timer de contador y si es posible 2 para que
  vayan acumulando pulsos hasta 2^31»*. Es el mismo techo de 16 bits que el del contador de pulsos de la Pico y de la
  ESP32 (`#1008`).

#### ✅ `#1008` — el contador de pulsos de las ESP32 vuelve a 0 al llegar a 32767, sin avisar, y `Freq.maxHz` cuenta con 65535 (abierta el 17-dic, de `#1005` · **hecha y CERRADA** el 18-dic: runtime `5d1c38d`)

- **Hoy:** el PCNT de las ESP32 se crea con `high_limit = 32767` y sin acumular (`gpio_esp32.c:1250`): al llegar, la
  cuenta vuelve a 0, y `Pulse.Counter.value()` da un número pequeño sin ningún error. La referencia dice «contador de
  16 bits → 0..65535», y `Freq.maxHz` calcula con 65535 en todas las familias (`Freq.bp:103`): en una ESP32, una
  medida por encima de la mitad de lo que promete sale mal.
- **Hecho cuando:** en las ESP32, el contador llega a lo que dicen la referencia y `maxHz` (o éstos dicen el suyo), con
  su prueba en una placa.
- **Decidido** (Eduardo, 18-dic: *«ok, puedes grabar»*, a lo propuesto, la A): el de las ESP32, de 16 bits como el de
  la Pico y el de la STM32 —de 0 a 65535 y vuelta a 0—, sin tocar la referencia, `Pulse` ni `Freq`. Contar hasta 2^31
  en todas es la idea de `#1022`, para V10.
- **Hecho** (18-dic, runtime `5d1c38d`): `gpio_esp32.c`, la unidad del PCNT con `flags.accum_count` y el 32767 como
  punto de vigilancia: cada vez que el PCNT llega, una interrupción del IDF suma 32767, y la cuenta entera sale de
  `pcnt_unit_get_count`; `value()`, sus 16 bits de abajo. La S31, grabada y medida con un cable del 48 al 49, a 9000 Hz:
  en 5 s, 45048 (antes, 12281); en 8 s, 6402 (unos 71928: en 16 bits, 6392); en 11,1 s, 34460 (34363); tras `reset()`,
  en 1 s, 8989; y otra vez a 4500 Hz, unos 4496 Hz en ventanas de 10, 16 y 22,2 s, sin vueltas perdidas. Sus packs
  (`Gui`, `SQLite`), sin regrabar: la zona y su bloque de RAM, en las mismas direcciones (lo dijeron los segmentos de
  las dos imágenes antes de grabar), y los dos cargan. Compiladas la S3, la C5, la C6, la P4 y la P4X; la C3 no tiene
  PCNT. Queda, sabido y escrito en el código: mientras se escribe en la flash, esa interrupción espera (no es
  `PCNT_ISR_IRAM_SAFE`); si en ese rato el PCNT llegara dos veces a 32767 —una señal de cientos de kHz—, se perdería
  una vuelta.

#### ✅ `#1023` — en las ESP32, un `Pwm.Slice` de más de unos 4900 Hz y otro de menos no pueden ir a la vez: el segundo falla con «pin N inválido»; y con la pantalla, según quién llegue antes, falla el PWM o la luz se queda sin configurar, sin avisar (abierta el 18-dic, de `#1008` · **hecha y CERRADA** el 18-dic: runtime `1c902f4`)

- **Hoy:** el LEDC de estos chips tiene UNA fuente de reloj para sus cuatro timers (la guía del IDF: *«all timers
  share one clock source»*), y cada timer, su divisor (10 bits de entero y 8 de fracción) y su resolución: frecuencias
  distintas, sí; fuentes distintas, no. El IDF no cambia la fuente mientras otro timer la usa («timer clock
  conflict»). Y con `LEDC_AUTO_CLK` —el PWM (`gpio_esp32.c`) y la luz de la pantalla de la P4 (`gui_display_dsi.c`) y
  de la S31 (`gui_display_rgb.c`)— la elige por la frecuencia, cada timer la suya: la primera de su lista que la dé,
  en las seis el XTAL (40 MHz; la C5 lo detecta al arrancar, 40 o 48), después la de 80 MHz y después el RC_FAST.
  `Pwm.Slice` va a 13 bits: hasta 4882 Hz, el XTAL; por encima, la de 80 MHz (hasta 9765 Hz). La luz (10 bits a
  5000 Hz), el XTAL. Y el `init` del PWM devuelve -1 por cualquier fallo, que `Pwm` da como «pin N inválido».
- **Medido** (18-dic, en la S31, con su imagen de `#1008`):
  - Sin GUI: el 48 a 9000 Hz y el 50 a 100 Hz, el segundo no («Pwm.Slice: pin 50 inválido»); al revés, igual («pin 48
    inválido»). Los dos por encima (9000 y 8000 Hz) o por debajo (100 y 4000), bien.
  - Tras un programa de GUI (la luz, encendida): `Pwm.Slice(48, 9000)`, «pin 48 inválido»; a 4500, bien. Reiniciada la
    placa, sin GUI: a 9000, bien.
  - Al revés, el PWM a 9000 Hz y después `Gui.Screen()`: el programa sigue, sin error, y la luz no se quedó el reloj
    (después, 9000 Hz va, y sólo puede ser si su timer no cogió el XTAL). Si la pantalla se queda oscura, sin ver; el
    aviso de la luz va al log, y en el de la placa no salió.
- Leído, sin medir: en las otras cinco ESP32, la misma lista de relojes y el mismo `LEDC_AUTO_CLK`.
- **Decidido** (Eduardo, 18-dic: *«la 1023 si»*, a lo propuesto): una fuente fija para todo el LEDC, la de 80 MHz, y
  cada timer con su divisor. Por debajo de unos 9,5 Hz `Pwm.Slice` ya no puede (antes, solo, bajaba a unos 2 Hz): el
  rango es `#1022` (🧊 V10). El mensaje («pin N inválido» también ahí), sin tocar.
- **Hecho** (18-dic, runtime `1c902f4`): `ESP32_LEDC_RELOJ`, en `hw_esp32.h` (el APB en la S3 y la C3, el PLL dividido
  en las otras cuatro), en el PWM y en la luz de la P4 y de la S31. La S31, grabada (lo que se le pidió con la
  propuesta: el arreglo y grabarla) y medida con el cable: el 48 a 9000 Hz y el 50 a 100, y al revés, los dos (el 48,
  9010 y 8983 flancos en 1 s); 9000 y 8000, y 100 y 4000, también. A 10 Hz, 20 flancos en 2 s; a 100, 100 en 1 s y
  500 en 5; a 9765, 9757 en 1 s; a 9766, ya fuera del rango, 9850, sin error (`#1022`); a 9, el error. La pantalla
  primero y el PWM a 9000 después: 8980 (antes, «pin 48 inválido»). El PWM primero y la pantalla después, recién
  arrancada la placa: sin error, y el PWM igual (9008 y 8992). Al pasar de 10 a 100 Hz en el mismo timer, el
  primer segundo dio 91: lo probable, que el periodo de 10 Hz en curso acaba antes de que entre el divisor nuevo,
  como el nivel de la Pico en `#1021`; recién creado, 100 en 1 s.
  Sin ver: la luz en ese orden inverso, que se queda como esté hasta el siguiente reinicio (se lo pido a Eduardo); y
  la P4, compilada (con la S3, la C3, la C5, la C6 y la P4X): su luz, con la imagen que se le grabe.

#### 🧊 `#1024` — en las ESP32, el cuarto `Pwm.Slice` comparte el timer del primero: al crearlo, y con su `setFreq`, la frecuencia del primero cambia, sin avisar (abierta el 18-dic, de `#1023` · 🧊 **para V10**)

- **Hoy:** el LEDC tiene cuatro timers (una frecuencia cada uno) y seis u ocho canales (un pin cada uno). El PWM
  (`gpio_esp32.c`) deja el timer 1 para la luz de la pantalla (en todas, aunque sólo la P4 y la S31 la llevan por el
  LEDC) y reparte los otros tres por turno (`idx % 3`): el cuarto `Pwm.Slice` cae en el timer del primero (y en la
  S3, la P4 y la S31, que dan seis, el quinto en el del segundo y el sexto en el del tercero). Al crearlo, su
  frecuencia pasa al timer, y con ella al otro pin. La referencia (§14.7) cuenta el modelo de la Pico —los dos pines
  de un slice comparten frecuencia, y el pin dice su slice—; del de las ESP32, nada.
- **Medido** (18-dic, en la S31, con el cable de `#1008`; los cuatro por debajo de 4882 Hz, fuera de `#1023`): el 48
  a 1000 Hz, 1002 flancos en 1 s; con el 50 a 2000 y el 51 a 3000, el 48, 1008; con el 52 a 4000, el 48, 4028; y
  `setFreq(250)` en el del 52: el 48, 250. Ningún error.
- Leído, sin medir: en la Nucleo, el PC7 y el PC8 van en el TIM3 (`gpio_stm32.c`, `s_pwm_map`), y el `init` del
  segundo reconfigura el TIM3 entero: lo mismo, por hardware, sin que lo diga nada. En la Pico, los dos pines de un
  slice, igual, y eso sí lo dice la referencia.
- **Decidido** (Eduardo, 18-dic): *«el tema debería ir así. Primero creo un timer, se pueden crear los que hayan.
  Depues creo un PWM y le paso un timer que haya creado previamente. Así un timer lo puede utilizar varios PWM sin
  limitaciones.»* Y después: *«Dejalo para V10»*. Queda por decidir allí cómo va en la Pico y en la STM32, donde el
  pin decide su timer, y qué hace el `Pwm.Slice(pin, freqHz)` de hoy. Hasta entonces, en V9 se queda como está: en
  una ESP32, el cuarto `Pwm.Slice` cambia la frecuencia del primero, y en la Nucleo el PC8 la del PC7, sin avisar.
- **Documentado** (Eduardo, 18-dic: *«OK, lo documentamos y ya lo arreglaremos»*): en la referencia (§14.7, en los
  dos idiomas), que los PWM de un mismo timer comparten la frecuencia, y cuáles van juntos en cada familia (en el
  RP2350, con lo leído en `#1020`); y en `PENDIENTES.md`, en lo de V10 que conviene saber al programar hoy.

#### ✅ `#1025` — un pack con código nativo hecho con `bp build` o con «Construir» lleva el nativo dos veces, fundido en su `.mod` y suelto en un `.mdn`: en la placa se carga dos veces, y el log dice que no engancha (abierta el 19-dic, en las pruebas finales · **hecha y CERRADA** el 19-dic: toolchain `ccb8005`, runtime `18dff74`; vista en la Metro y en la P4X)

- **Visto** (19-dic, al rehacer el `SQLite.pack` de la 9.0): con `./bp build bpstdlib/sqlite/SQLite.bpbuild` (lleva
  `"aot": {"enabled": true}`), el pack pesaba 1 122 304 B; con la receta de su LEEME (el compilador con `--project`,
  que no da el paso del AOT, y los `.mdn` de `nativo/` copiados a `out/`), 1 114 112: el mismo `SQLite.mod`, sin la
  sección `native`, y los dos `.mdn` sueltos, como el de la 8.5. El publicado se hacía con la receta.
- **Por qué:** desde el 25-ago, el nativo de una aplicación va fundido en su `.mod` (la sección `native`); para un
  pack, `AotBuild` escribía además los `.mdn` sueltos, con su sufijo. `bp build` y «Construir» dan el paso del AOT,
  y el pack llevaba las dos cosas.
- **En la placa** (leído en el código): `loader.c` carga la sección `native` del `.mod`; y luego el RUN
  (`bpvm_mdn_escanear`, sin mirar si ese módulo ya tiene sus thunks) carga encima el `.mdn` del pack. `aot_registry`
  los sobrescribe (`nuevos=0`), y el log dice que «NO engancho NI UN thunk», que es falso: el nativo va. Se pierde la
  copia de la arena (3–4 KB).
- **Decidido** (Eduardo, 19-dic): *«A mi modo de ver los .mdn del pack sobran, los nativos en el .mod es lo que
  pensamos. […] Para v9 lo que haría es quitar los .mdn del pack.»* Y a lo propuesto, *«OK»*: (1) en los packs, el
  nativo, sólo dentro del `.mod`, y los `.mdn.<SUF>` que queden de antes se retiran; (2) un `.mdn` suelto en `out/`
  es un error que dice qué hacer; (3) un pack con `native` de pack (sin su nativo, lanzan) al que le falta el de una
  familia —sin su compilador cruzado, o un módulo que no compila— no se construye; (4) SQLite, con `bp build`, y sin
  los `.mdn` de `nativo/`; (5) la red mira los bloques de dentro de los `.mod`; y (6) la placa, sin cambios: sigue
  leyendo los `.mdn` sueltos de los packs de antes. Lo de dejar en cada `.mod`, al grabar, sólo el nativo de su
  micro, a V10: `#1027`.
- **Hecho** (19-dic). Toolchain `ccb8005`: (1), (2) y (3), en `AotBuild` y `PackStep`; `PackAot`, al día; y sus
  pruebas (`PackStepTest`, y los casos 4 y 7 de `AotDeBpSmoke`): el compilador, 509 pruebas, 0 fallos;
  `AotDeBpSmoke` y `AotRiscvPicSmoke`, TODO OK. Runtime `18dff74`: los dos `.mdn` de SQLite, datos de `test-mdnscan` y
  `test-modhdr` (`test/fixtures/mdn/`, los mismos bytes); las dos, en verde. Y aquí: (4), el `SQLite.pack` con
  `bp build` (1 114 112 B: su `SQLite.mod` con los dos nativos dentro, el de ARM y el de RISC-V, `Orm.mod`, los dos
  `.npk` y el manifiesto) y su LEEME; (5), `packs_abi.py` (6 nativos, 0 problemas: mira también los `.mdn`
  versionados del runtime); y la referencia (§15.4 y §17.1), en los dos idiomas.
- **Vista en dos placas** (19-dic, el ZIP de prueba nuevo, con los packs de sus guiones): `SqlDemo`, en la Metro (ARM)
  y en la P4X (RISC-V), la misma salida que en el micro simulado, sus 25 líneas; y en el log de las dos, «[mdn] 1
  bloque(s) nativo(s) desde el propio .mod», sin el falso «NO enganchó». El `SQLite.pack`, de 1 114 112 B, podado al
  grabarlo: 450 560 en la Metro y 565 248 en la P4X.

#### ✅ `#1026` — con la flash llena, borrar un fichero colgó la Nucleo: una aserción de littlefs (`lfs.c:263`); y en la STM32, una aserción de la C deja la placa colgada, sin reiniciarse ni decir nada (abierta el 19-dic, en las pruebas finales · **hecha y CERRADA** el 19-dic: runtime `ced2fca`; vista en la Nucleo y en la Pico 2)

- **Visto** (19-dic, la tanda de 45 en la Nucleo, con la imagen del ZIP de la 9.0): `ListDirGrande` DIFIERE (su
  `IOError` al escribir el fichero 194: el FS, lleno), y después `DosBarras` y `ModuloPrincipal`, ERROR («PUT sin
  respuesta»): la placa, colgada.
- **Por SWD, sin reiniciarla:** el PC, en el `_exit` de `syscalls.c` (un `while (1) {}`); la pila: `abort` ←
  `__assert_func` (`lfs.c:263`, en `lfs_bd_prog`: «pcache->block == ((lfs_block_t)-1)») ← el commit y la
  compactación de littlefs ← `lfs_remove` ← el DEL del cable (`repl_del`). La imagen, la del ZIP, byte a byte; la
  caché de programación de littlefs, a medias (el bloque 9), y su lookahead, vacío: el FS, lleno. Con un reset por el
  pin, HELLO 9.0 y el FS al 100 %; en el log, la `IOError` de la prueba, y de la aserción, nada.
- **Por qué:** un fallo de littlefs 2.11 (su issue #760, abierta desde 2022; para su mantenedor, «a known but low
  priority issue»). Con el FS lleno, un directorio que se tiene que partir no encuentra bloque, la compactación que
  intenta en su lugar no cabe, y `lfs_dir_compact` devuelve NOSPC con su caché de programación a medio escribir; el
  commit siguiente, a otro bloque, salta en la aserción. Lo arregla su PR #1257 (del 14-dic, sin revisar ni
  publicar): soltar esa caché antes de devolver el error. Reproducido en el PC con la geometría de la Nucleo: con 40
  a 50 ficheros de 3000 B en `/app`, la aserción; con el parche, nada se pierde.
- **Y dos más, vistos al analizarlo:** (1) a un fichero nuevo que no cabe, littlefs no le dice NOSPC sino
  NAMETOOLONG (en `lfs_file_opencfg`), y la placa contestaba «nombre demasiado largo» con el FS lleno; y (2) en la
  STM32, una aserción de la C (`__assert_func` de newlib → `abort` → `_exit`, un bucle) deja la placa colgada: sin el
  perro, sin reinicio y sin una línea en el log, al revés que un HardFault (V8). En la Pico, la del SDK la escribe por
  el cable y acaba en un HardFault: el log dice «HardFault», no la aserción. (Las ESP32: pánico y reinicio, con su
  causa en el log.)
- **Decidido** (Eduardo, 19-dic, a lo propuesto: *«OK al parche de 1026»*): (a) el parche del PR #1257 en nuestra
  copia de littlefs, marcado y anotado en su README; (b) en `fs_lfs.c`, un NAMETOOLONG al crear un fichero cuyo
  nombre cabe es «sin espacio»; (c) en la STM32, la aserción, al camino fatal (el perro, la aserción en el log y el
  reinicio), y en la Pico, la aserción en el log; y (d) sus pruebas: la del PC, en la red; `prueba.fallo=2`; y en la
  Nucleo, con la imagen nueva, la misma tanda. Y lo que eso trae: imágenes nuevas, un ZIP de prueba nuevo y las
  pruebas finales otra vez (Eduardo: *«las pruebas yo las detendría»*).
- **Hecho** (19-dic), runtime `ced2fca`: (a) las diez líneas del PR, cada una con `// V9 #1026: el PR #1257`, y
  la nota en `third_party/README.md`; (b) `abrir_creando`, en las cinco aperturas de `fs_lfs.c` que crean; (c)
  `__assert_func` y `abort` en `platform_stm32.c`, para los dos proyectos (el `_exit` de `syscalls.c` no se toca: lo
  genera CubeIDE), y `__assert_func` en la Pico, por su `bpvm_pico_panic`; `prueba.fallo=2`, en la STM32 y en la
  Pico; y (d) `test-lfslleno`, en la red: A, littlefs con la geometría de la Nucleo, de 40 a 50 ficheros; B, la
  fachada (el camino del DEL de la placa) y el motivo: 60 «ok». Los controles: con el `lfs.c` de antes, la aserción
  mata el proceso; con el `fs_lfs.c` de antes, los seis motivos, NAME_TOO_LONG. Las demás pruebas del FS, en verde
  (con la inyección de fallos de littlefs: todos los cortes y los bloques malos). La Pico y la Nucleo compilan, y en
  sus ELF, `__assert_func` es el nuestro.
- **Vista en las placas** (19-dic, con las imágenes y el ZIP de prueba nuevos). **La Nucleo**, con el FS al 100 % (lo
  que dejó el cuelgue): borrar un fichero, bien (0,27 s); y `prueba.fallo=2`: la aserción en el log, el reinicio
  («fallo fatal») y el arranque siguiente sin autorun; quitada la clave, el RUN, bien. Después, sus `ldg` y `ldp`,
  borrados (Eduardo: *«Sí, borra ldg y ldp»*), y la tanda, en dos mitades (lo pidió Eduardo), sin un ERROR:
  `DosBarras` y `ModuloPrincipal`, bien, y `ListDirGrande` DIFIERE, con su `IOError` («No more free space»): no
  cabe. Pide 20 bloques libres de 8 KB y quedan 13 (las pruebas se quedan en `/app`); en el PC, con su geometría,
  con 12 o 13 libres escribe 194 ficheros, como la placa. Y con el FS lleno, la tanda borró los ficheros de cada
  prueba, y yo los 194 de `ldg`, sin un fallo: la placa, sin reiniciarse en toda la tarde. En la DK2, la otra
  STM32, `ListDirGrande`, idéntica. **La Pico 2:** `prueba.fallo=2`, «PANIC: assert prueba.fallo=2 (repl_v1.c:544,
  pico_run_antes)» en el log, el perro la reinicia (~4 s, «fallo fatal») y arranca sin autorun; detrás del PANIC,
  «FALLO HardFault … HFSR=80000000»: el `bkpt` con el que acaba su pánico (`#447`).

#### 🧊 `#1027` — al grabar un pack, cada `.mod` lleva los nativos de todas sus familias, y en la placa sólo sirve el de su micro (abierta el 19-dic, de `#1025` · 🧊 **para V10**)

- **Hoy** (desde `#1025`): el nativo de un pack va dentro de su `.mod`, un bloque por familia (en el `SQLite.mod`, el
  de ARM, 3276 B, y el de RISC-V, 4176). Al grabar, `PackBurn` poda los `.npk` de las otras familias, pero los `.mod`
  van enteros: en la placa, el bloque de la otra ISA ocupa flash y no sirve.
- **Decidido** (Eduardo, 19-dic): *«¿Se podría dejar dentro de cada .mod solamente el nativo que corresponde al micro
  a la hora de grabar el pack? Si se podría pero es una mejora que estaría pendiente y ahora no vamos a hacer.»*
- **Y en el log** (la DK2, 19-dic, con `log=1`): al cargar el `SQLite.mod`, el bloque de la otra ISA sale como «MDN:
  arch mismatch .mdn=243 firmware=40 — RECHAZADO», junto a «1 bloque(s) nativo(s) desde el propio .mod»; sin
  `log=1` (la Metro y la P4X), sólo la segunda. Con el bloque de su micro solo, no saldría.

#### ✅ `#1009` — `App.mainModule()` en la VM-C, con la ruta de Windows que le pasa `bp run --c`, da la ruta en vez del nombre (abierta el 17-dic, de `#1005` · **hecha y CERRADA** el 18-dic: toolchain `06b10cb`, runtime `2f21f19`)

- **Hoy:** busca sólo la última `/` y corta en el primer `.`, a 63 caracteres (`builtins.c:2018`). Con `bp run --c`,
  que le pasa una ruta de Windows, da «C:\Users\…» cortado; la VM Java, el nombre del módulo. Rompe la paridad de un
  programa (o una prueba) que lo imprima.
- **Y en las dos** (visto el 17-dic): las dos cortan en el primer `.`, y el `.mod` de un programa con `library` lleva
  el nombre entero (`com.ejemplo.Otro.mod`): las dos dan «com».
- **Hecho cuando:** el nombre tras la última `/` o `\`, sin su `.mod` (y nada más), en las dos VMs; con su prueba, con
  `library` y sin ella.
- **Decidido** (Eduardo, 18-dic, a lo propuesto: *«OK»*): eso, y en la VM-C sin el búfer de 64 bytes (visto al
  analizarla: un nombre con `library` de más de 63 caracteres salía cortado, callado); la prueba, en la red; y la
  referencia, en los dos idiomas.
- **Hecho** (18-dic), toolchain `06b10cb` y runtime `2f21f19`: las dos VMs, con la misma regla
  (`nombreDelPrincipal` en la Java), dan el nombre entero: `AppTest` con `bp run` y con `bp run --c`, y el de un
  programa con `library`, con ella delante. Su prueba, `test-mainmodule`, en la red: un programa sin `library` y otro
  con un nombre de 71 caracteres, en las dos VMs, con la ruta con `/` y con `\`: ocho «ok». Control: con el builtin
  de antes, tres FAIL; con la VM Java de antes, «es». La referencia (§App), en los dos idiomas. El micro simulado y
  los firmwares lo cogen al rehacerse (el simulado, antes de la red).

#### ✅ `#1010` — un resto del H8: «tipo no exportable», escrito a mano en español en el compilador (abierta el 17-dic, de `#1005` · **hecha y CERRADA** el 18-dic: toolchain `470bd6d`)

- **Hoy:** `ModuleInterface.java` (sus líneas 425, 449, 561, 660, 710, 730, 1111 y 1115) escribe «tipo no exportable»
  a pelo: en inglés, la línea «-- left out of the interface (1): …» sale mezclada.
- **Hecho cuando:** sus textos, en los recursos del compilador, en los dos idiomas; y la cita de `docs/en/manual.html`
  («the reason still comes out in Spanish»), al día.
- **Decidido** (Eduardo, 18-dic, a lo propuesto: *«OK a #1010»*): todas las razones, no sólo «tipo no exportable»; en
  español, el texto de antes; el miembro, código, sin traducir.
- **Hecho** (18-dic), toolchain `470bd6d`: las razones de «-- omitidas en interfaz» —eran seis frases a mano: «tipo no
  exportable», «sin AST literal accesible», «valor no es literal», «constructor (sobrecarga)», «retorno tipo no
  exportable» y «(se exporta sin firma: …)»—, en los recursos de la interfaz (`Interfaz.properties`), en los dos
  idiomas. El `<error>` que mira el compilador para dar el error (`#458`) sale del tipo, no de la frase: sigue en
  los dos. Su prueba, `InterfazFueraTest`, con el ejemplo del manual, en los dos idiomas (control: sin el tipo en la
  frase inglesa, falla). En el manual (§10.6, en los dos idiomas), la línea de hoy, sin «the reason still comes out
  in Spanish»; lo demás de ese párrafo, que está desfasado, con `#1015`.

#### ✅ `#1011` — los textos de ayuda de las herramientas, al día: el `--help` del compilador habla de `.bpi` y `bp help` no nombra los puertos de Linux (abierta el 17-dic, de `#1005` · **hecha y CERRADA** el 18-dic: toolchain `01fd26d`)

- **Hoy:** el `--help` del compilador dice que `--compile` deja «el .mod, su .dbg y su .bpi», que `--interface` escribe
  la interfaz (.bpi) y ofrece `--prune-bpi`; no escribe `.bpi` desde V6 (probado el 17-dic: `--compile` deja el `.mod`
  y el `.dbg`; `--interface`, nada: la interfaz, en memoria). Y `bp help` dice `--placa=<COM22 |
  IP …>` y `bp placa <COM22 | IP | sim>`, sin `ttyUSB0` (`#921`), que sí dice el error de `bp placa`.
- **Hecho cuando:** los dos textos, al día en los dos idiomas.
- **Decidido** (Eduardo, 18-dic, a lo propuesto: *«OK»*): `--compile` y `--interface`, con lo que hacen hoy;
  `--prune-bpi`, que no hace nada desde V6, fuera de la ayuda, y si se usa, un aviso, no un error; el parámetro
  interno del compilador, igual. Y en `bp help`, los puertos como los dice el error de `bp placa`.
- **Hecho** (18-dic), toolchain `01fd26d`: en el `--help` del compilador, en los dos idiomas, `--compile` deja «el .mod
  y su .dbg», y `--interface` es «sólo la pasada de interfaz: sin código y sin escribir nada» (como en la referencia,
  §16.1); `--prune-bpi`, fuera, y quien lo use lee «aviso: --prune-bpi no hace nada: el compilador no escribe .bpi
  desde V6», y compila igual. También fuera de `compat/stdlib_pack.sh`, de `packs/README.md` y del comentario de
  `bpstdlib/Stdlib.bpbuild` (y en los dos, de paso, el IDE con su nombre en español: *Proyecto → Construir
  proyecto*). En `bp help`, en los dos idiomas, «COM22 —en Linux, ttyUSB0—» en `bp run --placa` y en las dos líneas
  de `bp placa`.

#### ✅ `#1004` — ¿`check-jc`, el corpus escrito en JC, también a la red? (abierta el 13-dic · la pregunta, del 12-dic, al meter en la red los casos de C#, `#991`; hasta hoy, sólo en la conversación · **decidida** el 15-dic: sí, Eduardo, a lo propuesto, *«Seguimos con 1004»* · **hecha y CERRADA** el mismo día)

- **Hoy:** la red no lo corre (`compat.sh`, desde V8: «JC es un experimento de V8, y lo que se sube al final se
  decide al final»); se corre a mano, en unos 13 minutos. En `#990` dio 238 PASS y sus 2 SKIP declarados. Propuesto
  (12-dic): meterlo, como los casos de C#.
- **Hecho cuando:** decidido; y, si es que sí, en la red y en verde.
- **Hecho** (15-dic): `check_jc`, un frente más del grupo C de `compat.sh check` (`16-jc`, «en JC»), detrás del
  corpus en inglés: las dos pasadas del C, una detrás de otra, y nunca tres del corpus a la vez. Lo suyo, en el
  `$caso` de cada sample (`srcjc/`, `pjc.bpbuild`), en la `$WORK` del grupo. Y en `check-serie`, detrás de C#.
- **Medido:** la red, VERDE en 28:01 (antes, 25:37, y `check-jc` a mano, unos 13 min más): el A, 22:17; el B, 12:52; el
  C, 24:35, con el JC dentro (14:32). En JC, 242 PASS y sus 2 SKIP declarados (`ForStep` y `ContinueFor`).

#### 🧊 `#1003` — dos órdenes a la vez a la placa chocan (dos refrescos simultáneos, la mitad de las veces): que el IDE las ponga en fila (de `#868`, cerrada el 22-nov con esto «a la vista, sin decidir» · 🧊 **para V10**, 13-dic: una mejora; el que pierde ya lo sabe)

- **Hoy:** el IDE manda cada acción desde su hilo, y la placa atiende un listado o una transferencia cada vez. El que
  pierde lo sabe («… basta con repetirlo»), y a la IA se le pide una cada vez. Ponerlas en fila cambia cómo conviven
  el programa en marcha y su «parar».

#### 🧊 `#1002` — los datos de un formulario, que se refrescan solos, como el *binding* de Swing (idea de Eduardo, 11-dic · 🧊 **para V10** · registrada el 13-dic: hasta entonces, sólo en `V10_IDEAS.md`)

- Su texto, y lo que habrá que estudiar, en `V10_IDEAS.md` §E3.

#### 🧊 `#1001` — los formularios en varios idiomas (idea de Eduardo, 11-dic · 🧊 **para V10** · registrada el 13-dic: hasta entonces, sólo en `V10_IDEAS.md`)

- Su texto, y lo que habrá que decidir, en `V10_IDEAS.md` §E2.

#### ✅ `#1000` — las UART del micro no se pueden usar todas: la P4 tiene seis —la 0, el cable del IDE— y un programa sólo puede usar la 1 y la 2; y, por mirar, lo mismo con los demás buses y dispositivos de cada placa (abierta el 13-dic · de V8, sin número, «más puertos serie en las ESP32»: decidido el 2-oct, a V9 el 7-nov, archivado sin número el 6-dic · Eduardo: *«este tema se arregla en V9»* · **el paso 1, el número, hecho** el mismo día: `6b52bf9` de `runtime` y `180f630` de `toolchain` · **del paso 2, usarlas todas, la parte 1, hecha**: una abierta, «ocupada», en las dos VMs del PC, `6765da3` de `runtime` y `b3a6ad0` de `toolchain` · **y la parte 2**, la VM-C de las placas: la del sistema, «ocupada», y la que el micro no abre, su error, `b18eb25` de `runtime` y `9debc42` de `toolchain` · **y de la parte 3, cada familia, las ESP32**: todas las del micro, y el RS-485 que el micro no da, su error, `16a54a3` de `runtime` y `ff1187a` de `toolchain`, vistas en la S31 y la P4 · **la Pico 2**, probada en la placa, sin cambios · **y las STM32**, `02bc5e4` de `runtime`, y el I2C6 de la DK2, `f9ae9c6`: **CERRADA** el 13-dic, Eduardo: *«cierra #1000»*; lo que queda, en `#990` y en `#939`)

- **Lo visto** (13-dic, en el código y en los `soc_caps.h` del IDF 6.1). En las ESP32, la 0 es el cable del IDE, y de
  las demás el código de la familia sólo da la 1 y la 2 (`esp32/common/gpio_esp32.c`: la lista de los buses corta en
  la 2, `esp32_uart_port` sólo traduce la 1 y la 2, y los pines de cada una se guardan en tablas de 3). Se escribió
  para la S3, que tiene tres, y se adaptó a las que tienen menos (`#465`), no a las que tienen más:

  | micro | sus UART | un programa, hoy | sin poder usar |
  |---|---|---|---|
  | P4 | 5, y 1 de bajo consumo | la 1 y la 2 | la 3, la 4 y la de bajo consumo |
  | S31 | 4, y 1 de bajo consumo | la 1 y la 2 | la 3 y la de bajo consumo |
  | C5 y C6 | 2, y 1 de bajo consumo | la 1 | la de bajo consumo |
  | S3 | 3 | la 1 y la 2 | — |
  | C3 | 2 | la 1 | — |

  La de bajo consumo va por los pines de ese dominio: fijos en la C5 y la C6 (TX 5, RX 4); en la P4 (14 y 15, de
  serie) y en la S31 (6 y 7, los del RS-485 de la placa), por su matriz de pines de bajo consumo. Lleva otro reloj, y
  va más despacio.
- **Un fallo vecino** (13-dic, leído en el código, sin probar en placa): en las STM32 y en la Pico, lo que llega por
  una UART va a una de dos ranuras (`src/uart.c`, `BPVM_UART_RX_SLOTS`). La Nucleo da cuatro UART (de la 2 a la 5) y
  la DK2, cinco (de la 2 a la 6): la tercera que se abre no consigue ranura y no recibe nada, y el programa no se
  entera; sólo lo dice el log, apagado por defecto. En la Pico, igual con una `PioUART` abierta antes que sus dos UART
  (en el otro orden, la `PioUART` da su error).
- **Decidido** (Eduardo, 13-dic): *«Las UARTs, a ver hemos creado una ficha para cada placa donde se hace un recuento
  del número de periféricos: I2C, SPI, Pines, y UARTs. Si tenemos 4 UARTs, se han de poder utilizar todas, y lo mismo
  con el resto de puertos y dispositivos. Esta versión V9 trataba precisamente de eso, de poder utilizar los
  dispositivos y mejorar los drivers, así que este tema se arregla en V9.»* La ficha de cada placa es
  `docs/PLACAS.md`, que sale de lo que contesta la placa (en la P4, «UART 1, 2»).
- **El orden** (Eduardo, 13-dic): *«Lo primero, el número de UARTs de cada micro ha de ser el correcto, para todos los
  que tenemos hoy en día. Segundo, todas las UARTs deben estar operativas, y si un puerto ya está en uso o reservado se
  ha de indicar con un error que está ocupado y no se deja utilizar ( la UART 0 de los ESP32 ). Después viene el resto
  que tenemos pendiente.»* Y por pasos: *«primero que se informe correctamente del número de UARTs. El segundo punto
  que es la utilización de las UARTs es cuando deben salir si está ocupada o no.»*
- **La fuente, la de cada fabricante** (Eduardo: *«Mira si el IDF informa de las UARTs que dispone el micro y si es así
  lo utilizamos como la fuente fiable»*): en las ESP32, el `uart_port_t` del IDF (`UART_NUM_MAX`, el `SOC_UART_NUM` de
  su `soc_caps.h`): las normales desde la 0, y detrás la de bajo consumo (`LP_UART_NUM_0`); en las STM32, el CMSIS de
  cada chip (`stm32u575xx.h`, `stm32u5g9xx.h`); en la RP2350, el SDK de la Pico (`NUM_UARTS`, en
  `hardware/platform_defs.h`).
- **El censo** (13-dic, de esas fuentes y del código de cada familia):

  | micro (placas) | las del micro | la del sistema | `uarts()`, antes |
  |---|---|---|---|
  | RP2350 (Pico 2, Metro) | 0, 1 | — (el cable es el USB) | 0, 1 |
  | S3 | 0, 1, 2 | 0, el cable del IDE | 1, 2 |
  | C3 | 0, 1 | 0, la consola del IDF (el cable es el USB) | 1 |
  | C5 y C6 | 0, 1, y la 2, de bajo consumo | 0, la consola del IDF (el cable es el USB) | 1 |
  | P4 (Function-EV, Waveshare) | de la 0 a la 4, y la 5, de bajo consumo | 0, el cable del IDE | 1, 2 |
  | P4X | de la 0 a la 4, y la 5, de bajo consumo | — (el cable es el USB, y sin consola) | 1, 2 |
  | S31 | de la 0 a la 3, y la 4, de bajo consumo | 0, el cable del IDE | 1, 2 |
  | U575 (Nucleo) | USART1 a USART3, UART4, UART5, y la 6, la LPUART1 | 1, el cable (el VCP del ST-LINK) | de la 2 a la 5 |
  | U5G9 (DK2) | USART1 a USART3, UART4, UART5, USART6, y la 7, la LPUART1 | 1, el cable (el VCP del ST-LINK) | de la 2 a la 6 |

- **Decidido también** (Eduardo, 13-dic): la LPUART1 de las STM32, detrás de las normales, como numera el IDF la de
  bajo consumo; y `Machine.uarts()` da todas las del micro, también la del sistema (*«Es la opción A, lo único es que
  basta con que el aviso indique 'busy'. Pero lo mismo pasaría si intentamos abrir una UART ya abierta.»*): abrir la
  del sistema, o una que ya está abierta, da el mismo error, que está ocupada.
- **El paso 1, el número: hecho** (13-dic, `6b52bf9` de `runtime` y `180f630` de `toolchain`). La lista de cada familia
  sale de esas fuentes —en las ESP32, de la 0 a `UART_NUM_MAX`; en las STM32, las del CMSIS, la LPUART1 detrás; en la
  Pico, un `_Static_assert` con las del SDK—, y la dan `Machine.uarts()` y el INFO (`uartIds`). El Info de la placa,
  en el IDE, en `bp placa info` y en el `placa_info` de la IA, dice cuántas y cuáles (Eduardo: *«Y el Info ha de
  informar correctamente del número de UARTs»*): «UART        : 6 (0, 1, 2, 3, 4, 5)». Compilan las 7 imágenes de las
  ESP32, las 2 de las STM32 y la de la Pico. En placa, grabadas con el OK de Eduardo: la S31, `uarts() = [0, 1, 2, 3,
  4]`, y la P4 Waveshare, `[0, 1, 2, 3, 4, 5]`; las dos, con sus packs sin realojar, y la P4, con su GUI
  (`GuiStartDemo`). A la P4 se le quitó el arranque de `Estacion` (Eduardo: *«Puedes quitar estación, es un programa de
  demo»*): borrado `/sys/auto.txt`, que decía `/app/Estacion.mod`; el programa y su base siguen en la placa. Las demás
  placas, con su lote.
- **Mientras tanto** (hasta el paso 2): una UART de las nuevas (la 0, la 3, la 4, la de bajo consumo, la USART1, la
  LPUART1) se abre sin error y no toca el micro: `write` y `read` dan -1 (visto en la S31, con la 3). Y en
  `docs/PLACAS.md`, la fila de la S31, al día; la de la P4 Waveshare, la del 25-nov («1, 2»): con la imagen nueva habla
  inglés y `PinesPlaca` pierde los pines del sistema (`#929`); las demás, hasta su lote.
- **El paso 2, usarlas todas: analizado** (13-dic, sin tocar código; Eduardo: *«Si»*):
  - **«Ocupada», lo primero.** Hoy la del sistema no se mira: la 0 de la S31 se abre sin error y no hace nada, porque
    la familia no la traduce; en cuanto la abra, un programa cortaría el cable del IDE. Un solo error, «la UART 0 está
    ocupada» (`uart.ocupada`, 70031), para la del sistema y para una ya abierta, en las dos VMs.
  - **La del sistema, la de cada imagen al compilarse:** el cable (S3, P4, S31), la consola del IDF (C3, C5, C6), la
    USART1 (STM32); en la P4X, la Pico y el PC, ninguna.
  - **Lo que falta en cada familia.** ESP32: la 0 de la P4X, la 3 y la 4 (sus tablas son de 3) y la de bajo consumo,
    con sus límites —en la C5 y la C6, los pines 5 y 4; en la P4 y la S31, sus pines de bajo consumo (16 y 8); sólo
    el modo normal, sin RS-485 (lo dice el IDF); su FIFO, de 16; su reloj—. STM32: la LPUART1 —su reloj (con PCLK3 a
    160 MHz y sin divisor, no baja de unos 39 kbaud: los 9600 no salen), la AF8, `LPUART1_IRQn` y sus pines en
    `scripts/placas/buses.json`—; en la Nucleo, CubeMX la deja iniciada en PA2 y PA3, y nadie la usa. RP2350: nada.
  - **Tres fallos vecinos, a la vez** (si no, el paso 2 abriría otros): el micro que dice que no al abrirla (el
    `init` de cada familia es `void`: el IDF y el HAL lo dicen y nadie lo mira); las ranuras de recepción de las STM32
    y la Pico (una por cada UART del micro; las `PioUART`, de las que sobren, con su error); y los pines que no valen
    en las STM32 (ya pasa hoy), con la tabla de `#990`, justo después.
  - **El orden:** las dos VMs del PC; la VM-C de las placas; cada familia; y en placa, una de cada familia, con un
    cable de TX a RX. Luego, el paso 2 de `#990` (`open`, `close`, `isOpen`, `configure`): su «ya está abierta» será
    «ocupada». Y que `PinesPlaca` diga cuál es la del sistema. Después, «el resto»: los demás buses y dispositivos.
- **Decidido** (Eduardo, 13-dic): una UART abierta da «ocupada» también con los mismos pines (hasta hoy, `#940`, la
  reconfiguraba): *«Son 2 objetos diferentes y el programador se pensará que está utilizando 2 puertos diferentes y es
  falso.»* Para cambiarle la velocidad, `configure()` (`#990`). Un objeto cuyo constructor falla no suelta la de otro:
  su destructor sólo suelta lo que tomó (`tomado_`, `#668`).
- **Los pines de la UART 0 de las ESP32** (Eduardo, 13-dic: *«No se si realmente se pueden cambiar o son fijos»*): se
  pueden cambiar. En el IDF, cada UART normal, la 0 también, va por la matriz a cualquier pin; los de por defecto son
  los de su IOMUX, el camino directo: la 0, en la S3 43 y 44 (TX, RX), en la C3 21 y 20, en la C5 11 y 12, en la C6
  16 y 17, en la P4 37 y 38, en la S31 58 y 59; la 1, en la S3 17 y 18, en la P4 10 y 11; las demás, ninguno. Fijos,
  sólo los de la de bajo consumo de la C5 y la C6. En la P4X, la 0, libre en cualquier pin (en los suyos, la ROM
  escribe al arrancar).
- **El paso 2, la parte 1, las dos VMs del PC: hecha** (13-dic, `6765da3` de `runtime` y `b3a6ad0` de `toolchain`).
  Una UART abierta, desde otro objeto o con `Uart.init`, con los mismos pines o con otros, da «la UART 1 está
  ocupada» (`uart.ocupada`, 70031) en las dos VMs. Se van la reconfiguración con los mismos pines (`#940`) y, con
  ella, lo de quitarle el modo RS-485 al reabrirla (`#958`): sigue en él. `bpvm_uart_tomar` da el código (`int32_t*
  cod`). Los dos samples del corpus, al día: `UartPines.bp` (el caso 2, los tres intentos, con `e.code`) y
  `UartRs485.bp` (el 10); `make test-placa`, con los suyos; y la referencia, en las dos lenguas. Ningún programa ni
  driver abría dos veces la misma UART: sólo estos dos samples. Probado: las dos VMs, lo mismo; `test-placa`, 100
  bien; la red, VERDE (23 min, con las cifras de la anterior: la paridad, 240; en MOD8, 230 y los 10 SKIP
  declarados; las pruebas de C, 135; C#, 63); y `check-jc`, 238 y sus 2 SKIP. Lo siguiente, la parte 2, la VM-C de
  las placas: la del sistema, «ocupada»; el `init` de cada familia, con su error; y una ranura de recepción por cada
  UART del micro.
- **El paso 2, la parte 2, la VM-C de las placas: hecha** (13-dic, `b18eb25` de `runtime` y `9debc42` de `toolchain`).
  - **La del sistema, «ocupada»** (70031), y sus pines, sin tocar. Cada imagen la dice al arrancar, en su tabla
    (`bpvm_caps_t.uart_sistema`): en las ESP32, la de su cable (lo dice su transporte: la 0 en la S3, la P4 y la S31)
    y la de la consola del IDF (la 0 en la C3, la C5 y la C6); en las STM32, la USART1.
  - **La que el micro no abre, con su error:** «la UART 1 no se ha podido abrir a 100 baudios (tx 4, rx 5)»
    (`uart.noAbre`, 70032, sólo de la VM-C), y suelta entera; el porqué del IDF o del HAL, al log. El `init` de cada
    familia dice si la abre (era `void`). En la Pico, cuyo SDK no dice que no a nada (una velocidad que su divisor no
    da, la deja en su tope, callado), se mira con su misma cuenta: de 144 baudios a unos 9,4 millones. En las STM32,
    por debajo de unos 2.400 baudios el HAL no la abre: hasta hoy, callado. Y hasta la parte 3, las que la familia
    aún no abre (la 0 de la P4X; la 3, la 4 y la de bajo consumo de las ESP32; la LPUART1) dan este error: antes, se
    abrían sin hacer nada.
  - **Una ranura de recepción por cada UART del micro** (`BPVM_UART_RX_FIJAS`): en las STM32, ocho (unos 3 KB más de
    SRAM); en la Pico, la de la 0 y la de la 1, y las cuatro `PioUART`, en las otras cuatro. Y la ranura, antes de
    encender la interrupción (un byte que llegara en medio no tenía dónde ir). Las ESP32 no usan el anillo.
  - **Probado:** `test-placa`, 111 bien (la del sistema, la que no se abre y las ranuras), y `test-boot2` y
    `test-suelta`, con el `init` nuevo; compilan las 7 imágenes de las ESP32, las 2 de las STM32 y la de la Pico; la
    red, VERDE (23 min, con las cifras de la anterior: la paridad, 240; en MOD8, 230 y los 10 SKIP declarados; las
    pruebas de C, 135; C#, 63); y la referencia, en las dos lenguas. En placa, con la parte 3. Lo siguiente, la
    parte 3: cada familia.
- **El paso 2, la parte 3, las ESP32: hecha** (13-dic, `16a54a3` de `runtime` y `ff1187a` de `toolchain`). Eduardo:
  *«Hagamos las ESP32. Primero, despues la Pico y por último las STM32. Vaya cerrando cosas»*.
  - **Todas las del micro.** El número de la UART en BP es el `uart_port_t` del IDF: las normales desde la 0 y, detrás,
    la de bajo consumo (la 2 en la C5 y la C6, la 4 en la S31, la 5 en la P4); sus tablas, de `UART_NUM_MAX`. Se
    abren ya la 0 de la P4X, la 3 de la S31 y de la P4, la 4 de la P4 y la de bajo consumo, ésta con su reloj (comparte
    campo con el de las normales, y con ése el IDF tomaría otro).
  - **La de bajo consumo, con los límites del IDF:** sólo sale por sus pines (en la C5 y la C6, los fijos, tx 5 y rx
    4; en la S31 y la P4, los de bajo consumo); con otros, «no se ha podido abrir» (70032).
  - **El RS-485 que el micro no da, con su error:** «la UART 4 no se ha podido pasar al modo RS-485»
    (`uart.rs485NoPasa`, 70033, sólo de la VM-C), y como estaba: su dirección de antes, si la tenía, y el pin nuevo,
    libre. La de bajo consumo no tiene el modo (lo dice el IDF); hasta hoy, sólo lo decía el log. El `rs485` de la
    familia dice si lo consigue (era `void`).
  - **Probado:** `test-placa`, 116 bien (el RS-485 que el micro no da); compilan las 7 imágenes; la red, VERDE
    (25 min, con las cifras de la anterior: la paridad, 240; en MOD8, 230 y los 10 SKIP declarados; las pruebas de
    C, 135; C#, 63); y la referencia, en las dos lenguas.
  - **En placa** (la S31 y la P4, grabadas con el OK del día), dos vueltas iguales:
    - La S31: `uarts()`, de la 0 a la 4; la 0, «ocupada»; la 1, la 2 y la 3 se abren; la 4 en el 48 y el 49, 70032, y
      los dos, libres; en el RS485 de la placa (el 6 y el 7), la 4 se abre y su RS-485 da 70033 (y `rs485`, `false`).
      Con datos, por el adaptador USB-RS485 del PC (COM19): la 3, en el modo RS-485, de eco, 149 líneas de 149,
      iguales; la 4 recibe 38 de 38, enteras (su reloj, el bueno). En la S31, la de bajo consumo sólo cabe en ese
      RS485: sus otros pines son el I2C 0 (el 0 y el 1) y el CAN (el 4 y el 5) de la placa.
    - La P4: `uarts()`, de la 0 a la 5; la 0, «ocupada»; de la 1 a la 4 se abren; la 5 en el 20 y el 21, 70032, y en
      el 4 y el 5, sí; su RS-485, 70033, con el 6 (la dirección) libre después; la 3, en el 4 y el 5, con el RS-485.
      Con datos, por el puente del 47 al 48 (Eduardo): de la 1 a la 4, 200 bytes de 200, iguales, en los dos sentidos;
      la 5 no llega a esos pines (70032). Y por uno entre dos de bajo consumo, el 4 y el 3 (el que se pensaba del 4 al
      5; lo encontró un barrido de pines), a 115200 y a 9600: la 5, consigo misma, 200 de 200 en los dos sentidos; y
      cruzada con la 3, que tiene otro reloj, la 5 manda y la 3 lee, y al revés, 200 de 200 (su reloj, el bueno).
    - De paso: un pin de la placa o de un bus que la UART no puede tomar da su error sin código (0); es de `#931`.
- **El paso 2, la parte 3, la Pico 2: probada, sin cambios** (13-dic, con la imagen de `16a54a3`, grabada con el OK
  de Eduardo; el USB-TTL del PC, el COM18, en el GP0 y el GP1, cruzado por Eduardo). Dos vueltas iguales:
  - `uarts()`, la 0 y la 1. No tiene UART del sistema (su cable es el USB): la 0 se abre. A 100 baudios y a 10
    millones, 70032, y el 0 y el 1, libres; a 9 millones, sí; a 144, sí, y a 143, no (la cuenta de la parte 2). La 1,
    en el 4 y el 5, se abre; la 0, abierta, otra vez: «ocupada» (70031).
  - Con datos, la 0 de eco contra el PC, dos pasadas: a 115200, 195 líneas de 195, iguales; a 9600, 154 de 154 y 155
    de 155.
  - De paso, un 0x00 que le llegaba al PC antes del primer eco: era la propia prueba, que, para ver si el GP0 quedaba
    libre, lo tomaba como salida, a 0 (uno cada vez, medido). Soltar la UART y abrirla 10 veces no deja nada en la
    línea.
- **El paso 2, la parte 3, las STM32: hecha** (13-dic, `02bc5e4` de `runtime`; la Nucleo y la DK2, grabadas con el
  OK de Eduardo).
  - **El fallo de CubeMX:** el HAL llama al `HAL_xxx_MspInit` global de cada instancia, y el de CubeMX ponía SUS pines
    al abrir el port esa instancia, aunque el programa pidiera otros. En la Nucleo, con la imagen de antes: con el PD5
    de un `Gpio.Pin` del programa a 0, abrir la UART 2 en el PA2 y el PA3 se lo quedaba (el PD6, unido a él, leía 1).
    **Hecho** (Eduardo, en el CubeMX de las dos: *«Activo un dispositivo de cada, y luego se pueden desactivar al
    arrancar»*): las UART del programa, fuera de CubeMX; quedan un I2C y un SPI sin llamar a su init («Do Not
    Generate Function Call»), para que se compile su HAL, y el port registra en sus handles unos MspInit vacíos
    (`USE_HAL_I2C/SPI_REGISTER_CALLBACKS`, con un `#error` si no). En la DK2, fuera también el I2C1, el SPI2 y el
    SPI3; el I2C2 (el del táctil) y el SPI1 se quedan; el HSPI1 (la memoria), como estaba (al quitar los demás se fue
    con ellos, y Eduardo eligió devolverlo). Lo que CubeMX regeneraba encima de lo escrito a mano (la base de tiempos
    en el TIM17, los manejadores de FreeRTOS) sale ya del `.ioc`, y lo escrito a mano, de sus secciones USER CODE:
    regenerar no deshace nada. Se regenera con su línea de comandos (`STM32CubeMX.exe -q`: `config load` y `project
    generate`), con CubeMX cerrado.
  - **La LPUART1** (la 6 en la Nucleo, la 7 en la DK2), abierta: su reloj, el PCLK3 entre 16 (de 2.442 a 3.333.333
    baudios), AF8 y su interrupción.
  - **Un 0xFF al abrir, como `#978` en la Pico:** con la primera imagen nueva, el eco de la UART 2 empezaba por un 255:
    el RX se conectaba después de `HAL_UART_Init`. Ahora, antes; el TX, después.
  - **El VDDIO2:** del PG2 al PG15, aislados hasta validarlo, y lo validaba el código de CubeMX sólo si un periférico
    suyo usaba un pin del G (en la Nucleo, el I2C1, en el PG13 y el PG14); en la DK2, sin sus UART, ninguno. Lo hace
    el port al encender el reloj del puerto G.
  - **El I2C, una carrera en la HAL** (de junio, `de8b23a`): en la DK2, `I2c.scan()` daba direcciones vacías (30, 23,
    8 y 10) y se saltaba el GT911 (93), que sí contestaba a la lectura de su id. Eduardo: *«Puede ser un problema de
    pull-ups?»*. No: el sondeo (0 bytes) era `HAL_I2C_Master_Transmit`, que mira el NACK sólo mientras espera el STOP;
    si a la tarea la paran más de lo que dura la dirección (a 100 kHz, unos 100 µs: la salida del print, que va por
    otra tarea), al volver el STOP ya está: dice «sí» sin mirarlo y deja el NACKF puesto, y la operación siguiente
    falla aunque el dispositivo conteste. Medido, por vuelta `isPresent(8)` (nadie), `isPresent(93)` y el id: sin
    imprimir, 0 de 500; imprimiendo, 11 «sí» del 8 en 300, y 11 «no» del 93, los 11 justo detrás de uno; el id, bien
    las 1.300 (con unas pull-ups flojas, fallaría también). **Hecho:** escribir, leer y el sondeo (`.sondeo`, `#888`),
    por la transacción del port, que mira el NACK también tras el STOP y, con un «no», espera a su STOP antes de
    limpiar (el primer intento no lo hacía: el STOP llegaba después, la siguiente lo tomaba por suyo y fallaban 499 de
    500). Después, 0 de 1.300, dos veces; la búsqueda, el 93; y el táctil, 3 pulsaciones de 3.
  - **En placa**, dos vueltas iguales:
    - La Nucleo: `uarts()`, de la 1 a la 6; la 1, «ocupada» (70031); la 2, de 2.442 a 10 millones de baudios (a 2.441
      y a 11 millones, 70032, y sus pines, libres); la 3, la 4 y la 5 se abren; la 6 (la LPUART1), de 2.442 a
      3.333.333 (a 3,4 millones, no); la 7 no existe. Con datos, por puentes de Eduardo: la UART 2 en el PD5 y el PD6,
      de eco; la 6 en el PG7 y el PG8 (el D1 y el D0 del conector Arduino), a 9600, 115200 y 3.333.333; el SPI 1 y el
      3 en el SPI_B (el PB3, el PB5 y el PB4), modos 0 y 3, a 1, 4 y 10 MHz, iguales, y sus pines, libres al cerrar.
    - La DK2: `uarts()`, de la 1 a la 7; la 1, «ocupada»; los mismos límites (la 7, la LPUART1); la 8 no existe. Con
      datos, por un puente del PC10 al PC11: la UART 3 y la 4, a 9600, 115200 y 1 millón. El I2C 2 (el del táctil):
      la búsqueda, el 93; el id del GT911, «911»; lecturas de 200 bytes, iguales. El puerto G: el PG14 y el PG9 siguen
      a su pull-up y a su pull-down.
  - **Sin probar:** una lectura I2C de más de 255 bytes de una vez (su RELOAD): en el bus del táctil, a 100 kHz, no
    cabe en los 20 ms que la fachada deja a una transacción; hace falta un dispositivo en un bus más rápido.
  - De paso: con el RX al aire (el puente en otro sitio), al abrir llegaba un byte: el pin, sin pull-up (como lo deja
    CubeMX); con algo conectado, la línea en reposo está alta. Y el error de la UART que no existe, sin código (0): es
    de `#931`.
- **Los demás buses** (Eduardo, 13-dic: *«Lo hemos estado mirando esta mañana y se han arreglado. Si quedó este pues
  se arregla.»*): quedaba el I2C6 de la DK2. **Hecho** (`f9ae9c6` de `runtime`): el U5G9 tiene seis I2C (su CMSIS) y
  la imagen daba cinco, porque la lista del port acababa en el 5; y los abría todos con la AF4, y el I2C6 sólo tiene
  la AF2. Ahora, en la lista y con su AF. `scripts/placas_buses.py`, con él y con la LPUART1 (la UART 6 de la Nucleo,
  la 7 de la DK2), rehace `buses.json` de los XML de ST que trae CubeMX; `docs/PLACAS.md`, igual hasta su lote
  (`placas_doc.py --comprobar`: al día). En la DK2 (grabada), sus dos pares son de la placa —el PD0 y el PD1, de la
  pantalla; el PF0 y el PF1, el I2C 2 del táctil—: `i2cs()` da del 1 al 6; el 6, al abrirlo, dice de quién son sus
  pines; el 7, que no existe; y el táctil sigue (la búsqueda, el 93).
- **`PLACAS.md`, con su lote** (15-dic, en la parte 7 de `#931`): la Nucleo y la DK2, leídas otra vez con su imagen
  nueva, dos vueltas iguales. Entran la UART 1 (sin pines: son los del cable, del sistema) y la LPUART1, y el I2C 6 de
  la DK2 (en el PF0 y el PF1, los del táctil, como su UART 6); lo demás, igual.
- **Visto de paso** (13-dic, en los XML de ST y en el código del port, sin probar en placa): en las dos STM32, unos
  pines llevan su bus con una AF que la imagen no pone —el I2C4, el PB6 y el PB7 con la AF5, y el PB10 y el PB11 con
  la AF3; el SPI2, el PA9, el PC1 y el PD3 con la AF3; el SPI3, el PD6 con la AF5; la USART2, el PA15 (su RX) con la
  AF3—. `PLACAS.md` no los da; y el port no mira los pines: los toma, como cualquiera que no lleve el bus, y les pone
  la AF de la imagen, que en ellos es la de otro periférico. Es «los pines que no valen en las STM32»: los de la UART,
  con la tabla del paso 2 de `#990` (la AF de cada pin); los del I2C y el SPI, con la suya, en `#939`.
- **Fuera de esta ficha, a V10:** enviar por el RMT (`#994`) y el DMA (`#993`).
- **Hecho:** los dos puntos de Eduardo, en las tres familias y en las dos VMs del PC —el número de las UART, todas las
  del micro; y todas se abren, con «ocupada» la del sistema y la que ya está abierta, y su error la que el micro no
  abre—; y de los demás buses, el I2C6. **CERRADA** el 13-dic (Eduardo: *«cierra #1000»*). Lo que queda: en `#990`,
  su paso 2 (`open`, `close`, `isOpen`, `configure` y la tabla de pines de la UART), donde «ya está abierta» será
  «ocupada», y que `PinesPlaca` diga cuál es la UART del sistema; y en `#939` (V10), la tabla de pines del I2C y del
  SPI.

#### ✅ `#991` — los 63 casos del traductor de C# no los corre ninguna red: en `#990` la red salió verde y los 63 cayeron, y se vio al correrlos a mano (abierta el 12-dic, al acabar el paso 1 de `#990` · Eduardo: *«OK, añadelos a la red»* · **hecha y CERRADA** el 13-dic, de madrugada)

- **Lo visto** (12-dic): `cs2jc --casos` (`compat/csharp/cs2jc`, H7.3 `#756`) traduce los casos de
  `compat/csharp/casos`, compara el JC con el que tienen al lado y lo ejecuta en las dos VMs; pero sólo a mano. En
  `#990`, con el compilador nuevo, la red salió verde y `CsSystem.jc` ya no compilaba: los 63, en rojo. Y, al mirarlo
  para meterlos en la red, otra cosa: `cs2jc` lanzaba las dos VMs sin `--flash-dir`, con la flash del usuario
  (`~/.basicplus/flash`, con su `/lib` y su `/app`), lo que la red no hace desde `#808`.
- **Hecho** (13-dic):
  - `compat.sh check-cs`, un frente nuevo de la red, en el grupo C (acababa en 1:40: no la alarga), y en
    `check-serie`. Compila el traductor (`dotnet build`; si no cambió nada, unos segundos) y corre los casos, con
    60 s de plazo por VM (el de 10 podría no bastar con los otros grupos corriendo). Sin el SDK de .NET, en rojo:
    una guarda que no mira no da verde. Lo que no casa sale con su porqué.
  - `cs2jc` da a cada ejecución su flash nueva y vacía (`<salida>/.flash/<módulo>.<vm>`), como `run_vm`.
- **Probado:** solo, 63 bien en 34 s, y la flash del usuario sin tocar; en rojo con un `.jc` esperado que no casa
  (deja el `.jc.nuevo` al lado), sin `dotnet` en el PATH y con el traductor que no compila. La red, verde (23:45,
  como antes): el frente C#, 63 bien en 38 s, dentro del grupo C, que acabó en 2:17.

#### ✅ `#990` — las propiedades de los dispositivos mienten: `u.baudrate := 9600` compila, la propiedad dice 9600 y la UART sigue a 115200; y una propiedad sin `set`, que la gramática dice de sólo lectura, se puede asignar (el compilador le pone uno). La UART, con el constructor aparte de abrirla, `open`, `close`, `isOpen` y `configure`, y los pines por defecto de la placa o del micro (abierta el 12-dic, al cerrar `#958` · Eduardo: *«Mira puedes hacer la propiedades de solo lectura. Y en cuanto a la clase, separar el constructor del open o el init. Lo arreglamos en V9 porque es bastante grave.»* · el paso 3, los demás dispositivos, **a V10** el 13-dic, en `#939` · **el paso 2, en cuatro partes**, el 15-dic: Eduardo, *«OK, puedes empezar»*; **las partes 1a, 1b, 1c, 2, 3 (3a, las STM32; 3b, la Pico 2; 3c, las ESP32) y 4a, hechas** el 15-dic · y, de lo decidido el mismo día, **`configure` con los búferes vacíos**, hecho · **la 4b, en las doce placas, y la prueba del cable, hechas, y CERRADA** el 16-dic)

- **Lo visto** (12-dic, en las dos VMs):
  - Con la UART abierta a 115200, `u.baudrate := 9600` compila y `print u.baudrate` dice 9600, y la UART sigue a
    115200: sólo cuenta el constructor. Igual, unas 70 propiedades de 18 clases de la stdlib y de `bpdevices` (la
    UART, el I2C, el SPI, `Gpio.Pin`, el PWM, el contador, el frecuencímetro, el ADC, el NeoPixel, el perro
    guardián…): las de la forma corta, con su `get` y su `set`. Asignar su `id` o un pin deja al objeto hablando con
    un periférico que nunca abrió.
  - La gramática dice que una propiedad sin `set` es de sólo lectura, pero el compilador (`MivmEmitter`, «3) Setter
    (custom o auto)») le pone siempre uno: sin el bloque `set`, el automático. Si su `get` devuelve un campo privado,
    `c.x := 9` compila y no hace nada; si devuelve `field`, la cambia (de 5 a 9). En los tres repositorios, sólo 3
    propiedades no tienen `set`, y `samples/StaticPropTest.bp` prueba justo ese `set` automático
    (`Counter.fmtN := 3`).
  - Por el código, sin verlo en una placa: el RP2350 y la STM32 aceptan para una UART cualquier pin, y si no la
    lleva, se queda muda sin error. El RP2350 le pone la función UART (en el pin 2, la del CTS de la UART 0), y la
    STM32, la AF7 a cualquier pin de la USART2, cuando en la U575 el PA15 es su RX con la AF3 (lo dice el código de
    CubeMX de la Nucleo).
- **Lo decidido** (Eduardo, 12-dic):
  - *«En Linux los dispositivos son archivos, y se abren y cierran igual. Sin embargo hay una función especial donde
    se puede cambiar la configuración del dispositivo. Creo que si seguimos un patrón similar lo podemos aplicar en
    casi todos los sitios.»*
  - *«El constructor de la clase, si es de hardware se ha de indicar como mínimo el número de uart, en el PC el nombre
    del puerto. El resto de parámetros ( pines, velocidad , etc) o se indican o los valores por defecto. Cuando se
    crea la clase un parámetro por defecto que indique si se abre o todavía no, por defecto se abre por
    compatibilidad con lo que ya hay. Comandos: open close isOpen configure.»*
  - *«Si, los puede dar la placa, pero también el micro. En el RP2350 y en los STM cada uart tiene como unos pines ya
    asignados pero se permiten 2 o 3 pines alternativos.»* Y, a lo que le propuse, sí: la clave `uartN=tx:N,rx:N`
    del ENV; un pin -1, «el de por defecto», y `Uart.UART.NO_PIN`, «sin ese pin» (hoy, en la referencia, «un pin
    negativo no se pide»; en los tres repositorios nadie pasa -1 a una UART); y la velocidad por defecto, 9600.
- **El diseño, en tres pasos** (uno cada vez, con la red en cada uno):
  1. **El lenguaje:** una propiedad sin `set`, de sólo lectura. Asignarla desde fuera de su clase es un error de
     compilación, también desde otro módulo (una línea aparte en el `.bpi`, `readonly prop x`, la versión 14, que
     los lectores de antes se saltan: una marca en la línea `prop` la rechazan); dentro, `this.x := v` la escribe,
     que es como la inicializa el constructor. Un `.mod` ya compilado que la asigne deja de enlazar, con un error
     que la nombra. `StaticPropTest.bp`, a cambiar.
     - **Y su forma corta, y las interfaces** (12-dic): la prueba de C# cayó entera (`CsSystem.jc` no compilaba).
       Una interfaz de C# pide a menudo una propiedad sólo para leer (`string Nombre { get; }`); JC no sabía
       escribirlo, el traductor ponía `{ get; set; }`, y la clase que la implementa sin `set` ya no casaba. Eduardo:
       *«yo haría las dos formas, con get + set , con get, con property p:int ( get y set implícitos ) y con
       property const p:int ( un get implícito ) . En JC igual que en C#»*. Así:
       - `property const x: T`, la corta de sólo lectura (un `get` implícito, y su valor inicial si lo lleva); con
         su `get` o su `set`, un error: la larga de sólo lectura es la que no lleva `set`. `const` ya era palabra
         del lenguaje.
       - En una interfaz, `property const x: T` la pide sólo para leerla: la implementa una con `set` o sin él, y
         por la interfaz no se asigna. El `set` de la que la implementa no lleva el bit «implementa» (con él, el
         cargador diría E12: la interfaz no lo tiene).
       - JC, como C#: `T x { get; }`, en una clase y en una interfaz. El traductor de C# lo escribe en las
         interfaces, y `CsSystem`, en `IEnumerator.Current`. El de BP a JC y vuelta, `property const` ⇄
         `{ get; }`; y `bp api` escribe `property const` en las de sólo lectura (las dos formas).
  2. **La UART**, en la base `Uart.UART`, para que valga en `HardUART`, `PcUART`, `PioUART` y en una propia:
     - `Uart.HardUART(id, tx := -1, rx := -1, baudrate := 9600, dataBits := 8, stopBits := 1, parity := …,
       open := true)`; `modPcUart.PcUART(portName, baudrate := 9600, …, open := true)`; y
       `modPio.PioUART(pio, tx, rx, baudrate := 9600, …, open := true)`, con los pines siempre: la PIO no tiene.
     - Los constructores de hoy se quedan: con el mismo número de argumentos, el compilador elige el exacto, y los
       `.mod` ya compilados siguen enlazando. Un parámetro `open` y el método `open()` conviven. Las dos cosas,
       probadas en las dos VMs.
     - `open()`; `close()`, que la para y suelta sus pines (se puede volver a abrir); `isOpen()`; y
       `configure(baudrate, dataBits, stopBits, parity)`: cerrada, la guarda; abierta, la aplica en el momento, sin
       perder `rs485`. `release()`, como hoy.
     - `id`, `tx`, `rx`, `baudrate`, `dataBits`, `stopBits` y `parity`, de sólo lectura; `rs485` y `dirPin`, con su
       `set`. Cerrada, `write`, `read` y `available` dan «la UART 1 no está abierta» (70027); `open()`, abierta,
       «ocupada» (70031, el de `#1000`; antes de ella, «ya está abierta»).
     - **Los pines de un -1:** los de la placa (la línea `uartN` del ENV); si no, los del micro, el primer par de su
       tabla; si tampoco, un error con nombre («la UART 1 no tiene pines por defecto en esta placa: dalos en el
       constructor»). Un pin que no está en la tabla del micro, otro («la UART 1 no va por el pin 2 en el RP2350: su
       tx, en 4, 8, 20 o 24»). La tabla, en la de cada micro (`bpvm_caps_t`), y la misma en la VM-Java (el perfil
       del RP2350A):
       - RP2350 (del pico-sdk, la función UART): la UART 0, tx 0, 12, 16 y 28, y rx 1, 13, 17 y 29 (la B, además,
         32/33 y 44/45); la UART 1, tx 4, 8, 20 y 24, y rx 5, 9, 21 y 25 (la B, además, 36/37 y 40/41). Por
         defecto, 0/1 y 4/5. Los de la función AUX (tx y rx en los pines del CTS y el RTS), a V10.
       - STM32: la de cada chip, de su hoja de datos, con la AF de cada pin: la U575 de la Nucleo y la U5G9J de la
         DK2. La saca de los XML de ST `scripts/placas_buses.py` (en `buses.json`, sólo los pines con la AF de la
         imagen); con otra, la USART2 también va por el PA15, su RX, con la AF3 (`#1000`).
       - ESP32: la matriz lleva cualquier UART a cualquier pin; no hay pines del micro por defecto, sólo los de la
         placa.
         - **Decidido** (Eduardo, 13-dic, con `#1000`: *«En las ESP32, salvo la UART0 las otras UARTs no tienen pin
           por defecto»*; y, al ver que el IDF da también los de la 1 en la S3 y la P4: *«OK, vale, las que tengan
           pines por defecto se mantienen, las que no los tengan hay que indicar los pines que vayan a utilizar»*):
           los del IDF (`uart_pins.h` de cada chip, los de su IOMUX), como los del micro —la 0, en todas; la 1, en
           la S3 y la P4; la de bajo consumo, los suyos—, con los de la placa delante; las demás, sin ninguno: sus
           pines, en el constructor. La tabla, en `#1000`.
     - **`PinesPlaca` dice cuál es la UART del sistema** (de `#1000`, al cerrarla): hoy da las del micro (`uart: 1, 2,
       …`) y los pines del sistema con su porqué («PA9-PA10, del cable del IDE»), no el número de la del sistema.
     - Al rehacer `Uart.mod`, la stdlib entera: hoy (visto el 12-dic, al comparar los `.mod` del paso 1) `modPio`
       apunta la interfaz de `Uart` de antes de `#958`, y `Air` y `Log`, una de `IO` anterior. En MOD9 sólo da un
       diagnóstico («compilado contra otra interfaz»), pero el `.mod` no es el que sale de su fuente.
  3. **Los demás dispositivos** (lo que le propuse; Eduardo, 12-dic: *«ok»*): sus propiedades que mienten, de
     sólo lectura —las del periférico y sus pines, y las que sólo lee el constructor—; las que funcionan al
     asignarlas, porque las lee cada operación (`baudrate` y `mode` de `Spi.Device`…), como están. El patrón
     —`open`, `close`, `isOpen`, `configure` y la tabla de pines— en el I2C, el SPI y los demás, a V10, en `#939`.
     **Todo el paso, a V10** (13-dic), en `#939`.
- **Hecho, el paso 1** (12-dic; `941d65a` en `toolchain`): lo de arriba, con su forma corta y las interfaces. Con el
  compilador de antes y con éste, 802 fuentes: cambian sólo los tres `.mod` con una property sin `set` (`EvFull`,
  `EvSubs` y `StaticPropTest`), y la stdlib sale igual; de JC, sólo los cinco casos de C# que llevan una. Los casos
  de C#, 63 bien; `samples/SoloLectura.bp` y `SoloLecturaInterfaz.bp`, al corpus; `samples/errores/SoloLecturaMal.bp`
  y `ConstConGetMal.bp`; 16 sabotajes, cazados. La red, verde (en MOD8, un SKIP más, el declarado de
  `SoloLecturaInterfaz`), y `check-jc` también. Quedan el 2 y el 3.
- **El paso 3, a V10** (Eduardo, 13-dic: *«De 990 el paso 3 nos lo saltamos, lo puedes pasar a V10 pero no quiero
  abrir mas cosas en V9.»*): en `#939`, la segunda vuelta de periféricos. En V9 queda el paso 2, la UART.
- **El paso 2, en cuatro partes** (15-dic; Eduardo, al reparto: *«OK, puedes empezar»*), una cada vez y con la red:
  1. **La stdlib y las dos VMs del PC:** en la base `Uart.UART`, `open()`, `close()`, `isOpen()` y `configure()`;
     `HardUART`, con su constructor nuevo (el de siete se queda) y sus propiedades de sólo lectura; en el PC, el
     perfil RP2350A (un -1, los pines del micro; un pin por el que su UART no va, su error); dos builtins nuevos (el
     pin por defecto, y `configure` con la UART abierta). En dos tandas: la 1a, la base, `HardUART` y `Port`; la 1b,
     `PcUART` y `PioUART`.
  2. **Lo común de la VM-C en las placas:** la línea `uartN=tx:N,rx:N` del ENV, delante de la tabla del micro, y
     los errores con nombre; probado en las pruebas de C y en el micro simulado.
  3. **Cada familia, en sus placas:** sus tablas (el RP2350 A y B; la U575 y la U5G9, con la AF de cada pin; las
     seis ESP32, con los del IDF) y `configure` en el micro.
  4. **`PinesPlaca` dice cuál es la UART del sistema:** `Machine.systemUarts()`, del builtin de `Machine.uarts()`;
     y `PLACAS.md`, con las doce placas.
  - **Decidido** (Eduardo, 15-dic: *«-1 sigue siendo "sin pin"»*): en `PioUART`, que no tiene pines por defecto,
    el -1 sigue siendo «sin ese pin» (una que sólo envía o sólo recibe, como en `PioUart.bp`); `Uart.UART.NO_PIN`
    (-2), también.
  - **Una UART propia** (la de `StreamsUart`, del corpus, no abre nada) sigue valiendo sin cambios: la base la da
    por abierta mientras no se cierre. Las del micro empiezan cerradas, y su constructor las abre (salvo con su
    último parámetro, `open`, a `false`).
- **Hecho, la parte 1a** (15-dic; `27f4297` en `toolchain`, `e5f197b` en `runtime`): la base, `HardUART` y `Port`, y las
  dos VMs del PC.
  - En la base `Uart.UART`, `open()`, `close()`, `isOpen()` y `configure()`. Una propia está abierta mientras no se
    cierre: la de `StreamsUart`, sin cambios. `Uart.UART.NO_PIN`, -2.
  - `HardUART(id, tx := -1, rx := -1, baudrate := 9600, dataBits := 8, stopBits := 1, parity := 0, open := true)`,
    con el de siete detrás (lo ya compilado lo llama por su firma). Sus siete propiedades, de sólo lectura
    (`property const`); `rs485` y `dirPin`, con su `set`: cerrada, se guardan y los pone `open()`. `Port`, sin
    cambios: lo hereda todo.
  - En las dos VMs del PC, la tabla del RP2350A. Un pin que su UART no lleva: «la UART 0 no sale por el pin 8 en
    host; su tx: 0, 12, 16, 28» (70087), antes de mirar nada más. Un -1: el primero de la tabla.
  - Dos builtins:
    - `__uartPinDefecto` (367); sin tabla, 70088, «dalos en el constructor».
    - `__uartConfig` (368); en el PC, la línea `[uart] config …`; en una placa, 70089, «todavía no», hasta la
      parte 3.
  - En la VM-C, la tabla va en `bpvm_caps_t` (`uart_pines`, paralela a `uart[]`). Sin ella —las familias, hasta la
    parte 3— vale cualquier pin que exista, como antes.
  - **Un cambio sobre lo de arriba:** `open()` con ella abierta dice «UART 1: ya está abierta», con el código de
    «ocupada» (70031), porque es el mismo objeto y no otro. «La UART 1 está ocupada» queda para otro objeto con la
    misma UART.
  - Los samples:
    - `UartAbrir.bp`, nuevo, al corpus (245).
    - `UartPines.bp`, y `BusDosHilos.bp` de las pruebas de C, con pines de la tabla. En `UartPines`, la UART 1 iba
      por el 6 y el 7, y la 0 por el 24 y el 25; en `BusDosHilos`, la 0 iba por el 8 y el 9.
    - `samples/errores/UartSoloLectura.bp` (h13: 176 bien).
    - Fuera de toda batería, `UartLoopback_Esp32.bp` (la UART 1 por el 17 y el 18, los de la S3) da en el PC el
      error del pin: es lo acordado.
  - La referencia (§14.5, es y en): abrirla y cerrarla, la tabla del PC y los errores 70087 a 70089.
  - Medido:
    - `UartAbrir` y `UartPines`: las dos VMs dan lo mismo, en español y en inglés; en MOD8, la misma salida que en
      MOD9; y en JC, la de BP.
    - La stdlib, rehecha en limpio: cambian `Stdlib`, `Uart`, `modPcUart` y `modPio`. El pack y los blobs de las
      tres familias, al día.
    - La red, VERDE en 28:22: MOD9, 245; MOD8, 235 y sus 10 SKIP; dos workers, 245; inglés, 244 y 1; JC, 243 y 2;
      C#, 63; hacia atrás, 59. Sin un SKIP nuevo.
  - **Para la parte 3:** quitar de la referencia (§14.5, es y en) el «todavía no» de los pines por defecto y de
    `configure` en una placa.
- **Hecho, la parte 1b** (15-dic; `2cdf296` en `toolchain`, `89e3263` en `runtime`): `PcUART` y `PioUART`, como la del
  micro.
  - `PcUART(portName, baudrate := 9600, dataBits := 8, stopBits := 1, parity := 0, open := true)`, con los dos de
    antes detrás. Creado cerrado, no toca el puerto; en una placa, el error es al abrirlo. Sus cinco propiedades, de
    sólo lectura.
  - `configure`, con el puerto abierto, sin cerrarlo: cerrarlo mueve el DTR y el RTS, y una ESP32 puede reiniciarse
    o quedarse esperando a que la graben. Para eso, un builtin nuevo, `__uartPcConfig` (369), declarado en
    `modPcUart.bp` (en `gen_builtins.py`, entre los módulos con builtins propios):
    - en la VM-Java, `setSerialPortParams`; lo escrito ya ha salido (cada `write` espera: el `flush` de
      purejavacomm es un `tcdrain`);
    - en la VM-C, antes, que salga lo escrito: `FlushFileBuffers` y `SetCommState` en Windows; `tcsetattr` con
      `TCSADRAIN` en Linux (compilado con `gcc -fsyntax-only` en la Ubuntu de WSL, sin probarlo con un puerto).
  - **Si `configure` no puede, queda cerrado, en las dos VMs**, con un mensaje para los dos porqués: «no se pudo
    cambiar a 9600 baudios 5N1 (¿no lo admite? ¿se desenchufó?): queda cerrado»; `open()` lo abre como estaba.
    Visto con el FTDI de COM18: purejavacomm cierra el puerto cuando le falla una llamada (con una velocidad que no
    admite, sí; con 5 bits, no), y luego `write` falla, y `available` y `read` sin plazo dan 0, «nada»; la VM-C lo
    deja abierto y sigue.
    Con la decisión en BP, las dos dan lo mismo (probado con el FTDI: velocidades y formatos que no admite, y lo de
    después).
  - `PioUART(pio, tx, rx, baudrate := 9600, dataBits := 8, stopBits := 1, parity := 0, open := true)`, con el de
    siete detrás; guarda su PIO para volver a abrirla. `configure`, abierta, para cada máquina, le pone su
    frecuencia nueva y la vuelve a arrancar, sin soltar sus pines; si falla, vuelve a la de antes y sigue abierta.
    Sus siete propiedades, de sólo lectura. Sin TX o sin RX, el error dice el pin que tiene («rx = -2»), y no
    siempre «-1».
  - Los samples:
    - `UartAbrirOtras.bp`, nuevo, al corpus (246): `PioUART` en el PC (la PIO simulada), también un `configure` que
      su PIO no puede dar; y un `PcUART` creado cerrado.
    - `UartPcPar.bp`, a mano, con COM40 y COM41 (com0com): `configure` con los dos abiertos, `close` y `open`, y uno
      creado cerrado. Las dos VMs dan lo mismo.
    - `samples/errores/UartSoloLectura.bp`, también con `PioUART` y `PcUART` (h13: 178 bien).
  - La referencia (§14.5, §14.5.1 y §14.5b, es y en); y en `BUILTINS.md`, el 369 y los dos de la 1a, el 367 y el
    368, que se quedaron sin su sección.
  - Medido:
    - `UartAbrirOtras`: las dos VMs dan lo mismo, en español y en inglés, y con dos workers; en MOD8, la misma salida
      que en MOD9; y en JC, la de BP.
    - En la VM-C, `PioUart`, `StreamsUart` y `UartPcPlaca` dan lo mismo con la stdlib de antes y con la nueva.
    - La stdlib, rehecha en limpio: cambian `Stdlib`, `modPcUart` y `modPio`. El pack, al día; los blobs de las
      placas, sin cambios: no llevan ni `modPcUart` ni `modPio`.
    - La red, VERDE en 28:59: MOD9, 246; MOD8, 236 y sus 10 SKIP de siempre; dos workers, 246; en inglés, 245 y 1
      SKIP; JC, 244 y 2 SKIP; C#, 63; hacia atrás, 59. Sin un SKIP nuevo.
  - **Lo decidido** (Eduardo, 15-dic: *«1) Si 2) Si 3) Si»*, a las tres preguntas):
    - `open()` sobre una abierta (de la 1a): «ya está abierta», con el código de «ocupada» (70031), como está;
    - en la VM-Java, dos arreglos, a la 1c: con un puerto que no existe, «no existe», como la VM-C, y no «ocupado»
      (`UartPcPlaca`, fuera del corpus; es de antes); y con el puerto cerrado por dentro por purejavacomm,
      `available` da un error, y no 0 (visto de paso, al probar el `configure`).
- **Hecho, la 1c** (15-dic; `661fc03` en `toolchain`): lo que Eduardo decidió de la 1b, en la VM-Java (`PuertosPc`).
  - Un puerto que no existe, «no existe», como en la VM-C. Con `/dev/NO_HAY_TAL_PUERTO`, en Windows, decía
    «ocupado»: jtermios traduce a `ENOENT` sólo el error 2 de Windows («no se encuentra el fichero»), y el 3 («no se
    encuentra la ruta»), a `EBUSY`; la VM-C da los dos por «no existe». Ahora, si purejavacomm dice «ocupado», se
    mira si existe: en su lista de puertos (en Windows, sus COM, sin abrirlos) o como fichero (en Linux, los de
    `/dev`: los pseudoterminales no están en su lista, que sólo lleva los serie). Sólo entonces: lo que se abre, se
    abre como antes.
  - Con el puerto cerrado por dentro por purejavacomm (lo hace cuando le falla una llamada: ¿se desenchufó?),
    `write` daba un error, y `available` y `read` sin plazo, 0, «nada»; ahora, los tres, un error, como en la VM-C
    («no se pudo leer (¿se desenchufó?)»). Su `available()` da 0 sin decir nada con el puerto cerrado: se mira antes
    su estado (`getBaudRate`, que no toca el puerto).
  - Probado: con el FTDI de COM18 (una velocidad que no admite cierra el puerto en purejavacomm), `PuertosPc` a mano:
    antes, `disponibles` y `lee`, 0 y 0; ahora, -1 y -1. `UartPcPlaca`, las dos VMs, lo mismo (antes, no).
    `UartAbrirOtras`, en el corpus, abre dos que no existen, uno con `/dev/…`. `UartPcPar`, con COM40 y COM41, igual.
  - La red, VERDE en 28:48: MOD9, 246; MOD8, 236 y sus 10 SKIP de siempre; dos workers, 246; en inglés, 245 y 1
    SKIP; JC, 244 y 2 SKIP; C#, 63; hacia atrás, 59. Sin un SKIP nuevo.
  - **Visto, sin arreglar:** el `available()` de purejavacomm, cuando la consulta falla (al desenchufar el puerto, si
    es la primera llamada que lo nota), escribe el número del error de Windows con `System.out.println`: en la
    VM-Java, por el stdout del programa; en la VM-C, nada. Arreglarlo es de la VM entera (que lo que escriba una
    librería no vaya al stdout del programa), no de `PcUART`. Sin probar: hay que desenchufarlo. Se queda anotado
    aquí (Eduardo, 15-dic: *«Si»*, a dejarlo en `#990` o pasarlo a V10).
- **Hecho, la parte 2** (15-dic; `38e8227` en `runtime`, `01a0c36` en `toolchain`): lo común de la VM-C en las
  placas, la línea `uartN=tx:N,rx:N` del ENV.
  - Los pines de un -1 en `Uart.HardUART` son los de su línea (`uart0`, `uart1`…), delante de los de la tabla del
    micro; sin ella, los del micro, como en la 1a; y sin tabla (las familias, hasta la parte 3), 70088.
  - Se lee al crear la UART, del ENV de la flash, como `Machine.getEnv`: un cambio vale sin reiniciar. Estricta, como
    las de `rs485` y `can`. Mal escrita (sin el rx, el mismo pin dos veces, con `dir`, una letra, vacía, una que no
    cabe): un error con nombre, «la UART 1: su línea del ENV, uart1, no vale; se escribe uart1=tx:N,rx:N» (70090), y
    no los del micro, que no son los que quería la placa; el porqué, en el log.
  - No reserva nada: sus pines los mira la UART al abrirse, como los del constructor. Con `conector`, tienen que estar
    en él (si no, «el pin 3 es de la placa»); uno que la UART no lleva, 70087.
  - Probado en las pruebas de C (`test_placa`, con la S31 de mentira, sin la tabla del micro y con ella: 134 bien) y
    en el micro simulado (`uart_env_smoke`, nuevo, en la red: sin la línea; con ella, sin reiniciar; una que la UART
    no lleva; mal escrita, en los dos idiomas; sin ella otra vez, y tras reiniciar: 25 bien).
  - La referencia (§14.5 y el apéndice A, es y en): la línea `uartN` y su error.
  - La red, VERDE en 28:42: MOD9, 246; MOD8, 236 y sus 10 SKIP de siempre; dos workers, 246; en inglés, 245 y 1
    SKIP; JC, 244 y 2 SKIP; C#, 63; hacia atrás, 59; las pruebas de C, 136; el micro simulado, 18 de 18 (con
    `uart_env_smoke`). Sin un SKIP nuevo.
- **Hecho, la parte 3a, las STM32** (15-dic; `0496f5c` en `runtime`, `782ff8d` en `toolchain`; la Nucleo y la DK2,
  grabadas con el OK de Eduardo: *«OK, adelante.»*): por qué pines sale cada UART, y `configure` con ella abierta.
  - La tabla de cada micro, la U575 y la U5G9, de los datos de ST (los XML de CubeMX), con la AF de cada pin; el
    primero de cada lista, el de por defecto. Antes, una AF por UART: el RX de la USART2 por el PA15 (la AF3) no iba;
    ahora sí. Comparada con los XML: las 12 listas de la U575 y las 14 de la U5G9, iguales.
  - `configure`, abierta: una operación nueva de la familia (`config`), que cambia la velocidad y el formato sin
    soltar sus pines ni su interrupción. Si el micro no puede (una velocidad que su reloj no da, un formato que no
    tiene), «la UART 2 no se ha podido cambiar a 1000 baudios 8N1: sigue como estaba» (70091), y sigue como estaba.
    Una familia sin ella (la Pico 2 y las ESP32, hasta su parte), 70089, como antes.
  - **Un arreglo de paso, en el formato:** en las STM32 la palabra cuenta el bit de la paridad y va de 7 a 9 bits.
    Antes, con paridad, la palabra era siempre de 9 (7 datos con paridad salían con 8: mal), y con 5 y 6 bits, de 8,
    sin decirlo. Ahora, lo que no tiene es un error al abrirla (70032, que también dice el formato: «…no se ha podido
    abrir a 100 baudios 8N1 (tx 4, rx 5)») o al cambiarlo (70091). Y lo que llega, sin el bit de la paridad.
  - En las pruebas de C (`test_placa`, 145 bien), `configure` con ella abierta, con una familia de mentira: cerrada,
    70027, sin llamar a la familia; lo que pide, tal cual; si no puede, 70091, y sigue abierta y con sus pines.
  - Probado en la Nucleo y la DK2 con un programa a mano (`UartStm32`, fuera del corpus: sus pines son los de estas
    dos placas), dos veces seguidas:
    - los pines por defecto: la UART 2, el 2 y el 3; la 3, el 7 y el 5; la 4, el 0 y el 1; la 5, el 44 y el 50; la
      LPUART1 (la 6 en la Nucleo, la 7 en la DK2), el 2 y el 3; la USART6 de la DK2, el 35 y el 34; la 1, «ocupada»;
    - un pin que no lleva, 70087 («…no sale por el pin 4 en stm32u575; su tx: 2, 53»); el RX de la UART 2 por el
      PA15, abierta;
    - `configure`, medido por lo que tarda en salir lo escrito (192 bytes a 9600: 8N1, 200 ms; 8E1 y 8N2, 220; 7N1 y
      6O1, 180; 7E1, 200; a 115200, 20); 5N1 y 1000 baudios, 70091, y sigue a 9600 6O1;
    - con los puentes de `#1000` (la LPUART1 de la Nucleo, por el PG7 y el PG8; la UART 3 y la 4 de la DK2, por el
      PC10 y el PC11), lo que vuelve, también tras cada `configure`; con 7E1, 193, 65, 255 y 0 vuelven como 65, 65,
      127 y 0 (sin el octavo bit, el de la paridad). La UART 2 de la Nucleo, sin puente (el PD5 y el PD6).
  - En las placas sigue el `Stdlib.pack` de esta mañana (de antes de la 1a). Para la prueba, el `Uart.mod` nuevo, en
    la carpeta del programa (`/app/p990`), que sólo la ve él. El pack nuevo no cabe sin formatear la zona: con el
    lote.
  - La referencia (§14.5, es y en): en las STM32, los pines del micro y `configure` abierta, y su error; el formato,
    en el error de abrir. El «todavía no», ya sólo para la Pico 2 y las ESP32. `scripts/placas_buses.py`: las UART,
    con cualquier AF, como la imagen; en `buses.json` y en `PLACAS.md`, el PA15 en el RX de la UART 2 de las dos.
  - La red, VERDE en 27:37: MOD9, 246; MOD8, 236 y sus 10 SKIP de siempre; dos workers, 246; en inglés, 245 y 1 SKIP;
    JC, 244 y 2 SKIP; C#, 63; hacia atrás, 59; las pruebas de C, 136; el micro simulado, 18 de 18. Sin un SKIP nuevo.
  - **Queda de la parte 3:** la Pico 2 (el RP2350 A y B) y las ESP32, con sus placas, cuando vuelva Eduardo. Hechas
    el mismo día, abajo: la 3b y la 3c.
- **Hecho, la parte 4a** (15-dic; `4e95842` en `runtime`, `5c4ce32` en `toolchain`): `Machine.systemUarts()`, la UART
  del sistema, y `PinesPlaca` la dice.
  - `Machine.systemUarts()`: de las de `uarts()`, las que usa la imagen (el cable del IDE, la consola), las que dan
    «ocupada». Del builtin de `uarts()`, `__capsArray`, con una clase más, la 8, de `uart_sistema`: en las STM32,
    `[1]`; en las ESP32, `[0]` (en la P4X, ninguna); en la RP2350, cuyo cable es el USB, y en el PC, ninguna (en la
    VM-Java, también).
  - `PinesPlaca`, una línea más: «uart del sistema: 1» (en el PC, «ninguna»); `Caps`, la lista.
  - `scripts/placas_doc.py` la lee (`--lee`) y la pone en la tabla de cada placa, «UART 1 | del sistema», en vez de
    «—»; y en la introducción de `PLACAS.md`, que abrirla es «ocupada». Con las respuestas guardadas, que no la
    traen, como hasta hoy.
  - La stdlib, rehecha en limpio: cambian `Machine` y, por su interfaz, `Gpio`, `Pico` y `Rtc` (4 bytes cada uno).
    El pack y los blobs de las tres familias, al día.
  - La referencia (la tabla de `Machine`, es y en) y `BUILTINS.md` (el 250, su clase 8).
  - Probado: en el PC, `Caps` y `PinesPlaca`, las dos VMs lo mismo; en la Nucleo y la DK2, grabadas con la imagen de
    la 4a, `systemUarts [1]: 1` y «uart del sistema: 1» (con el `Machine.mod` nuevo en la carpeta del programa: el
    pack de las placas es el de antes).
  - La red, VERDE en 28:18: MOD9, 246; MOD8, 236 y sus 10 SKIP de siempre; dos workers, 246; en inglés, 245 y 1
    SKIP; JC, 244 y 2 SKIP; C#, 63; hacia atrás, 59; las pruebas de C, 136; el micro simulado, 18 de 18. Sin un SKIP
    nuevo.
  - **Queda la 4b:** releer las doce placas con `placas_doc.py --lee`, para `PLACAS.md` (las respuestas de las ESP32
    son de antes de `#1000`: no traen la UART 0). Cada una con su `Stdlib.pack` nuevo (en las STM32 no cabe sin
    formatear la zona) y, la Pico 2 y las ESP32, con la imagen de su parte 3.
- **Hecho, las partes 3b y 3c, la Pico 2 y las ESP32** (15-dic; `08b73db` en `runtime`; la Pico 2, la P4 de Waveshare
  y la S31, grabadas, con su `Stdlib.pack` nuevo: Eduardo las conectó, *«He conectado La P4 y la S31»*, *«Y una
  Pico2»*): por qué pines sale cada UART, y `configure` con ella abierta. Ya, en todas las familias: el «todavía no»
  (70089) queda para una familia sin `config`, y no hay ninguna.
  - **La RP2350** (la 3b): su tabla, la de la hoja de datos (la de `buses.json`): la UART 0, por el 0, el 12, el 16 y
    el 28 (tx), y la 1, por el 4, el 8, el 20 y el 24; en la B (la Metro), además, por el 32 y el 44, y por el 36 y el
    40. Los de por defecto, los primeros: el 0 y el 1, y el 4 y el 5. Fuera, como hasta hoy, los de su función AUX
    (el tx y el rx también por los pines del CTS y el RTS): la imagen no la usa (en el código, «a V10»; lo decide
    Eduardo). `configure`, con `uart_set_baudrate` y `uart_set_format` del SDK, que esperan a que salga lo escrito y
    no tocan la FIFO ni las interrupciones.
  - **Las ESP32** (la 3c): los de por defecto, los del IDF (`uart_periph_signal`): la 0, en todas; la 1, en la S3 (el
    17 y el 18) y en la P4 (el 10 y el 11); las demás, ninguno (70088). La matriz lleva una UART a cualquier pin, salvo
    a la de bajo consumo, que el IDF sólo deja en los de su dominio (`uart_set_pin`): en la P4, del 0 al 15; en la
    S31, del 0 al 7; en la C5 y la C6, sin esa matriz, sólo en los suyos, el 5 y el 4. Por eso el «cualquier pin» es
    un bit por UART (`uart_cualquier_pin`, como `uart_sistema`), y la de bajo consumo lleva su lista: un pin que no
    está en ella, 70087 con la lista, y no un «no se ha podido abrir» (70032) sin el porqué. `configure`, con
    `uart_set_baudrate` (que mira la velocidad antes de tocar nada), y la palabra, la parada y la paridad.
  - **Dos arreglos de paso, en el formato:** lo que el micro no da es ahora un error, al abrirla (70032) y al
    cambiarla (70091), mirado antes de tocar nada: de 5 a 8 bits de datos, 1 o 2 de parada. Antes, en la Pico, el SDK
    (con sus comprobaciones apagadas) ponía 5 bits por 9, y 1 de parada por 3; y en las ESP32, 5 y 6 bits salían como
    8 (el número iba tal cual a un enum que empieza en 0 con los 5). Sin decirlo, los dos.
  - En las pruebas de C (`test_placa`, 150 bien): con la matriz, una UART con su bit va por cualquier pin; una sin él,
    como la de bajo consumo, por los de su lista (70087).
  - Probado con un programa a mano (`UartMicro`, fuera del corpus: sus pines son los de estas placas), dos veces
    seguidas en cada una, y otras dos con la imagen definitiva:
    - la Pico 2: ninguna del sistema; las dos, por sus pines por defecto; la 0 por el 12 y el 13, y la 1 por el 8 y el
      9, abiertas; la 0 por el 4, 70087 («…su tx: 0, 12, 16, 28»);
    - la S31: la 0, «ocupada»; la 1, la 2 y la 3, 70088; la de bajo consumo (la 4), por el 6 y el 7; la 1 por el 48 y
      el 49, y la 2 por el 50 y el 51, abiertas; la 4 por el 48, 70087 («…su tx: 6, 0, 1, 2, 3, 4, 5, 7»);
    - la P4 de Waveshare: la 0, «ocupada»; la 1, por el 10 y el 11; la 2, la 3 y la 4, 70088; la de bajo consumo (la
      5), «el pin 14 es de la radio» (70048); la 1 por el 32 y el 33, y la 2 por el 34 y el 35, abiertas; la 5 por el
      2 y el 3, abierta, y por el 32, 70087 («…su tx: 14, 0, 1, …, 13, 15»);
    - `configure`, en las tres, medido por lo que tarda en salir lo escrito (192 bytes a 9600: 8N1, 200 ms; 8E1 y
      8N2, 220; 7N1 y 6O1, 180; 7E1, 200; 5N1, 140; a 115200, 17); 9N1, 8N3 y 10 baudios, 70091, y sigue a 9600 5N1;
      y abrirla con 9N1, 70032. De una vez a otra, a veces 1 ms: el grano del reloj.
  - Las imágenes: la de la Pico (la A y la B) y las siete de las ESP32, compiladas sin avisos; grabadas, la Pico 2, la
    P4 y la S31. En la P4 y la S31, los packs nativos valen sin regrabarlos: la zona y el bloque de RAM, en el mismo
    sitio; SQLite, probado. La Metro (la B), sin probar: no está conectada. Las dos STM32, compiladas con lo común
    nuevo, y sin regrabar: no les cambia nada.
  - La referencia (§14.5, es y en): los pines del micro y `configure`, en todas, y el formato de cada familia; sin el
    «todavía no». `BUILTINS.md`: el 368, en una placa.
  - La red, VERDE en 29:44: MOD9, 246; MOD8, 236 y sus 10 SKIP de siempre; dos workers, 246; en inglés, 245 y 1
    SKIP; JC, 244 y 2 SKIP; C#, 63; hacia atrás, 59; las pruebas de C, 136; el micro simulado, 18 de 18. Sin un SKIP
    nuevo.
  - **Visto, para Eduardo:** la P4 de Waveshare no lleva hoy la línea `audio` en su ENV (el 25-nov, sí: en
    `PLACAS.md`, el 9-10, el 12-13 y el 53 son del sonido); por eso la UART 1 abre por el 10. Antes de releerla, en la
    4b.
- **Lo decidido** (Eduardo, 15-dic, a las cuatro preguntas de la 3b y la 3c: *«1) si 2) a V10 3) De momento no
  soportamos CAN. No tengo nada que funcione con CAN así que hasta que no tengamos nada para probar no tiene sentido.
  4) Si, eso se hace con lo buffers vacios (mejor antes y despues de los cambios) para asegurarse que no se cuela
  basura.»*):
  1. la línea `audio`, otra vez en el ENV de la P4 de Waveshare antes de releerla, en la 4b (su valor, el de
     `scripts/placas/esp32p4-waveshare.txt`);
  2. los pines de la función AUX de la RP2350, a V10, en `#939`;
  3. la 4b, como la propuse —`placas_buses.py` lee también el IDF (la tabla de la UART de bajo consumo de cada
     ESP32), `placas.json` dice cuál usa cada una de las ocho y `placas_doc.py` le da su fila—, sin el CAN: el 4 y
     el 5 de la S31, los del CAN de la placa, salen en la de su UART 4 (la UART los rechaza);
  4. `configure` con los búferes vacíos: abajo.
- **Hecho, `configure` con los búferes vacíos** (15-dic; `280d19e` en `runtime`; la Pico 2, grabada, con su zona de
  packs formateada y el `Stdlib.pack` nuevo: Eduardo, *«Sí, formatea y graba»*): lo que se colaba al cambiarla con
  ella abierta —lo que llegó con lo de antes, mal leído o a medias—, fuera.
  - Antes del cambio, lo escrito sale entero, con lo de antes: el stream de escritura se vacía (`flush`, como en
    `close`), y cada familia ya esperaba al último bit. Después, lo recibido y sin leer se tira: lo de la FIFO del
    micro, el anillo de 512 bytes de la VM y lo que ya trajo el stream de lectura. Si el micro no puede (70091), no
    se tira nada. Como el `tcsetattr(TCSAFLUSH)` de Linux, y un vaciado más, después.
  - Cada familia, lo suyo: la Pico 2, la FIFO del PL011 (hasta 3 bytes esperan ahí, sin interrupción, a que la línea
    calle 32 bits) y el anillo, con un cerrojo compartido con la interrupción, que puede ir en el otro núcleo (un
    spinlock del hardware, cogido después del cerrojo común); las ESP32, `uart_flush_input`; las STM32, sólo el anillo
    (su interrupción ya pasa la FIFO al anillo, byte a byte). Lo común, `bpvm_uart_rx_ring_vaciar` (`uart.c`), con el
    cerrojo común cogido. En el PC, la `PioUART` y una propia, la clase: lee y tira lo que diga su `available`, sin
    esperar (`descartaRx_`; la `PioUART`, lo de su búfer, si tiene RX).
  - **Un resto, arreglado:** tras `close()` y `open()`, el stream de lectura daba primero lo de antes. Ahora se vacía
    al cerrarla y al abrirla (una `PcUART` que `configure` deja cerrada no pasa por `close()`).
  - La stdlib, rehecha en limpio: cambian `Uart` (`UartEntrada`, el stream de lectura que se puede vaciar, y
    `descartaRx_`), `modPio`, `Stdlib` y, por la interfaz de `Uart`, `modPcUart`. El pack y los blobs de las tres
    familias, al día.
  - Probado:
    - en las pruebas de C (`test_placa`, 151 bien): vaciar la ranura de una UART tira lo suyo, y sólo lo suyo, y lo
      que llega después se queda;
    - `samples/UartConfigVacia.bp`, nuevo, al corpus: con una UART propia, lo escrito sale antes; lo de su stream y
      lo de la UART, fuera; un `configure` que falla no tira nada; y `close()` y `open()`. Con la stdlib de antes,
      10 FALLO;
    - `samples/UartPcPar.bp`, a mano, con COM40 y COM41, cuatro líneas más: las dos VMs, lo mismo; con la stdlib de
      antes, 19 en el stream y 5 en el puerto sin tirar, y el «AT» sin salir antes;
    - en la Pico 2, con un cable del GP4 al GP5 (la UART 1), un programa a mano (`UartVacia`, fuera del corpus: el
      cable es de esta placa): 300 que vuelven y nadie lee, 0 tras `configure`; 3 en la FIFO, sin interrupción, 0 y 0
      al rato; 63 en el stream y 36 en la UART, 0 y 0; lo de después, a 115200, llega; el que falla (10 baudios,
      70091) no tira los 10; `close()` y `open()`, nada de antes. Y la `PioUART`, por los mismos pines
      (`UartVaciaPio`): 20, 0, y lo de después, a 9600, llega.
  - Las imágenes: la de la Pico, grabada en la Pico 2; las siete de las ESP32 y las dos STM32, compiladas (con los
    avisos de siempre, los de `builtins.c` en las que no tienen GUI) y sin grabar: con la 4b. Y con ellas, la prueba
    del cable, como en la Pico 2, en una ESP32 y en una STM32: cada familia vacía los suyos con su código.
  - En el micro simulado del PC, `UartAbrirOtras` escribe una línea más, la del `available` de su `PioUART` abierta
    al cambiarla (`[pio] uart available …`), igual en las dos VMs; la `HardUART` simulada, igual que antes.
  - La referencia (§14.5, §14.5.1 y la `PioUART` de §14.5b, es y en) y `BUILTINS.md` (el 368 y el 369).
  - La red, VERDE en 30:29: MOD9, 247 (con `UartConfigVacia`); MOD8, 237 y sus 10 SKIP de siempre; dos workers, 247;
    en inglés, 246 y 1 SKIP; JC, 245 y 2 SKIP; C#, 63; hacia atrás, 59; las pruebas de C, 136; el micro simulado, 18
    de 18. Sin un SKIP nuevo.
- **Hecho, el código de la 4b** (16-dic): `PLACAS.md` dice por qué pines sale la UART de bajo consumo de las ESP32; las
  demás, «cualquiera», como hasta hoy.
  - `scripts/placas_buses.py` lee también el IDF (un argumento más, su carpeta). De cada ESP32, los I2C, los SPI y
    las UART normales, «cualquiera»: van por la matriz del GPIO. La de bajo consumo, sus pines: con su propia matriz
    (la P4 y la S31), los de su dominio (`rtc_io_num_map`, lo que mira `uart_set_pin`), en la P4 del 0 al 15 y en la
    S31 del 0 al 7; sin ella (la C5 y la C6), los suyos, el 5 (tx) y el 4 (rx). Lo mismo que la imagen, que da esas
    listas en su error (70087). Cuántos buses de cada uno, los que pone la imagen. La RP2350 y las STM32, igual.
  - `scripts/placas/placas.json`: las ocho ESP32, con su tabla (`buses`), como las demás; `placas_doc.py` ya no
    escribe una placa sin ella.
  - `placas_doc.py`: los de «cualquiera», juntos en una fila; la de bajo consumo, en la suya, con los pines del
    programa. Con lo leído el 15-dic, la S31: «UART | 1, 2, 3: cualquiera…» y «UART 4 | TX 0, 1, 4, 5, 6, 7 · RX …»
    (sin el CAN, como se decidió: el 4 y el 5, los del CAN de la placa, salen aunque la UART los rechaza); la P4 de
    Waveshare, la UART 5, por el 0-8 y el 11. Las otras seis ESP32, al releerlas: sus respuestas son de antes de
    `#1000`, y no traen esa UART.
  - La introducción de `PLACAS.md` (es y en): la UART de bajo consumo, por los suyos; y, con otro pin, la UART da un
    `RuntimeError` que los dice (el 70087), y el I2C y el SPI no contestan.
- **Hecho, la 4b en cuatro placas** (16-dic, por la mañana, en remoto; Eduardo: *«Si, puedes grabar las placas»*): la
  S31, la P4 de Waveshare y la Metro, grabadas con su imagen y el `Stdlib.pack` de hoy, y releídas, con la Pico 2.
  - Las imágenes, compiladas otra vez: las de la P4, la S3, la C3, la C5, la C6 y la P4X, de las 20:04 del 15-dic, no
    llevaban el `uart_flush_input` de `configure` (`280d19e`, de las 20:44; sin grabar ninguna); las de hoy, sí, sin
    avisos. La de la S31 ya estaba al día. Las dos STM32, también otra vez (eran de las 20:03), con los cuatro avisos
    de siempre de `builtins.c` en la Nucleo. La de la Pico, la de anoche (la de la Pico 2: `ninja`, nada que hacer).
  - El `Stdlib.pack`, el de `bpstdlib` byte a byte (`compat/stdlib_pack.sh`). En las tres, el de antes sigue activo,
    tapado por el nuevo (gana el último grabado, `bpvm_pack.c`); retirarlo, con el OK de Eduardo. **Retirado** el
    mismo día (Eduardo: *«si»*), por su offset y mirando antes su fecha (`packdel` se lleva todos los vivos con ese
    nombre): en la S31 y la P4, el del 15-dic a las 16:32; en la Metro, el del 25-nov. Las tres se reinician (tienen
    motores, `#671`), y `SqlDemo` sale como por la mañana, con la stdlib del pack de hoy.
  - La Metro, con la imagen del 3-dic hasta hoy: `SqlDemo`, bien, con su pack de SQLite del 26-nov. En la S31 y la
    P4, también; y la lista de la parte 7 de `#931`, 24 de 24, como el 15-dic
    (`compat/informes/tanda_990_4b_16dic.md`).
  - Releídas con `placas_doc.py --lee` y `--mira`, dos veces cada una: la S31 y la P4, lo mismo que el 15-dic; la
    Pico 2 y la Metro, con «uart del sistema: ninguna» (la línea de la 4a). `PLACAS.md`, sin cambios.
  - **Quedaban, para la tarde** (hecho, en el punto siguiente): las otras ocho (la S3, la C3, la C5, la C6, la P4 del
    kit, la P4X, la Nucleo y la DK2; las STM32, con su zona formateada) y la prueba del cable en una ESP32 y en una
    STM32.
  - En las cuatro, ningún módulo de la stdlib suelto en `/lib` ni en `/app`, que taparía al pack (el paso 5 del
    lote): el 24 de 24, con la stdlib nueva.
  - **La prueba del cable, preparada:** `UartVacia`, la de la Pico 2, en dos copias, fuera del corpus como ella. En la
    P4 de Waveshare, la UART 1 del GPIO47 (pata 37 de su conector) al GPIO48 (pata 39). El cable de `#1000` ya no está
    (ni el del 4 al 3): la prueba lo mira primero, dice «SIN CABLE» y acaba. En la Nucleo, la UART 6 (la LPUART1),
    por el puente del D1 al D0 (el PG7 y el PG8) de `#1000`, si sigue.
- **Hecho, la 4b en las otras ocho y la prueba del cable** (16-dic, por la tarde, con Eduardo y las placas; su *«OK»* a
  grabar las ocho, a retirar el `Stdlib` viejo y quitar los módulos sueltos, a formatear la zona de la Nucleo y de la
  DK2 y a regrabar los packs nativos que no carguen; y *«si formatea la c6»*): la S3, la C3, la C5, la C6, la P4 del
  kit, la P4X, la Nucleo y la DK2, con las imágenes compiladas esta mañana desde el árbol de `#953` y el
  `Stdlib.pack` de hoy.
  - Las ESP32, con `idf flash` (su tabla de particiones, la misma: el FS y el ENV, intactos); las STM32, por SWD y el
    número de serie de su ST-Link. En todas, el arranque con la imagen de hoy y, al acabar, `/lib` vacía y ningún
    módulo de la stdlib suelto en `/app` (los dos viejos de la C5, `Spi` y `Uart`, los repuso la imagen y se fueron
    con el pack).
  - El `Stdlib.pack`: en la S3, la C3, la P4X, la C5 y la P4 del kit, el nuevo, y el viejo retirado por su offset; en
    la Nucleo, la DK2 y la C6, con su zona formateada (no cabía). Los nativos que no cargaban con la imagen nueva
    («relocated for ANOTHER address»: la zona se movió una página), sellados otra vez: el `SQLite` y el `Gui` de la
    P4X y de la P4 del kit, el `GuiMini` y el `DriverSpi` de la C6, y el `Gui` y el `DriverSpi` de la C5, que no
    tenía GUI desde el 4-dic. El `Gui` de la DK2 cargaba (en las STM32 la zona no se mueve), y va con la zona
    formateada. En todas, el `STATE` sin «casi»; `SqlDemo`, en la P4X y en la P4 del kit, lo mismo que en la de
    Waveshare por la mañana.
  - Releídas con `placas_doc.py --lee` y `--mira`: la línea de la 4a (`uart del sistema`) y, en las ESP32, las UART
    de `#1000`; en la P4 del kit, además, los pines de su SD (el 39 y del 43 al 45, por el 70049 de la parte 7 de
    `#931`), como en la S31. `PLACAS.md` (es y en), rehecho; `--comprobar`, las 12 al día.
  - La tanda de la parte 7 de `#931`, placa a placa (`compat/informes/tanda_990_4b_16dic.md`): 88 de 96 bien y 8
    saltadas, las que la placa no puede correr (las dos de la pantalla en la S3, la C3 y la Nucleo; y en la S3, que es
    Xtensa, las dos del código nativo). Ni un DIFIERE. Las capturas de `GuiShot`, miradas: las de siempre (en la C5 y
    en la C6, el mismo CRC que en los informes de antes).
  - La prueba del cable, dos veces seguidas e iguales: en la Nucleo, `UartVaciaStm` por el puente del D1 al D0 (la
    UART 6, la LPUART1); en la P4 de Waveshare, `UartVaciaEsp` con un cable del GPIO47 al GPIO48 (la UART 1). Las 10
    comprobaciones, lo esperado, como en la Pico 2 el 15-dic: lo escrito sale antes; lo recibido y sin leer se tira;
    el `configure` que falla (70091) no tira nada; y tras `close()` y `open()`, nada de antes.
  - Visto al grabar: el `esptool` del IDF 6.1.1 sólo reescribe los sectores que cambian frente a la última imagen que
    se grabó desde esa carpeta de compilación, y la P4 del kit y la de Waveshare comparten la suya: la verificación vio
    que la placa no tenía esa imagen y la grabó entera. Y la P4 del kit se queda con 24 KB libres en su zona (con tres
    lápidas): el próximo pack, con la zona formateada.
  - La S31 y la P4 de Waveshare siguen con la imagen de esta mañana (sin `#953`, que allí no cambia nada): se igualan
    al publicar.
- **CERRADA** el 16-dic: sus pasos 1 y 2, hechos y probados (el 2, con la 4b, en las doce placas). Su paso 3 y los
  pines de la función AUX de la RP2350, en `#939` (V10).

#### 🧊 `#989` — para V10, lo que sigue de `#954`, para las matrices de LEDs: `show()` que no espera (por DMA en la RP2350, sin esperar al RMT en la ESP32), con todas las tiras a la vez, y lo de BP (una imagen de golpe, y el orden de los LEDs) (abierta el 12-dic, al cerrar `#954` · 🧊 **para V10**, Eduardo: *«OK, entendido. De momento tengo esta matriz nada mas. Pero si, en algún momento lo ampliaré a varias matrices.»*)

- **Para qué** (Eduardo, 12-dic, después del «OK»): *«Había pensado en crear bandas de matrices e ir llenándolas en
  paralelo para acelerar la carga de una imagen.»* Y en `#954` (7-dic): *«varios canales neopixel»*. Ninguno de los
  dos pasos arregla un fallo (con los de `#954`, una tira y una matriz van bien): dan velocidad, sobre todo con
  varias matrices.
- **De dónde se parte** (medido en `#954`, el 12-dic, en la Pico 2 con una matriz de 16x16, 256 LEDs): llenar una
  imagen desde BP (256 `setPixel`), 14,4 ms; mandarla (`show()`), 8,1, con su run parado todo ese rato (los hilos
  de BP que lleve; el otro run sigue). Con una imagen ya hecha, unas 44 por segundo con una matriz, 11 con cuatro
  y 4 con doce (12 tiras en la RP2350, una por pin; 4 en la S3, la P4 y la S31; 2 en la C3, la C5 y la C6).
- **El 3, `show()` que no espera**: por DMA, con un búfer por tira (4 bytes por LED) y un canal (la RP2350 tiene
  16), y todas las tiras a la vez; la ESP32, lo mismo con su RMT: cambia el contrato en las dos familias. Con lo
  medido, cuatro matrices, de unos 88 ms por imagen a unos 58 (sin probar). Con doce, mandarlas, de 97 ms a unos
  8 (sin probar); llenarlas desde BP, unos 172 (14 por matriz), sin cambio: eso es el 4. Por decidir: qué pasa si
  el programa toca la imagen mientras sale.
- **El 4, lo de BP**: un `setPixels(colores)` de golpe, o una clase `Matrix` con `x, y` y el zigzag; a diseñar con
  Eduardo, con su programa de las matrices delante. Con una imagen ya hecha, llenarla pasaría de 14 ms a casi nada.
- **Las bandas de Eduardo, con lo que hay** (12-dic, leído en el código; sin probar): una banda, una tira en su
  pin. Hoy cada `show()` espera a su trama: las bandas salen una tras otra, y cuatro de 256 tardan lo mismo que una
  cadena de cuatro matrices, unos 32 ms; a la vez, con el 3. Llenarlas a la vez, un hilo de BP por banda: la Pico 2
  lleva dos runs, los de por defecto (uno por núcleo; su INFO, `runs: 2`), y llenan dos a la vez, uno en cada
  núcleo; con más hilos que runs, por turnos. Mandarlas a la vez, no: el builtin de `show()` pasa los píxeles por la
  zona compartida de los builtins (`__npShow`, en `builtins.c`), y con dos runs el segundo `show()` espera a que el
  primero la suelte (lo mira cada 5 ms). Con el 4, llenar una imagen ya hecha casi no cuesta. (Corregido el mismo
  día: ponía que la Pico 2 corre con un run por defecto, y que los hilos se turnan en un núcleo salvo con
  `vm.runs=2` en el ENV.)
- **La idea de Eduardo** (12-dic, para discutir): *«llenar un buffer, dejar que la pio vaya enviando los bytes,
  cambio de thread, hace lo mismo con su pin y su buffer y así sucesivamente.»* Es el 3, con la trama entera por
  DMA: la FIFO de la PIO guarda 8 LEDs (240 µs, lo que tardan unos cuatro `setPixel` desde BP), y un cambio de
  hilo o una colecta dejarían la tira sin datos más que su reset (50 µs en los WS2812 viejos, 280 en los de hoy):
  se quedaría con media imagen. Lo que sale de ahí (leído en el código, sin probar): con el DMA, un hilo basta para
  mandar a la vez (doce `show()` seguidos vuelven enseguida, y las doce salen en unos 8 ms); los hilos ayudan a
  llenar, hasta los runs. Un búfer por tira, del driver (4 bytes por LED), no la zona compartida, que pararía a las
  demás; con esa copia, el programa puede tocar su imagen mientras sale la anterior (lo por decidir del 3). Si se
  llenan todas y luego se mandan todas, cambian a la vez; si cada hilo manda la suya al acabar, en momentos
  distintos. La única espera, la de un `show()` sobre una tira que aún no ha acabado, puede dormir el hilo como un
  `sleep`, sin parar a los demás. En la ESP32, lo mismo: `rmt_transmit` ya vuelve sin esperar, y la espera pasaría
  al `show()` siguiente de esa tira.
  Y Eduardo, después: *«coger una imagen, descomponerla en bandas para enviarlas a una línea de varias matrices de
  por ejemplo 16 x 16 leds es un algoritmo sencillo y tenemos el máximo de paralelismo que se puede tener.»* El
  tiempo de una imagen, el de la banda más larga (30 µs por LED: una matriz, 8 ms; dos, 16; cuatro, 31): tantas
  bandas como pines, y cortas. Repartirla desde BP, píxel a píxel, es lo caro (doce matrices, 172 ms, veinte veces
  lo que tardan en salir): va en el native, con el 4 (la imagen entera y cómo están puestas las matrices, en una
  llamada); lo que hay que fijar, el orden de los LEDs en cada matriz, según el cableado. Y con una máquina de la
  PIO por tira, el tope de la RP2350 son 12; una sola puede llevar más si van en pines seguidos (el ejemplo
  `ws2812_parallel` de `pico-examples`: en cada palabra de 32 bits, un bit de cada tira, reordenados por la CPU).
- **Para cerrar lo de las bandas** (Eduardo, 12-dic): *«si la banda es de 16 * 16 y led RGB ocupa un 1cm2 tenemos
  un mural de 192cm en horizontal con la altura que deseemos y 12 bandas verticales. A ver para muchos casos es mas
  que suficiente.»* Con más de doce, dos caminos: *«tal como vayan terminando una banda habría que avanzar a las
  siguientes»*, o varias tiras en una máquina de la PIO, en pines seguidos (*«también es una buena opción»*). La
  altura se paga en imágenes por segundo: cada matriz más en una banda, unos 7,7 ms más por imagen (con seis, un
  metro de alto, unos 46 ms, unas 21 por segundo); y en RAM, 4 bytes por LED en los búferes de las tiras, y otros
  tantos la imagen en BP (con seis matrices por banda, 72 KB cada uno).
- Y la referencia (§14.13), con cada uno.

#### ✅ `#988` — en el PC con Windows, la VM-C no abre un fichero cuya ruta entera pase de 260 caracteres, y la VM-Java, sí: le falta `longPathAware` en su manifiesto (abierta el 12-dic, de `#987` · Eduardo: *«Si, abre una ficha, no es nada urgente.»*; una suelta · **hecha y CERRADA** el mismo día: `01fd0a8` de `runtime`)

- **Lo visto** (12-dic, con `PathLargo` en una carpeta de 133 caracteres, la de las pruebas en el scratchpad): su
  fichero de 128 bytes, en la VM-C del PC, «error de escritura»; en la VM-Java, escrito. La ruta entera, la carpeta
  y la del programa, pasaba de los 260 de Windows (MAX_PATH). En una placa no pasa: una ruta, 255 bytes como mucho,
  sin carpeta del PC delante. Sí, a quien descomprima el ZIP en una carpeta muy honda.
- **Por qué** (Eduardo: *«En windows no puede haber un path mas grande de 256? Creo que es configurable»*): desde
  Windows 10 (1607), el límite se quita con dos cosas a la vez: el ajuste del sistema, `LongPathsEnabled` (en el PC
  de Eduardo, a 1; en un Windows recién instalado, a 0), y que el programa lo declare en su manifiesto
  (`longPathAware`). La VM-C lleva el de UTF-8 (`win/utf8.manifest`, `#763`), sin él. Java no depende de ninguno
  de los dos: a una ruta larga le pone el prefijo `\\?\`.
- **Lo que pediría:** `longPathAware` en `win/utf8.manifest` (el CLI y el simulador), y probarlo con `PathLargo`
  desde una carpeta larga, en las dos VMs. Por ver: si `fopen`, `stat` y `opendir` de la biblioteca de C (las
  funciones «A» de Windows) lo respetan todas. Con el ajuste apagado seguiría fallando, con su error; para eso, lo
  de Java (el prefijo, en la capa de ficheros del PC), si Eduardo lo quiere.
- **Hecho cuando:** en un PC con el ajuste puesto, las dos VMs escriben, leen y listan un fichero cuya ruta entera
  pasa de 260.
- **Hecho** (12-dic; Eduardo: *«OK, que la red las cuente y luego 988»*): medido antes, con un programa de prueba
  en el scratchpad y una carpeta de 331 caracteres: con `longPathAware`, las funciones de `msvcrt` que usa la VM-C
  (`fopen`, `_stat`, `_mkdir`, `_rmdir`, `rename` y `remove`) pasan de 260; sin él, ninguna. Todas menos una: el
  `opendir` de MinGW copia la ruta absoluta en un búfer de MAX_PATH y, con una más larga, abre sin quejarse y no
  ve nada, o ve otra carpeta. En `runtime`, pues: `longPathAware` en `win/utf8.manifest` (lo enlazan el CLI y el
  simulador), y `host_list` (`fs_host.c`), en Windows, con `_findfirst` y `_findnext`, lo que usaba el `readdir`
  de MinGW por dentro, sin su búfer; los nombres y su orden, los de antes. En Linux, como estaba.
- **Probado:** `samples/RutaHonda.bp`, nuevo, en el corpus: cuatro carpetas de 50 bytes, una dentro de otra, y
  en la última un fichero de 46 (250 bytes, que con la carpeta del programa delante pasan de 260 en cualquier PC);
  se crea, se escribe, se lee, se lista, se copia, se renombra y se borra todo. Antes, en la VM-C, el primer
  `mkdir`, un `Core.IOError`; con el manifiesto nuevo y el listado de antes, todo como en la VM-Java menos
  `listDir`: 0 entradas, y luego 3 en una carpeta vacía. Con los dos, igual byte a byte, desde una carpeta de 120
  caracteres (la ruta entera, 370), dos veces seguidas. Y `PathLargo`, con el que asomó, desde una de 155 (su
  fichero de 128 bytes, a 284): igual en las dos. La red, en verde (24 min): el corpus, 237 de 237, uno más; en
  MOD8, 228 y los 9 SKIP de siempre; con dos workers, 237; las pruebas de C, 135 de 135, con la cuenta; el sim, la
  sombra y `rutas_smoke`, como siempre.
- **Lo que no cubre:** con el ajuste apagado, el de un Windows recién instalado, Windows no lo da aunque lo pida
  el manifiesto: la VM-C sigue sin pasar de 260, con su error, como sin el manifiesto (medido así; el ajuste no se
  tocó); la VM-Java, sí, con el prefijo `\\?\`. Lo mismo en la VM-C pediría las funciones «W» en
  `fs_host.c` (cada ruta, a UTF-16, y con el prefijo). No se hace: Eduardo, el 12-dic, a la propuesta de no
  hacerlo (en una placa no pasa, y en el PC, sólo con una carpeta muy honda y el ajuste apagado): *«OK»*.

#### ✅ `#987` — `Overlay.load` con una ruta de más de 255 bytes: la VM-C la corta sin decirlo, y busca otra; la VM-Java la usa entera (abierta el 12-dic, de `#921`, con el 4 de lo que asomó con el 6 · Eduardo: *«OK»* a que las dos lancen el mismo error, como `#980` · **hecha y CERRADA** el mismo día, en las dos VMs: `96295e3` de `runtime`, `cd4db2e` de `toolchain`)

- **Lo visto** (12-dic, leyendo el código; sin probar): `overlay_load` (`builtins.c`) lee la ruta con
  `read_bp_string` en un búfer de `BPVM_FS_PATH_MAX` (256): la corta en 255 bytes, en el límite de un carácter, y
  nadie mira lo que devuelve. Con la ruta cortada, la carga dice «no encuentro» de una ruta que no es la pedida, o,
  si hay un fichero con ese nombre, carga ése. La VM-Java (`overlayLoad`) usa la ruta entera.
- **Lo que pediría:** como `#980` con `IO.pathAbsolute`: con una ruta de más de 255 bytes, `pathDemasiadoLargo`
  (60032), con el mismo texto en las dos VMs, antes de buscar nada; y un caso en el corpus.
- **Hecho cuando:** un programa que carga con una ruta de 300 bytes recibe en las dos VMs el mismo error, en la red.
- **Hecho** (12-dic): en las dos VMs, lo segundo de `Overlay.load`, tras mirar que se llama desde Main y antes de
  buscar nada: si la ruta no cabe en el tope de un path (256 bytes con el NUL), `pathDemasiadoLargo` (60032), un
  `RuntimeError` como los demás de `Overlay.load`. La VM-C la lee con `read_bp_path` (`#456`), como las funciones
  de ficheros; la VM-Java, con `PATH_MAX_BYTES`, como `pathAbsoluteBp` (`#980`).
- **Probado:** `PathLargo` (en el corpus), con dos casos nuevos: la de 256, que lanza, y una de 255 con su `/`
  delante, que se busca y no está (el texto, con la ruta entera). Igual en las dos VMs, en español y en inglés, y
  por `bp run`; con las de antes, «no encuentro» en las dos, con 256 x en la VM-Java y 255 en la C.
  La red (`compat.sh check`), en verde y como la anterior: el corpus, 236 de 236 (en MOD8, sus 9 SKIP de
  siempre), y las pruebas de C, 119 de 119, una más: es la primera con `test-loaderr` (`#921`).
- **De paso** (no es de esta ficha): en una carpeta de 133 caracteres (la de las pruebas, en el scratchpad),
  `PathLargo` no pudo escribir su fichero de 128 bytes en la VM-C del PC y en la VM-Java, sí: la ruta entera
  pasaba de los 260 caracteres de Windows; abierta como `#988`. Y el micro simulado de este PC no corrió
  `PathLargo`: su flash tiene una `Stdlib` de antes de `getCode` (`#931`).

#### ✅ `#986` — 19 pruebas del Makefile de la VM-C que no corre ninguna red: 17 de antes del 2-oct, cuando `#629` iba a meterlas todas, y 2 del 6-nov (abierta el 12-dic, al meter `test-loaderr` en la red, con el 4 de lo que asomó con el 6 de `#921` · Eduardo: *«OK»* · **hecha y CERRADA** el mismo día: 16, a la red, y 3, fuera con su porqué; `6700314` de `runtime`)

- **Lo visto** (12-dic): de las 138 pruebas `test-*` del Makefile de `runtime`, la red corre 118 (con
  `test-loaderr`, desde hoy). Fuera, 20: `test-compressbench`, a propósito (una medida: su prueba es
  `test-compressnat`; lo dice `compat.sh`), y 19 sin su porqué:
  - de antes del 2-oct: `test-aotgc-control`, `test-arbitro-control`, `test-bios`, `test-driverspi`, `test-fsfb`,
    `test-guidrop`, `test-lfsdirty`, `test-listtrunc`, `test-longnat`, `test-mdnscan`, `test-modhdr`,
    `test-packres`, `test-packskip`, `test-sd`, `test-sdsc`, `test-sqldemo` y `test-xmethodnat`;
  - del 6-nov: `test-cables` y `test-wifi`.

  Una prueba que no corre ninguna red se rompe sin que nadie lo vea: `test-bmgr`, dos veces (`#629`).
- **Lo que pediría:** correrlas; las que salgan en verde, a la red (con su señal en `senal_testc`, si no es la de
  siempre); de las demás, el porqué: arreglarla, o fuera, con él escrito en `compat.sh`, como `test-compressbench`.
  Y, por decidir: que la red cuente sola las `test-*` del Makefile contra su lista y sus excluidas, y se ponga en
  rojo con una nueva que no esté en ninguna.
- **Hecho cuando:** las 19, en la red o fuera con su porqué.
- **Hecho** (12-dic), con las 19 corridas una a una:
  - 14 salieron en verde, y a la red (la lista de `check_testc`, en `compat.sh`): `test-bios`, `test-driverspi`,
    `test-fsfb`, `test-longnat`, `test-packres`, `test-packskip`, `test-sd` y `test-xmethodnat`, con la señal de
    siempre; `test-arbitro-control`, `test-cables`, `test-wifi`, `test-guidrop` y `test-sdsc`, con la suya (en
    `senal_testc`); y `test-lfsdirty`, que no decía nada al final (su veredicto era un texto fijo, de julio):
    ahora dice `[status=OK]` o `[status=FAIL]`, con lo que cuenta.
  - 2, en rojo, arregladas y a la red: `test-modhdr`, en rojo desde el 17-sep (no sabía de MOD9): ahora recorre
    también la subtabla `refs`, y la huella de la receta (`#441`) la mira con los `.mdn` de SQLite que se
    versionan, los de hoy; en un blob de un `.mod` sólo informa (`NatNew8` lleva la de su día, el 15-sep). Y
    `test-mdnscan`, que buscaba un `.mdn` de la ABI 3 que ya no estaba: ahora, el versionado de ARM; en el PC no
    carga (el gate de arquitectura, del 6-sep), y se pide que lo diga; el «no enganchó ni uno», con un `.mdn` de
    la arquitectura del PC.
  - 3, fuera, con su porqué en `compat.sh`: `test-aotgc-control` (un alias de `test-aotgc`, que ya está),
    `test-listtrunc` (`check-sim` ya corre su `list_trunc_smoke.py`) y `test-sqldemo` (`test-sqltexto` corre el
    mismo `SqlDemo` con el compilador y el puente de hoy; ésta, con un `aot_SQLite.c` guardado y los `.mod` que
    haya en `build/sql`; lo dice también el Makefile).

  Del Makefile, hoy: 138 `test-*`; la red corre 134, y las 4 de fuera (con `test-compressbench`) dicen su porqué.
  Si cambia la receta de `bpvm_aot_recetas.h`, `test-modhdr` se pone en rojo hasta que se rehagan los `.mdn` de
  SQLite, como `packs-abi` con la ABI: con otra receta, la placa los rechaza. Y `test-longnat` rehace
  `test/aot_LongNat.c` con el compilador de hoy, como el 24-sep (`0b3205c`), del que era el de antes.
- **Probado:** cada arreglo, saboteado: `Collections.mod` con una `ref` de más en la cuenta, y `SQLite.mdn.ARMV8`
  con un bit de la huella cambiado (`test-modhdr`, en rojo); un pack sin `SQLite.mdn` (`test-mdnscan`, 7 fallos),
  y el 2b con un `.mdn` de ARM (1). La red, en verde: las pruebas de C, 135 de 135 (16 más); el corpus, 236 de
  236 (en MOD8, sus 9 SKIP de siempre); 25 min (la red16, 23). La anterior, en rojo por mí: al meter el
  comentario en `compat.sh`, junté los dos primeros nombres de la lista.
- **Lo por decidir** (que la red cuente sola las `test-*` del Makefile contra su lista y sus excluidas): Eduardo,
  el 12-dic: *«OK, que la red las cuente»*. **Hecho** (`0b8feedb`): en `check_testc`, antes de las pruebas, cada
  `test-*` del Makefile, en la lista o en `fuera` (las 4 de hoy, con su porqué en los comentarios); una que no esté
  en ninguna, en rojo, con su nombre; y también si una de la lista no se ve en el Makefile (una regla escrita de
  otra manera dejaría la cuenta ciega). Probado en una copia de `compat.sh` sin las pruebas, con tres Makefiles:
  tal cual, en verde; con una `test-*` nueva y con «`test-bios :`», en rojo. Y con `check-testc`: «138 test-*, 134
  en la lista y 4 fuera», y las pruebas de C, 135 de 135.

#### 🧊 `#985` — el ZIP en un Linux de ARM64, como la Raspberry de Eduardo: la VM-C y el micro simulado, compilados para él (abierta el 11-dic, de `#921`, con el 6 · 🧊 **para V10**, Eduardo: *«Lo de la Raspberry lo dejamos para V10. De momento lo probamos en el PC.»*)

- **Hoy:** el ZIP (`#921`, el 6) lleva en `bin/` los de Windows y los de Linux de x86-64, compilados en la Ubuntu 22.04
  de WSL (`scripts/linux_bin.py`). El IDE y la VM-Java son Java; la VM-C y el micro simulado, no: en un Linux de
  ARM64, los de `bin/` no arrancan.
- **Lo que pediría:** compilarlos para ARM64 (con un compilador cruzado en la 22.04, o en la Raspberry), con la misma
  glibc de tope; que el IDE y `bp` cojan los de su arquitectura; y la prueba de Linux de `montar-zip.sh`, en ella.
- **Hecho cuando:** por decidir (Eduardo), para V10.

#### ✅ `#984` — una ruta con `\`: en la placa, una letra del nombre; en el PC con Windows, las dos VMs la toman por una barra (`d\b.txt`: en la placa, un fichero suelto; en el PC, dentro de `d`) (abierta el 11-dic, de paso, con `#983` · Eduardo, el mismo día: *«yo creo que una \ es un error»* · **hecha y CERRADA el 11-dic**, la (a), en las dos VMs, el micro simulado y la S31: `8617115` de `runtime`, `d636d32` de `toolchain`)

- **Lo visto** (11-dic, al probar `..\x` para `#983`): un programa en `/app/rutas` con `writeFile("c\\b984.txt", …)`
  y, tras `IO.mkdir("d")`, `writeFile("d\\b984.txt", …)` (en BP, `"\\"` es una `\`). En el micro simulado (LittleFS,
  como la placa), los dos se escriben en la carpeta del programa con la `\` en el nombre (`/app/rutas/c\b984.txt`), y
  `fileExists("d/b984.txt")` da false. En la VM-Java (como el IDE y con `--workdir`) y en la VM-C del PC
  (`--basedir`), en Windows, la `\` es una barra: el primero falla (60024, «error de escritura»: no hay carpeta `c`) y
  el segundo va a `d/b984.txt`. Las dos VMs del PC dicen lo mismo; la placa, otra cosa: con una `\`, lo que se depura
  en el PC no es lo que hace el micro. En Linux (`#921`), la `\` es una letra, como en la placa. Con «..», ya no:
  `#983` no lo admite con ninguna de las dos barras.
- **Las salidas** (dichas a Eduardo): (a) que una `\` no se admita en una ruta, en todas partes, con un error con su
  número (como «..»); (b) que sea una barra en todas partes (la VM de la placa la cambia por `/`); (c) dejarlo así,
  documentado. Propuesta: la (a). En Windows no puede haber un nombre con `\`, así que un programa que la use no puede
  hacer lo mismo en los dos lados: mejor un error claro en los dos que un fichero en otro sitio; y sin cambiar nada
  por detrás, como haría la (b).
- **Decidido** (Eduardo, 11-dic): *«#984 yo creo que una \ es un error.»* La (a): una `\` en la ruta de un programa,
  un error con su número, en las dos VMs y en la placa, como «..» (`#983`).
- **Por mirar antes de hacerlo:** en el PC, con `--workdir` (la VM-Java) y con `--basedir` (la VM-C),
  `App.projectPath()` da la carpeta de Windows, con `\` (en la prueba, `<tmp>\wd_c\sub`). Una ruta absoluta hecha con
  ella (lo de `#981`: *«que el programador se encargue de convertir los path relativos en absolutos»*) no puede fallar
  por eso: qué hacen hoy las dos VMs con una así, y si la carpeta tiene que salir con `/`.
- **Mirado** (11-dic, antes de hacerlo): con `bp run` y en el IDE, `App.projectPath()` no lleva `\` (con `bp run`,
  `""`; en el IDE, `/app/<proyecto>`). Con `--workdir` y con `--basedir` fuera de la flash, sí (la VM-Java la da con
  `\` aunque se le pase con `/`; la VM-C, como se le da), y una ruta absoluta hecha con ella vale en las dos: `C:\…`
  es una dirección con esquema (`#362`: *«de regalo, en el host un "C:/..." no es relativo»*), que no se mira, como
  con «..». No hacía falta tocar la carpeta.
- **Hecho** (11-dic), la misma regla en las dos VMs: una `\` en la ruta de un programa (`conBarraInvertida` en la
  VM-Java, `bpvm_fs_con_barra_invertida` en la VM-C; una con esquema, `pack:P/x` o en el PC `C:\…`, no se mira). «..»
  se mira antes: `..\x` sigue siendo «path con '..'» (60037). Las funciones de ficheros lanzan un `IOError`
  «path con '\'», con su número, 60038 (el siguiente de `ficheros.properties`), antes de buscar la ruta en ningún
  sitio, también `fileExists` e `isDirectory`; `IO.pathAbsolute`, un `RuntimeError` con el mismo número. Una imagen o
  una fuente, sin cargar; una base de SQLite, sin abrir. En la VM-C (`8617115`), `read_bp_ruta_leer` da -3 y
  `mensaje_de_ruta` pone el mensaje, en `throw_ruta` y en `pathAbsolute`; `bpvm_fs_resolve` y la BIOS, NULL. En la
  VM-Java (`d636d32`), en los cuatro sitios de «..». El mensaje, en `Vm` (la `\`, escapada en el `.properties`; las
  tablas de la C, regeneradas). La documentación: la referencia (§13.11, en las dos lenguas: la barra es `/`; y
  `pathAbsolute`), `BUILTINS` (la 68) y `PENDIENTES` (`pathAbsolute`, entre los `RuntimeError` a secas).
- **Probado:** `RutaFueraFlash`, con tres rutas más (`c\x`, `/data\x`, `\x`) y la `\` también de destino de `rename` y
  `copyFile`, cada ruta con su código: 121 `IOError` 60037 y 53 con 60038, 7 `RuntimeError` 60037 y 3 con 60038, igual
  en las dos VMs. `rutas_smoke`: una relativa con `\` en los ocho sitios de `RutasRel` (60038), y una imagen con `\`,
  relativa y absoluta, sin cargar, en los de `RutasPlaca`; con el micro simulado de antes, rojo: en la flash escribía
  `c\r984.txt` como nombre, y en la SD fallaba al escribir (60024) y cargaba la imagen. La fachada (`test_fs_vfs`,
  84). SQLite, en un micro simulado con base de datos: con `\`, relativa o absoluta, no se abre ni deja nada (el de
  antes las abría, con la `\` en el nombre). Las 98 pruebas de la VM-Java. La red, VERDE (23 min: el corpus 236 en
  MOD9, 227 y los 9 SKIP de siempre en MOD8, 236 con dos workers; las pruebas de C, 118; el micro simulado, 17;
  `rutas_smoke`, 30).
- **Visto de paso:** en la propia placa no coincidían la flash y la SD. En la flash (LittleFS), la `\` era una letra
  del nombre; en la SD (FatFs), una barra, como en Windows. Con la regla, lo mismo en todas partes.
- **En la placa** (11-dic, la S31, en la misma tarea de las rutas): la imagen nueva, con `nm` antes de grabar (los
  packs sellados, sin regrabar). Por el cable (`rutas_placa.py`), 22 de 22: la `\`, 60038 en `/app/rutas`, en `/app` y
  en la SD, y la imagen con `\`, sin cargar en los cinco sitios de `RutasPlaca`, también en la SD. `RutaFueraFlash`,
  por `bp run --placa`: los mismos códigos que en el PC, línea a línea (197 líneas). En la flash, nada con `\`.

#### ✅ `#983` — `"../x"`: la VM-C la resuelve, sube a la carpeta de arriba (en la flash y, desde `#981`, en la SD), y la VM-Java la rechaza (`sandbox: path escapa del workdir`, con código 0); la referencia dice que falla en la placa (abierta el 11-dic, en la placa de `#981` · Eduardo, 11-dic: *«De momento no soportamos '..'»* · **hecha y CERRADA el 11-dic**, en las dos VMs, el micro simulado y la S31: `a4d7a38` de `runtime`, `264e0a2` de `toolchain`)

- **Lo visto** (11-dic, al probar «.» en la SD para `#981`): un programa en `/app/rutas` con
  `writeFile("../sube981.txt", …)`. El micro simulado lo escribe en `/app/sube981.txt` (y en la SD, desde `#981`, en
  la carpeta de arriba también), e `IO.pathAbsolute` dice `/app/rutas/../sube981.txt`: la VM-C no mira el «..», lo
  resuelve el sistema de ficheros, que sube una carpeta (más allá de la raíz, LittleFS falla, `LFS_ERR_INVAL`). La
  VM-Java, como el IDE, lanza un `RuntimeError` con código 0: «sandbox: path escapa del workdir: ../sube981.txt» (su
  workdir es la carpeta del programa). En el PC, a mano: la VM-Java con `--workdir`, igual; la VM-C con `--basedir`,
  lo escribe en la carpeta de arriba, en el disco del PC.
- **La referencia**, de antes de `#981` (§13.11): «Y una relativa que sube (`"../x"`) falla en la placa y en el IDE».
  En la placa no falla. (La del párrafo de arriba, que `/../x` no sale de la raíz y falla, sí es así, en las dos VMs:
  `#810`.)
- **Para decidir** (Eduardo): (a) que falle también en la VM-C: una relativa no sale de la carpeta del programa, como
  en la VM-Java y como dice la referencia, con un error con su número (`#931`); (b) que suba en las dos, como en la
  placa: por la regla de `#981` (*«'x' habría que entenderlo como './x'»*), `"../x"` es `App.projectPath()` +
  `"/../x"`, la carpeta de arriba, donde la VM-Java ya deja escribir con la ruta absoluta (`/app/x`): dentro de la
  flash, su rechazo no protege nada. Lo que sí protege es el disco del PC: con la (b), no se sale de la flash del IDE
  ni de la carpeta de `--workdir` o `--basedir` (falla, como `/../x`), y la VM-C del PC, que hoy sale, tampoco.
  Propuesta: la (b).
- **Decidido** (Eduardo, 11-dic): *«OK. De momento no soportamos '..' . O se indica el path absoluto, o el relativo de
  './' en adelante.»* Ni la (a) ni la (b): «..» no se admite, ni en una relativa ni en una absoluta (tampoco
  `/data/../x`, que la placa usaba sin salir de la flash).
- **Hecho** (11-dic), la misma regla en las dos VMs: un trozo entre barras que es «..» (`conPuntoPunto` en la VM-Java,
  `bpvm_fs_con_puntos` en la VM-C; una ruta con esquema, `pack:P/x`, no es de ficheros y no se mira). Las barras, `/`
  y `\`: en Windows, `..\x` también sube (la VM-Java lanzaba «sandbox: path escapa del workdir» y la VM-C del PC
  escribía en la carpeta de arriba); en la placa, la `\` es una letra más y `..\x`, un nombre. No se admite en
  ninguna, para que sea lo mismo en todas (lo demás de la `\`, `#984`). Las funciones de ficheros lanzan un `IOError`
  «path con '..'», con su número, 60037 (el siguiente de `ficheros.properties`), antes de buscar la ruta en ningún
  sitio, tampoco en el pack en ejecución (que busca por el nombre del fichero: `"../x.png"` le daba su `x.png`);
  también `fileExists` e `isDirectory`, como con un path demasiado largo. `IO.pathAbsolute`, un `RuntimeError` con el
  mismo número (no toca ficheros). Una imagen o una fuente de la GUI, sin cargar (como un path demasiado largo); una
  base de SQLite, sin abrir (la capa de ficheros de la BIOS). En la VM-C (`a4d7a38`), `read_bp_ruta_leer` y
  `throw_ruta` en los dieciséis sitios de los builtins que leen la ruta de un programa, y `bpvm_fs_resolve` da NULL;
  el marco de la pila de los builtins, el mismo (1800 bytes en la Pico, con `-fstack-usage`). En la VM-Java
  (`264e0a2`), en `sandboxPath`, `enPcSinLanzar`, el envoltorio del pack y `pathAbsoluteBp`. El mensaje, en `Vm` (el
  de las dos VMs), con las tablas de la C regeneradas. Fuera, lo que carga módulos (`Overlay.load`, un RUN, un
  `import`): no son funciones de ficheros. La documentación: la referencia (§13.11, en las dos lenguas: las rutas y
  `pathAbsolute`), `BUILTINS` (la 68: `pathAbsolute("a/../b")` ya no da `a/../b`) y `PENDIENTES` (la limitación, *de
  momento*).
- **Probado:** `RutaFueraFlash` (en el corpus desde `#810`), reescrita: siete rutas (`/../x`, `/a/../../x`,
  `/data/../x`, `../x`, `a/../x`, `..\x`, `a\..\x`) por las funciones de ficheros, `File` y `pathAbsolute`: 121
  `IOError` y 7 `RuntimeError`, todos 60037, igual en las dos VMs, también por `bp run` (el camino del usuario).
  `rutas_smoke`: `"../x"` y `pathAbsolute("../x")` en los ocho sitios de `RutasRel` (60037), y una imagen con «..»,
  relativa y absoluta, sin cargar, en los de `RutasPlaca` (el micro simulado y la VM-Java como el IDE); con el micro
  simulado de antes, rojo (escribía `../x` y cargaba la imagen). La `\`, en los cuatro sitios (el micro simulado, la
  VM-Java como el IDE y con `--workdir`, la VM-C con `--basedir`): 60037, y nada escrito en ningún sitio. Las pruebas
  de la fachada (`test_fs_vfs`, 81): «..» entre barras, al principio y al final; no «.», «...», «..x» ni un esquema.
  SQLite, en un micro simulado con base de datos: con «..», relativa, absoluta o con la `\`, no se abre ni deja nada;
  con `./x`, en la carpeta (el de antes la abría arriba). Las 98 pruebas de la VM-Java. La red, VERDE, dos veces:
  antes de la barra de Windows y con ella (23 min: MOD9 236; MOD8 227, con los 9 SKIP de siempre; dos workers 236; la
  cápsula 59; las pruebas de C, 118 de 118; el micro simulado, 17 de 17; `run_tarea_smoke`, 49; `rutas_smoke`, 30).
- **En la placa** (11-dic, la S31, con el OK de `#981`): la imagen nueva, con `nm` antes de grabar (el texto y el
  rodata en sus páginas de 64 KB y el heap quieto: los packs sellados, sin regrabar; en la placa, `packRamBase` y la
  zona, los de antes). Por el cable (`rutas_placa.py`), 22 de 22: `"../x"`, 60037 en `/app/rutas`, en `/app` y en la
  SD, y la imagen con «..», sin cargar, en los cinco sitios de `RutasPlaca`. Y `RutaFueraFlash`, por `bp run --placa`:
  los mismos códigos que en el PC, línea a línea (136 líneas; el texto, en inglés: la placa no tiene `language`).

#### 🧊 `#982` — el caso G de `run_tarea_smoke` otra vez en ROJO, y ahora tres de tres: 200 RUN de un programa vacío, ~1,5 s con la tarea `run` contra ~0,54 con `--run-viejo` (el tope, el doble más 0,3) (abierta el 10-dic, en la red de `#980` · viene de `#812` · el 12-dic, mirada, y no se reproduce: el caso G dice ya lo de cada RUN, `eb48077` de `runtime`; **pendiente** de la próxima vez que salga rojo · Eduardo, 15-dic: abierta **hasta las pruebas finales** · 🧊 **para V10**, Eduardo, 19-dic)

- **Lo visto** (10-dic, 22:38, en la red de `#980`): el sim, 15/16, ROJO sólo por el caso G (1,48 s contra 0,52). Solo,
  dos veces seguidas, con la máquina quieta (la CPU en reposo; el temporizador de Windows, en 15,625 ms): 1,53 contra
  0,55 y 1,50 contra 0,54. La VM-C es la misma que pasó unas horas antes la red de la parte 3 de `#931` (VERDE, el sim
  16/16): `#980` no la toca, es de la VM-Java.
- **De antes:** `#812` (cerrada el 13-nov, en el archivo de V8) era este filo: el 9-nov, 1,41 contra 0,47, y solo,
  1,16–1,23; después, dos rojos más en la red (1,47 contra 0,53; 1,38 contra 0,52, con la carga de los otros grupos),
  que pasaron al repetirlos. Eduardo, entonces: *«si vuelve a salir en ROJO, se repite con la máquina quieta antes de
  buscar»*. Hoy se repitió y siguió rojo: se reproduce en unas condiciones, y son ésas las que hay que encontrar. El
  13-nov, con la máquina quieta, un RUN costaba 1,1 ms con la tarea y 1,35 con `--run-viejo`; hoy, 7,5 y 2,7.
- **Por mirar:** el tiempo de cada RUN, uno a uno (el medidor de `#812`, `mide_run.py`, ya no está): si unos esperan
  ~15 ms y otros nada (una espera con plazo que el temporizador de 15,6 ms alarga) o todos un poco más (la CPU).
- **Lo mirado** (12-dic; Eduardo: *«OK, la #982 está bien»*): leído el relevo entero de la tarea `run` —el programa
  que `io` cuelga en la cola, el fin, el despertar de `io` (con la marca de `#812`) y el semáforo `hecho`—: ningún
  aviso se pierde, y en un RUN normal no vence ninguna espera con plazo. Y medido RUN a RUN, con un medidor en el
  scratchpad (el cable del smoke y el `elapsedMs` del EXITED), en las condiciones del caso G: la mediana, 2,5 ms con
  la tarea y 2,6 con `--run-viejo`; lo mismo con el temporizador de Windows a 15,625 ms (el del 10-dic) que a 1, y
  con la Ubuntu de WSL en marcha. Con el sim en el modo de eficiencia de Windows (EcoQoS), o en los núcleos E (la
  CPU, una i9-12900HK, híbrida), los dos modos, más lentos, pero por igual. En todo, la VM, de 0 a 2 ms por RUN. No
  se reprodujo; el PC, sin batería y en el modo equilibrado.
- **Hecho** (Eduardo: *«ok»*, a que el caso G lo diga): el caso G dice, de los dos modos, lo de cada RUN —la mediana,
  el p90, el máximo, cuántos pasan de 5 ms y lo que tarda la VM (`elapsedMs`)— y el temporizador de Windows en ese
  momento (`eb48077` de `runtime`); lo que juzga, igual. Probado: el smoke, en verde (49 comprobaciones); y
  saboteado sin tocar el código, rojo las dos veces y diciendo dónde: con `--ensayo-hecho=5` (`run` tarda 5 ms en
  avisar, como un despertar que falla), la VM, mediana 12 ms; con el sim en el modo de eficiencia, la VM, mediana 1
  (el tiempo, fuera). Y el frente del sim de la red (`check-sim`), en verde.
- **Lo que queda:** que vuelva a salir rojo, y leer en su línea dónde se va el tiempo. El temporizador cambia solo
  (el 12-dic, en una hora, de 1 ms a 15,625 y vuelta): lo pide algún programa del PC; por eso se lee en cada medida.
- **Hasta las pruebas finales** (15-dic; a cerrarla por no haber vuelto a salir, recordado su criterio del 14-nov, que
  ninguna se cierra por no repetirse, Eduardo: *«OK, las dejamos de momento, al menos hasta las pruebas finales»*):
  abierta. Desde el 12-dic, el caso G, verde en todas las redes.
- **A V10** (Eduardo, 19-dic, al acabar las placas de las pruebas finales: *«#934 y #982 a V10»*): abierta, como
  todo lo que no se ha vuelto a ver; si sale rojo, su línea dice dónde se va el tiempo.

#### ✅ `#981` — `IO.pathAbsolute` en la placa: de una ruta relativa dice `/app/<proyecto>/x`, y `writeFile` la escribe en la raíz, `/x` (abierta el 10-dic, de paso, con `#980` · Eduardo, 11-dic: una ruta relativa, relativa a la carpeta del programa, en todas partes, en V9 · **hecha y CERRADA el 11-dic**, en las dos VMs, el micro simulado y una placa, la S31: `d9bd0c1` y `4c96ecf` de `runtime`, `d65d9a3` de `toolchain`; a la P4, cuando `Estacion` abra `/estacion.db`)

- **Lo visto** (10-dic, en el micro simulado, un programa en `/app/largo`): `pathAbsolute("corto.txt")` da
  `/app/largo/corto.txt`, y `writeFile("corto.txt", …)` deja el fichero en `/corto.txt`; `readFile` lo encuentra,
  porque busca primero en la carpeta del programa y después en la raíz.
- **Por qué:** dos decisiones de antes que no se miraron juntas. `pathAbsolute` es «el nombre que el FS va a usar»,
  función pura de la ruta y de la carpeta del proyecto (`#484`, 9-sep; así lo dice la referencia, §13.11). Y en la
  placa una ruta relativa se escribe en la raíz y se lee buscando antes en la carpeta del programa (`#823`, 14-nov;
  Eduardo: *«es el programador el que tiene que decidir donde quiere crear los ficheros»*; documentado en la misma
  §13.11, con `/data` de recomendación). En el PC no pasa: la VM-Java escribe en la carpeta del programa, la que da
  `pathAbsolute`.
- **Para decidir** (Eduardo): (a) decirlo en `pathAbsolute`: es el nombre con que se busca al leer; al escribir, en
  la placa, una relativa va a la raíz. Lo mínimo, y las dos decisiones se quedan como están. (b) Que en la placa diga
  dónde se escribe, la raíz: entonces no es dónde se lee un fichero que esté en la carpeta del programa. (c) Que en la
  placa la relativa se escriba en la carpeta del programa: es volver sobre `#823`. Propuesta: la (a).
- **Decidido** (Eduardo, 11-dic), otra regla, que cubre las tres: *«las aplicaciones han de poder trabajar con path
  relativos y con path absolutos. […] Nosotros podemos trabajar con el path de la aplicación como path base. […]
  Entonces './' hay que entenderlo como App.getPath() y 'x' habría que entenderlo como './x'. Si las funciones de
  archivos solo soportan path absolutos, se documenta y entonces que el programador se encargue de convertir los path
  relativos en absolutos.»* De esas dos formas, a la propuesta, la primera (*«OK»*; *«Y si en V9»*): las funciones de
  ficheros entienden «x» como `App.projectPath()` + «/x», en todas partes, al leer y al escribir: `writeFile("x")` es
  `writeFile(IO.pathAbsolute("x"))`. La otra, sólo absolutas, o lanza con una relativa (y rompe lo que hoy funciona en
  el IDE) o calla, que es documentar la trampa de hoy. Vuelve sobre `#823`. Con cuatro puntos, también a la propuesta:
  1. Sin proyecto (`/app/X.mod`), la carpeta del programa es `/app`, como ya hace el IDE.
  2. En una VM del PC lanzada a mano, la carpeta desde la que se lanza, como hoy (con `--workdir`, otra); propuse la
     del `.mod`, y al mirarlo no: `pathAbsolute` sacaría por el stdout rutas del PC (lo que quitó `#484`; `IoPathAbs`,
     del corpus, daría otra cosa en cada máquina), en la VM-Java esa carpeta decide también dónde se buscan los
     módulos, y es lo que dijo Eduardo el 14-nov de un programa del PC (*«los ficheros se crean según desde donde se
     llama el programa»*). Con la corrección, *«OK»* (11-dic).
  3. Al leer, sólo en la carpeta del programa, sin buscar después en la raíz ni en `/app`; los recursos de los packs,
     por su nombre, como hoy.
  4. `Estacion` abre su base, `estacion.db`, en la raíz, con la `/` delante (*«La aplicación de la estación que añada
     '/' al nombre de la BD y problema resuelto»*). Es de Eduardo: antes de que llegue a la P4 una imagen con esto.
- **El plan:** el mapa de lo que toca —las operaciones de ficheros de las dos VMs, la base de datos, las imágenes y
  los sonidos, `App.projectPath()`, los programas y las pruebas que usan relativas, la documentación (la referencia
  §13.11, la guía del IDE, `BUILTINS`, `AGENTS.md`)—; después, Java → C → placa.
- **Al hacer el mapa, una corrección** (dicha a Eduardo): «la VM-Java ya cumple tu regla» era falso. Escribía y leía
  en su carpeta, pero en el IDE `App.projectPath()` y `App.mainModulePath()` daban rutas del PC, que las funciones de
  ficheros rechazaban (`readFile(App.projectPath() + "/x")`: «path absoluto rechazado por sandbox»), y las imágenes
  se leían de la carpeta desde la que se lanzó la VM.
- **Hecho** (11-dic), en la VM-C (`d9bd0c1` de `runtime`): la regla, una función, `bpvm_fs_del_programa`, la misma que
  da `IO.pathAbsolute`, en el mismo búfer (uno más agrandaría la pila del `switch` de los builtins). Las funciones que
  escriben, borran o crean, con ella; las que leen, con `bpvm_fs_resolve`: la carpeta del programa y, si no está, los
  packs (ya no tal cual ni `/app`). Lo que no cabe con la carpeta, «path demasiado largo» (antes se truncaba y se
  buscaba otro fichero). Un programa suelto (`/app/X.mod`), con carpeta, `/app`. Los mensajes, con la ruta del
  programa. `listDir("")`, la carpeta, como `"."` (y como la VM-Java). La capa de ficheros de la BIOS (la base de
  SQLite y su journal), también. La VM-C del PC, con `--basedir` absoluta. En la VM-Java (`d65d9a3` de `toolchain`):
  `carpetaDelPrograma()`, la de la placa si su carpeta está en la flash (el IDE), la del PC si no (`--workdir` a
  mano); la dan `App.projectPath()` y `pathAbsolute`, y con ella se mide el tope, como en la C; `mainModulePath()`, la
  de la placa; una absoluta dentro de su carpeta vale; las imágenes, los packs y después la carpeta. Y la
  documentación: la referencia (§13.11, `App`), la GUI, la guía del IDE (con las suyas en inglés), `SHOT_FORMAT`,
  `BUILTINS`, `AGENTS.md`, la ayuda de `bp` (`get /app/X.shot`) y los comentarios de `App` e `IO` (sin mover una
  línea: su `.mod` y su `.dbg`, los mismos).
- **Probado:** `rutas_smoke`, nuevo, en la red (`check-sim`): tres programas —las funciones de ficheros con relativas;
  la carpeta, el principal, la raíz y las imágenes; el tope de 255 bytes con la carpeta— en siete sitios: el micro
  simulado en `/app/rutas` y en `/app`, la VM-Java como el IDE en los dos, la VM-Java con `--workdir` y la VM-C con
  `--basedir`, absoluta y relativa; lo esperado, y lo mismo byte a byte. Con el micro simulado de antes, rojo en
  cuatro casos, los cuatro por lo que arregla esto. `test-fsvfs`, 16 comprobaciones más. La pila, con la orden de la
  Pico: `bpvm_call_builtin`, de 2136 a 1800 B (el búfer de 600 de `readFile` fijaba el marco); en la BIOS, +96 B en el
  camino de SQLite, que corre en la pila del run (16 KB; el peor caso medido, unos 6,5). La red, VERDE (23 min: 236 en
  MOD9, 227 en MOD8 con los 9 SKIP de siempre, 236 con dos workers, las 118 pruebas de C y el micro simulado, 17/17,
  con `rutas_smoke`); también el caso G de `run_tarea_smoke`, esta vez: `#982` sigue abierta (un fallo intermitente no
  se cierra por no salir).
- **Por el camino**, una regresión mía, cazada antes de la red: `listDir("")`, que la VM-C de antes resolvía a la
  carpeta del programa, daba error. Arreglada, y en `rutas_smoke`.
- **La carpeta del `.mod`** (Eduardo, 11-dic, a lo que quedaba por decidir, un programa fuera de `/app`: *«la carpeta
  del .mod»*), en la VM-C (`4c96ecf`): la de su `.mod`, esté donde esté: `/data/X.mod` → `/data`; `/app/<p>/sub/X.mod`
  → `/app/<p>/sub` (antes, la del proyecto); `/X.mod` → la raíz, `""`. Y un RUN con una ruta relativa (`X.mod`: a
  mano, en el cable o en `/sys/auto.txt`; el IDE y `bp` mandan la absoluta), la del que encuentra, `/app` (antes,
  ninguna: sus relativas, a la raíz). La VM-Java ya lo hacía. La referencia (§13.11 y `App.projectPath()`) y el
  comentario de `App`, al día.
- **La SD no entendía «.»** (lo destapó la S31): con el programa en `/sd/rutas`, `listDir(".")` daba «could not be
  opened». `"."` llega a la FAT como `/sd/rutas/.`, y con `FF_FS_RPATH 0` FatFs toma «.» por un nombre y lo rechaza;
  también `"./x"` (error de escritura) e `isDirectory(".")` (false). En la flash no: LittleFS se salta «.» y resuelve
  «..». Arreglado en la FAT (`4c96ecf`): `FF_FS_RPATH 1` («Enable relative path and dot names»; la quinta decisión de
  `ffconf.h`, medida en la Pico: +160 B de código y +4 de RAM) y `fat_isdir`, que mira con `f_opendir` una que acaba
  en «.» (`f_stat` no la acepta). `IO.pathAbsolute` no cambia: sigue igual en las dos VMs. Y en la referencia, «`"x"`
  (o `"./x"`)», la regla de Eduardo entera.
- **Probado**, la segunda vuelta: `rutas_smoke`, con una SD en el micro simulado (`fat_imagen.py`): `RutasRel`, con
  `"./x"` e `isDirectory(".")`, en ocho sitios (también la SD), y `RutasPlaca` en `/data`, en `/app/rutas/sub`, en la
  SD y con un RUN relativo; con el micro simulado de `d9bd0c1`, rojos `/data`, `/app/rutas/sub` y el RUN relativo, y
  con el de antes del arreglo de la FAT, `RutasRel` en la SD. SQLite, en un micro simulado con SQLite
  (`make sim SQLITE=1`): la base y su journal en la carpeta, en `/app/rutas`, en `/app`, en `/data` y con un RUN
  relativo (la red no lo prueba: su micro simulado no lleva SQLite, y `test-sqltexto` corre sin carpeta; la VM-Java no
  tiene SQLite). La red, VERDE (22 min: 236 en MOD9, 227 en MOD8 con los 9 SKIP de siempre, 236 con dos workers, las
  118 pruebas de C y el micro simulado, 17/17, con `rutas_smoke` en 30 comprobaciones; también el caso G de
  `run_tarea_smoke`: `#982` sigue abierta).
- **En la placa** (11-dic, la S31, con el OK de Eduardo; *«en S31 tienes suficiente flash y psram, y a demás hay una
  sd»*; a la Pico 2, *«no te cabe el SQLite»*: sólo compilada), los mismos programas por el cable (`rutas_placa.py`):
  la carpeta del `.mod` en `/app/rutas`, en `/app`, en `/data`, en `/app/rutas/sub` y en la SD, con las imágenes de la
  GUI; el tope de 255; el RUN relativo; y SQLite, con su pack: la base y su journal en la carpeta, también en la
  tarjeta. 22 de 22 (con la primera imagen, 21: el «.» en la SD). Los packs sellados (`Gui`, `SQLite`), sin regrabar:
  con `nm`, antes de grabar, el texto y el rodata en sus páginas de 64 KB y el heap quieto; en la placa, `packRamBase`
  y la zona, los de antes.
- **Para la P4** (Eduardo: *«La aplicación de la estación que añada '/' al nombre de la BD y problema resuelto»*):
  antes de grabarle una imagen con esto, `Estacion` con `/estacion.db`; con `"estacion.db"`, abriría una base nueva y
  vacía en la carpeta del programa, y la de la raíz quedaría sin tocar. Lo mismo para cualquier programa de una placa
  que guarde con una ruta relativa: lo de antes sigue en la raíz.
- **De paso, `#983`:** `"../x"` sube en la VM-C y la VM-Java la rechaza; la referencia dice que falla en la placa.

#### ✅ `#980` — `IO.pathAbsolute` con una ruta de más de 255 bytes: la VM-C lanza «path demasiado largo» y la VM-Java la devuelve tal cual (abierta el 10-dic, de paso, con la parte 3 del paso 2 de `#931` · Eduardo: *«980 primero»* · **hecha y CERRADA** el mismo día, en la VM-Java: `a7c56fb` de `toolchain`)

- **Lo visto** (10-dic, al numerar `pathDemasiadoLargo`, 60032): con una ruta de 300 bytes, relativa o con su `/`
  delante, la VM-C lanza «path demasiado largo» (un RuntimeError, 60032) y la VM-Java la devuelve, de 300 y de 301
  bytes. Con una corta, las dos lo mismo (`IoPathAbs`, en el corpus).
- **Por qué:** la VM-C lee la ruta en un búfer de `BPVM_FS_PATH_MAX`, el tope de la SPEC (256 bytes con el NUL,
  `#456`), y lanza si no cabe; y otra vez si no cabe con la carpeta del proyecto delante. `pathAbsoluteBp`, en la
  VM-Java, no mira el largo. `PENDIENTES` (los errores que no llevan su tipo) da por hecho que lanza.
- **Viene de antes:** las dos son espejo una de otra desde `#484`, salvo el tope. Ninguna prueba lo pisaba:
  `PathLargo` mira el tope con `writeFile` y con `IO.File`, no con `pathAbsolute`.
- **Propuesto:** la VM-Java, con el mismo tope, la misma clave y su código; y un caso de `pathAbsolute` en
  `PathLargo`.
- **Hecho:** la VM-Java, como la C: `pathAbsoluteBp` mira los dos topes, el de la ruta sola y el de la ruta con la
  carpeta del proyecto delante, con la misma clave, `pathDemasiadoLargo` (60032), y un `RuntimeError` a secas, como
  dice `PENDIENTES` (no toca ficheros). La VM-C no cambia.
- **Probado:** `PathLargo`, con dos casos nuevos —una de 256 bytes, que lanza, y una de 255 con su `/` delante, que
  cabe—: igual en las dos VMs, en español y en inglés, y por `bp run`; con la VM-Java de antes, «no lanzó». El
  segundo tope, con un programa del scratchpad que mide su carpeta (`App.projectPath()`) y prueba el borde: la
  VM-Java con `--workdir` y la C en el micro simulado, en `/app/largo`, con la misma salida en los dos idiomas. Las
  pruebas de la miVM (98) y del compilador (477). La red, ROJA sólo por el caso G de `run_tarea_smoke`, que mide
  tiempos en la VM-C del micro simulado y es de `#982`; lo demás, verde (27 min: 236 en MOD9, 227 y los 9 SKIP de
  siempre en MOD8, 236 con dos workers; las pruebas de C, 118; el sim, 15/16).
- **Ojo** (no es de esta ficha): en la VM-Java, la carpeta del proyecto es la del PC (`App.projectPath()` ya la da),
  más larga que la de la placa (`/app/<proyecto>`): una ruta relativa que cabe con la carpeta de la placa y no con la
  del PC lanza en la VM-Java y no en la placa. Y de paso, `#981`.

#### 🧊 `#979` — para V10, lo que sigue de los streams del H10: los ficheros, el `TextReader` y el `TextWriter`, los demás canales y los `Data…Stream` (abierta el 10-dic, al cerrar el H10 · los ficheros, decidido por Eduardo; lo demás, a la propuesta, *«OK»*)

El H10 dejó en V9 las clases base (`IO.InputStream` e `IO.OutputStream`) y los streams del socket (`Net.Tcp`) y de la
UART (`Uart.UART`, todas). Lo demás, aquí. Eduardo, 10-dic: *«Si lo de la UART funciona yo creo que para la V9 sería
suficiente y la extensión a los archivos lo podemos dejar para V10.»*
- **Los ficheros** (`IO.File`): su `InputStream` y su `OutputStream`, sobre las mismas clases base (sus ganchos:
  `readRaw_`, `writeRaw_`, `flushRaw_` y `closeRaw_`).
- **El `TextReader` y el `TextWriter`**, en UTF-8, encima de un stream de bytes: la otra mitad del modelo de Eduardo del
  24-oct (`V8_IDEAS` §E8), *«separar la lectur/escritura de la codificación»*. Lo mínimo ya está en `Net.Tcp.recvStr`
  (`#711`): los bytes de un carácter a medias esperan al paquete siguiente.
- **Los demás canales**, los que sean un flujo de bytes.
- **Los `Data…Stream`**: leer y escribir números sobre un stream o un `byte[]`, como `DataInputStream` y
  `DataOutputStream` de Java (la idea de Eduardo del 28-nov, con sus tres cosas por decidir: `PENDIENTES`, «Idea: leer
  y escribir números en un `byte[]`»).
- **Ya decidido en el H10:** sin un `read` que espere a tener los `n` (el `readNBytes` de Java; Eduardo: *«De momento
  no, se puede hacer uno en BP si alguien lo necesita. Yo no utilizo algo así porque puede bloquear el programa.»*).

#### ✅ `#978` — en la Pico, al abrir una UART con un aparato conectado, al programa le llega un `0xFF` que nadie mandó (abierta y cerrada el 10-dic, con la prueba de los streams de la UART con el cable · `fb4eb54` de `runtime`: **CERRADA**; la Metro, con su próxima imagen)

- **Lo visto** (10-dic, la Pico 2 con el cable USB-TTL contra un eco en el PC): «al abrir, disponibles: 1» antes de
  mandar nada, y «una línea» leía `255` y «hola, plac»: ese byte desplazaba todo lo demás (los 4 KiB y los 300, todos
  «distintos»). El eco no lo había recibido (su cuenta, exacta): lo ponía la propia Pico. En la S31, no.
- **La causa** (en el código): al soltarla, `pico_pin_al_reset` deja el pin sin función (`GPIO_FUNC_NULL`), y al
  abrirla, `pico_uart_init_impl` la encendía (`uart_init`) antes de conectar sus pines (`gpio_set_function`). La
  entrada de un periférico sin pin lee 0: la UART lo tomaba por un bit de arranque, y al conectar el pin, con la línea
  en reposo (alta), sus bits salían a 1. Sólo a veces, según los µs entre las dos cosas: con la imagen de `#942`, en
  la primera apertura sí y en las siguientes no.
- **Hecho** (Eduardo: *«si»*; `fb4eb54` de `runtime`): el RX se conecta antes de `uart_init`; el TX, después, como
  siempre (es una salida: conectarlo con la UART en reset podría bajar la línea). Con la imagen nueva, dos veces: «al
  abrir, disponibles: 0», y todos los casos, como en el PC.

#### ✅ `#977` — en MOD8, el destructor de una clase que no es `public` no corre: ni por el GC ni por `owner`, ni el suyo ni el heredado; en MOD9, sí (abierta el 10-dic, en el H10, al probar en MOD8 el destructor de una UART · viene de antes: igual en la 8.1 · Eduardo, a las tres opciones: *«Haz la 1 pero Mod8 da igual, el que importa es Mod9»* · **hecha y CERRADA** el mismo día, en el compilador: `c046783` de `toolchain`)

- **Lo visto** (10-dic): `samples/StreamsUart.bp`, con sus clases sin `public`, daba en MOD8 una línea menos que en
  MOD9 —la del destructor de una UART que se pierde sin soltarla—, igual en las dos VMs. Con una sonda sin nada de la
  stdlib —dos clases con destructor, `Privada` y `Publica`; de cada una, un objeto que se suelta para el GC y un local
  `owner`—, en MOD9 corren los cuatro destructores; en MOD8, sólo los dos de `Publica`. Con `public`, en MOD8 corre
  también el heredado de otro módulo (el `~UART` de una clase que hereda de `Uart.UART`).
- **Viene de antes:** con la 8.1 —su compilador, su stdlib compilada en MOD8 como en la red y su VM Java—, lo mismo.
  (La 8.1 y la 8.5 ya emitían MOD9: MOD8, sólo con `--formato=8`.)
- **Por qué no lo vio la red:** sus samples con destructores (`Destructor`, `DestruyeGc`, `OwnerHondoDtor`…) declaran
  sus clases `public`. `StreamsUart` también, desde hoy, y lo dice en su cabecera.
- **A quién le pasa:** a un programa compilado con `--formato=8` que tenga un destructor en una clase que no es
  `public`: lo que ese destructor suelta no se suelta (en una UART, se pierde lo que esperaba en su stream).
- **La causa** (10-dic, por la noche): en MOD8 las dos VMs sacan la ranura del destructor del marcador
  `Clase#__dtor#n` de los exports (`slotOfMarker` en la VM-Java; `ranura_dtor` en la C), y el compilador sólo
  exportaba los marcadores de una clase `public` (`MivmEmitter`, junto al descriptor). En la sonda, `Publica#__dtor#2`
  y nada de `Privada`. Con la misma causa: `bindMember` ignoraba en silencio el manejador de una clase no pública (lo
  de `#664`, en `PUBLICAR.md`); una hija de `Keyboards.Keyboard` o de `Mice.Mouse` daba «la clase no tiene
  `__despacha`»; y en la stdlib, `Spi.BusDevice` (no es `public` y hereda `~Device`) no soltaba su CS. En MOD9, la
  ranura sale de la subtabla `CLASES`, que lleva todas las clases.
- **Hecho:** de las tres opciones —el compilador, las VMs (subir por los padres hasta un marcador: sólo lo heredado)
  o no arreglarlo—, la del compilador: en MOD8, los marcadores de toda clase (`exportVtableMarkers`, fuera del `if`
  de `public`; el descriptor, como antes). Arregla los cuatro casos; un `.mod` MOD8 ya compilado, al recompilarlo.
- **Probado:** MOD9, igual byte a byte (los 805 `.mod` de los 741 fuentes que compilan, y los 40 de la stdlib; los
  55 que no compilan, los mismos errores); las 477 pruebas del compilador. `samples/DestruyeClasePrivada.bp`, nuevo en
  el corpus —tres clases sin `public`: con su destructor, con el de una madre del mismo módulo y con el `~UART` de
  `Uart.UART`; por el GC y por `owner`—: seis `ok` en MOD9 y en MOD8, en las dos VMs y con dos workers; con el
  compilador de antes, en MOD8, seis `FALLO`. `StreamsUart` vuelve a sus clases sin `public`. La red, VERDE (23 min:
  235 en MOD9, 226 y los 9 SKIP de siempre en MOD8, 235 con dos workers).

#### ✅ `#976` — en el IDE, el «Run on Device» de un proyecto que sale en pack pasaba por el paso del AOT de la placa después de montar el pack: compilaba otra vez para un `.mod` que no sube, y decía que subía (abierta el 9-dic, vista al hacer `#923` · Eduardo, a la pregunta: *«Sí, quitarlo»* · **hecha y CERRADA** el mismo día, `45952ff` de `toolchain`)

- **Lo visto** (9-dic, al hacer `#923`): tras «== compilación OK: NatPack.pack ==», «== AOT: compilando funciones
  native (target arm — del proyecto) ==» y «== AOT: el nativo, dentro de su .mod (1) — sube con él ==». Lo que sube
  es el pack, que ya lleva sus `.mdn` (el paso del pack); el `.mod` de fuera, no. Desde `#974` no acumulaba copias,
  pero costaba un gcc en cada Run y decía algo falso. `bp` no lo hacía.
- **Hecha:** con pack, el «Run on Device» no pasa por el paso de la placa (`FrmMain`, `if (!packRun)`).
- **Visto** por el camino del usuario: el comando `ejecutar_placa` del IDE, sin enseñar la ventana y con un
  `user.home` de prueba, contra el micro simulado, con un proyecto en pack que lleva la `native` en su librería: tras
  montar el pack, sube el pack y sale 42, sin el paso. Con el `FrmMain` de antes delante, la misma prueba enseña los
  dos mensajes. Cerrada.

#### ✅ `#975` — tras compilar las `native` para la placa, el IDE decía «sin funciones native que compilar» (abierta el 9-dic, vista con la prueba nueva de `#923`; ya era así desde el 25-ago · **hecha y CERRADA** el mismo día, `e178324` de `toolchain`, con `#923`)

- **Lo visto** (9-dic, `AotDeBpSmoke`): «[aot] NatUno: 1 thunk(s), 52 B nativo — dentro del .mod» y, detrás, «== AOT:
  sin funciones native que compilar ==». Falso: se acababa de compilar.
- **La causa:** desde el 25-ago, el nativo de la app va dentro de su `.mod`, y el `.mdn` suelto sólo se escribe si no
  estaba el `.mod`. El paso de la placa (el del «Run on Device», `runAotPass`) sólo contaba los sueltos.
- **Hecha:** el paso cuenta también los `.mod` que se llevan dentro su nativo (`AotBuild.Result.fundidos`) y lo dice:
  «== AOT: el nativo, dentro de su .mod (1) — sube con él ==», en los dos idiomas. Es el mismo paso en el IDE y en
  `bp` (`#923`).
- **Visto:** en `AotDeBpSmoke`, lo dice, y lo otro ya no. Cerrada.

#### ✅ `#974` — el nativo de un módulo que el build no recompila se le volvía a sumar en cada build: el `.mod` crecía, y la placa carga todas las copias (abierta el 9-dic, vista con la prueba nueva de `#923`; ya era así, en el IDE · **hecha y CERRADA** el mismo día, `1b01334` de `toolchain`)

- **Lo visto** (9-dic, `AotDeBpSmoke`): un proyecto que sale en pack, con la `native` en una librería que importa el
  main. Dos builds seguidos, sin cambiar nada: la sección native de la librería, de 92 a 184 B.
- **La causa:** el AOT funde el nativo en el `.mod` (`ModFormat.conBloqueNativo`, que acumula: un blob por familia),
  y el build siguiente no recompila un módulo al día que no es raíz (lo importa el main). Así, el AOT le añadía otra
  copia de la misma familia. En el IDE pasa en cada build de un proyecto así y en cada «Run on Device» de uno con
  `native` fuera del main. La placa carga todas las copias (`loader.c`): más arena, y los mismos thunks otra vez. Ya
  era así desde que el nativo va dentro del `.mod` (25-ago).
- **Hecha:** `conBloqueNativo` deja uno por familia también la segunda vez. Si la sección ya trae uno de la familia
  del nuevo (la misma arquitectura y la misma receta: la huella de su cabecera), el nuevo lo reemplaza. Los de las
  otras familias se quedan, en su orden, alineados como los recorre el cargador de C. Con otra familia, lo de
  siempre, byte a byte. No cambian el formato ni la VM-C.
- **Visto:** tres pruebas nuevas en `ModV7SeccionNativaTest`:
  - la misma familia dos veces da un blob;
  - con otra familia delante, ésa se queda;
  - otra receta de la misma arquitectura (el P4 y la C3) se acumula, como siempre.

  Las de miVM, 98 de 98. En `AotDeBpSmoke`, la librería pasa de 92 a 92 B (con la de antes, a 184). La red, VERDE
  (18:19–18:48): MOD9, 232 de 232; MOD8, 223 y sus 9 SKIP; con dos workers, 232. Cerrada.

#### ✅ `#973` — la placa guarda 32 puntos de parada: si se llenan, el IDE no pone los demás y no lo dice (abierta el 9-dic, vista al hacer `#970`; ya era así · decidida el mismo día, Eduardo: *«Pones el límite en 32 breakpoints»*, y el IDE avisa · **hecha y CERRADA** el mismo día, `158f53e` de `toolchain`)

- **Lo visto** (9-dic, en el código): la tabla de la VM-C tiene 32 sitios (`BPVM_MAX_BREAKPOINTS`, 8 bytes cada uno);
  llena, `SET_BP` contesta `-1`, y el IDE (`applyDeviceBreakpoints`, `alineaLosPuntosDeLaPlaca`) se lo calla: ese
  punto no para. Una línea puede gastar varios sitios: la de un `for`, dos (`#948`); la de un `finally` de una línea,
  uno por copia (`#970`). El paso de la placa, que usa uno temporal, ya se apaña sin sitio: va instrucción a
  instrucción, más lento.
- **Lo que le propongo a Eduardo:** que el IDE lo diga, en la consola y a la IA: que la placa no admite más puntos
  (32) y cuál no se ha puesto. Subir el número cuesta RAM en todas las placas (8 bytes por punto), y la C3 y la C6
  van justas.
- **Decidido** (Eduardo, 9-dic: *«Pones el límite en 32 breakpoints, si se quiere añadir uno el IDE avisa que se ha
  llegado al límite. En toda mi vida nunca he tenido 32 breakpoints en una sesión, es un límite mas que
  razonable»*): 32, los de la tabla de la placa, y el aviso al poner uno de más.
- **Hecha:** el IDE admite 32 puntos de parada entre todos los ficheros (`DebugSession.MAX_PUNTOS`, el
  `BPVM_MAX_BREAKPOINTS` de la placa), en el PC y en la placa: con 32 puestos, uno más no se pone, y lo dice, en la
  ventana y a la IA («Se ha llegado al límite de 32 puntos de parada: para poner éste, quita otro»), como el de una
  línea sin código (`#969`). Y como una línea puede ocupar más de un sitio en la placa, si aun así no le caben, la
  consola dice en qué línea no parará, una vez por línea y sesión; antes, nada. En el PC no sale: la VM-Java no tiene
  ese límite. La guía del IDE (§11), en los dos idiomas. Sólo el IDE.
- **Visto:** en la prueba de los pasos, dos guiones más, con 17 `for` de una vuelta (34 sitios en la placa): AG, el
  IDE admite 32 puntos, el 33 no y lo dice, y quitado uno, sí; AH, el PC para en los 17 y la placa en los 16 primeros,
  y su consola dice que el de la 55 no tiene sitio (en el PC, nada). 76 de 76. Con el IDE de antes, AG falla (pone
  el 33) y AH también (la consola no dice nada): 74. Los textos (`TextosSmoke`, con las fuentes), bien. La red no
  corre nada del IDE, y el cambio no toca el compilador ni las VMs. Cerrada.

#### ✅ `#972` — en el PC, un punto para en una línea que no se ejecuta: el `then` de un `if` que es lo último del cuerpo de un `while`, de un `try` o del `then` de otro `if`, y la última línea de un `finally` de dos, antes de ejecutarlo; el paso para ahí, en el PC y en la placa (abierta el 9-dic, vista con una sonda al hacer `#970`; ya era así · decidida el mismo día, Eduardo: *«La 0, como #947»* · **hecha y CERRADA** el mismo día, `57b7c84` de `toolchain`)

- **Lo visto** (9-dic, con una sonda en el PC y en el micro simulado, con los jars de `#970`): lo que pone el
  compilador al final de una sentencia compuesta no tiene entrada en la tabla de líneas, y cuenta como de la última
  línea que va delante en el código: el salto atrás de un `while`, lo que cierra los manejadores al final del cuerpo
  de un `try` (`TRY_END`) y el principio del manejador que ejecuta el `finally` con un error. Cuando se llega allí
  saltando desde dentro (un `if` sin `else`, lo último del cuerpo, que es falso), la VM-Java cambia a esa línea sin
  ejecutarla, y para si tiene un punto. En la sonda:
  - un punto en el `then` de un `if` al final del cuerpo de un `while` (`n` de 1 a 3, el `if` cierto con 2): el PC
    para con 1, 2 y 3; la placa, con 2. Igual al final de un `try` con `catch`, y en un `if` dentro del `then` de
    otro;
  - un punto en la última línea de un `finally` de dos: el PC para una vez de más antes de ejecutarlo, al llegar con
    el `if` falso (con un `break` en su `then`) y con un error (lo que guarda el error va delante de la copia); la
    placa, no;
  - el paso sobre desde el `if` falso para en el `then`, en el PC y en la placa (van con las mismas reglas).

  En la placa, los puntos van bien (por dirección, donde empieza la línea). El `for` (su paso no tiene línea, `#948`)
  y el `do` con condición (la suya, `#971`), bien.
- **Java** (`javac` y `javap -l`): el `if` falso salta directo a donde va: a la cabecera del bucle, o en un `try`, a
  la copia del `finally` (no hay `TRY_END`: los manejadores van en una tabla aparte). El `goto` del final del cuerpo de
  un `try` lleva la línea de su `} catch`, y el manejador del error empieza con la primera línea del `finally`.
- **Lo que le propongo a Eduardo:** que lo que pone el compilador al final de una sentencia compuesta, adonde saltan
  sus ramas, y el principio del manejador de un `finally` no tengan línea (la 0), como el final común de una función
  (`#947`): la VM-Java no cambia de línea en ellos, y el punto y el paso paran en la siguiente línea que se ejecuta
  (la condición del `while`, el `finally`, la sentencia de después). Sólo el `.dbg`; el `.mod`, no. En la placa, los
  puntos ya van así. Lo de Java, saltar directo, cambia el código, el `.mod`.
- **Decidido** (Eduardo, 9-dic, entre ésa y darles línea como `javac`: *«La 0, como #947»*). Es un fallo: no se
  publica con él.
- **Hecha:** en el compilador (`MivmEmitter`, `lineaDeRama(0)`), sin línea, la 0, lo que pone él detrás de un cuerpo:
  el salto del final de cada rama de un `if` (el `then` y cada `elseif`) y de cada `case`, el salto atrás de un
  `while` y el de un `do` sin condición, lo que cierra el cuerpo de un `try` (sus `TRY_END`) y el de un `catch`, lo
  que sigue a cada copia del `finally` (la del final, y la de un `return`, un `break` o un `continue`), el principio
  del manejador que lo ejecuta con un error y los `join` de un `parallel`. Como el final común de una función: ni la
  VM-Java ni el paso de la placa cambian de línea ahí. Un error ahí (soltar los `owner` tras la copia del `finally`
  de un `return`, un `join`) sale en la traza con su función y sin línea. Sólo el `.dbg`, que sigue en la 5; el
  `.mod`, igual. La referencia (§17.3), en los dos idiomas.
- Y los `.dbg` de `bpstdlib`, regenerados: eran de la 3 (de `#951`; `#969`, `#970` y `#971` no los rehicieron), y al
  depurar desde el repositorio, el paso por una función de la stdlib iba con las reglas de antes. Recompilada la stdlib
  desde el fuente (su proyecto, con `out/` vacío: si no, da sus módulos por al día y no los recompila): de la 5; sus
  40 `.mod` y el pack, iguales, y de los `.dbg` sólo cambian la tabla de líneas y `starts`. El ZIP no los lleva. En
  `runtime`, el `Hello.dbg` de sus samples, que regenera la red (`ff87265`).
- **Visto:** `LineasDeRamasTest`, con las entradas de la 0, en BP y en JC: 477 de 477. Los 800 `.mod` del corpus,
  iguales, byte a byte; de sus `.dbg`, 324 iguales y 476 con 3111 entradas de la 0 de más, y ninguna otra cambia (424
  de la 0 se van, cubiertas por otra 0 de delante, como la del final de una función tras la del último cuerpo). En la
  de los pasos, un programa nuevo, con un `if` que es lo último de once cuerpos (un `while`, un `do` sin condición, el
  `then` y un `elseif` de otro `if`, un `case`, un `try`, un `catch`, un `finally` con error y sin él, otro al que se
  llega con un `return` y otro con un `break`, y el `default` de un `parallel`), y cuatro guiones, en el PC y en el
  micro simulado: AI, un punto en el `then` de cada uno, que para sólo cuando se ejecuta, y en las mismas en el PC y
  en la placa; AJ, AK y AL, el paso por el final de un `while`, de un `try` y por el error de un `try` con `finally`,
  que ya no paran en el `then`: 84 de 84. Con los jars de antes, los cuatro fallan (en AI, el PC para de más, y la
  placa, no). La red (17:26 a 17:54), VERDE: la paridad, 232; MOD8, 223 y los 9 de siempre; las pruebas de C, 118.
  Cerrada.

#### ✅ `#971` — el código al que se salta sin una sentencia delante se queda con la línea de lo anterior: la condición de un `elseif`, las comparaciones de un `case`, la entrada de un `catch` y la condición de un `loop`; en el PC, el paso y un punto paran en una línea que no se ejecuta, y en la placa un punto no (abierta el 9-dic, vista al hacer `#969`; ya era así; una suelta · decidida el mismo día, Eduardo: *«Como Java»* · **hecha y CERRADA** el mismo día, `25c3acb` de `toolchain`)

- **Lo visto** (9-dic, con una sonda en el PC y en el micro simulado, el `.dbg` del compilador de `#969`): el
  compilador da una entrada en la tabla de líneas a cada sentencia, y lo que pone él antes de una rama (la condición de
  un `elseif`, las comparaciones de un `case`, lo que guarda el error al entrar en un `catch`, la condición del `loop`
  de un `do`) no la tiene: cuenta como de lo que va delante en el código, la última sentencia de la rama anterior. En
  la sonda (`n = 3`; un `if n == 1` con un `elseif n == 3`; un `switch n` con `case 1` y `case 3`; un `try` que divide
  por cero en la 19, con la 20 detrás y un `catch`; un `do` con un `continue` en la primera vuelta y un `print` al final
  del cuerpo, en la 30):
  - el paso sobre, desde el principio, en el PC y en el micro simulado:
    `6, 7, 8, 10, 12, 14, 16, 18, 19, 20, 22, 24, 26, 27, 28, 30, 26, …`. Para en la 8 (el `print` del `then`, al mirar
    el `elseif`), en la 14 (el del `case 1`, al mirar el `case 3`), en la 20 (tras el error, al entrar en el `catch`) y
    en la 30 (tras el `continue`, al mirar la condición), sin ejecutarlas;
  - un punto en la 8, en la 14 o en la 20 para en el PC, sin ejecutarlas, y en la placa no (para por dirección, donde
    empieza la línea); uno en la 30, en el PC, tres veces (la primera, sin ejecutarla), y en la placa, dos.
  - Y con `#969`, en la línea de un `elseif`, de un `case`, de un `catch` o de un `loop` el IDE no deja poner un punto:
    no tienen entrada, aunque haya código.
- **Lo que le propongo a Eduardo:** que el código al que se salta no herede nunca la línea de lo anterior, y que cada
  cosa tenga la línea que tiene en Java (visto el 9-dic con el `javac` de aquí y `javap -l`). La condición de un
  `elseif` y la de un `loop`, con su línea, como las de un `if` y un `while` (en Java, la del `else if` y la del
  `while` de un `do`); y la entrada de un `catch`, con la del `catch` (en Java, el manejador empieza en ella): el paso
  para en ellas, y un punto, igual, en el PC y en la placa. Las comparaciones de un `case`, sin línea, la 0 (en Java,
  un `case` no tiene código: el `switch` es una instrucción, en su línea): el paso va derecho al cuerpo que se
  ejecuta. Sólo el `.dbg`; el `.mod`, no. `#970` es de la misma familia: lo que guarda el error antes de la copia del
  `finally` tampoco tiene línea.
- **Decidido** (9-dic, Eduardo, a la pregunta, en remoto): *«Como Java»*, lo propuesto. Después, `#970`.
- **Hecha:** en el compilador, `lineaDeRama` (`MivmEmitter`): la condición de un `elseif` y la de un `loop`, y la
  entrada de cada `catch`, con su línea; las comparaciones de cada `case` desde el segundo, con la 0 (las del primero
  van con el sujeto, en la línea del `switch`). La línea del `loop` es nueva en el árbol (`DoLoopStmt.lineaDelLoop`):
  la ponen los dos parsers (en JC, la del `while` de `do … while`), y la ida y vuelta de los escritores
  (`ComparaAst`) no la mira, como las demás posiciones. Un `loop` sin condición es sólo el salto atrás, como un
  `endwh`: sin línea, como antes. El `.dbg` sigue en la 4 (la de `#969` no salió de aquí); el `.mod`, igual. Con
  eso, el IDE deja poner un punto en un `elseif`, un `catch` y un `loop`, y no en un `case`, como NetBeans. La
  referencia (§17.3) y la guía del IDE (F9: un `case`, entre las líneas sin código), en los dos idiomas; el texto
  del comando para la IA.
- **Visto:** una prueba nueva del compilador (`LineasDeRamasTest`: la tabla de líneas, en su orden, de un programa
  con un `elseif`, un `switch`, un `try` y un `do`, en BP y en JC; antes, sin el `elseif`, el `case`, el `catch` ni
  el `loop`) y la de `#969`, con sus dos `loop`: 475 de 475. Los 800 `.mod`, iguales, byte a byte. En la prueba de
  los pasos, en el PC y en el micro simulado: Z, con los `loop`, y cuatro guiones más: puntos en un `elseif`, un
  `catch` y un `loop` (AA), uno en la última línea del cuerpo de un `do` con un `continue`, que para dos veces
  (AB), en líneas que no se ejecutan, que no paran (AC), y el paso por todas las ramas (AD): 65 de 65; con los jars
  de `#969`, los cinco fallan (siete fallos: en AB y AC, además, el PC y la placa paran distinto). La red (11:58 a
  12:24), VERDE: la paridad, 232; MOD8, 223 y los 9 de siempre; las pruebas de C, 118. Cerrada.

#### ✅ `#970` — en la placa, un punto en una línea de un `finally` no para cuando se sale del `try` por un error: el bloque se copia en cada salida, y la copia del error va justo detrás de la del camino normal (abierta el 9-dic, vista al hacer `#948`; ya era así · decidida el mismo día, Eduardo: *«Como el PC, sin más»*: el `.dbg` dice dónde empieza cada copia · **hecha y CERRADA** el mismo día, `9b53e8e` de `toolchain` y `9c89c81` de `runtime`)

- **Lo visto** (9-dic, en el `.dbg` de un programa de prueba: `r := a / b` en la 7, dentro de un `try`, y
  `print "suelta"` en la 9, en su `finally`): el compilador copia el bloque del `finally` en cada salida. Tras el
  cuerpo, la del camino normal (en 63), y un salto sobre el manejador; el manejador guarda el error, ejecuta la otra
  copia (en 74) y lo relanza. Las dos entradas de la 9 van seguidas en la tabla de líneas, y lo que guarda el error no
  tiene entrada: cuenta como de la 9. La VM-Java para en la 9 en los dos caminos (con el error, al entrar en el
  manejador: cambia de la 7 a la 9); el IDE pone el punto de la placa donde empieza la línea (`relPcsForLine`), y con
  las dos entradas seguidas ve un solo comienzo, el 63: con el error, la placa no para. Antes de `#948`, igual (el
  primero). En el micro simulado, por ver.
- **Por analizar:** cómo dice el `.dbg` dónde empieza cada copia (la entrada del manejador), sin confundirlo con dos
  sentencias de una misma línea (`if c then x := 1`, en una línea: el PC para una vez); y las demás copias (un `return`
  o un `break` dentro del `try`; el `catch` con `finally`).
- **Analizado** (9-dic, tarde, con dos programas de prueba y sus `.dbg`): pasa siempre que dos copias quedan seguidas
  y la última línea de la primera es la primera de la otra: un `finally` de una línea (lo normal: `f.close()`), o un
  `for` entero (su salto atrás lleva su línea, `#948`). Y no sólo con un error: con un `return` o un `break` dentro de
  un `if` al final del `try` (sin `else`, el `if` salta justo detrás de su copia), las tres copias van seguidas, y en
  la placa el punto sólo para por el `return` o el `break`: ni en el camino normal (las vueltas de un bucle) ni con
  un error. Con un `catch`, la copia del `catch` y la del error, seguidas. El PC para bien en todos (cambia de línea
  al entrar), y los pasos de la placa, también (van instrucción a instrucción, con las reglas de la VM-Java,
  `PasoEnLaPlaca`): sólo fallan los puntos de la placa y del micro simulado. Un separador con la línea 0 no sirve: el
  IDE no cuenta esas entradas (la VM-Java no cambia de línea en ellas). Entre dos copias tiene que haber una entrada
  de otra línea, y eso se ve al dar pasos; o que el `.dbg` diga dónde empieza cada copia.
- **Java** (`javac` y `javap -l`): copia el `finally` igual, y separa las copias con lo que va detrás: el `goto`, con
  la línea de la `}` del `finally` (sin `finally`, el del final del `try`, con la de la última `}`: el paso de Java
  para en esa llave), el `athrow`, igual, y la vuelta de un `return`, con la línea del `return` (el paso vuelve a
  él). Pero con un `break` en un `if` al final del `try`, la copia del camino normal se queda sin entrada: un punto de
  Java en esa línea tampoco para ahí. «Como Java» no lo arregla entero.
- **Propuesto** (por decidir, Eduardo): (1) como el PC, sin cambiar nada más: el `.dbg` dice dónde empieza cada copia
  (una sección nueva; el `.dbg`, a la versión 5, con sus tres lectores) y el IDE pone ahí también el punto de la
  placa; los pasos, como hoy. O (2) el `finally`, con su línea, como el `try` y el `catch`: el paso para en él al
  entrar desde el final del cuerpo, desde un `catch` o con un error, y se puede poner un punto en él; sin tocar el
  formato.
- **Decidido** (9-dic, Eduardo, a la pregunta, en remoto): *«Como el PC, sin más»*, la (1).
- **Hecha:** en el compilador (`MivmEmitter.copiaDelFinally`), cada copia del `finally` a la que se llega sin pasar
  por la sentencia de delante (la del final del cuerpo, la del final de un `catch` y la del manejador del error)
  apunta dónde empieza; al escribir el `.dbg`, las que la tabla no enseña (su entrada va justo detrás de una de su
  misma línea) van a una sección nueva, `starts`, que sólo sale si hay alguna, y el `.dbg` pasa a la 5. Las copias de
  un `return`, un `break` o un `continue`, no: se llega a ellas desde su sentencia, de otra línea. El IDE
  (`DbgFile.relPcsForLine`) pone el punto de la placa también en ellas; la VM-Java (`ModuleManager`) y las trazas de
  la placa (`traza_dbg.py`) la saltan. Los lectores de la 4 ya la saltaban: el IDE de la 8.5 lee un `.dbg` de la 5,
  sin el arreglo. El `.mod`, igual. En los ejemplos, la llevan los 13 programas con un `finally` que compilan (de 1 a
  9 comienzos). La referencia (§17.3), en los dos idiomas.
- **Visto:** una prueba nueva del compilador (`ComienzosDelFinallyTest`: en BP y en JC, un `finally` de una línea
  con un error, con un `catch`, y con un `break` o un `return` en un `if`; un punto por cada copia, y sin los
  `starts`, los de antes) y una más de la VM-Java (`LineasDelDbgTest`, la sección): las 477 y las 95, bien. Los 800
  `.mod`, iguales, byte a byte. En la prueba de los pasos, dos guiones más, en el PC y en el micro simulado: un punto
  en un `finally` de una línea para en las seis salidas del programa (AE) y el paso sobre por ellas (AF): 69 de 69;
  con los jars de antes, AE falla (la placa para en tres de las seis: no en la del error ni en las normales tras un
  `if` con su `break` o su `return`), y AF no (los pasos no cambian). La red (13:26 a 13:53), VERDE: la paridad,
  232; MOD8, 223 y los 9 de siempre; las pruebas de C, 118. Cerrada.
- **Visto al hacerlo**, con una sonda: `#972` (en el PC, un punto para en una línea que no se ejecuta: lo que pone el
  compilador al final de un `while`, de un `try` o de un `if`, adonde saltan sus ramas, no tiene línea) y `#973` (la
  placa guarda 32 puntos de parada, y si se llenan, el IDE no lo dice).

#### ✅ `#969` — un punto de parada en una línea sin código (el `do` de un bucle, el `next` de un `for`, una línea en blanco) no para nunca: en el PC se queda en su línea y en la placa no se pone, sin decirlo (abierta el 9-dic, al hacer `#948` · decidida el mismo día, Eduardo: *«el IDE no le deja»*, con un aviso que diga la causa · **hecha y CERRADA** el mismo día, `a98950a` de `toolchain`)

- **Lo visto** (9-dic): la VM-Java para en un punto cuando empieza una instrucción de su línea (la del `.dbg`, en
  `DebugController.checkAndCountBreakpointAt`), y una línea sin código no tiene ninguna; la placa para por dirección,
  y el IDE no le encuentra ninguna (`direccionesDeLosPuntos`): no lo pone. En los dos, la marca se queda en el editor
  y el punto no para nunca, sin un aviso.
- **Y una sentencia sin código se queda con la línea de la siguiente** (9-dic, con dos programas de prueba): cuando
  dos sentencias empiezan en la misma dirección, el compilador se queda con la primera (`emitStmt`: «conservamos sólo
  la primera»). Un `do` no tiene código propio, y su entrada es la de la primera sentencia de su cuerpo: un punto en
  ésta no para nunca, en el PC ni en la placa, y el paso enseña el `do` mientras la ejecuta. Igual una declaración sin
  valor (`var x: integer`) con la sentencia que la sigue, y un `do` dentro de otro. Para que la regla de Eduardo valga
  (la línea sin código no tiene punto), el compilador tiene que quedarse con la última: la que tiene el código.
- **Decidido** (9-dic, Eduardo, en remoto): *«Las líneas que no tienen código asociado ( el 'do' de un 'do ... while' )
  no pueden tener breakpoint, se pone en la línea siguiente.»* Le propuse cómo: el IDE lo pasaría a la siguiente línea
  con código del `.dbg` (como Visual Studio). Y después, más sencillo, lo suyo: *«Mira si es mas sencillo si un
  usuario intenta poner un breakpoint en una línea sin código, el IDE no le deja y así no hay que hacer nada especial.
  A mi el Netbeans ya me lo hace cuando lo intento en un programa de Java.»* Visto que sí, y con el aviso: *«En los
  casos que no puede añadir un aviso explicando la causa: ' Missing code' o algo similar.»*
- **Hecha:** en el compilador (`emitStmt`), cuando dos sentencias empiezan en la misma dirección, la entrada es de la
  última, la que tiene el código; y una sentencia que no deja código no tiene entrada (una declaración sin valor al
  final de un bloque se quedaba con el salto atrás de un `while` o el del final de un `if`). El `.dbg` pasa a la
  versión 4 (el mismo formato: sus tres lectores, los dos de Java y el de Python, aceptan cualquiera), y `DbgFile` la
  lee: el IDE sólo se fía de uno de la 4, compilado después del último cambio de su fuente y sin cambios por guardar en
  su pestaña. Con él, no pone un punto en una línea sin entrada: en la ventana, un aviso que dice por qué (*«En la
  línea 9 de SinCodigo.bp no hay código donde parar: no se puede poner en ella un punto de parada.»*); a la IA, el
  resultado. Sin él, lo pone, y al depurar (en el PC y en la placa, con lo recién compilado) quita los que estén en
  líneas sin código, y la consola dice cuáles. Los textos, en los dos idiomas, y el del comando para la IA; la guía del
  IDE (F9) y la referencia (§17.3, el `.dbg` de la 4), en los dos.
- **Visto:** una prueba nueva del compilador (las líneas con entrada de un programa con un `do`, otro dentro, dos
  declaraciones sin valor y una constante: antes `5, 7, 10, 14, 16, 17, 19, 20`; ahora `6, 9, 11, 15, 16, 19, 20`) y
  una de la VM-Java (la versión); las 94 y las 473, bien. Los 800 `.mod`, iguales, byte a byte. En la prueba de los
  pasos, tres guiones más, en el PC y en el micro simulado: un punto en un `do` sin compilar se pone y al depurar se
  quita, y ya compilado no se deja poner (X); los puntos de la primera línea del cuerpo de un `do` y de otro dentro
  paran en cada vuelta (Y); y el paso no para en las líneas sin código (Z): 57 de 57; con los jars de antes, los tres
  fallan. La red (11:05 a 11:30), VERDE: la paridad, 232; MOD8, 223 y los 9 de siempre; las pruebas de C, 118.
- **La línea `loop <condición>`** (lo que estaba por decidir), con las demás de su familia, en `#971`: su condición es
  código, pero no tiene entrada, y el IDE no deja poner un punto en ella.

#### ✅ `#968` — la traza de un error que se relanza empieza donde se relanza: con un `finally`, con los `owner` de una función o con un `throw e` en un `catch`, se pierde dónde nació (abierta el 9-dic, vista al hacer `#947`; ya era así desde la traza, `#582`; una suelta · decidida el mismo día, Eduardo: *«La del origen»*, también con un `throw e` · **hecha y CERRADA** el mismo día, `536ea45` de `toolchain` y `e9ee7a8` de `runtime`)

- **Lo visto** (9-dic, en la VM-Java; en la VM-C y en el micro simulado, la misma traza, `traza_smoke`): un error en
  `divide` (una división por cero), llamada desde una función `f`, llamada desde `Main`:
  - con un `try … finally … endtry` en `f`: `en TrazaFinally.bp:13 (conFinally)`, la última línea del `finally`, donde
    se relanza; ni `divide` ni la línea de `f` que la llamó salen;
  - con un `var owner` en `f`: lo relanza su final, que suelta el owner: `en TrazaFin.bp (conOwner)`, sin línea desde
    `#947` (antes, con la de su última sentencia, que no tenía que ver);
  - con `catch e: Exception … throw e`: `en TrazaCatch.bp:14 (conCatch)`, la del `throw e`.

  Las dos VMs toman la traza cuando ya nadie atrapa el error (`anotaTraza` en la VM-Java; `exceptions.c`, «sin
  handler», en la VM-C), y es la de ese momento: la del último relanzamiento. Lo de dentro ya se ha deshecho.
- **La propuesta** (por decidir, Eduardo): la traza, la de donde se lanzó la primera vez, y la excepción la conserva al
  relanzarse (como en Java, que la toma al crearla). En las dos VMs, igual: cada hilo recuerda la última excepción que
  lanzó y su traza, y si se relanza la misma, se queda con la que tenía. Ni el objeto ni el `.mod` cambian. Por
  decidir también el `throw e` de quien programa: en Java, la de donde nació.
- **Decidido** (9-dic, Eduardo, a la pregunta, en remoto): *«La del origen»*, lo propuesto, también con un `throw e`
  escrito a mano (la otra opción: que con él empezara de nuevo).
- **Hecha** (9-dic, `536ea45` de `toolchain` y `e9ee7a8` de `runtime`): en las dos VMs, cada hilo guarda el origen de
  la última excepción que lanzó: su handle y los marcos de su cadena de llamadas (el pc y el bp de cada uno, hasta 8),
  tomados al lanzarla (`anotaOrigen` en la VM-Java, `anota_origen` en la VM-C). Un error de la VM, de un builtin o de
  una native lo toma siempre (la excepción del OOM es una prefabricada, siempre la misma: dos OOM no son una
  relanzada); un `THROW` del bytecode, sólo si lanza otra que la última: el que pone el compilador al final de un
  `finally` o de una función con `owner`, y un `throw e` de quien programa, conservan el origen. De ahí salen la traza
  de un error sin atrapar (la del `EXITED` y la de `=== traza: … ===`), la del que sale de un programa cargado
  (`Overlay.getTrace`) y el stack trace de la VM-Java (los marcos del origen, hasta 8; antes, los de donde se
  relanzaba, hasta 256: con un `finally`, los dos decían cosas distintas). Al empezar un RUN, el del main se olvida
  (en modo servidor, el hilo es el mismo). El formato de la traza no cambia: el IDE y `traza_dbg.py`, igual. En la
  VM-C, 80 bytes más por hilo (en el PC, de 240 a 320, medido). El manual (los errores sin atrapar, en los dos
  idiomas) y el protocolo del cable (`stackTrace`).
- **El límite** (el de lo decidido): el hilo recuerda una, la última. Si entre que se lanza y se relanza el hilo lanza
  otra (un `finally` que llama a algo que lanza y atrapa la suya), el relanzamiento ya no es «la misma», y la traza es
  la de donde se relanza, como antes. En una `native`, como antes: desde quien la llamó.
- **Visto:** `traza_smoke`, tres casos más y uno cambiado: el `owner` (el 9: antes, el final de la función, sin línea),
  un `finally` (el 10), un `throw e` (el 11) —los tres, desde la línea donde nació, en las dos VMs y en el micro
  simulado— y una excepción nueva en un `catch` (el 12: la suya); con los binarios de antes, el 9, el 10 y el 11
  fallan; con los nuevos, 44 de 44, y los demás programas (los de antes, salvo el del 9, y el del 12), la misma traza
  que antes, byte a byte. `overlay_smoke`, un programa cargado que falla dentro de un `finally` (12c y 12d): con los
  de antes, el 12d falla (la línea del `finally`); con los nuevos, 73 de 73. Las pruebas de la VM-Java, 94, y las del
  compilador, 475. La red (12:31 a 12:58), VERDE: la paridad, 232; MOD8, 223 y los 9 de siempre; las pruebas de C,
  118; y en el grupo del micro simulado, `traza_smoke` con 44 y `overlay_smoke` con 73. Cerrada.

#### ✅ `#967` — en el PC, `/sd` sin tarjeta: la VM-C lo reserva, como la placa, y la VM-Java no; `IO.mkdir("/sd")` va en la VM-Java y falla en la VM-C, y lo que se escribe después en `/sd`, igual (abierta el 8-dic, vista de paso al hacer `#963` · un fallo de la paridad · **decidida** el mismo día por Eduardo, *«OK»* a lo propuesto · **hecha y CERRADA** el mismo día, `480bea0` de `toolchain` y `f5da3a6` de `runtime`)

- **Lo visto** (8-dic, las dos VMs del PC, con la flash en una carpeta aparte): sin la carpeta `sd` en la flash,
  `writeFile("/sd/x")` falla igual en las dos («error de escritura»). `IO.mkdir("/sd")`, en la VM-Java, bien (crea
  `<flash>/sd`), y en la VM-C, «no se pudo crear»; y después, `writeFile("/sd/x")`, en la VM-Java, bien, y en la
  VM-C, el error. La salida de las dos, distinta.
- **Por qué:** `/sd` es un prefijo reservado (23-ago, el H3 de V7): sin tarjeta montada, una ruta de `/sd` falla en
  vez de caer en la flash interna. Lo hace la fachada (`fs_facade.c`, `route`), la misma en el PC y en las placas; la
  VM-Java no lo tiene: su `enFlash` (`#921`) suma la ruta a la raíz, y nada más.
- **Lo que pesa:** poco: el programa tiene que crear `/sd`. Pero lo que en la placa sin tarjeta falla, en el PC, con la
  VM-Java, va.
- **Propuesto:** que la VM-Java reserve `/sd` como la fachada: la ruta tal cual empieza por `/sd` y sigue una `/` o el
  final (en el PC no hay tarjeta: siempre falla), con los mismos mensajes. `//sd/x`, en el PC, como hoy en las dos: a la
  carpeta `sd` de la flash (la regla de la barra es de la placa, `#963`).
- **Hecho cuando:** por decidir (Eduardo); si se hace, `/sd` lo mismo en las dos VMs del PC, con su prueba en la red.
- **Decidido** (Eduardo, el mismo día): *«OK»*, a lo propuesto.
- **Hecho** (8-dic, `480bea0` de `toolchain` y `f5da3a6` de `runtime`): en la VM-Java, `enFlash` —la única traducción de
  una ruta de la placa: la usan el programa, el cable y el RUN— da `null` con una ruta de `/sd` (la ruta tal cual
  empieza por `/sd` y sigue una `/` o el final), como con una que se sale de la flash; y cada operación falla con su
  texto, el de la VM-C (`#810`). `//sd/x`, como antes en las dos: a la carpeta `sd` de la flash. El cable de la VM-Java,
  con `/sd`, contesta `INVALID_PATH` («la ruta se sale de la flash»): falla, como la placa sin tarjeta, con su texto.
  La prueba, `SdSinTarjeta` (en el CORPUS): crea la carpeta `sd` de la flash por `//sd` y pasa por `/sd` 21
  operaciones —preguntar, leer, escribir, crear y borrar carpetas, listar, `File` y `TextFile`, copiar y renombrar de
  y a `/sd`, borrar—; lo de la flash queda sin tocar; y `/sdx.txt`, que no es de `/sd`, va.
- **Lo que cambia para un programa:** nada en los ejemplos de la SD (`SdCard`, `SdPaso`, `C5SdGui`…): preguntan antes
  `IO.isDirectory("/sd")`, que en el PC ya daba `false` (la flash del PC no trae la carpeta `sd`). Lo que cambia es lo
  que funcionaba sólo en la VM-Java, tras crear `/sd`: ahora falla, como en la VM-C y en una placa sin tarjeta.
- **Visto** (8-dic): antes del cambio, en la VM-Java iban todas, y el programa acababa en un error (el `rename` se
  había llevado el fichero); después, las dos VMs, iguales línea a línea, con MOD9, con MOD8 y en JC; las 88 pruebas de
  la VM-Java y las 472 del compilador, bien; la red (21:55 a 22:20), VERDE: la paridad, 232; MOD8, 223 y los 9 de
  siempre; las pruebas de C, 118.

#### 🧊 `#966` — la zona de los packs, con los del sistema delante: un formateo que los deja y otro que lo borra todo (abierta el 8-dic · 🧊 **para V10**, Eduardo: *«Esto también para V10.»* · **decidido el cómo** el mismo día, por Eduardo)

- **La idea** (Eduardo, 8-dic): *«He estado pensando que la zona de packs podría tener una zona reservada para packs del
  sistema. La frontera no es fija ni cambia nada de como funciona actualmente excepto dos cosas: uno, los packs de
  sistema siempre van antes del resto. 2º hay dos formats, el normal no borra los packs del sistema y el 2ª lo borra
  todo. No cambia mucho pero protege un poco mas a los packs del SO y evita que se borren accidentalmente. Nosotros
  estamos constantemente modificando los packs del SO pero para los usuarios normales solamente se hace si se
  actualiza la imagen.»*
- **Las preguntas** (el mismo día): qué hace a un pack del sistema (los de la instalación: el `Stdlib.pack` y los
  motores, como el Gui y SQLite); dónde va uno del sistema que se graba con packs del usuario detrás (hoy, el que se
  graba va detrás de los que hay, y uno viejo con su nombre se queda tapado: el `Stdlib.pack` de la P4, el 8-dic); y
  los dos formateos en el wire (`PACK_FORMAT`), en el IDE, en `bp placa` y en la herramienta de la IA
  (`packs_formatear`).
- **Decidido** (Eduardo, 8-dic):
  - lo que hace a un pack del sistema: *«una entrada en el fichero del proyecto del pack que lo indique. En el fichero
    del pack, algo en la cabecera que lo indique.»*
  - dónde va uno del sistema con packs del usuario: *«se hace un format normal que borre los packs normales y el nuevo
    pack del sistema se graba a continuación de los otros.»*
  - los dos formateos: *«un 'Format Packs' y otro 'Format System Packs'»*: el primero deja los del sistema, y el
    segundo lo borra todo.
- **Por mirar, al hacerlo:** la marca en la cabecera del pack (si cabe sin cambiar su formato, y quién la lee: la placa,
  el IDE y `packtool`); y que al grabar uno del sistema sobre packs del usuario, éstos se borran: hay que volver a
  grabarlos.
- **Hecho cuando:** un pack del sistema lo es por su proyecto y su cabecera; se graba a continuación de los del sistema
  (con un Format Packs antes, si hay packs del usuario); Format Packs deja los del sistema, y Format System Packs lo
  borra todo; en la placa, en el IDE, en `bp placa` y en la herramienta de la IA.

#### 🧊 `#965` — una memoria USB en la placa, como la SD: qué placas pueden, y lo que costaría (abierta el 8-dic, de `#957` · 🧊 **para V10**, Eduardo: *«La memoria USB, podemos soportarla? Y cuanto costaría? En cualquier caso para V10»*)

- **Hoy:** ninguna placa la tiene en BasicPlus: no hay driver de almacenamiento USB.
- **Las placas** (8-dic, de sus hojas de datos, esquemas y guías; sin probar nada en ellas):

  | placa | el micro, de host | el conector, y los 5 V | lo que pide |
  |---|---|---|---|
  | P4-Function-EV y P4X | sí, HS y FS | un USB-A, y da 5 V (500 mA) | nada: se enchufa |
  | S31 | sí, HS | J3, un MX1.25 de 4 pines con 5 V | un cable a USB-A |
  | P4 de Waveshare | sí, HS | el USB-C OTG, sin 5 V | 5 V de fuera (un hub alimentado o un cable en Y) |
  | S3 (DevKitC-1) | sí, FS | el micro-USB del log, sin 5 V | 5 V de fuera; y el log, sin puerto |
  | Nucleo-U575 y DK2 | sí (la DK2, HS) | su USB-C, que sólo recibe | 5 V de fuera |
  | Metro RP2350 | por la PIO (su USB es el del wire) | pads con 5 V, soldando | una PIO; el reloj, múltiplo de 12 MHz |
  | Pico 2 | su único USB es el del wire | — | no |
  | C3, C5 y C6 | no tienen | — | no |

  Por confirmar en la placa: que la S3 y la P4 de Waveshare no dan los 5 V, y que el USB-A de la P4-EV da los 5 V
  siempre (de los esquemas, no lo dicen sus guías).
- **Lo nuestro, común:** la capa FAT es de un volumen (`fs_fat.c`, `FF_VOLUMES 1`): pasar a dos, la SD y el USB, con
  `/usb` como montaje; montar al enchufar y desmontar al sacar ya lo hace con la SD (`bpvm_fs_fat_vigilar`); un backend
  de bloques más (`bpvm_blk`); los bloques, de 512 B (un disco de 4 KB, con su error); y en el ENV, la línea de la
  placa que diga que su puerto es para eso.
- **Por familia:** en las ESP32, los componentes de Espressif (`usb` y `usb_host_msc`, del registro de componentes desde
  el IDF 6) hacen el USB y el disco, y nuestro backend de bloques va encima; en las STM32, USBX (sin FileX ni RTOS); en
  la RP2350, Pico-PIO-USB, con lo que pide. La RAM y la flash que gasta, por medir: las guías no lo dicen.
- **Lo que costaría** (estimado): lo común, poco (lo de la SD, para dos volúmenes); las ESP32, lo que más rinde (la pila
  es de Espressif, y la P4-EV, la P4X y la S31 dan los 5 V); las STM32, más (una pila nueva en su build, y 5 V de
  fuera); la RP2350, no compensa. El informe, placa a placa y con sus fuentes, en `notas/V10_memoria_usb.md`.
- **Hecho cuando:** por decidir (Eduardo), para V10.

#### 🧊 `#964` — las operaciones con ficheros, lentas: la capa de ficheros de los packs (`bpvm_bios_fs.c`, la de SQLite) abre y cierra el fichero en cada lectura y cada escritura, y en la flash interna littlefs, al escribir en medio de un fichero, copia lo que va detrás (abierta el 8-dic, de lo medido en `#957` · 🧊 **para V10**, Eduardo: *«Antes he visto que algunas operaciones con archivos van lentas en nuestro sistema. Añade una entrada como una mejora pendiente para V10»*)

- **Lo medido** (8-dic, `#957`, con su tabla): `SqlBench` en la S31, 583 s con la base en la flash interna y 22 s en
  su SD; en la flash, 20 filas con un commit cada una, 68 s, y borrar 5 000 filas, 278 s.
- **Por qué** (el código): el descriptor de `bpvm_bios_fs.c` guarda el camino, no un fichero abierto: cada lectura y
  cada escritura van a la fachada, que abre el fichero por su nombre —recorriendo el directorio— y lo cierra, en la
  flash y en la SD. Lo dice su cabecera: una deuda elegida, para que la API sea la de un descriptor y, el día que
  moleste, guardar en él el fichero abierto sin que los packs se enteren. Y littlefs no escribe en el sitio: al cerrar
  un fichero escrito en medio, copia lo que va detrás; SQLite reescribe la página 1 en cada commit, así que cada
  commit copia la base entera.
- **Por analizar** (lo de `#957`): el fichero abierto en el descriptor y el volcado en `sincronizar` (quita las
  aperturas, no la copia de lo de detrás); el diario de SQLite en WAL (escribe al final, lo que littlefs hace bien; el
  punto de control sigue escribiendo en medio); y las demás operaciones con ficheros, medidas antes de tocar nada.
- **Hecho cuando:** por decidir (Eduardo), con su análisis; y el banco de `#957` otra vez, en la flash y en la SD.

#### ✅ `#963` — una ruta con dos barras seguidas (`//sd/x.db`) no va a la SD: cae en la flash interna sin decir nada (abierta el 8-dic, vista en `#957` al lanzar `SqlBench` en la S31 desde Git Bash · decidido cómo por Eduardo el mismo día · **hecha y CERRADA** el mismo día, `57dd98a` de `runtime` y `abb897a` de `toolchain`: vista en el PC, en el micro simulado y en la S31)

- **Lo visto** (8-dic, la S31): con la base en `//sd/x.db`, SQLite da «disk I/O error», y la base no va a la SD.
- **Por qué:** la fachada de ficheros (`fs_facade.c`, `route`) elige el montaje por el prefijo: `/sd` coincide si la
  ruta empieza por `/sd` y sigue una `/` o el final, y `//sd/x.db` no empieza por él; tampoco la reconoce lo de `/sd`
  reservado (sin tarjeta, un error en vez de la flash). Va a la raíz: la flash interna. Las escrituras no pasan por
  `bpvm_fs_resolve` (una ruta, tal cual): el arreglo, en la fachada, en cada operación con una ruta.
- **Decidido** (Eduardo, 8-dic): *«// es un error de enlazar dos rutas, yo ignoraría la segunda barra y la dejaría
  como una sola y lo admitiría como ruta válida.»*
- **Y dónde** (Eduardo, el mismo día, a la pregunta del PC: en Windows, una ruta que empieza por `//` es de la red,
  `//servidor/carpeta/x.db`): *«una barra es en las placas»*. En el PC, las dos VMs como hoy, y la paridad no cambia. El
  micro simulado del IDE es una placa: allí también (la fachada es la misma en el PC y en las placas; lo dirá la
  plataforma, como el montaje de `/sd`).
- **Corregido** (Eduardo, el mismo día): *«Ya hablamos que a la ruta el intérprete le añadia una ruta de PC (relativa
  en principio)»*. En el PC, la VM suma su raíz a la ruta (`#921`): `//data/x` es `<raíz>//data/x`, no una ruta de la
  red, y el sistema lee las dos barras como una. Mi pregunta partía de un supuesto equivocado. Y al probarlo, la VM-Java
  no sumaba bien (`enFlash`, del 7 de `#921`, `26a063c`, sin publicar): quitaba una barra del principio, y `//data/x`
  quedaba `/data/x`, para Java una ruta absoluta del disco: se salía de la flash y la operación fallaba. La VM-C, bien.
- **Hecho cuando:** en la placa y en el micro simulado, `//sd/x.db` y `/sd//x.db` son `/sd/x.db`; en el PC, como hoy;
  con su prueba en la red.
- **Hecho** (8-dic, `57dd98a` de `runtime` y `abb897a` de `toolchain`):
  - **La fachada** (`fs_facade.c`): cada operación con una ruta, al entrar y antes que nada (el pack en ejecución, el
    montaje, el motor), si la regla está encendida y la ruta empieza por `/` y lleva dos barras seguidas, la deja con
    una y vuelve a llamarse. El búfer, aparte: cada operación tiene su gemela `_1b`, que no se mete dentro
    (`noinline`), y la de siempre no lo lleva. La regla la enciende la flash de la placa (`bpvm_fs_lfs_attach`: las
    placas, el micro simulado y el oráculo `--fs=lfs:`), y un backend raíz nuevo la apaga: en el PC, apagada.
  - **La pila**, medida en ARM con las opciones de la Pico (`-fstack-usage`): `stat`, `rename` y `copy`, 8 B más; las
    otras 49 funciones de la fachada, `builtins.c` y `fs_lfs.c`, igual. Con el búfer en cada operación eran 256 B más,
    y la pila de un hilo es de 4 KB.
  - **Un fichero ya abierto** (`#657`, en `builtins.c`): se compara con `bpvm_fs_misma_ruta`, que lee las barras
    seguidas como una. En la placa, `fopen` guarda la ruta con una y la que llega viene tal cual; en el PC, `/data//x`
    y `/data/x` son el mismo fichero (la VM-Java ya lo veía así: compara las rutas del disco).
  - **La VM-Java** (`enFlash`): suma la ruta sin todas las barras del principio.
  - **Las pruebas:** `test_fs_vfs`, su parte (E) (`test-fsvfs` en la red; 55 comprobaciones en total): un montaje con
    dos barras, cada operación, `fopen`, la regla apagada como en el PC y `misma_ruta`. `DosBarras`, en el CORPUS de la
    paridad: cada operación con la ruta escrita de otra manera, en las dos VMs. Y `sd_smoke` (el micro simulado con la
    SD), su sección 5: un programa y el cable (PUT, GET y LIST_DIR) con `//sd/…` y `/sd//…`, en la tarjeta.
- **Visto** (8-dic):
  - en el PC, `DosBarras`, igual en las dos VMs, con MOD9 y con MOD8, a mano y con `bp run` y `bp run --c`;
  - en el micro simulado con la SD, `sd_smoke`, bien; con la regla apagada en su flash, 8 fallos: la prueba ve el
    arreglo;
  - en el micro simulado sin tarjeta (`bp run --sim`), `DosBarras` como en el PC (los mensajes, en inglés: su ENV no
    lleva `language`);
  - compilan la Pico, las siete ESP32 y las dos STM32, sin avisos nuevos;
  - la red (20:59 a 21:23), VERDE: la paridad, 231 (una más, `DosBarras`); MOD8, 222 y los 9 de siempre; las pruebas
    de C, 118; `sd_smoke`, 52 comprobaciones;
  - en la S31 (Eduardo: *«OK»*; grabada sólo la app, y sus packs aguantan: la zona en `0x401cc000` y la RAM de los
    motores en `0x50001000`, como antes): `DosBarras`, como en el PC (el mensaje, en inglés); un programa con `//sd/…`
    y `/sd//…` en su SD, bien, y por el cable, el GET de `//sd/B963//DOS.TXT`; y `SqlBench` con la base en
    `//sd/b963.db`, bien, en 22,9 s (en la SD, el 8-dic, 22,4; en la flash, 583), y la base, en la tarjeta. Lo de la
    prueba se queda en la placa: `/sd/B963`, `/sd/b963.db` y los dos programas en `/app`.
- **Visto de paso** (no es de `#963`: ya estaba): en el PC, `IO.mkdir("/sd")` va en la VM-Java y falla en la VM-C; a
  `#967`, hecha y cerrada el mismo día.

#### ✅ `#962` — en la P4, el Bluetooth no enciende si la WiFi no se ha encendido antes desde el arranque: `turnOn` da «the esp_hosted events: ESP_ERR_INVALID_STATE» (abierta el 8-dic, en el H9, al probar `#955` en la P4 con `radio=c6` en su ENV · un fallo de lo publicado, de V8 y de la V8.5 · **hecha y CERRADA** el mismo día, `0776f8e` de `runtime`: vista en la P4 sin la WiFi y con ella)

- **Lo visto** (8-dic, la P4 de Waveshare, COM15, con la imagen de HEAD): con `radio=c6` y sin la WiFi encendida,
  `S31BtApaga` acaba a los 26 ms, en su `turnOn`, con «the esp_hosted events: ESP_ERR_INVALID_STATE». La placa sigue
  (su `uptime` continúa), y la C6, en reset.
- **Por qué:** el enlace con la C6 (`esp32p4/main/radio_p4.c`, `abrir_c6`) registra su manejador de los eventos de
  esp_hosted en el bucle de eventos por defecto, y no lo crea: lo crean la WiFi (`net_esp32_preparar`, antes de abrir
  el enlace) o el Ethernet; y sin el bucle, el IDF contesta `ESP_ERR_INVALID_STATE` (`default_event_loop.c`). El
  registro es del 6-nov (la WiFi de la P4); el Bluetooth usa el mismo enlace desde el 11-nov, y se probó siempre con
  la WiFi conectada.
- **Lo que pesa:** en una P4 sin la WiFi encendida —ni al arrancar ni por el programa—, el Bluetooth no va. Las demás
  placas, no: su Bluetooth no pasa por esp_hosted.
- **Propuesto:** que `abrir_c6` cree el bucle si no está, como `net_esp32_preparar` (que da por bueno
  `ESP_ERR_INVALID_STATE`: ya estaba creado). Una línea; después, la imagen de la P4 y sus pruebas del Bluetooth.
- **Hecho cuando:** en la P4 con `radio=c6` y sin la WiFi, `S31BtApaga`, `S31BtEncargos` y `S31BtFin` (las de `#955`),
  bien y sin reiniciarse; y con la WiFi, como antes.
- **Hecho** (8-dic, `0776f8e` de `runtime`): `abrir_c6` crea el bucle de eventos si no está, y si ya estaba
  (`ESP_ERR_INVALID_STATE`) lo da por bueno, como la WiFi. Compilan la P4 y la P4X; frente a la imagen que llevaba la
  P4, el texto y el rodata acaban en las mismas páginas de 64 KB y el heap no se mueve: sus packs, sin regrabar.
- **Visto** (8-dic, la P4, grabada sólo la app; Eduardo: *«Puedes grabar la P4 cuando quieras»*; su `Estacion`, parada
  con un KILL y otra vez en marcha con un reset al acabar): sin la WiFi, `S31BtApaga` (`turnOn: true`, apagar y
  `EXITED OK`), `S31BtEncargos` (tres vueltas de encender, buscar —un aparato— y apagar) y `S31BtFin` (con la GUI; lo
  apaga el fin del programa), bien y sin reiniciarse: el `uptime` sigue, y nada fuera del wire. Los packs, `ok`, con el
  mismo `packRamBase`.
- **Faltaba, con la WiFi:** la P4 no tiene `/sys/wifi.json` (`S31Radios`: «no hay /sys/wifi.json»), y sin él la WiFi
  no enciende. Propuesto ponérselo con el guion de la S31 (sin enseñar los datos), probar y quitarlo; Eduardo: *«962 si
  puedes pasar el archivo»*.
- **Visto con la WiFi** (8-dic, la misma imagen): con la WiFi encendida por el programa, `S31Radios` (dos vueltas de
  encender la WiFi —unos 6 s hasta la IP— y el Bluetooth, buscar y apagar los dos); y con la WiFi encendida por el
  arranque (el fichero lleva el encendido al arrancar; tras un reset), `S31BtApaga` y `S31Radios`. Todo `EXITED OK`,
  sin reiniciarse (el `uptime` sigue). Después, el fichero, borrado (un `DEL`), y un reset: la `Estacion`, en marcha
  como siempre.

#### ✅ `#961` — la fachada de la PIO (`pio.c`, del H6) guarda su tabla de programas, 7 296 B, en la RAM interna de todas las imágenes, también en las que no tienen PIO: en la C3 y la C6, RAM que necesita el sistema (abierta el 8-dic, en el H9, al hacer el censo de la RAM interna de la S31 para `MEMORIA.md` · una suelta, decidido cómo por Eduardo · **hecha y CERRADA el mismo día**, tras el H9, `bd225c0` de `runtime`)

- **Lo visto** (8-dic, por el `.map` de cada imagen): `.bss.s_prog` de `pio.c`, 7 296 B (3 PIO, 32 instrucciones cada
  una, 76 B por casilla), en la C3, la C5, la C6, la S3, la P4 y la S31; con las demás tablas de la fachada, unos 7,5
  KB. Es casi todo lo que ha crecido lo nuestro fijo en la RAM interna de la P4 desde el censo del 14-nov de
  `MEMORIA.md` (de 90 381 a 98 097 B). Las STM32, por mirar.
- **Por qué:** `pio.c` es la fachada de todas las familias (las máquinas, sus programas y sus pines); sin backend, la
  PIO dice `BPVM_PIO_SIN_PIO`, pero sus tablas son estáticas y se reservan igual.
- **Lo que pesa:** en la C3 y la C6, sin PSRAM, 7 KB menos para el sistema (la C6, 72 KB libres en el lote del 27-oct
  y 33 con la GUI: `MEMORIA.md`, §7). En las que tienen PSRAM, RAM interna que también se busca (`#710`).
- **Decidido** (Eduardo, 8-dic): *«Lo de la PIO no está bien. En las otras familias con decir que el número de PIOs es
  =0 es suficiente.»* El número de PIOs (`BPVM_PIO_N`, hoy un 3 para todas), de la familia: 3 en el RP2350 y en el PC,
  que lo simula (`PioSim`, en miVM, con los mismos números); 0 en las demás, y con 0, sin tablas (en C99 un array no
  puede tener 0 elementos: `pio.c`, sin ellas, dice `BPVM_PIO_SIN_PIO` en todo). Lo que ve un programa, igual: sin
  backend ya dice «no tiene PIO». Se hace tras el H9.
- **Hecho cuando:** en el `.map` de las imágenes sin PIO no están sus tablas; la red, y las familias compiladas.
- **Hecho** (`bd225c0` de `runtime`): `BPVM_PIO_N`, fuera del enum de `bpvm_pio.h` y con 0 por defecto; el 3 lo dicen
  el Makefile del PC y el build de la Pico, por capacidad, como el TLS (`#472`): una familia nueva que no dice nada, sin
  PIO. Con 0, `pio.c` no declara sus tablas, y cada primitiva dice lo que decía sin backend (`BPVM_PIO_SIN_PIO`, o
  nada). Y no tiene `bpvm_pio_set_backend`: un backend en una familia que no dice su número no enlaza.
- **Visto** (8-dic): la red, VERDE (en el PC, las líneas `[pio]` de la paridad, las de antes); las diez imágenes
  compilan. En el `.map` de las nueve sin PIO —las siete ESP32 y las dos STM32—, `pio.c` sin RAM (antes, 7 498 B en
  cada una), y de código, de 64 a 121 B (antes, de 2 000 a 3 000); en la RAM interna, 7 504 B menos de `.bss` en la
  S31, la P4 (en su segundo banco, `.dram1`), la C3, la C6 y las dos STM32, con el mismo compilador antes y después (la
  S3 y la C5, lo mismo, con el paso al IDF 6.1.1 por medio). La Pico, como antes: 7 512 B. Sin grabar ninguna: las
  placas, con su próxima imagen.
- **Y en una placa** (8-dic, la S31, con la imagen de `#963`): tras el reset, el mínimo libre de la RAM del sistema
  (`rtosHeapMinFreeBytes` del INFO), de 132 468 a 139 972 B: los 7 504 del `.map`.

#### 🧊 `#960` — en la S31, el código nativo (el motor de un pack, como el de SQLite) corre desde la flash por una caché de instrucciones de 16 KB sin L2 detrás: en la SRAM o en la PSRAM, por medir (abierta el 8-dic, al acabar la imagen del H9 · la idea de Eduardo del 4-dic, que sólo estaba en el bloque del H9: *«La otra opción es reservar una memoria en la SRAM. Tendríamos que hacer un censo de RAM pero entiendo que la S31 con PSRAM no debería tener problemas de SRAM.»* · para más adelante, **pendiente** · 🧊 **para V10**, 15-dic)

- **Lo medido** (8-dic, `SqlBench`, el mismo programa en las dos placas; `#957`): lo que es sólo el motor de SQLite va
  más despacio en la S31 que en la P4: diez recorridos con `LIKE`, 1 098 ms frente a 612; leer 5 000 filas con el
  cursor, 1 058 frente a 376. En la SD de la S31, lo mismo (982 y 1 046): no son los ficheros. Y el intérprete de BP, al
  revés: la S31 hace lo mismo en un 77 % del tiempo de la P4 (el bloque del H9).
- **Por qué:** el `.mdn` de un pack se ejecuta donde está, en la zona de los packs de la flash, por la caché de
  instrucciones: 16 KB en la S31, fija en el IDF, y sin L2 (la P4 tiene una de 256 KB). Un motor grande no cabe, y cada
  fallo va a la flash; con QIO, la mitad de caro que antes, pero a la flash. El `.mdn` de un `.mod` se copia a la arena,
  en la PSRAM: la misma caché, pero sus fallos van a la PSRAM (octal, a 200 MHz).
- **La idea** (Eduardo, 4-dic): el código nativo, en la SRAM interna (en la S31, sin caché delante: no habría que
  sincronizar) o en la PSRAM. Lo que cuesta: la RAM que ocupe (el motor de SQLite son cientos de KB: en la SRAM libre
  no cabe entero) y copiarlo al cargar el pack.
- **Hecho cuando:** medido (`SqlBench` y la batería de rendimiento, con el motor fuera de la flash) y decidido por
  Eduardo, con un censo de la RAM antes (el mínimo libre de la S31 con la WiFi, el Bluetooth y la GUI: 66,7 KB).
- **A V10** (15-dic; Eduardo, al repasar lo que quedaba abierto en V9: *«#960 a V10»*): es una mejora de
  rendimiento, por medir, y no un fallo.

#### ✅ `#959` — las demás ESP32 con el IDF 6.1.1 (la S3, la C3, la C5 y la C6, compiladas todavía con el 6.1), y la flash en QIO donde se pueda, también en la P4 (abierta el 8-dic, al acabar la imagen del H9 · Eduardo: *«Lo de las imágenes, también se puede probar mas adelante»* · **CERRADA** el 19-dic, en las pruebas finales; QIO, a `#1028`)

- **Lo de la S31** (el bloque del H9): con el 6.1.1, un 30 % más rápida que con el 6.1; con QIO, `AllocBench` −28 % y
  la pantalla −20 %, sin gastar RAM.
- **La P4:** con el 6.1.1, un 3-4 % más lenta que con el 6.1, y su arranque, de 0,48 a 0,73 s. Su flash va en DIO a
  40 MHz: el IDF no deja más mientras la revisión mínima del chip sea la 0 (con la 1.0, 80 MHz y QIO), y una imagen con
  la mínima 1.0 no arranca en un chip anterior: por mirar la revisión de las nuestras.
- **Las demás** (la S3, la C3, la C5 y la C6): compiladas el 7-dic, con el 6.1; `tools/entorno_idf.ps1` ya apunta al
  6.1.1 (`aa21886` en `runtime`), así que la próxima compilación es con él. Con el 6.1.1, mirar su RAM (la C3 y la C6
  van justas, `MEMORIA.md`) y su batería de rendimiento; y en su flash, si admite QIO (el bit QE) y cuánto gana.
- **La C5, además** (lo que acechaba desde el 4-dic, el paso 2 del H9): grabada ese día con la imagen del gancho de los
  nativos, sus packs `Gui` y `DriverSpi` siguen sellados para la del 26-nov y no cargan («relocated for ANOTHER
  address»): su GUI no va. Al grabarla con el 6.1.1, regrabarlos (con el OK de Eduardo).
- **Hecho, el 16-dic** (con la 4b de `#990`): las cuatro, grabadas con el 6.1.1 (las imágenes de esa mañana) y con la
  tanda de la parte 7 de `#931`, bien; y en la C5, `Gui` y `DriverSpi`, sellados otra vez (Eduardo: *«OK»*): su GUI
  vuelve, 12 de 12. Falta lo demás: su RAM, su batería de rendimiento y QIO; y en la P4, su flash.
- **Las pruebas finales** (19-dic, las imágenes de `#1026`). **La tanda** de 45, sin un DIFIERE ni un ERROR: la C5 y
  la C6 (15:09), la S3 (15:58) y la C3 (16:09). **Su RAM**, la del lote del 18-nov: en la C6, el heap de BP, 112 KB;
  el bloque de los packs, 136 KB, y el mínimo del heap del sistema, 95 692 B (95 680); en la C3, 96 KB y 119 792 B
  (120 144). **La batería**, en DIO (`compat/informes/rendimiento/*_idf611.json`): la C5, 12 de 12; la C6, 11:
  `BenchMem` no cabe (pide un array de 128 KB, y su heap es de 112): «No space in heap», como debe —es para las
  placas con PSRAM—; la S3, 12 de 12 (`PrintBench`, 21 s: el cable, su UART, como el 5-sep); la C3, 11: `BenchMem`,
  igual que en la C6 (su heap, 96 KB). Las de la mañana en la S3 y la C3, cortadas al desenchufarlas, no cuentan.
- **QIO:** en la C5, medido el 19-dic con una imagen de ensayo (`rendimiento_esp32c5_idf611_idf611_qio.md`): un 1 %
  (`AllocBench`, un 13 %). La S31 ya va en QIO, desde el H9. **Decidido** (Eduardo, 19-dic): *«DIO en la 9.0; QIO, a
  V10»*: a `#1028`, y con ella la flash de la P4.
- **Hecho cuando:** las cuatro, compiladas y probadas con el 6.1.1 (la tanda y la batería), y QIO, medido en las que lo
  admitan y decidido por Eduardo; en la P4, lo mismo con su flash.

#### 🧊 `#1028` — la flash en QIO en las ESP32 que no la llevan (la S3, la C3, la C5 y la C6), y en la P4, QIO a 80 MHz (abierta el 19-dic, de `#959` · 🧊 **para V10**)

- **Hoy:** la S31 va en QIO (desde el H9: `AllocBench` −28 % y la pantalla −20 %, sin gastar RAM); las demás, en DIO,
  el modo por defecto del IDF. En la C5 (19-dic, una imagen QIO de ensayo y la batería entera): un 1 % más rápida
  (`AllocBench`, un 13 %). La P4 va en DIO a 40 MHz: el IDF no deja más mientras la revisión mínima del chip sea la 0
  (con la 1.0, 80 MHz y QIO), y una imagen con la mínima 1.0 no arranca en un chip anterior.
- **Decidido** (Eduardo, 19-dic): *«DIO en la 9.0; QIO, a V10»*.
- **Por medir:** la S3, la C3 y la C6 en QIO (si su flash lo admite: el bit QE), con su batería; y en la P4, la
  revisión de las nuestras.

#### 🧊 `#1029` — el arranque de la C3, la C5 y la C6 dice «(ensayo)», y el de las ESP32 del arranque común, «(H4.3 — wire v1)»: los nombres de cuando eran ports de prueba (abierta el 20-dic, en las pruebas finales de la 9.0 · 🧊 **para V10**, Eduardo, 20-dic)

- **Qué:** el `CHIP_NOMBRE` de `esp32c3/main/chip_cfg.h` (y el de la C5 y la C6) es «ESP32-C3 (ensayo)», desde la V6,
  cuando eran ports de prueba. Sale al arrancar por la consola, en `esp32/common/main.c` («=== BasicPlus VM en
  ESP32-C3 (ensayo) (H4.3 — wire v1) ===»; el «(H4.3 — wire v1)», también en la S3 y la S31), y en el log («=== boot
  ESP32-C3 (ensayo) ===»; visto el 19-dic, al arrancar la batería de la C3). No cambia nada del funcionamiento.
- **Decidido** (Eduardo, 20-dic): a V10. La 9.0 sale con las imágenes probadas en las doce placas: quitarlo obligaba a
  compilar esas tres, grabarlas otra vez y repetir su tanda.
- **Hecho cuando:** las tres, con su nombre sin «(ensayo)», y el mensaje de la consola sin el «(H4.3 — wire v1)», en las
  imágenes de V10.

#### 🧊 `#1030` — el árbol de la placa avisa «LISTADO INCOMPLETO» por una carpeta de nombre largo, y el IDE no la puede ver ni borrar: el `dir` corta su nombre a 63 caracteres, sin avisar (abierta el 20-dic · vista por Eduardo en las pruebas manuales del IDE, con la Pico 2 · Eduardo: *«De momento lo apuntas»* · 🧊 **para V10**, Eduardo, 20-dic: *«podemos publicar como está»*)

- **Lo visto** (20-dic, la Pico 2 con el IDE del ZIP de prueba): al conectar, el Explorer avisa «⚠ LISTADO INCOMPLETO:
  el árbol enseña N entrada(s) y en la placa hay 1 más que no caben en el recorrido (topes del listado plano). Usa
  `dir <carpeta>` en la consola para ver esa carpeta entera». Eduardo fue borrando los ficheros de `/app` y el aviso
  siguió, con N de 58 a 0 (*«El primer mensaje era correcto pero los de despues no»*). Lo que faltaba era una carpeta
  de una prueba, `/app/t_ruta_larga_…`: `dir` la enseña con 63 caracteres, y un `cd` a ese nombre y `dir` dan «cannot
  list»: el nombre, cortado, no existe.
- **Por qué** (reproducido en el micro simulado, que lleva el mismo `bpvm_repl.c` y `bpvm_listdir.c` que las placas):
  - el LIST, el del árbol, no entra en una carpeta cuya ruta no cabe en sus 64 bytes (`REPL_LIST_NAME_MAX`): la
    declara (`#456`) y el IDE lo dice, pero como «entradas» que «no caben», sin decir cuál —su nombre, sólo en el log
    de la placa— y mandando a un `dir` que no sirve;
  - el LIST_DIR, el del `dir`, guarda cada nombre en 64 bytes (`LISTDIR_NAME_MAX`, `bpvm_listdir.c`) y corta los
    largos sin contarlos en `omitidas`: lo que `#456` quitó del LIST («emitirlo recortado es lo peor de los tres
    desenlaces»), aquí sigue, y en silencio;
  - el IDE no puede borrar una carpeta: «Borrar» se salta las carpetas, la consola no tiene `rmdir`, y el `DEL` de una
    carpeta responde «no existe» (`repl_del` sólo mira `bpvm_fs_exists`), que es falso. El `RMDIR` de la placa la
    borra, vacía, pero el IDE no lo usa (aparcado desde V8, `#444`);
  - y el otro tope del LIST, de V8 (`#816`, 13-nov): recorre como mucho 16 carpetas en total, la raíz, `/sys`, `/lib`,
    `/app` y `/data` incluidas (su cola no reutiliza los huecos, aunque el comentario dice «pendientes»), y una carpeta
    vacía cuenta aunque el árbol no la enseñe (las carpetas no se emiten).

  Todo, de antes: también en la 8.5 publicada. En la documentación de quien usa BasicPlus, nada.
- **Para seguir las pruebas** (Eduardo, 20-dic: *«Ahora necesito quitar el error para continuar las pruebas»*): un
  programa en la placa, `C:\tmp\prueba_Ia\QuitaRutaLarga.bp`, que borra de `/app` las carpetas `t_ruta_larga_…`, con
  lo que tengan dentro. Probado antes en la VM-C, con una carpeta de 185 caracteres y otra dentro.
- **Decidido** (Eduardo, 20-dic: *«Ok, podemos publicar como está»*): la 9.0 sale sin arreglarlo, y va a V10.
  Documentado para quien usa BasicPlus, como `#1024`: en las notas de la 9.0 («Lo que todavía no») y en
  `PENDIENTES.md` («Para V10»).
- **Hecho cuando:** el árbol y el `dir` enseñan lo que hay en la placa, o dicen qué no y por qué —una carpeta de nombre
  largo, las vacías—, y el IDE puede borrar una carpeta.

#### ✅ `#958` — el RS485 de la S31: la UART toma el TX 6 y el RX 7, pero nadie maneja la dirección (el 61, el RS485_EN, que es también el botón BOOT), y sin ella el bus no va en los dos sentidos (abierta el 8-dic, al acabar la imagen del H9 · era el paso 3 de los pines · Eduardo, 8-dic: *«RS485 a parte, si . No nos llevará mucho tiempo y seguro que funciona pero hay que verficarlo. Con las pruebas finales servirá.»* · el modo RS-485 de la UART, `rs485` y `dirPin`, **hecho y probado el 12-dic**: en la S31 con el adaptador, en los dos sentidos · **CERRADA** el 12-dic: toolchain `6f2889c` y `981301c`, runtime `1b83cfd`, BasicPlus `0f4529b1` · lo demás de lo decidido el 11-dic: reconfigurar al cambiar la velocidad, en `#990` (`configure`), y el control de flujo y el RTS y el DTR a mano, a V10, en `#939`)

- **Lo que hay** (el H9, pasos 7 y 8; `#940`): la línea `rs485=tx:6,rx:7,dir:61` del ENV; los tres pines, sólo para
  una UART, y enteros; `bpvm_placa_rs485()` (`bpvm_machine.c`) los da, y `uart.c` sólo la usa para exigir el TX y el
  RX de la placa. La dirección no la mueve nadie.
- **Lo que hace Waveshare:** el modo RS485 half-duplex del IDF, con el RTS de la UART en el 61: el periférico la sube al
  transmitir y la baja al acabar.
- **Lo que haría falta** (`ESTADO`, 5-dic): en BP, cómo se pide (un constructor más de `HardUART` con el pin de la
  dirección, o una `Uart.RS485`); en las ESP32, `uart_set_pin` con el RTS y `uart_set_mode` en half-duplex. La STM32
  tiene la dirección por hardware (el DE de cada USART, en un pin fijo); la Pico, no (a mano o con la PIO).
- **Se prueba con el adaptador** (Eduardo, 6-dic: *«necesito un adaptador que ahora mismo no dispongo»*).
- **El cambio de sentido, con la señal de `#942`** (Eduardo, 10-dic: *«Y para un RS485, antes de cambiar de modo
  transmitir a modo recibir también es necesario asegurarse que se han enviado todos los bytes.»*): en las ESP32, el
  modo half-duplex del IDF baja el RTS en la interrupción TX_DONE, y sólo con la máquina de envío parada; en la STM32,
  el DE de la USART baja tras el bit de parada; en la Pico, a mano: subir el pin, escribir, `uart_tx_wait_blocking` y
  bajarlo.
- **Hecho cuando:** decidido en BP (Eduardo), hecho en las ESP32 y probado con el adaptador, en los dos sentidos.
- **Eduardo, 11-dic** (al preguntarle si quedaba algo sencillo): *«El #958 . En algunas UARTs soportan trabajar en
  modo RS485 ( Creo que las ESP32 lo soportan ). En ese caso el RTS lo utilizan para controlar la dirección. Si no
  está soportado por hardware, lo tenemos que hacer nosotros. Se puede hacer fuera de nuestra clase pero suyo sería
  que lo soportase, ahorrando trabajo a los programadores. También algunas familias soportan el modo IrDA ( infrarojos
  ) y TTL invertido. De momento nos podemos concentrar en el RS485 que es el mas frecuente despues del TTL normal.»*
  Que lo haga la clase: con el modo RS485 de la UART donde lo haya (el RTS, en las ESP32; el DE, en la STM32), y a
  mano donde no (la Pico). El IrDA y el TTL invertido, más adelante. **Lo siguiente:** mirar cómo está hoy la UART (la
  clase del H10 y las tres familias) y proponerle cómo se pide en BP, con un ejemplo.
- **Eduardo, 11-dic, tarde** (a la propuesta de una `Uart.RS485`): *«Lo normal con las UARTs es que se fijen algunas
  opciones que cambian un poco el funcionamiento. La comunicación puede ser Full-Duplex o Half-Duplex . En RS485 es
  half-duplex pero en el RS-420 es full . El Rts (y el Dtr) puede ser manual o control de flojo por hardware.
  Normalmente las UARTs ya soportan esa cosas, no hace falta hacer una clase específica para ello. Con añadir un par
  de propiedades es suficiente.»* Sin clase aparte: unas propiedades de la UART (como en Java: el mismo puerto tiene
  el control de flujo, el RTS y el DTR). **Decidido** (el mismo día; Eduardo, a los nombres: *«si»*): en `Uart.UART`,
  `halfDuplex` (el RTS, la dirección: alto mientras transmite), `flowControl` (RTS/CTS por hardware), y `rts` y `dtr`,
  a mano; en la `HardUART`, los pines (`rtsPin`, `ctsPin`, `dtrPin`; -1, ninguno); al asignar una, la UART se
  reconfigura (con un `set` de la propiedad, como las de la GUI). En la ESP32, el half-duplex y el RTS/CTS, la UART;
  en la Pico 2 y la STM32, el half-duplex a mano, en el C de la VM (dentro del mismo `write`), y el RTS/CTS, la UART,
  sólo en sus pines; en el PC, el adaptador y el puerto. Y, propuesto de paso, que las de siempre (`baudrate`,
  `parity`…), que hoy, al cambiarlas, no hacen nada (sólo cuenta el constructor), también la reconfiguren. **Cuándo**
  (Eduardo, a si todo o primero el half-duplex): *«Esperamos a tener el adaptador»* (*«en teoría llega mañana»*): con
  él, la S31 en los dos sentidos.
- **Hecho, 12-dic** (Eduardo, a las tres recomendaciones —primero sólo el half-duplex y su pin; la dirección, de la
  placa; y escuchando al arrancar—: *«ok»*). Y su corrección del diseño, esa tarde, con `halfDuplex` y `rtsPin` ya
  hechos: *«agregamos una propiedad a la clase UART (o HardUart) que fuese modo RS-485. Eso implicaría que hay una línea
  que controla la dirección y que la UART trabaja en modo half-duplex»*; pasaron a ser `rs485` y `dirPin` (*«Es una
  corrección del diseño de UART que estamos haciendo en esta V9 así que se queda en V9»*). `rs485` en `Uart.UART`
  (`false` al abrirla) y `dirPin` en `HardUART` (-1, ninguno), con la primitiva 366 (`__uartRs485`, declarada en
  `Uart.bp`) en las dos VMs.
  - El pin de la dirección, de la UART mientras está en el modo RS-485; lo suelta al volver, al cambiarlo, con
    `release()`, al abrirla otra vez y al final del RUN.
  - En el RS485 de la placa (sus tx y rx, los del ENV), sin `dirPin`, la dirección de la placa (`dir:`), y sólo ésa
    (con otra, `uart.rs485Dir`; Eduardo, a quitar esa comprobación: *«En teoría si, pero dejalo estar, no hagamos mas
    cambios.»*); desde otra UART, no (el error de los pines del RS485).
  - Mientras no la lleva ninguna UART, la dirección del RS485 de la placa, una salida baja (escuchando): al arrancar
    (el común, tras los pines de la placa) y tras todo lo que la suelta. Lo de esta mañana, con la imagen de antes: el
    PC → la S31, sólo con el botón BOOT pulsado (el 61 tiene un pull-up: suelto, el transceptor transmitía).
  - Escribir en el RS485 de la placa sin el modo: lo escrito no sale al bus, y no es un error. Eduardo: *«No hagas
    nada, el programador es quien tiene que hacerlo bien. Se documenta»* (la referencia, §14.5).
  - En las ESP32, el modo RS485 half-duplex del IDF (`uart_set_mode`, y la dirección en la señal RTS de la UART con
    `uart_set_pin`): el periférico la sube al transmitir y la baja cuando ha salido el último bit. En la Pico 2 y la
    STM32, todavía no (`uart.rs485No`). En el PC, la línea `[uart] rs485 …`; una `PcUART` lo admite sin tocar el
    puerto (el adaptador USB-RS485 cambia de sentido solo).
  - Los errores, con código: 70027 (`uart.noAbierta`), 70028 (`uart.sinDir`), 70029 (`uart.rs485Dir`) y 70030
    (`uart.rs485No`).
  - Las pruebas: `samples/UartRs485.bp` (el corpus, en las dos VMs), `make test-placa` (la regla de la dirección, con
    una UART y una GPIO de mentira; 4 sabotajes, y otros 3 tras el cambio de nombres: todos cazados) y
    `make test-boot2` (el caso 10: la dirección, baja al arrancar; 2 sabotajes, cazados).
  - De paso, el compilador: en MOD8, un `get` o un `set` que llama a un método de su clase no compilaba («Método no
    encontrado en UART: vivo_»), y la stdlib no compilaba en MOD8 (la red, en rojo). Las ranuras de los métodos, antes
    de los cuerpos de los accesores; MOD9, igual byte a byte.
  - La red, en verde (25 min: el corpus, 238 de 238; en MOD8, 229 y los 9 SKIP de siempre; con dos workers, 238; las
    pruebas de C, 135 de 135).
  - **En la placa** (Eduardo: *«OK, puedes grabar cuando quieras»*): la S31 con la imagen de hoy (sólo la app;
    `imageCrc` f4f5422c; las páginas del texto y del rodata, las mismas) y el `Stdlib` nuevo, y el adaptador USB-RS485
    en el PC; los programas, por `bp run --placa`.
    - Sin el modo, la S31 recibe lo que manda el PC sin tocar BOOT: 100 líneas de 100 (2090 bytes, nada raro). Y lo
      que escribe no sale al bus (al PC, 0 bytes): lo documentado.
    - Con `rs485 := true`, al PC llegan las 10 líneas, 260 bytes justos: el 0x00 que llegaba esta mañana al abrir la
      UART, ya no.
    - El eco, en los dos sentidos: el PC manda una línea y la S31 la contesta; en 30 s, 301 de 301, ninguna perdida
      ni mal (la ida y vuelta, 100 ms: el plazo del `read` del programa).
    - Tras un reset, arranca como siempre; la imagen deja el `Uart.mod` nuevo en `/lib`, y `packRamBase`, el de antes.
  - **Lo que queda**, de lo decidido el 11-dic: `flowControl` (RTS/CTS por hardware), `rts` y `dtr` a mano, sus pines,
    y que las de siempre (`baudrate`, `parity`…) reconfiguren la UART al cambiarlas (hoy sólo cuenta el constructor).
    **Dónde va** (Eduardo, 12-dic, al decidir `#990`): reconfigurar, con `configure`, en `#990`, donde esas
    propiedades pasan a ser de sólo lectura; el control de flujo y el RTS y el DTR a mano, a V10, en `#939`.
- **Un resto, arreglado** (15-dic; visto al añadir la fila `uartN`, `#990`, la parte 2): la fila `rs485` del apéndice A
  de la referencia y la línea `rs485` de `INSTALAR_FIRMWARE`, en los dos idiomas, seguían diciendo que la UART aún no
  mueve la dirección; en su modo RS-485, sí (en las ESP32; en la Pico 2 y las STM32, el modo, todavía no).

#### ✅ `#957` — SQLite en la flash interna: cada commit reescribe la base entera (la capa de ficheros abre y cierra el fichero por cada página, y littlefs, al escribir en medio, copia lo que va detrás); 26 veces más lento que en la SD de la misma placa (abierta el 8-dic, en el H9, al medir SQLite en la S31 y en la P4 · Eduardo: *«SQLite con la BD en la flash interna, en la S31 debería ser mas rápida que en la P4, por QIO y por IDF 6.1.1 , pero cuanto mas ?»* · **decidida** el mismo día por Eduardo: las bases, en la SD, y en la flash interna no se recomienda; **hecha y CERRADA** el mismo día: lo dice la guía de la base de datos; la capa de ficheros, a V10, `#964`; las dos barras, `#963`)

- **Lo medido** (8-dic; `SqlBench`, en el scratchpad: crear dos tablas, 10 000 filas en una sentencia, 1 000 desde BP
  en una transacción, 20 con un commit cada una, recorridos, un índice y búsquedas, el cursor, actualizar y borrar).
  En ms, la P4 y la S31 con el IDF 6.1.1 (la S31, con la imagen definitiva):

  | fase | P4, flash | S31, flash | S31, SD |
  |---|--:|--:|--:|
  | crear las tablas | 988 | 951 | 144 |
  | 10 000 filas, una sentencia | 6 980 | 6 180 | 2 404 |
  | 1 000 filas desde BP, una transacción | 7 930 | 7 817 | 1 835 |
  | 20 filas, un commit cada una | 88 059 | 68 174 | 1 618 |
  | diez recorridos con `LIKE` | 612 | 1 098 | 982 |
  | crear un índice | 6 910 | 6 263 | 656 |
  | 1 000 búsquedas por el índice | 13 361 | 17 390 | 7 639 |
  | leer 5 000 filas con el cursor | 376 | 1 058 | 1 046 |
  | actualizar 10 000 filas | 233 085 | 196 911 | 2 606 |
  | borrar 5 000 filas | no acabó en 286 s | 277 611 | 3 495 |
  | **total** | | **583 s** | **22 s** |

  La S31 escribe entre un 1 y un 23 % más deprisa que la P4 y lee más despacio (el motor: `#960`).
- **Por qué** (el código): `bpvm_bios_fs.c` no guarda el fichero abierto: cada `leer`, `escribir` y `tamano` lo abre
  por su nombre, y el cierre vuelca (su `sincronizar` lo dice: el día que el descriptor guarde un fichero abierto de
  verdad, allí irá el volcado). littlefs no escribe en el sitio: escribir en medio de un fichero copia, al cerrarlo,
  todo lo que va detrás. Y SQLite, con su diario de siempre, reescribe la página 1 (el contador de cambios de la
  cabecera) en cada commit: cada commit copia la base entera (al acabar el banco, 454 KB), y al actualizar una tabla,
  cada página escrita copia lo que tiene detrás. FAT, en la SD, escribe en el sitio.
- **El riesgo:** una base en `/app` que crece tarda más en cada commit, y gasta la flash en proporción (un aparato días
  sin supervisión). La de `Estacion`, en la P4: `estacion.db`, en la flash interna (16 KB el 8-dic).
- **Y `SqlDemo`** (8-dic, el lote de la P4 del H9; seis filas, un commit cada una): la misma salida en las dos placas, y
  en la P4, 6,2 y 7,5 s seguidas; en la S31, 2,6.
- **Por analizar** (nada decidido): el fichero abierto en el descriptor y el volcado en `sincronizar` (quita las
  aperturas, no la copia de lo de detrás); el diario en WAL (escribe al final, lo que littlefs hace bien; el punto de
  control sigue escribiendo en medio); y, mientras, la SD para las bases que escriben mucho (y decirlo en el manual).
- **Visto de paso:** una ruta con dos barras (`//sd/x.db`) no va a la SD: cae en la flash interna (el montaje de `/sd`
  no la reconoce), y SQLite da «disk I/O error». Pasó al lanzar la prueba desde Git Bash: `#963`.
- **Hecho cuando:** por decidir (Eduardo), con su análisis, y el banco otra vez.
- **Decidido** (Eduardo, 8-dic): *«Las BD es mejor que vayan en disco SD o memoria USB. La flash interna si bien
  funciona con el uso acabaría estropeándose, para BD la recomendación es que mejor no.»* En la capa de ficheros no se
  toca nada (ni el fichero abierto ni el diario en WAL; a V10, `#964`). Una memoria USB, hoy ninguna placa la tiene en
  BasicPlus (no hay driver de almacenamiento USB): en la guía, la SD. **Hecho cuando:** la guía de la base de datos
  (`basedatos.html`, en los dos idiomas) lo dice donde explica dónde vive la base: en la SD; la flash del micro, para
  probar.
- **La `Estacion` de la P4**, con `estacion.db` en la flash interna, se queda así (Eduardo, 8-dic: *«La estación es una
  demo. La DB se puede dejar en la Flash interna porque es un ejemplo, no un programa que tenga que funcionar miles de
  veces en un micro.»*).
- **Hecho** (8-dic): la guía de la base de datos (`basedatos.html`, y en inglés con su `.md`), en «Dónde vive la
  base»: en la SD; la flash del micro, para probar —y la del micro simulado, sin tarjeta—, no para una base que se usa
  de verdad: cada commit la reescribe entera, va mucho más lenta y, con el uso, la flash acabaría estropeándose.

#### 🧊 `#956` — el ratón por Bluetooth, «un poco lento» en la S31: el retraso (LVGL lee la entrada cada 33 ms, y con la WiFi, huecos de hasta 89 ms) y la ganancia (la flecha se mueve lo mismo que el ratón, sin aceleración) (abierta el 8-dic, en el H9 · Eduardo, 8-dic: *«El ratón funcionaba pero un poco lento»*; *«cierto retraso. También puede ser la relación de desplazamiento»*; y al decidir: *«El ratón, si como un pendiente a parte, tampoco es nada grave.»* · 🧊 **para V10**, Eduardo, 9-dic: *«Pasarla a V10»*)

- **Lo medido** (8-dic, `S31RatonRitmo`, 5 s moviendo el ratón): con la WiFi, 73 y 83 posiciones por segundo y huecos
  de hasta 89 y 46 ms; sin ella, 86 y huecos de 21 ms.
- **Lo que hay:** LVGL lee la entrada y repinta cada 33 ms (su periodo), y la flecha se mueve lo mismo que el ratón:
  sin ganancia ni aceleración.
- **Por mirar:** el periodo de la entrada (más corto, y lo que cuesta); una ganancia o una aceleración, y dónde (en la
  imagen, en `Mice`, en la GUI); y los huecos con la WiFi, que comparten la radio. Si en la P4 pasa lo mismo, con su
  lote.
- **Hecho cuando:** decidido por Eduardo y medido otra vez.
- **A V10** (Eduardo, 9-dic, a la propuesta de leer la entrada cada 10 ms, con una aceleración o sin ella: *«Pasarla a
  V10»*): es una mejora, no un fallo. Lo de arriba sigue valiendo.

#### ✅ `#955` — en la S31, apagar el Bluetooth reinicia la placa (un pánico): nuestros eventos de NimBLE no vuelven a su depósito, y el controlador de la S31 lo comprueba al cerrarse (abierta el 8-dic, en el H9 · Eduardo, al acabar los programas: *«Cuando termina el programa aparece en la pantalla unas líneas verticales y parte de la pantalla desplazado un poco.»*; al arreglo: *«OK, adelante.»* · **hecha y CERRADA el mismo día**, `e29d3ca` de `runtime`)

- **Lo medido** (8-dic; una imagen de diagnóstico de la S31, fuera del árbol, con la consola por la UART0):
  - `assert failed: btdm_osal_elem_mempool_deinit btdm_osal_freertos.c:1349`, con la condición
    `s_btdm_osal_ev_pool.mp_num_free == s_btdm_osal_ev_pool.mp_num_blocks`, en el núcleo 1.
  - La traza: `apagar` (`bpvm_bt.c:373`) → `r_apagar` (`esp32/common/bt_esp32.c:1152`) → `nimble_port_deinit` →
    `esp_bt_controller_deinit` (`bt/controller/esp32s31/bt.c:290`, del IDF 6.1) → la aserción.
  - Pasa con `turnOff()` y al acabar un programa que encendió el Bluetooth (`bpvm_bt_fin_de_run`): tres veces el
    8-dic (dos de `S31Bt` y una de `S31RatonRitmo`), y con `S31BtApaga` (encender, 3 s y apagar), siempre. Uno sin
    Bluetooth (`GuiFlushBench`), no.
  - Lo que queda en la pantalla (las rayas verticales y la imagen corrida) es ese reinicio: el panel RGB, sin su
    señal hasta el siguiente `Gui.Screen()`, y con la luz encendida. No es la caché: el IDF baja a la PSRAM las filas
    de cada `draw_bitmap` (`esp_cache_msync`).
- **La causa, en el código:** `bt_esp32.c` inicia dos clases de eventos de NimBLE y nunca los desinicia
  (`ble_npl_event_deinit`): el del connect, `s_pedido.ev`, que usa también el pase de los recordados de cada `turnOn`
  (`bpvm_bt.c:261`; la S31 recuerda el ratón y el teclado), y los de los encargos (buscar, desconectar, olvidar),
  `s_ordenes[i].ev`. En la S31 (`porting_btdm`, con `CONFIG_BT_DUAL_MODE_ARCH`), NimBLE y el controlador sacan sus
  eventos del mismo depósito, y el controlador, al cerrarse, comprueba que estén todos.
- **En las demás ESP32** (S3, C3, C5, C6 y la P4), el depósito se libera sin comprobar nada, y no falla; pero los
  nuestros se quedan apuntando a él. Si el del siguiente `turnOn` cae en la misma dirección, `ble_npl_event_init` toma
  el puntero viejo por un bloque suyo (`os_memblock_from` sólo mira el rango) y lo usa sin sacarlo de la lista de
  libres: ese bloque puede ir luego también a un evento de NimBLE. No se ha visto fallar; es lo que dice el código.
- **Hecho** (`e29d3ca` de `runtime`): en `r_apagar`, tras `nimble_port_stop()` y antes de `nimble_port_deinit()`, los
  nuestros vuelven a su depósito (`ble_npl_event_deinit` de `s_pedido.ev` y de las `ORDENES`). Con uno que no se
  inició no hace nada, en los tres puertos de la npl.
- **Probado** (8-dic, en la S31, con la imagen de diagnóstico y con la normal): `S31BtApaga`, dos veces seguidas;
  `S31BtEncargos`, tres vueltas de encender, buscar, desconectar el primer recordado y apagar (el pase, la búsqueda,
  un encargo, y los eventos devueltos, iniciados otra vez); y `S31BtFin`, un programa con GUI que acaba sin apagar el
  Bluetooth. Sin un reinicio (el uptime sigue) ni un error del IDF. Las tres, en el scratchpad, sin `connect` ni
  `forget`: el fichero de los recordados, sin tocar.
- **Las demás ESP32**, con el mismo código: encender y apagar el Bluetooth, en la P4 con su lote del H9; en la S3, la
  C3, la C5 y la C6, en las pruebas finales. **En la P4, sin probar:** con `radio=c6` en su ENV (8-dic, con el OK de
  Eduardo), su Bluetooth no enciende si la WiFi no se ha encendido antes: `#962`, que lleva las tres pruebas.

#### ✅ `#954` — el NeoPixel en la RP2350: su driver sólo usa la PIO 0 (4 tiras, 3 en la Metro; el micro da para 12), y `show()` vuelve con la trama aún saliendo y sólo espera 60 µs (abierta el 7-dic, al cerrar el H6 · Eduardo preguntó por varias tiras a la vez · Eduardo, 7-dic: *«Si abre una ficha y lo modificaremos mas adelante»*; una suelta · **hecha y CERRADA** el 12-dic, con la matriz de 16x16 de Eduardo en la Pico 2: el 1, el reset, `34f196e` de `runtime`, y el 2, hasta 12 tiras, `d0b1e6c`; el 3 y el 4, a V10, en `#989`)

- **Para qué** (Eduardo, 7-dic): *«Tengo un proyecto en mente con matrices de leds de 16x16 leds en las que tengo
  pensado utilizar varios canales neopixel.»* Una matriz, 256 LEDs.
- **Lo visto en el código** (7-dic, sin medir):
  - `pico/neopixel.c` (V7, H7.4) va siempre por la PIO 0 (`s_pio = pio0`, `NEOPIXEL_MAX_STRIPS 4`): 4 tiras a la vez,
    menos las máquinas de `modPio` en esa PIO; en la Metro, 3, porque su NeoPixel toma una al arrancar y no la suelta
    (`neopixel_init_placa`, en `pico/main.c`). El RP2350 tiene 3 PIO de 4 máquinas: hasta 12. En las ESP32, el tope
    es el del RMT: 4 canales de transmisión en la S3, el P4 y la S31; 2 en la C3, la C5 y la C6.
  - `show()` empuja las palabras con `pio_sm_put_blocking` y espera 60 µs: vuelve con hasta 8 aún en la FIFO (unos
    240 µs de trama), y el WS2812B de hoy pide 280 µs en bajo para el reset. Dos `show()` seguidos a la misma tira,
    con poco entre medias, podrían ir en una sola trama, y perderse el segundo. La ESP32 cierra cada trama con un
    reset de 300 µs y espera a que salga.
- **Lo que haría falta:** el driver, en la primera PIO con una máquina libre (como `modPio`: los mismos `claim` de la
  SDK, y el programa `ws2812` en cada PIO que use); y el reset, bien: que entre una trama y la siguiente haya al menos
  280 µs. En la referencia (§14.13), los números nuevos, y la S31, que no la nombra.
- **Por mirar, para las matrices** (medirlo antes de decidir):
  - El tiempo: una matriz son unos 7,7 ms de trama, y hoy `show()` tiene a la VM empujando palabras todo ese rato;
    cuatro, unos 31 ms por imagen. Con DMA en la RP2350 (y sin esperar al RMT en la ESP32), `show()` volvería
    enseguida y las tiras saldrían a la vez.
  - Lo de BP: 256 `setPixel` por matriz e imagen; y el orden de los LEDs en la matriz (en zigzag, en muchas).
  - En el PC una tira no existe: `Strip` lanza en las dos VMs (`#469`; Eduardo, 8-sep: *«si alguien lo pide y no
    está, que salte una excepción»*). Las animaciones, hoy, sólo se prueban en la placa.
- **Medido** (12-dic, en la Pico 2, con la matriz de 16x16 de Eduardo en el GP0 —*«en la pico tienes una matriz de
  leds de 16x16 conectados en GP0»*—, y una fuente de 5 A: los 256 en verde tenue, 0,22 A): un `show()` de 256 LEDs,
  7680 µs, justo la trama (256 × 30: ningún hueco entre una y la siguiente); 256 `setPixel` desde BP, una imagen,
  14 350 (56 cada uno: las llamadas del intérprete); `setColor`, 7800; una imagen y su `show()`, 22 000. Con cuatro
  matrices, unos 88 ms por imagen: 11 por segundo; llenar cuesta casi el doble que mandar.
- **El 1, el reset, hecho** (12-dic, `34f196e` de `runtime`; Eduardo, con la matriz: *«OK, se ve bien»*). Antes, la
  matriz llenada LED a LED, con un `show()` tras cada `setPixel`: *«varios bloques parpadeando»*; con un `sleep(2)`
  tras cada `show()`: *«si ahora si, tarda entre 2 y 3 segundos»*. Las tramas iban pegadas, sin el reset. `show()`
  espera ahora, como la ESP32 (el contrato de `bpvm_neopixel.h`), a que la trama salga y 300 µs en bajo; `release()`,
  igual. Un `show()` de 256, de 7680 a 8140 µs (el reset y lo del intérprete, que antes se solapaba con la cola).
- **El 2, más tiras, hecho** (12-dic, `d0b1e6c` de `runtime`; Eduardo, con los pines de la Pico 2: *«La pico está todo
  libre»*, y con la matriz: *«Si vi los 3»*). Una tira nueva va a la primera PIO con una máquina libre y sitio para
  el programa ws2812, empezando por la 0 (hasta 4 tiras, donde siempre): 12, menos las máquinas que use `modPio`.
  El programa entra en una PIO con su primera tira y sale con la última: sus 4 instrucciones, de vuelta para
  `modPio` (antes se quedaba en la PIO 0 para siempre). El error, «ninguna PIO tiene sitio (12 tiras, menos las de
  modPio)»: el de antes no cabía en los 90 bytes de un error sin atrapar («… (at most 4 at a t»).
  - **Probado** en la Pico 2, con la matriz en el GP0 y 11 tiras de relleno en pines sin nada (del GP2 al GP12),
    mirando lo que le queda a cada PIO con `modPio` (`NpDoce` y `NpConPio`, en el `/app` de la placa): con la imagen
    de antes, la quinta tira lanza; con ésta, la matriz en la PIO 1 (en azul) y en la última máquina de la PIO 2 (en
    rojo), la decimotercera con su error, y todas sueltas, las tres PIO con sus 4 máquinas y sus 32 instrucciones.
    Con un programa de `modPio` de 30 instrucciones en la PIO 0, la matriz, a la PIO 1 (en verde), y la PIO 0 con
    sus 3 máquinas libres. Un `show()` de cada una de las 12 (256 LEDs cada una): 97 ms por vuelta.
  - La referencia (§14.13 y §14.5b, en los dos idiomas) y `BUILTINS.md`, al día: las 12 tiras, que `modPio` las
    comparte, y que `show()` vuelve con la trama ya en los LEDs.
- **Lo demás, a V10** (12-dic, en `#989`): el 3, `show()` que no espera, y el 4, lo de BP. Eduardo: *«OK,
  entendido. De momento tengo esta matriz nada mas. Pero si, en algún momento lo ampliaré a varias matrices.»*
  Ninguno arregla un fallo: con el 1 y el 2, una tira y una matriz van bien; dan velocidad con varias matrices.

#### ✅ `#953` — la PIO, en los pines del 32 al 47 del RP2350B (la Metro): la máquina no arranca, y quien programa sólo ve «no se pudo arrancar» (abierta el 7-dic, al cerrar el H6 · lo que quedaba de su fase 2 · Eduardo, 7-dic: *«Los pines a pendientes»*; una suelta · **se queda en V9**, 15-dic · **hecha y CERRADA el 16-dic**, `af53e2d` en `toolchain`, `1deb0c3` del runtime y su commit en BasicPlus; probada en la Metro)

- **Lo que pasa** (desde la fase 2 del H6, 29-nov): una PIO alcanza 32 pines seguidos: con su base en 0, del 0 al 31;
  en 16, del 16 al 47. La imagen de la RP2350 deja las tres en 0, así que con un pin del 32 al 47 —los que el RP2350B
  de la Metro tiene de más— `b_start` (`pico/pio_bp.c`) no arranca la máquina y lo dice al diagnóstico («los pines
  del 32 al 47 (RP2350B) todavía no (piden la base 16 de la PIO)»); en BP, `active(true)` da «… no se pudo arrancar»,
  sin el porqué. Igual un `PioI2C`, un `PioSPI` o un `PioUART` en esos pines. Lo dice la referencia (§14.5b, «Sus
  pines son suyos»).
- **Lo que haría falta:** que la PIO pase a la base 16 cuando una máquina pida esos pines —la PIO entera: las que ya
  corran en ella con pines del 0 al 15 no podrían, y sería un error con nombre—; el error, a quien programa, con su
  porqué; y probarlo en la Metro (la Pico 2 no tiene esos pines). Por mirar, de paso: un `Neopixel` en esos pines (su
  driver, `pico/neopixel.c`, va siempre por la PIO 0, con la base 0).
- **Se queda en V9** (15-dic; Eduardo, a mi propuesta de pasarla a V10, al repasar lo que quedaba abierto:
  *«#953 lo mantenemos en V9»*). Hace falta la Metro, que no está conectada.
- **Analizada** (16-dic, sin tocar código; Eduardo, en remoto; **por decidir**):
  - La SDK sólo cambia la base de una PIO sin ningún programa cargado (`pio_set_gpio_base`; si no, un error), y
    `modPio` carga el de una máquina al crearla (`__pioAdd`, en el constructor de `StateMachine`), antes de saber sus
    pines. Que la PIO pase sola a la base 16, como decía esta ficha, obliga a descargarlo en `active(true)`, cambiar la
    base y volver a cargarlo, y sólo si la PIO no tiene otro.
  - **La propuesta:** una propiedad de la PIO, `gpioBase` (0 o 16), que se pone antes de crear sus máquinas, como el
    `PIO.gpio_base` de MicroPython. Con algo cargado, un error con nombre (en la PIO 0, el NeoPixel de la placa ya
    está); con un pin fuera de su ventana, el 70016 con el porqué, en vez de «no se pudo arrancar».
  - De paso: lo que `modPio` sólo pone hasta el 31 (sus máscaras son de 32 bits: el colector abierto de `PioI2C`, el
    bypass de `PioSPI` y el estado inicial de los pines); y un `Neopixel` del 32 al 47, que hoy no da error y no hace
    nada (`pico/neopixel.c` no pone la base): que elija una PIO que llegue al pin, o un error.
  - Qué cambia: `modPio` (la propiedad y una primitiva: la stdlib entera y su pack), las dos VMs (`pio_host.c`,
    `PioSim.java`), `pio_bp.c`, la referencia (§14.5b) y `BUILTINS.md`. La prueba: en el PC, la base 16 con los pines
    del 16 al 29 (el simulado es un RP2350A) y los errores; en la Metro, sin cables, una máquina que pone el 40 y lo lee
    con `in pins`, y un `Neopixel` en el 40.
- **Decidido** (16-dic; Eduardo, tras pedir que se le explicara: *«Es bastante sencillo, el constructor de la clase PIO
  tiene un parámetro con un valor por defecto baseAddress=0 y trabaja con el primer grupo por defecto. Pero si cambiamos
  baseAddress=1, trabaja con el segundo grupo.»*): el grupo de pines se elige al crear la PIO, `modPio.PIO(n)` (del 0 al
  31, como hoy) o `modPio.PIO(n, 16)` (del 16 al 47). Cada PIO, el suyo: las tres son independientes (un registro de
  cada una, `GPIOBASE`). El segundo, con 16, su primer pin, como la SDK y MicroPython (*«vale con 16, no hay
  problema»*); dos constructores y no un valor por defecto, que cambiaría la firma del de hoy (*«OK»*, la regla de
  `#711`); y los errores, con su porqué (*«que se generen los errores que corresponda para que el programador conozca la
  razón del problema, nada de problemas silenciosos»*).
- **Hecho** (16-dic; `af53e2d` en `toolchain`, `1deb0c3` del runtime y su commit en BasicPlus):
  - `modPio.PIO(n)` y `modPio.PIO(n, 16)`. La base se pone al cargar el primer programa de la PIO (una primitiva
    nueva, la 370, `__pioAddBase`; la 346, `__pioAdd`, es la misma con la base 0), y sin ninguno vuelve a 0.
  - Los errores, con su porqué. Una PIO con programas en el otro grupo, `OTRO_GRUPO` (-6), de `modPio`: «PIO 0: tiene
    programas con los pines del 0 al 31; a los del 16 al 47 sólo cambia vacía». Un pin fuera, al arrancar, el 70016:
    «el pin 43 no llega: la PIO trabaja con los pines del 0 al 31 (el grupo, al crearla: modPio.PIO(2) o
    modPio.PIO(2, 16))». El de un `addWait` de un `GPIO`, en `stateMachine`; y un `gpioBase` que no es 0 ni 16.
  - En la Pico (`pio_bp.c`): la base, la de la SDK; las máscaras de los pines (las resistencias, el colector abierto,
    el bypass y el estado inicial), desde la base; y lo que devuelve `pio_sm_init`, mirado.
  - El `Neopixel` (`pico/neopixel.c`), en una PIO que llegue a su pin: primero, las que ya llegan; si no, una vacía,
    que pasa al grupo del pin; si ninguna, el 70083 con su porqué («las 3 PIO tienen programas con los pines del 0 al
    31»). Antes, del 32 al 47, la SDK no configuraba la máquina (`PICO_ERROR_BAD_ALIGNMENT`, que nadie miraba) y la
    tira no daba ningún error.
  - Lo que salió al probarlo: la Metro no tiene `/sys/board.json` (su arranque, `npx=-1`), así que la PIO 0 no lleva
    el NeoPixel de la placa, como suponía el análisis; si lo declarase, iría allí, con los del 0 al 31.
  - La prueba. En el PC, `samples/PioGrupos.bp`, al corpus: 11 de 11, con paridad en los dos idiomas. En la Metro,
    grabada con su imagen y su `Stdlib.pack` (el de la mañana, retirado), `samples/PioGruposPlaca.bp`, sin cables (no
    va en la red): 10 de 10, dos veces —el 41, puesto y leído por la PIO 1 con los del 16 al 47; un WAIT GPIO 42; un
    `Neopixel` en el 44; un `PioI2C` en el 45 y el 46; y los errores—. En la Pico 2, grabada igual, `PioI2cPlaca` con
    el BME280, 23 de 23. Y en el PC, los samples de la PIO y del `Neopixel` que ya había (doce, los del corpus y los
    de placa), con la VM-C y la stdlib de antes y las de hoy: la misma salida.
  - La red, VERDE (27:45): la paridad, 247 PASS y el SKIP de siempre (`JsonErrores`); JC, 246 y sus 2; ningún SKIP
    nuevo. La pila de `bpvm_call_builtin` en la Pico, la misma (1800 B).
  - La referencia (§14.5b, «Los pines de una PIO», y el `Neopixel`, §14.13, en los dos idiomas) y `BUILTINS.md` (la
    370, y la cuenta de su cabecera, que seguía en 367).

#### 🧊 `#952` — el depurador, los objetos por dentro: una referencia sale como «@» y un número, sin su clase ni sus campos, y una lista, sin lo que tiene (abierta el 7-dic, al cerrar el H2 · lo que faltó de verdad en la prueba del H2.4, con las globales · Eduardo, 7-dic: *«para mas adelante»*, y al cerrar el H2, *«a pendientes»*; una suelta · **a V10** el 10-dic, Eduardo: *«952 lo pasamos a V10, no es nada urgente»*)

- **Lo visto** (7-dic, en la prueba del H2.4, `notas/V9_H2_comandos.md`, «H2.4, la prueba»): depurando `Notas.bp`,
  `alumnos` sale `@1073741829` (tipo «ref»), y `a`, un número crudo: ni la nota de un alumno ni lo que tiene la lista.
  Con datos de un sensor o de un fichero, no habría forma. Igual en el PC y en la placa, en las locales y en las
  globales.
- **Lo que hace falta** (el análisis del H2.4, allí mismo, su punto 6): leer un objeto por su handle en las dos VMs (hoy
  `READ_INT` es por dirección); saber de qué clase es (en la placa, dónde está cada módulo); y los nombres de sus
  campos, que el `.dbg` no lleva: el compilador tendría que escribirlos. Lo más útil y lo más caro: el protocolo, las
  dos VMs, el compilador, la cascada Java → C → placa y la red. Y, de paso, la clase de una referencia: un parámetro
  `List` sale con el tipo «ref».
- **Y el protocolo:** `BPVM_WIRE_PROTOCOL.md` describe `INSPECT` y `EVAL` como si existieran; ninguna VM los tiene.
  `EVAL`, decidido que no (Eduardo, 23-nov: *«No»*). Con esta ficha, el documento, con lo que haya. *(17-dic, en el
  repaso de los docs, `#1005`: el documento, ya como es: `EVAL` no existe, e `INSPECT` sí, mínimo, sólo en la VM Java.
  Lo de los objetos por dentro sigue aquí.)*

#### ✅ `#951` — en el depurador, `this` y una local declarada dentro de un bloque (un `while`) salen con el tipo «?» y su valor crudo (abierta el 7-dic, al cerrar el H2 · lo «menor» de la prueba del H2.4 · Eduardo, 7-dic: *«ponlo como pendiente, lo resolvemos mas adelante»*; una suelta · **hecha y CERRADA el mismo día**, `084cfa0` de `toolchain`)

- **Lo visto** (7-dic, en la prueba del H2.4, `notas/V9_H2_comandos.md`, «Menores»; y el mismo día, en el PC y en la
  Pico 2, con el `Notas.bp` de `PasosDelDepuradorSmoke`): en el constructor de `Alumno`, `this` sale con el tipo «?» y
  el número de su handle (`this:?=1073741832`); en `suma` y en `cuenta`, `a` (`var a: Alumno`, declarada dentro del
  `while`), con «?» y `0`, mientras `alumnos`, su parámetro, sale como «ref». Igual en el PC y en la placa.
- **Por mirar:** qué tipo apunta el compilador en el `.dbg` (su sección `vars`) para `this` y para una local de un
  bloque. La clase de una referencia (que un `List` salga «ref»), con `#952`.
- **La causa** (7-dic, noche; Eduardo: *«continuamos 932, 933, etc»*), en el compilador, al escribir el `.dbg`: `this`
  se declaraba sin tipo (en los métodos, `ModWriter.addMethod`; en los constructores, `declareParamRef`); y una local
  tomaba el tipo de su declaración, que para una clase o un array es nulo (un apunte del H1.8 ya lo decía:
  *«mejorable, pero es otra tarea»*). No era el bloque, era la clase: toda local de una clase o de un array salía «?»,
  dentro de un bloque o fuera; los parámetros, no. Mirando todos los sitios que declaran una variable de quien
  programa, lo mismo en otros cuatro: la de un `catch`, la de un `for` sobre una `List` y el parámetro del `set` de
  una property, sin tipo; y la variable de un hilo de `parallel`, con «Thread», que el depurador no sabe enseñar.
- **Hecho** (`084cfa0` de `toolchain`): todas, con su tipo: «ref» las referencias; el parámetro del `set`, el de la
  property. Sólo cambia el `.dbg`. Los parámetros de las funciones del compilador (`__strconcat`…), que no depura nadie,
  como estaban.
- **Probado:** `LocalesDelDepuradorTest` (nueva): los tipos en el `.dbg`; y la VM-Java, parada en el constructor y
  dentro de un `while`, con `this` y la local del bloque en «ref» y «@» con su referencia. Sin el arreglo, en rojo
  (`this`, «?» en todas las funciones). `PasosDelDepuradorSmoke`, 27 de 27: las mismas paradas, con sus locales y sus
  tipos, en el PC y en el micro simulado (el camino de una placa en el IDE; el `.dbg` lo lee el IDE, no la placa). Los
  `.mod`, iguales: de 788 fuentes, 733 compilan con los dos compiladores y 55 con ninguno, como antes, y los 797 `.mod`,
  byte a byte; la stdlib y su pack, también. La red (24:45), sin nada nuevo: sólo el rojo de la pasada de dos workers
  (`#941`).
- **Los `.dbg` de `bpstdlib`, regenerados** (32 de 40; sus `.mod` y el pack, iguales): sólo cambia el tipo de 1974
  variables (1778, `this`); y a `Gui` y `Log` les llega la sección `properties` de las globales (H2.4, `bc68d95`), que
  no tenían: su `.mod` no cambió, y nadie los rehízo. Los otros 24 `.dbg` de `bpstdlib/`, que no son de la stdlib (las
  demos de la GUI y `L2Lib`), como estaban.
- **Esos 24, quitados** (9-dic; Eduardo, a la pregunta: *«Sí, quitarlos»*), `c754d8d0`: sus `.mod` habían salido de
  `bpstdlib/` por intrusos, y nada los nombraba (ni la red, ni los guiones, ni el ZIP); siguen en la historia. La red
  (20:48 a 21:19), VERDE.

#### ✅ `#950` — en la placa, un «paso sobre» o un «paso fuera» desde la iniciación del módulo ejecuta `Main` entera: el programa acaba sin parar en su primera línea, como en el PC (abierta el 7-dic, al probar las globales del H2.4 · **hecha y CERRADA el mismo día**, `bc68d95` de `toolchain`)

- **Lo visto** (7-dic, en el micro simulado, con `Globales.bp` de `PasosDelDepuradorSmoke`): sin puntos de parada, la
  primera parada es la iniciación del módulo (las globales cuyo valor se calcula, en `__globales`, con sus líneas). Un
  «paso sobre» desde la última de ellas: en el PC, a la primera línea de `Main`; en la placa, el fin del programa.
- **Acotado** (leyendo `PasoEnLaPlaca`): de `__globales` se vuelve a `__init` y a `__startup`, sin líneas, y el IDE
  sigue instrucción a instrucción; `__startup` llama entonces a `Main`, y el IDE, que la veía más honda que el marco
  por el que iba, la tomaba por una función a la que llama la línea: con «paso sobre» y «paso fuera», entera. La
  VM-Java mira el marco del paso: «paso sobre» para en una línea de un marco que no sea más hondo que el suyo, y
  «paso fuera», en uno menos hondo; `Main` lo está menos que `__globales`. Un fallo de `#944`, de esta mañana: los
  guiones de entonces no empezaban en la iniciación de un módulo.
- **Hecho** (`bc68d95` de `toolchain`): en la placa, la regla de la VM-Java: una función a la que se llama tras la
  vuelta de la del paso, con un marco que no es más hondo que el suyo, no es de la línea; el paso sigue en ella.
- **Visto:** en `PasosDelDepuradorSmoke`, tres guiones nuevos, con las globales (`K`, `L` y `M`): sin el arreglo, el
  `K` acababa el programa en el micro simulado; con él, las mismas paradas que en el PC. Y en la Pico 2 (`COM11`,
  imagen 8.5), los trece guiones, con las mismas paradas que en el PC.

#### ✅ `#949` — en la placa, un punto de parada de otro hilo durante un paso deja el paso a medias: al «continuar», el hilo del paso para donde no hay punto (abierta el 7-dic, al cerrar `#944`; visto en el código, sin reproducir · fuera del H2, al cerrarlo: Eduardo, *«#946 a #949 también fuera de H2, lo resolvemos como pendientes»*; una suelta, **pendiente** · **CERRADA sin cambios** el 9-dic, Eduardo: *«Depurar con varios hilos de ejecución es un lio»*)

- **Lo visto** (7-dic, leyendo `interp.c`): la placa marca el paso en el hilo (`tc->dbg_step`) y sólo lo borra cuando
  ese hilo vuelve a parar. Si, con el paso de un hilo en marcha, otro para en un punto de parada, el paso acaba allí,
  como en el PC; pero la marca del primero se queda, y al «continuar» para en cuanto vuelve a correr, a mitad de una
  línea y sin punto. En el PC no pasa: el paso es del hilo, y «continuar» lo deja. Con los pasos de línea del IDE
  (`#944`), un paso son muchas instrucciones, y la ventana para que pase, mayor que antes.
- **La propuesta, en el IDE** (sin tocar el firmware): una parada de un hilo que no está dando un paso, fuera de un
  punto de parada, es la de esa marca: el IDE la deja seguir sin enseñarla. Por decidir (Eduardo).
- **Decidido** (9-dic, Eduardo, en remoto, al preguntarle por `#946` a `#949`): *«Depurar con varios hilos de
  ejecución es un lio. Me da igual lo que haga, si se quiere depurar es mejor desactivar los hilos temporalmente, o
  hacerlo fuera del hilo.»* No se toca: la marca del paso se queda como está. Cerrada sin cambios.

#### ✅ `#948` — un punto de parada en la línea de un `for` para en cada vuelta en el PC, y una sola vez en la placa (abierta el 7-dic, al cerrar `#944` · fuera del H2, al cerrarlo: Eduardo, *«#946 a #949 también fuera de H2, lo resolvemos como pendientes»*; una suelta, **pendiente** · decidida el 9-dic, Eduardo: *«Hazlo como el PC»* · **hecha y CERRADA** el mismo día, `0893bac` de `toolchain`)

- **Lo visto** (7-dic, en el micro simulado; en `Bucles.bp`, un punto en `for i := 1 to 3 do` y «continuar»): en el
  PC, cuatro paradas (al empezar, y con `i` = 2, 3 y 4: la comprobación de cada vuelta); en la placa, una. La VM-Java
  para por línea, cada vez que se vuelve a ella; la placa, por dirección: el punto está en la primera instrucción de la
  línea, la que da valor a `i`, y la comprobación, a la que salta cada vuelta, está más adelante en la misma línea, sin
  entrada propia en la tabla de líneas. Ya era así antes del H2.4.
- **Por decidir** (Eduardo): el de los depuradores de siempre es el del PC. En la placa, el punto tendría que estar
  también en la comprobación, que hoy no tiene entrada propia: se la tendría que dar el compilador, de la misma línea
  (en el PC no cambiaría nada). Por analizar.
- **Decidido** (9-dic, Eduardo, en remoto): *«Hazlo como el PC»*: la placa, en cada vuelta.
- **Hecha** (9-dic): en el `.dbg`, el salto atrás de cada vuelta lleva la línea del `for`, y el paso del bucle (lo que
  avanza la variable, adonde salta un `continue`), la 0, como lo demás que pone el compilador
  (`MivmEmitter.pasoDelForSinLinea` y `lineaDeLaVueltaDelFor`, en los tres `for`: el de números, el de un array y el de
  una lista). La línea del `for` empieza así en dos sitios, y el IDE pone el punto de la placa en cada sitio donde
  empieza su línea (`DbgFile.relPcsForLine`; `relPcForLine` daba sólo el primero): la placa para en cada vuelta, como
  el PC. El PC para en el salto atrás, y no en la comprobación que va justo detrás: la misma línea, con las mismas
  variables. Con el paso sin línea, un `continue` ya no para en el PC en la última línea del cuerpo sin ejecutarla (la
  placa no paraba), y el paso va del `continue` a la línea del `for`. Si el cuerpo no tiene código en otra línea, nada:
  el PC tampoco para en cada vuelta. El `.mod` no cambia: los 800 de los samples, la stdlib y JC, iguales byte a byte
  con el compilador de antes.
- **Sus lectores:** la tabla de líneas la leen el gancho de la VM-Java (por línea, y `esInicioDeLinea`, que distingue
  la vuelta de una llamada a mitad de una línea), el IDE (la línea de una pausa de la placa, su pila y el paso en la
  placa) y la traza de un error (la de la llamada). Todos buscan la línea por la entrada de antes, y ni el salto atrás
  ni el paso son nunca la vuelta de una llamada: una llamada como sentencia acaba guardando lo que devuelve en
  `__discard` (la vuelta cae a mitad de su línea), y una que da un valor, en lo que lo usa. Nada que tocar.
- **Visto** (9-dic): `PasosDelDepuradorSmoke`, con un programa nuevo (`Recorridos`) y seis guiones: R, S y T, un punto
  en el `for` de números, en el de un array y en el de una lista (cuatro paradas en los dos, la última en la
  comprobación que sale); U, un punto en la última línea del cuerpo con un `continue` (tres, sin la de `i` = 2); V, el
  paso sobre el `continue`; W, el «paso fuera» de una función llamada al final del cuerpo (a la línea de la llamada,
  como antes). Con los jars de antes, R, S y T fallan en el micro simulado; U, en el PC (paraba también con `i` = 2);
  y V, en los dos (el paso paraba en la 22); con los nuevos, 47 de 47. `LineasDelDbgTest` (nueva, en la VM-Java), las
  93 de la VM-Java y las 472 del compilador, bien. La red (09:48 a 10:12), VERDE: la paridad, 232; MOD8, 223 y los 9
  de siempre; las pruebas de C, 118.
- **Visto de paso:** el bloque de un `finally` se copia en cada salida, y las dos copias del final de un `try` (la del
  camino normal y la del error, que se relanza) van seguidas en la tabla de líneas: la placa no para en la segunda.
  Ficha nueva, `#970`.

#### ✅ `#947` — la vuelta común de una función no tiene línea propia: cuenta como de su última línea, y en el PC un punto en ella para también en un `return` temprano, cuando no se ejecuta (abierta el 7-dic, al cerrar `#944` · fuera del H2, al cerrarlo: Eduardo, *«#946 a #949 también fuera de H2, lo resolvemos como pendientes»*; una suelta, **pendiente** · decidida el 9-dic, Eduardo: *«Sí, la línea 0»* · **hecha y CERRADA** el mismo día, `691c298` de `toolchain` y `63d6b7a` de `runtime`)

- **Lo visto** (7-dic, en `Recursion.bp`): `cuenta` vuelve por el `return 0` de la 26 o por el
  `return 1 + cuenta(n - 1)` de la 28, la última. El compilador junta las vueltas en un final común, al que salta cada
  `return`, y ese final no tiene entrada en la tabla de líneas: cuenta como de la 28. Con un punto en la 28 y
  «continuar», el PC para cuatro veces (con `n` = 3, 2, 1 y 0; con 0, la 28 no se ejecuta) y la placa, tres (su punto
  está en la primera instrucción de la 28). Y, en los dos, el paso tras `return 0` para en la 28, con `n` = 0, como si
  fuera a ejecutarla, antes de volver a la que llamó. Ya era así antes del H2.4.
- **La propuesta** (por decidir, Eduardo): que el compilador dé al final común la línea 0, como a lo que pone él: el
  paso no pararía allí, sino justo tras la vuelta, en la línea que llamó; y el punto de la última línea, sólo cuando se
  ejecuta, en el PC como en la placa. Sólo cambia el `.dbg`; el `.mod`, no.
- **Decidido** (9-dic, Eduardo, en remoto): *«Sí, la línea 0»*, la propuesta.
- **Hecha** (9-dic): el compilador da la línea 0 al final común de cada función (`MivmEmitter.lineaCeroAlFinal`, al
  principio de `emitFunctionEnd`): soltar sus owners, el manejador que los suelta y relanza una excepción, la vuelta a
  la que saltan los `return` y el RET. Ni el punto ni el paso paran ahí: el paso tras un `return`, justo tras la
  vuelta, en la línea que llamó; el punto de la última línea, sólo cuando se ejecuta, en el PC como en la placa; y el
  paso al acabar un bucle que cierra la función, igual (antes paraba en la última línea del bucle, sin ejecutarla).
  El `.mod` no cambia: los 800 de los samples, la stdlib y JC, iguales byte a byte con el compilador de antes (y lo
  que dice el compilador de los 55 que no compilan, igual).
- **Sus lectores** (un formato se cambia con sus lectores): la línea 0 era sólo lo que pone el compilador fuera de las
  funciones del programa (el `__init` del módulo; las suyas, `#591`), y la traza de un error se saltaba esos marcos.
  Ahora también es el final de una función del programa, y un error que sale por el `owner` de una función lo relanza
  ese final: su marco desaparecía de la traza (visto: sólo `en TrazaFin.bp:27 (Main)`, sin `conOwner`). La traza
  (`Traza.marcos`: la VM-Java, `bp` y el IDE) y su espejo en Python (`traza_dbg.py`, el de la tanda) lo sacan con su
  función y sin línea: `en TrazaFin.bp (conOwner)`. Antes, con la de su última sentencia, la 22, que no tenía que ver
  con el error. Las líneas crudas de la VM-Java (`at …`) ya decían `:0` del `__init`, y la pila de llamadas del IDE da
  direcciones: nada que tocar. Y el manual (§11, en las dos lenguas, y su copia en el IDE), una frase.
- **Visto** (9-dic): `PasosDelDepuradorSmoke`, 35 de 35: H y J, una parada menos (la de la 28 con `n` = 0), y dos
  guiones nuevos: P, un punto en la última línea con un `return` de antes (tres paradas, en el PC como en el micro
  simulado), y Q, el paso al acabar un bucle que cierra la función (tras su última comprobación, en la línea que llamó).
  Con el jar de antes, los cuatro fallan como dice arriba: en P, el PC para una cuarta vez, en la 28 con `n` = 0,
  donde el micro simulado ya acaba. `TrazaTest` (nueva, en la VM-Java); `traza_smoke`, con el caso 9 (un error que
  sale por un owner: su marco, sin línea; las dos VMs y el micro simulado, la misma traza). Las 92 de la VM-Java y las
  472 del compilador, bien. La red (09:10 a 09:33), VERDE: la paridad, 232; MOD8, 223 y los 9 de siempre; las
  pruebas de C, 118.
- **Visto de paso:** la traza de un error que se relanza (un `finally`, los owners de una función, un `throw e`)
  empieza donde se relanza, no donde nació. Ya era así: ficha nueva, `#968`.

#### ✅ `#946` — en la placa, un punto de parada que se pone con la sesión en marcha no le llega, y uno que se quita no se quita (abierta el 7-dic, al cerrar `#944` · fuera del H2, al cerrarlo: Eduardo, *«#946 a #949 también fuera de H2, lo resolvemos como pendientes»*; una suelta, **pendiente** · decidida el 9-dic, Eduardo: *«Sí, así»* · **hecha y CERRADA** el mismo día, `3ae618e` de `toolchain`)

- **Lo visto** (7-dic, en el micro simulado; en `Notas.bp`, parado en la 49, un punto nuevo en la 24 y «continuar»):
  el PC para en la 24, en cada vuelta; en la placa, el programa acaba. Los puntos le llegan a la placa al empezar la
  sesión, por dirección (`applyDeviceBreakpoints`); los de después van por fichero y línea
  (`DebugSession.toggleBreakpoint`), que la VM-Java entiende y la placa no: ella sólo para en direcciones (la regla de
  oro del H6). Por lo mismo, quitar uno no lo quita en la placa (visto en el código). Ya era así antes del H2.4.
- **La propuesta, en el IDE:** con la sesión en la placa, el punto, por dirección, con el `.dbg` (como al empezar); y
  al quitarlo, por su número. Por decidir (Eduardo).
- **Decidido** (9-dic, Eduardo, en remoto): *«Sí, así»*, la propuesta.
- **Hecha** (9-dic, `3ae618e` de `toolchain`): antes de seguir o de dar un paso en la placa (`ordenALaPlaca`), el IDE
  le deja los puntos como están en el editor (`alineaLosPuntosDeLaPlaca`): los que faltan, `SET_BP` por su dirección
  (del `.dbg`); los que sobran, `CLR_BP` por el número que dio ella al ponerlos (`puntosEnLaPlaca` guarda ahora la
  dirección y el número). Los del fichero que se depura (el `source` del `.dbg`), no los del que esté abierto. Con el
  programa en marcha, la placa no atiende al depurador: lo que le llega espera en su cola de control, que sólo se vacía
  con ella parada (`bpvm_dbg_wire.c`). Así que el cambio le llega en la próxima parada, y la consola lo dice («En la
  placa, los puntos de parada cambian con el programa parado: el de la línea N, en la próxima parada»). En el PC, como
  antes: la VM-Java los recibe al momento.
- **Visto** (9-dic): `PasosDelDepuradorSmoke`, con dos guiones nuevos: un punto puesto y luego quitado a mitad de la
  sesión, y el del principio quitado a mitad (las órdenes `+N` y `-N`). Con el jar de antes, en el micro simulado los
  dos fallan como dice arriba (el programa acaba sin parar en la 24; el quitado vuelve a parar). Con el nuevo, las
  mismas paradas que en el PC, y los 13 guiones de antes igual: 31 de 31. Y el aviso, con un programa que no acaba:
  con él en marcha, sale; parado, no. Cerrada.

#### ✅ `#945` — el primer «paso sobre» en una línea con una llamada dentro de un bucle se queda en la misma línea: hace falta otro para pasar a la siguiente, en las dos VMs (abierta el 7-dic, en la prueba del H2.4 · **hecha y CERRADA el mismo día**, `3dfbff4` de `toolchain`)

- **Lo visto** (7-dic, depurando `Notas.bp` por la IA, en el PC, en el micro simulado y en la Pico 2): parado en la
  línea 22, `var a: Alumno := Alumno(alumnos.get(i))` (dentro de un `while`), el primer `paso_sobre` vuelve parado en la
  22, con las mismas variables; el segundo, en la 23. Igual en las dos VMs, así que no es de una de ellas: el compilador
  (dos entradas de la 22 en la tabla de líneas: la llamada y el cast) o cómo se decide la parada al volver de una
  llamada. Es el F10 de la ventana: quien depura lo ve igual.
- **Por mirar, en el H2.4** (Eduardo, 7-dic, a lo propuesto: *«1) si»*). El fuente de la prueba,
  `C:\tmp\prueba_v9\h24\Notas.bp`.
- **La causa** (7-dic): no era de los bucles, ni del compilador (la 22 tiene una sola entrada en la tabla de líneas).
  Al volver de una llamada a una función con líneas, la línea «cambia» (de la de la función a la que llamó), y la
  VM-Java lo tomaba por entrar en una línea nueva: el «paso sobre» paraba otra vez en la misma, a mitad de ella. Aquí,
  la función era `List.get`, de `Core`, que en el repo tiene líneas (su `.dbg`; en una instalación, no). En la placa,
  lo mismo por otro camino (`#944`: su paso era de una instrucción). Y dos hermanos de la misma causa: el «continuar»
  volvía a parar en el punto de su línea, a la vuelta de una llamada; y un punto de parada de dentro de lo que el
  «paso sobre» o el «paso fuera» ejecutaban entero no paraba.
- **Hecho** (`3dfbff4` de `toolchain`, con `#944`; lo decidido, allí): en la VM-Java, las reglas de los tres pasos de
  los depuradores de siempre (`DebugController`): volver a mitad de la línea que llamó no es entrar en ella
  (`DebugContext.vuelta`); un punto de parada para también durante un paso; y el paso es del hilo que estaba parado. Y
  el gancho avisa también al volver a un marco menos hondo con el mismo número de línea: en una función que se llama a
  sí misma, el «paso fuera» no paraba tras la vuelta. La prueba, `PasosDelDepuradorTest` (8 casos).
- **Visto:** la VM-Java, 86 pruebas, y el compilador, 470. Y los diez guiones de `PasosDelDepuradorSmoke`: en el PC,
  las paradas que se esperan; en el micro simulado y en la Pico 2, las mismas (`#944`).

#### ✅ `#944` — en la placa (y en el micro simulado), «paso dentro» en una línea que llama a la stdlib entra en ella, y el IDE lo enseña como una línea del programa: la misma, después la 0 con variables de otra función (en la Pico, la -1 y sin ninguna); en el PC no entra (abierta el 7-dic, en la prueba del H2.4 · **hecha y CERRADA el mismo día**, `3dfbff4` de `toolchain`)

- **Lo visto** (7-dic, depurando `Notas.bp` por la IA; los comandos, los del F11 de la ventana): parado en la línea 22,
  `var a: Alumno := Alumno(alumnos.get(i))`. En el PC, `paso_dentro` no entra en `List.get` (de `Core`) y para en la 23,
  y el paso siguiente en la 24: bien. En el micro simulado, `paso_dentro` dice «línea 22» con las variables de antes, y
  el paso siguiente, «Notas.bp, línea 0» con unas variables que no son del programa (`a`, `b`, `la`, `lb`, `out`, `d`,
  de tipo «?» y valores crudos: las de alguna función de la stdlib, leídas con el `.dbg` de `Notas`); `paso_fuera`
  se queda allí, y `continuar` vuelve bien al punto de parada. En la Pico 2, lo mismo hasta el paso siguiente:
  «línea -1», sin variables.
- **La pista:** la placa da sus marcos como `[pc, bp]` y el IDE los resuelve con el `.dbg` del módulo que se depura
  (`DeviceFrameResolver`), sin mirar de qué módulo es el marco (lo era ya el punto 1 del análisis del H2.4: «un marco de
  otro módulo, la stdlib»). Y la VM-Java no entra en código sin fuente; la VM-C, sí: la misma orden, distinta en las dos
  VMs (la paridad del depurador es de comportamiento, `CLAUDE.md`).
- **Por mirar, en el H2.4** (Eduardo, 7-dic, a lo propuesto: *«1) si»*): primero acotar, y después el arreglo.
- **Acotado** (7-dic): la placa sólo da pasos de UNA instrucción (el STEP del cable, sea cual sea su modo) y no sabe
  de líneas: el `.dbg` lo tiene el IDE (la regla de oro del H6). Los tres pasos eran el mismo, y el IDE enseñaba la
  instrucción a la que llegaba, leída con el `.dbg` del programa aunque fuera de la stdlib (la pista). Y «en el PC no
  entra» vale para una instalación, cuyo ZIP no lleva los `.dbg` de la stdlib: en el repo, que sí los tiene, el «paso
  dentro» del PC entraba en `Core.bp` (la 714, `List.get`).
- **Decidido** (Eduardo, 7-dic, de «run in» y «run out»: *«La primera salta a la función y se para en la primera
  línea dentro de la función. La segunda orden es ejecutar la función entera y pararse justo despues de la vuelta. Eso
  es lo que hacen los depuradores normales»*; y a lo propuesto —los tres pasos así, iguales en el PC y en la placa; en
  la placa, en el IDE y sin tocar el firmware; y la prueba, automática en el PC y en el micro simulado, y después en la
  Pico—, *«OK, adelante»*).
- **Hecho** (`3dfbff4` de `toolchain`): los pasos de línea en la placa los da el IDE (`PasoEnLaPlaca`), con las reglas
  de la VM-Java (`#945`): instrucción a instrucción mientras no cambia la línea; una llamada en la que no se entra (a
  la stdlib, a otro módulo, o cualquiera con «paso sobre» o «paso fuera»), entera y a toda velocidad, con un punto de
  parada temporal en su vuelta, la dirección que guarda su marco. Sin tocar el firmware: vale con las placas ya
  grabadas. En el PC, la stdlib, sin líneas para el depurador (`ModuleManager.lineaParaElDepurador`): «paso dentro» no
  entra en ella, tampoco en el repo. Si una parada cae fuera del programa, se dice («parado fuera del programa»), sin
  las variables de otra función; y la ventana marca la línea de la parada también en la placa.
- **Visto:** `PasosDelDepuradorSmoke`, nueva (el IDE, con la ventana sin enseñar: diez guiones de órdenes —los tres
  pasos, puntos dentro de lo que se ejecuta entero, «continuar», bucles y recursión— en el PC y en el micro simulado;
  en el PC, las líneas que se esperan, y en los dos, las mismas paradas, con sus variables): bien, también desde el jar
  solo; con la regla de la vuelta quitada, cinco guiones distintos. En la Pico 2 (COM11, con la imagen 8.5 publicada),
  los mismos diez guiones y las mismas paradas que en el PC: 107 pasos, de 74 ms de media (el más lento, 573 ms). Las
  de humo del IDE (`TextosSmoke`, `DeviceWireOracleSmoke` y `BpvmClientSmoke`), bien. La red, no: no pasa por aquí (el
  gancho del depurador sólo se pone con `--listen`).
- **Lo que sigue distinto, dicho en `PasoEnLaPlaca`:** en un programa de varios módulos, el IDE sólo tiene el `.dbg`
  del que se depura, y en los demás no entra; una función del programa a la que llama la stdlib va entera con esa
  llamada; y una excepción que salta la vuelta de la llamada que va entera no para hasta un punto o el final. Y, vistas
  al probar, cuatro diferencias más entre el PC y la placa, que ya estaban: `#946` a `#949`.
- **En la Pico quedan,** de la prueba, `/app/Bucles.mod` y `/app/Recursion.mod` (`/app/Notas.mod`, el mismo de antes).

#### ✅ `#943` — la clave del idioma en el ENV de la placa, en inglés: `language`, no `idioma` (abierta el 6-dic, al apuntar para V10 los módulos multilenguaje, §E1 de `V10_IDEAS.md` · Eduardo: *«Si, la ponemos en inglés»* · **hecha y CERRADA el mismo día**, `2d00349` de `runtime` y `0facf0b` de `toolchain`)

- **Lo visto:** el idioma de los recursos de V10 será el de la variable de entorno; en la placa, la clave del H8.4
  (3-dic), `idioma`, de las pocas del ENV en español (casi todas van en inglés: `stack`, `quantum`, `wifi`,
  `audio`…). Sin publicar (la 8.5 no la lleva) y, en los informes de las tandas, ninguna placa la tenía puesta.
- **Decidido** (Eduardo, 6-dic): *«Perdón la clave del environment será 'lan' o 'language' la que corresponda»* y
  *«Si, la ponemos en inglés. A ver, seamos realistas, aunque yo hablo español la lengua franca es el inglés. Así que
  lo que vaya para todo el mundo y solo va en una lengua lo normal es que esté en inglés.»* De las dos, `language`:
  `lan` se leería como la red local. Ya en V9: si saliera con `idioma`, cambiarla después dejaría en inglés, sin
  avisar, las placas que la tuvieran.
- **Hecho:** el arranque común (`bpvm_boot2.c`, el de todas las placas y el del micro simulado) lee `language=es|en`;
  `idioma` ya no cuenta (una clave que no conoce: inglés). Con ella, su prueba (`test-boot2`, y un caso para la de
  antes), la ayuda del micro simulado (la tabla de mensajes, regenerada), `tanda.py` y `compat/placas_v9.py` (el
  oráculo, en el idioma de cada placa), la guía para IA (los dos `AGENTS.md`) y lo que el servidor le dice a la IA, y
  la referencia (las variables de entorno, en los dos idiomas, y su `.md`). Las opciones del PC (`--idioma=`,
  `basicplus.idioma`) no son el ENV: no cambian.
- **Visto:** `test-boot2`, bien. En el micro simulado, de punta a punta, sin `--idioma`, con la clave puesta y
  arrancado otra vez (la sonda, un RUN sin `path`): sin la clave, inglés; `idioma=es`, inglés; `language=es`, «falta
  'path'»; `language=en`, inglés. La red, sin rojos nuevos: MOD9, 227 de 227; MOD8, 218 y sus 9 SKIP; las pruebas
  de C, el micro simulado, la sombra y el estrés, bien; y el de la pasada de dos workers, `#941`. Esta vez,
  `test-cola` (`#918`), bien.
- **Las placas** la leen con su próxima imagen (el arranque es común a todas). Hasta entonces hablan inglés, como
  ahora: ninguna tiene ninguna de las dos.
- **Las demás claves del ENV en español**, como están (Eduardo, 6-dic: *«De momento deja las variables como están. Si
  hace falta se puede hacer que sean válidas en los dos idiomas»*): `conector` (del H9, sin publicar) y, en la 8.5,
  `latido`, `imagen`, `imagen.fecha`, `prueba.fallo` y, dentro de su línea, `cdalto`, `pwralto` y `paalto`.

#### ✅ `#942` — la UART del micro, al soltarla, puede cortar lo último que escribió: en la Pico y en las ESP32, `write` vuelve con los bytes en la FIFO del periférico, y `release` lo apaga sin esperar a que salgan (abierta el 6-dic, en el H6, al hacer que `PioUART.write` vuelva con sus bytes fuera · visto en el código, **sin medir** · medida el 10-dic con el cable, en la S31 y en la Pico 2, y **hecha**: `fb4eb54` de `runtime`: **CERRADA**; las demás placas, con su próxima imagen)

- **Lo visto** (en el código): en la Pico, `pico_uart_write_impl` es `uart_write_blocking` de la SDK, que vuelve en
  cuanto el último byte entra en la FIFO de envío (32 bytes), y `pico_uart_release_impl` hace `uart_deinit` —el
  periférico, al reset— sin esperar a que salga. En las ESP32, el driver va sin búfer de envío (`uart_write_bytes`
  vuelve con los bytes en la FIFO, de 128), y `esp32_uart_release_impl` hace `uart_driver_delete` y pone el pin al
  reset, sin `uart_wait_tx_done`. Un programa que escribe y suelta la UART, o que acaba (el fin del RUN la suelta),
  perdería lo que quedaba en la FIFO. La STM32, no: `HAL_UART_Transmit` espera a que acabe la transmisión (TC).
- **Para medirlo**, en la Pico 2, como la PioUART: con la UART 0, escribir 600 bytes a 9600 y acabar sin soltarla, y
  contar en el PC los que llegan (con la PioUART, llegan los 600). Con el cable de hoy no se puede: el GP0, el TX de la
  UART 0, es la salida del FTDI; hay que cruzar sus dos cables.
- **El arreglo, si se confirma:** antes de soltarla, esperar a que salga (`uart_tx_wait_blocking` en la Pico,
  `uart_wait_tx_done` con un plazo en las ESP32); o que `write` vuelva con sus bytes fuera, como la PioUART: el mismo
  contrato en las dos.
- **10-dic, con el H10:** lo que manda el stream de una UART al soltarla (`release()` y el destructor) es justo lo que
  se cortaría. Lo mide la prueba de los streams con el cable, en la S31 (un caso espera antes de soltarla y otro no);
  si se confirma, se arregla antes de cerrar el H10 (Eduardo, a la propuesta: *«OK»*).
- **El arreglo, decidido** (10-dic; Eduardo: *«Habría que saber si quedan bytes pendientes de transmitir antes de
  cerrar el puerto. […] Sin embargo habria que mirar si en la UART podemos ver que ya ha terminado de enviar.»*). Las
  tres lo saben: las ESP32, `uart_wait_tx_done` (la FIFO vacía y la máquina de envío parada, `uart_ll_is_tx_idle`); la
  Pico, `uart_tx_wait_blocking` (el BUSY del PL011, hasta el bit de parada); la STM32 ya espera a TC en cada `write`.
  El `release` del C espera a que salga todo, con un plazo: así quedan cubiertos el `release()` del programa, el del
  stream, el destructor y el final del programa. Sin control de flujo (no lo lleva ninguna), un cable suelto no alarga
  la espera: es lo que quede en la FIFO, a su velocidad (a 115200, 11 ms en las ESP32 y 3 ms en la Pico); si el plazo
  se acaba, se apaga igual y se dice en el log. Eduardo: *«OK»*, y que se cierra esta tarde, con el H10.
- **Medida** (10-dic, tarde; la prueba de los streams de la UART con el cable USB-TTL, contra un eco en el PC): en la
  S31, de «pendiente» (`release()` sin esperar) llegaban una «p» y una «e» cortada (`112 229`: la `e`, `0x65`, con su
  último bit a 1), y de «adiós» (el destructor), una «a» y una «d» cortada (`97 228`); el eco, 4417 de 4428 bytes. En
  la Pico 2, lo mismo (`112 229` y `97 100 253`; el eco, 4418). El caso de control, esperar 20 ms antes de soltarla,
  bien en las dos.
- **Hecho** (`fb4eb54` de `runtime`): antes de apagarla o de reconfigurarla —también el `init` sobre una UART abierta
  vaciaba la FIFO—, se espera a que salga, con plazo: en las ESP32, `uart_wait_tx_done`; en la Pico, el BUSY del PL011
  (`uart_tx_wait_blocking` no tiene plazo). El plazo: la FIFO y el byte en curso, a 12 bits, dos veces, y 10 ms; si se
  acaba, se apaga igual y lo dice el log. Con las imágenes nuevas, dos veces en cada una: los casos, como en el PC, y
  el eco, los 4428. La P4, compilada y sin grabar (lleva `Estacion`); ella, las demás ESP32 y la Metro, con su próxima
  imagen. El `make` del PC no compila ninguno de los dos ficheros: la red no cambia.
- **De paso, `#978`** (en las sueltas): en la Pico, un `0xFF` fantasma al abrir una UART con un aparato conectado.

#### ✅ `#941` — en la red, la pasada de dos workers: `Utf8Descodifica` y `Utf8Sistema`, uno detrás de otro, acaban con 1 en la VM-C y con 0 en la VM Java (abierta el 6-dic · la red de `#940` · volvió en la de `PioUART`, y su rastro estaba mudo · la causa, vista con el rastro arreglado, en la red de cierre: `listDir('.')` de la carpeta de trabajo de la red, que pasa del tope de la VM-C; no es intermitente · **decidida y hecha** el 7-dic, `8e73299` de `runtime` y, en la red, `compat.sh`: **CERRADA**; las placas, con su próxima imagen)

- **Lo visto** (6-dic, la red de `#940`, hacia las 12:30, al final de la pasada de dos workers, con los grupos B y C ya
  acabados): «el codigo de salida no casa: VM-Java 0, VM-C 1», en los dos; los otros 224, bien. La red no dijo más:
  con el código distinto no compara la salida, y el stderr no lo enseñaba. Los dos escriben y leen ficheros a su lado
  (`u711.txt`; el recurso `¡año€.txt` y los que crea) y ninguno usa la UART. Las pasadas de un worker y de MOD8, minutos
  antes, bien.
- **Lo probado, sin que salga:** los dos, como los ejecuta la red en esa pasada (la stdlib al lado, el recurso y el
  argumento de su cabecera, una flash nueva y vacía en cada ejecución, en español, `--smp=2` y `--workers=2`): 10
  vueltas, 40 ejecuciones; y cuatro copias a la vez, 15 vueltas cada una, 240 más. Todas con 0, y la misma salida en
  las dos VMs.
- **El rastro** (6-dic): con dos códigos que no casan, la red dice ahora la última línea del stderr de cada VM
  (`run_vm` deja uno por VM).
- **Si vuelve:** esa línea dirá si fue el programa (una excepción sin atrapar: un fichero que no se abre, por ejemplo) o
  la VM. Si sale con los mismos samples en las mismas condiciones, es intermitente, y se buscan.
- **Volvió** (6-dic, tarde, la red de `PioUART`, a las 14:15): los mismos dos, en la misma pasada y del mismo modo (VM-C
  1, VM-Java 0); los otros 225, bien, y las pasadas de un worker y de MOD8, también. Dos redes de dos: no es «una vez».
- **Y el rastro estaba mudo:** «stderr de la VM-C:», vacío en los dos. Leía `.stderr.c.$$` después de `run_vm`, que lo
  borra al acabar (`rm -f "$err"`); y aunque no lo borrase, la última línea de la VM-C es siempre «fin de RUN». Ahora
  `run_vm` deja las doce últimas líneas con algo de cada VM en `.dijo.java` y `.dijo.c`, y el FAIL enseña cinco, sin las
  del final de RUN de la VM-C (`lo_que_dijo`). Probado forzando el caso, que la red no da: una copia suya con una VM-C
  falsa que acaba con 3, en tres samples; en `ThrowSinAtrapar`, el error y su traza, de las dos VMs.
- **A solas, otra vez nada:** la VM-C sola con `--smp=2`, 10 vueltas; y la secuencia exacta de `run_vm` (la VM-Java con
  `--workers=2` en la flash, `rm -rf` y `mkdir`, la VM-C en la misma ruta, el stdout por una tubería), 15: todas con 0.
  Sale en la red y no fuera: es algo de su contexto (lo que corre antes en la misma `$WORK`, la carga), y lo dirá el
  rastro la próxima vez.
- **Una sospecha, sin probar:** los dos trabajan en el directorio del programa, que en la red es la `$WORK` del grupo,
  la misma para todo el corpus, y no en la flash nueva de cada ejecución. `Utf8Descodifica` escribe y borra `u711.txt`
  ahí (la VM-Java lo borra al acabar y la VM-C lo crea enseguida); `Utf8Sistema` lee su recurso y lista el directorio,
  donde `run_vm` acaba de borrar el stderr de la VM-Java. En Windows, un fichero borrado mientras otro lo tiene abierto
  (el antivirus, que mira lo recién escrito) queda «pendiente de borrar»: sigue en la lista y no se puede abrir ni
  crear otro con su nombre. Si es eso, el rastro dirá un error de fichero en la VM-C.
- **No era eso: la causa** (6-dic, la red de cierre, a las 14:53; lo dijo el rastro): en la VM-C, los dos, «IOError:
  listDir('.'): demasiadas entradas (más de 8192 bytes de nombres)». Los dos listan su directorio, que en la red es la
  `$WORK` del grupo A: entre sample y sample se borran los `.mod`, y no los `.dbg` ni los `.slots` de cada compilado.
  Medida con la red en marcha: 529 entradas (260 `.dbg`, 218 `.slots`, 41 `.mod`…), unos 8232 bytes de nombres. La
  VM-C junta los nombres en la zona de rascar (`#338`; 8192 B en el PC) y, si no caben, lanza; miVM no tiene tope.
  En las pasadas de un worker y de MOD8 todavía cabían; en la tercera, ya no. Empezó el 6-dic porque el corpus creció
  (`UartPines`, por la mañana; `PioUart`, por la tarde). **No es intermitente: sale en cada red desde entonces.** A
  solas no salía porque esos directorios tenían unas 45 entradas.
- **Lo que queda, dos cosas, a decidir con Eduardo:** (1) la red: que cada sample corra en un directorio limpio, como
  ya tiene una flash nueva (`#808`), para que ninguno vea lo que dejaron los demás; (2) las dos VMs no dicen lo mismo
  ante un directorio con más de 8 KB de nombres: en la VM-C, un error; en miVM, la lista. O miVM pone el mismo tope
  (el PC avisa de lo que fallaría en la placa), o la VM-C lo quita. En una placa que deja ficheros en una carpeta
  durante días, el tope llega.
- **Decidido** (7-dic, noche; Eduardo: *«1) y 2) si»*): las dos cosas, y en la (2), la VM-C quita el tope.
- **(1), hecho en la red** (`compat.sh`): cada sample compila y corre en una carpeta nueva (`$caso`, dentro de la
  `$WORK` de su grupo), con su stdlib y sus recursos, y ya no ve lo que dejaron los demás; los registros de la red,
  donde estaban.
- **(2), hecho en la VM-C** (`8e73299` de `runtime`): `listDir` junta los nombres en la zona de rascar y, si no caben,
  sigue en un búfer de C que crece, en la misma pasada. Con el cerrojo del motor cogido se puede reservar memoria de C;
  la del programa, no (el GC cierra ficheros tomando ese cerrojo). El único tope, la memoria: sin ella, «listDir: sin
  memoria», como al crear la lista; «demasiadas entradas», fuera. La referencia (`listDir`, en los dos idiomas) y
  `BUILTINS.md`, al día.
- **Probado:** `samples/ListDirGrande.bp`, nuevo en CORPUS: 200 ficheros con nombres de 90 caracteres (18 200 bytes de
  nombres, más del doble del tope de antes) y una carpeta de 3; igual en las dos VMs, con uno y con dos workers. Con la
  VM-C de antes, «demasiadas entradas»: sin el arreglo, rojo. `test-sinmemoria`, su caso 6: sin tope, la lista entera;
  con `builtins.c` sin memoria por encima de la zona, falla el primer búfer de C, y por encima del doble, al crecer
  (el `realloc`): las dos, «listDir: sin memoria», sin fugas, y después la carpeta pequeña, bien. La red (7-dic, de
  las 18:48 a las 19:14), VERDE entera: la paridad, 230 de 230; MOD8, 221 y los 9 SKIP de siempre; dos workers, 230 de
  230; las pruebas de C, 118 de 118; hacia atrás, 59. Las nueve imágenes compilan; no se grabó ninguna.
- **Una nota:** sin el tope, el número de nombres ya no está acotado, y la VM-C los ordena por inserción (sin memoria
  aparte): casi lineal si el FS los da ya ordenados, y cuadrática si no. Con miles de entradas desordenadas, se notaría.

#### ✅ `#940` — la UART no comprueba sus pines, en ninguna familia: en la S31, `Uart.HardUART(1, 20, 21, …)` se lleva la SD sin un error (abierta el 6-dic, en el H9, al estudiar los pines de la S31 con Eduardo · **hecha y vista en la S31** el mismo día, `0666388` de `runtime` y `081966d` de `toolchain`: **CERRADA**; las demás placas, con su próxima imagen)

- **Lo que pasa:** el SPI y el I2C comprueban sus pines en la HAL BP (`bpvm_bus_abrir` y `bpvm_gpio_reservar_bus`: que
  existan, que no sean del sistema ni de otro, y que sean los de un bus que declara el ENV o la imagen); la UART, no. El
  builtin 90 sólo mira la instancia (`bpvm_gpio_instancia_ok`), `bpvm_uart_init` reenvía, y las tres cinturas ponen los
  pines tal cual: `uart_set_pin` en las ESP32, `gpio_set_function` en la Pico y `cfg_af_pin` en la STM32. Una UART en
  un pin de la flash, de la pantalla o de un bus no da error; y sus pines no quedan marcados: un `Gpio.Pin` sobre el TX
  de una UART abierta, tampoco.
- **Va con el H9:** la regla de los pines de Eduardo (6-dic) pide que la UART los compruebe como el SPI y el I2C; en la
  S31, sólo los del conector o los del RS485 (la fila del H9, arriba).
- **6-dic, el paso 1 de esa regla, hecho** (`00a8425` en `runtime`): las líneas `conector`, `led`, `rs485` y `can` del
  ENV; un `Pin`, un PWM o un bus ya no pueden usar los pines del RS485, y `bpvm_placa_rs485()` los da para cuando la
  UART compruebe los suyos. Lo de esta ficha sigue igual: la UART no comprueba nada.
- **El arreglo** (6-dic, el paso 2; Eduardo: *«Puedes continuar con #940»*): la UART reserva sus pines como un bus, en
  las dos VMs. En la VM-C, `bpvm_uart_tomar` (`uart.c`), antes de abrirla en el builtin 90: los marca en la tabla de
  los pines con un tipo nuevo, `BPVM_GPIO_TIPO_UART`, por `bpvm_gpio_reservar_bus` (que existan, que no sean del
  sistema ni de otro); o todos o ninguno; un pin negativo no se pide. Los sueltan `release()` (281) y el fin de RUN. La
  misma UART, otra vez con los mismos pines, se reconfigura; con otros, `uart.yaAbierta` («ya está abierta, con tx 4 y
  rx 5: primero release()»). Quien pida un pin de una UART abierta —un `Pin`, un bus u otra UART—, `bus.pinDeLaUart`
  («el pin 4 es de la UART 1»). En miVM, lo mismo (`uartTomar` y `uartSoltar`, en `pinDeBus`), con los mismos textos.
- **Lo de la placa** (sólo la VM-C: en el PC no hay ENV): `bpvm_placa_pin_admite` distingue el pin suelto, el bus y la
  UART. El RS485, sólo para la UART, y entero: tx y rx, los de la línea (si no, `uart.rs485`: «el RS485 de la placa se
  usa entero, con tx 6 y rx 7»); el LED, ni para un bus ni para una UART; el CAN, para nadie. Y las líneas `rs485` y
  `can` del ENV, enteras o nada: con un pin que no existe o que ya es de otro, la línea no cuenta (antes se saltaba ese
  pin y los otros se quedaban con un papel sin su par); `tx` y `rx` el mismo pin, una errata.
- **Probado:** `test-placa`, de 45 a 72 comprobaciones (la UART con la S31 de mentira, y las líneas enteras);
  `samples/UartPines.bp`, nueva en CORPUS, igual en las dos VMs. La red, verde salvo `test-cola`, cortada por su
  tope (`#918`; sola, PASS en 287 s), y, una vez, dos samples en la pasada de dos workers (`#941`, que no es de esto:
  no usan la UART): la paridad, 226; MOD8, 217 y los 9 de siempre; hacia atrás, 59. En la S31, la imagen
  nueva (sólo la app; las bases de los packs, las mismas, y sin regrabarlos): la UART 1 o la 2 en el conector y en el
  RS485 6/7, sí; la SD, el RS485 partido o al revés, el 61, el CAN, el LED, lo de la placa, el I2C 0 y el cable, cada
  uno con su error; con la UART 1 abierta, `Pin(48)` y la UART 2 en el 49, «es de la UART 1». Dos RUN seguidos: el
  segundo abre la que el primero dejó abierta sin objeto (la soltó el fin de RUN).
- **Las demás placas, con su próxima imagen:** el código es el común. Las UART de las pruebas de placa (`SueltaPwmA/B`,
  `SueltaRedA`, los ecos) van en pines que la tanda ya usaba sin quejas, pero nada lo comprobaba: si alguno es de otro
  (de la pantalla, de un bus del ENV), ahora sale su porqué; lo dirá el próximo lote. Y en la S31 esas pruebas no
  tienen rama: sus pines por defecto son de la pantalla, de la SD o del RS485 (la fila del H9, con su instalación).

#### 🧊 `#490` — el bajo consumo: dormir y despertar el equipo, y el ahorro de energía, todo junto (abierta el 10-sep · a V9 el 6-nov · archivada con lo de V8 el 6-dic y de vuelta el mismo día · 🧊 **para V10**, Eduardo: *«También hecho en falta al tema de dormir y despertar el equipo, o el ahorrro de energía, va todo unido. Este tema lo pasaremos a V10.»*)

- **Su historia**, en el archivo (`docs/HECHO_V8_FICHAS.md`, `#490`): el estudio preliminar, a pregunta de Eduardo
  (*«[…] si fuese un micro que funciona con baterías lo ideal es que se durmiese. ¿Cómo está ahora?»*): cómo se duerme
  en cada familia; qué despierta al micro (en todas hay un contador en el dominio siempre encendido que puede
  hacerlo); la regla de las radios (19-oct: apagadas por defecto y encendidas cuando hacen falta), y cómo sabe una
  placa si va a pilas.
- **Hoy:** el micro nunca duerme; no hay un `sleep` de placa ni fuentes de despertar en BP (`PENDIENTES`, «No hay
  bajo consumo»).
- **La S31** (8-dic, al acabar su imagen en el H9): su CPU, fija a 320 MHz, como la P4 a 360: `gpio_esp32.c` sólo le
  da la de la imagen (`s_cpu_mhz`), y el IDF le da también 240 (`Kconfig.cpu`). Cambiarla, con lo de aquí.

#### 🧊 `#939` — para V10, la segunda vuelta de periféricos, con drivers nuevos: el IMU (el QMI8658 de la C5 y de la S31), la cámara (la de la P4), y el reloj, el medidor de batería y el CAN de la S31 (abierta el 6-dic, en el H9, al preguntar Eduardo si había algo hecho del IMU · 🧊 **para V10**, Eduardo: *«Apunta el IMU y la cámara para V10.»*; y del reloj y la batería, el mismo día: *«hará falta una segunda vuelta de periféricos con algunos drivers nuevos, pero lo dejamos para V10»* · y, de `#958`, el control de flujo de la UART y el RTS y el DTR a mano, 12-dic · y, de `#990`, su paso 3: las propiedades que mienten de los demás dispositivos, 13-dic · y los pines de la función AUX de la RP2350, 15-dic)

- **El IMU:** un QMI8658 (giróscopo y acelerómetro) en el I2C del táctil, en las dos: en la C5, en los GPIO 0 y 1 (su
  tabla, la que llevó a compartir ese bus, `#669`); en la S31, en el I2C 0 (sda 0, scl 1), en la 0x6B (0x6A si no),
  con su INT1 en el GPIO 54 (`board_devices.yaml` de Waveshare). Lo hecho, sólo el bus compartido (`#669`): un
  programa puede hablarle por `I2c`, pero no hay driver en `bpdevices` ni ejemplo. Sería un `Qmi8658.bp` en
  `bpdevices`, como el `Bme688`, y valdría para las dos placas.
- **La cámara:** la de la P4, por su conector MIPI-CSI (Eduardo, 6-dic: *«la S31 no tiene cámara, pero la P4 sí»*; en
  el esquema de la S31 no hay ninguna). El ejemplo de Waveshare (`09_video_lcd_display`) la lleva a la pantalla con
  `esp_video`, de Espressif, y un sensor SC2336 en una placa adaptadora de 32 pines. En BasicPlus, nada hecho.
- **El reloj y el medidor de batería de la S31** (del inventario de sus pines, 6-dic): un PCF85063 (0x51, con su INT en
  el GPIO 3) y un BQ27220 (0x55), los dos en el I2C de la placa, el del táctil (`board_devices.yaml` de Waveshare y el
  esquema). Sin driver en `bpdevices`; un programa les puede hablar por `I2c`. En el barrido del 6-dic, el reloj
  contesta y el medidor no.
- **El CAN de la S31** (TX 4, RX 5, con su transceptor): tampoco tiene driver; el micro tiene dos controladores CAN FD
  (TWAI), y BasicPlus no tiene CAN en ninguna familia. Sin probar (Eduardo, 6-dic: *«el bus CAN no lo probamos, no
  tenemos periféricos ni driver»*); sus pines, en la línea `can` del ENV, no son de nadie.
- **Lo que queda de `#958`** (12-dic, al cerrarla): en la UART, el control de flujo (`flowControl`, RTS/CTS por
  hardware) y el RTS y el DTR a mano, con sus pines. Lo decidido el 11-dic: las opciones de un periférico, como
  propiedades con su `set`, que reconfiguran (no una clase por modo).
- **Lo que queda de `#990`, su paso 3** (13-dic; Eduardo: *«De 990 el paso 3 nos lo saltamos, lo puedes pasar a V10
  pero no quiero abrir mas cosas en V9.»*): las propiedades que mienten de los demás dispositivos (de las unas 70 de
  `#990`, las que no son de la UART: el I2C, el SPI, `Gpio.Pin`, el PWM, el contador, el frecuencímetro, el ADC, el
  NeoPixel, el perro guardián…), de sólo lectura —las del periférico y sus pines, y las que sólo lee el
  constructor—; las que funcionan al asignarlas, porque las lee cada operación (`baudrate` y `mode` de
  `Spi.Device`…), como están (Eduardo, 12-dic: *«ok»*). Y el patrón de la UART —`open`, `close`, `isOpen`,
  `configure` y la tabla de pines— en el I2C, el SPI y los demás. El mecanismo, del paso 1 de `#990`, ya está: una
  propiedad sin `set` es de sólo lectura. En las STM32, la tabla, con la AF de cada pin: hoy el port no mira los
  pines del I2C ni del SPI, y unos llevan su bus con otra AF que la de la imagen (del I2C4, el SPI2 y el SPI3; en
  `#1000`, al cerrarla).
- **De `#990`, los pines de la función AUX de la RP2350** (15-dic; Eduardo: *«a V10»*): en el RP2350, el tx y el rx
  de cada UART salen también por los pines de su CTS y su RTS (la función AUX: el tx, por el del CTS; el rx, por el
  del RTS), como la UART 0 por el 2 y el 3, o la 1 por el 6 y el 7. La imagen no la usa, y la tabla de cada UART
  (`#990`, la 3b) sólo lleva los de la función UART: con uno de ésos, 70087. Sería otra columna en la tabla, la
  función de cada pin, como la AF en las STM32.

#### ✅ `#938` — el `Ad7177` con un `Spi.Device`, en una placa: falta el chip (abierta el 5-dic, al cerrar el H3 y `#884` · 🧊 **aplazada** el mismo día, Eduardo: *«Ad7177 ahora no podemos probarlo, quizás mas adelante pero no se si en v9»* · **CERRADA sin probarlo** el 16-dic, Eduardo: *«#938 cierralo»*)

- **Lo hecho** (en `#884`, 5-dic): el constructor `Adc(dev, sync)` del `Ad7177`, detrás del de siempre;
  `bpdevices/Ad7177.mod`, recompilado; `samples/AdcIdDevice.bp`, el id con un `HardSPI` (y, en un comentario, con un
  `SoftSPI`); la referencia (§14.22). Probado en el PC, en las dos VMs y en MOD8: con un `HardSPI`, con un `SoftSPI` y
  con el número, los mismos bytes por el cable.
- **Lo que falta, con el chip:** `AdcIdDevice` en una placa, con los dos buses; y `adcid`, `adcpower` y `adctemp`, con
  la librería nueva. El modo 3, el del `Ad7177`, ya se vio con el BME688 en las tres familias (en la S31, tras `#935`).
- **Cerrada sin probarlo** (16-dic; Eduardo, a la pregunta de pasarla a V10: *«#938 cierralo»*): sin el chip, no hay
  prueba en una placa. Lo hecho se queda como estaba (arriba): el constructor, la muestra y la referencia, probados en
  el PC.

#### ✅ `#937` — en las ESP32, escribir, leer o transferir 0 bytes por el SPI del periférico daba -1; en las demás familias y por software, 0 (abierta el 5-dic · vista en el H3, `#884`, en el contrato del SPI en la S31 · grabada con el OK de la tarea, Eduardo: *«ok, puedes grabar»* · **hecha y vista en la S31** el mismo día, `7654658` de `runtime`: **CERRADA**; las demás ESP32, con su próxima imagen)

- **Lo visto** (5-dic, `SpiContrato` en la S31, con la rama de sus pines): 26 iguales y 14 distintas; en la Pico 2 y
  en la Nucleo, 27 y 13, las 13 del idioma (`#927`). La de más, «write 0»: -1 por el periférico y 0 por software.
- **La causa:** la cintura de las ESP32 (`esp32_spi_xfer`, en `esp32/common/gpio_esp32.c`, de donde salen `write`,
  `read` y `transfer`) daba -1 con 0 bytes. La Pico (el SDK devuelve los bytes: 0), la STM32 (su bucle no corre) y el
  PC dan 0, y `modSoftSpi`, también.
- **El arreglo:** con el bus abierto, 0 bytes dan 0, sin tocar el bus; sin abrir, -1, como antes (y como la STM32).
- **Probado en la S31** (la imagen nueva, sólo la app; los packs sellados, en su sitio: con `nm`, el texto, 2 B menos
  en la misma página de 64 KB, y el INFO, las mismas bases): el contrato, dos vueltas, 27 iguales y 13 distintas, las
  13 del idioma; las dos vueltas, idénticas.

#### ✅ `#936` — en las ESP32, leer de una UART con plazo 0 esperaba a tener los bytes pedidos, y un plazo de 1 a 9 ms no esperaba nada (abierta el 5-dic · vista en la S31, con su UART 1 contra el FTDI del PC · Eduardo: *«Arréglalo ya»* · **hecha y vista en la S31** el mismo día, `d7af891` de `runtime`: **CERRADA**; las demás ESP32, con su próxima imagen)

- **Lo visto** (5-dic; Eduardo conectó un cable USB-TTL a la regleta H4 de la S31, *«por si también quieres probar
  la UART»*): la UART 1, con el TX en el GPIO52 y el RX en el GPIO53, a 115200, contra el FTDI del PC (COM18), que
  devuelve lo que le llega (`modPcUart.PcUART`, del H5). Cuál era el TX lo dijo la sonda pasiva: el 53 lee 1 con
  pull-down (lo mueve el TX del FTDI). Un byte, una línea, los 256 valores y 4 KiB, ida y vuelta, bien;
  `available()`, 10; y un `read(rx, 64, 0)` con esos 10 esperando se quedó colgado (acabó al mandarle 64 bytes desde
  el PC).
- **La causa:** la cintura de las ESP32 (`esp32_uart_read_impl`, en `esp32/common/gpio_esp32.c`) leía con el contrato
  de antes: con un plazo de 0 o menos, `portMAX_DELAY`, hasta tener los n. El de `Uart.UART` («con 0, no espera: lo
  que haya», dice su `read`) y el de la fachada (`uart.c`, `rx_drenar`, de donde leen la Pico y la STM32) es otro: 0,
  lo que haya, sin esperar; >0, hasta tener los n o agotar el plazo; <0, hasta tener los n. Las ESP32 no leen del
  anillo de la fachada: el IDF tiene el suyo. Y con el tick de 10 ms, `pdMS_TO_TICKS` dejaba en 0 un plazo de 1 a
  9 ms.
- **El arreglo:** el contrato de la fachada, y el plazo, redondeado hacia arriba a ticks, como la espera de la
  plataforma (5-sep).
- **Probado en la S31** (la imagen nueva, sólo la app; los packs sellados, en su sitio): lo de arriba, bien; leer con
  plazo 0, los 10 al momento; sin nada esperando, 0 en 0 ms con plazo 0, en 198 ms con 200 y en 10 ms con 5 (un
  tick). El eco devolvió los 4382 bytes que se le mandaron.

#### ✅ `#935` — en las ESP32, la primera transferencia del SPI en el modo 3 llegaba un bit corrida: el reposo del reloj no llegaba al pin hasta que arrancaba, con el CS ya abajo (abierta el 5-dic · vista en el H3, `#884`, con el BME688 en la S31 · Eduardo: *«ok, puedes grabar»* · **hecha y vista en la S31** el mismo día, `335d052` de `runtime`: **CERRADA**; las demás placas, con su próxima imagen)

- **Lo visto** (5-dic, la S31 con el BME688 en el SPI 2, por la matriz de GPIO: SCK 48, MOSI 50, MISO 49 y el CS en
  el 51): el id, 97 en los modos 0 y 3; el 0x73 leído antes (la página de su memoria), 0 en el modo 0 y 255 en el 3.
  Una sonda (`SondaS31Modo3`: dos lecturas de 0x73 tras abrir el bus, en tres casos, dos vueltas): en el modo 3, la
  primera 255 y la segunda 0, cuatro de cuatro; con una transferencia antes, con el CS arriba, 0 y 0; en el modo 0,
  0 y 0.
- **La causa:** el IDF escribe el reposo del reloj (CPOL) de un dispositivo al darlo de alta, pero no lo pone en el
  periférico hasta que arranca una transacción (`spi_hal_user_start` llama a `spi_ll_apply_config`). Hasta entonces el
  reloj sigue bajo, el reposo del reset; el CS, un GPIO, ya está abajo, y el reloj sube en ese instante: el sensor ve
  un flanco de más y todo llega un bit corrido.
- **El arreglo** (`runtime`): la cintura de las ESP32 recuerda el reposo que tiene el periférico (0 al abrir) y, al
  ajustar a un modo con otro, manda un byte con los CS arriba, que lo deja en el pin; y la fachada (`src/spi.c`)
  ajusta un bus RECIÉN abierto ya, en un turno, a la velocidad y el modo de quien lo abre (antes, en su primer turno,
  con el CS del programa ya abajo). Sólo con una cintura con `abrir`: el PC y el micro simulado, igual. Descartado,
  `spi_device_acquire_bus`: configura, pero tampoco lo pone en el pin.
- **Probado:** `test-bus` (el ajuste al abrir; el SPI 3 recién abierto en el modo 3, ya ajustado y con el bus libre),
  `test-arbitro`, `test-sd-turnos` (con sus controles) y `test-driverspi`. La red: la paridad, 225; MOD8, 216 y los 9
  de siempre; dos workers, 225; el sim, la sombra y el estrés, bien; las pruebas de C, 116 de 117 (`test-cola`, por
  su tope: `#918`). En la S31, la imagen nueva (sólo la app; los packs sellados, en su sitio: con `nm`, el texto,
  +140 B en la misma página de 64 KB, y el INFO, las mismas bases): la sonda, 0 y 0 en los tres casos, dos vueltas;
  el id, las medidas y el id otra vez, bien; el contrato, el modo 3 igual por los dos buses.
- **Lo que queda igual:** el límite de V7_IDEAS §H6.11.6b: un `Spi.Bus` con su CS abajo cuando le toca, en un bus
  compartido con otro de otro reposo, recibe ahora el byte en vez del flanco. La fachada nueva llega a la Pico y a la
  STM32 con su próxima imagen, sin el byte (el contrato, con el modo 3, salió igual por los dos buses en la Pico 2 y
  en la Nucleo): a ver con el contrato, como aquí. No explica `#934`: aquel id se leyó en el modo 0, sin cambio de
  reposo.

#### 🧊 `#934` — el SPI del periférico de la Nucleo leyó una vez el id del BME688 con un bit corrido: 194 (0xC2) por 97 (0x61) (abierta el 5-dic · vista en el H3, `#884`, en el contrato del SPI · una prueba razonable, sin repetirse · **un error esporádico, una vez: apuntada por si vuelve** · Eduardo, 15-dic: abierta **hasta las pruebas finales** · 🧊 **para V10**, Eduardo, 19-dic)

- **Lo visto** (5-dic, la Nucleo con el BME688: el SPI 1 en PA5, PA7 y PA6, y el CS en PD14): `SpiContrato`, en la
  primera de dos vueltas. El id leído por el periférico (un `writeRead` de un `Spi.Device`, en el modo 0; antes,
  leer 0x73 y poner la página alta) dio 194; el leído por software, 97. 0xC2 es 0x61 desplazado un bit: el sensor iba un
  flanco por delante. Lo demás de esa vuelta, igual en los dos buses (la calibración, el registro escrito y releído, el
  modo 3): 26 iguales y 14 distintas, en vez de 27 y 13. Lo de antes, por orden: `Bme688SpiId_Nucleo`,
  `Bme688Spi_Nucleo` (las medidas), `Bme688SpiId_Nucleo`; y `SpiContrato`, recién subido a la placa.
- **Lo probado, sin que salga:** la segunda vuelta, 97 (27 y 13); la misma secuencia otra vez (id, medidas, id,
  contrato, contrato), 97 en todas. Y una sospecha, descartada: en la STM32 un `writeRead` son dos llamadas al HAL
  (`HAL_SPI_Transmit` y `HAL_SPI_Receive`, en `stm32/port/gpio_stm32.c`), con `MasterKeepIOState` a DISABLE. Con el
  periférico apagado entre las dos, el pull-up de la placa del sensor podría subir el SCK, y un flanco de más correría
  el dato un bit. Una sonda que deja 1 ms entre la dirección y el dato, en los modos 0 y 3, leyó 97 siempre, y 20
  `writeRead` seguidos por un `Spi.Device`, 20 de 20.
- **Si vuelve:** apuntar qué corrió antes, el modo, y qué operación era tras `openDevice`, y repetir el contrato varias
  veces tras ese mismo programa: si sale en unas condiciones, es intermitente, y se buscan. Con un analizador lógico en
  SCK y SDO se vería el flanco de más.
- **Hasta las pruebas finales** (15-dic; Eduardo: *«OK, las dejamos de momento, al menos hasta las pruebas finales»*):
  abierta. En la Nucleo ya no puede salir: el BME688 está en la S31 desde el 5-dic (en la parte 7 de `#931`, el
  contrato del SPI, sin él, leyó ceros por los dos buses).
- **A V10** (Eduardo, 19-dic, al acabar las placas de las pruebas finales: *«#934 y #982 a V10»*): abierta, como
  todo lo que no se ha vuelto a ver; para buscarlo, el BME688, otra vez en la Nucleo.

#### ✅ `#933` — el IDE no conectaría con una placa detrás de un pseudoterminal de Linux: `BpvmClient.connectSerial` pone DTR y RTS, y en un pseudoterminal purejavacomm lanza (abierta el 5-dic · vista en el código al arreglar lo mismo en la VM-Java, en el H5 · Eduardo: *«Abre ficha y lo dejamos como pendiente»* · **hecha y CERRADA** el 7-dic, `11ec30e` de `toolchain`)

- **Lo visto** (5-dic, el H5 en la Ubuntu de WSL, con un par de pseudoterminales): la VM-Java no abría el puerto. Un
  pseudoterminal no tiene líneas de módem, y purejavacomm lanza al poner DTR (TIOCMGET, una `RuntimeException`).
  Arreglado allí (`d7e913e` de `toolchain`, `PuertosPc.lineasDeModem`): DTR y RTS a 1 si el puerto las tiene; si no,
  sigue, como la VM-C.
- **En el IDE, lo mismo** (visto en el código, sin probarlo): `connectSerial` llama a `setDTR(true)` y `setRTS(true)`
  sin atrapar esa excepción, y lo que lanza después de abrir el puerto lo deja abierto. Con un USB de verdad
  (`ttyACM0`, `ttyUSB0`) no pasa, porque tienen esas líneas; le pasaría a una placa detrás de un pseudoterminal (un
  puente por la red con `socat`, por ejemplo), en el IDE y en `bp placa`, que usa el mismo cliente.
- **El arreglo, a la vista:** el de la VM-Java, DTR y RTS si el puerto las tiene (con un USB de verdad no cambia nada:
  la Pico mira DTR para saber que hay alguien al otro lado, y en las ESP32 las dos van al reinicio); y cerrar el puerto
  si algo lanza después de abrirlo.
- **Hecho** (7-dic, noche; Eduardo: *«continuamos 932, 933, etc»*; `11ec30e` de `toolchain`): el de la VM-Java.
  `lineasDeModem` pone DTR y RTS a 1 y, si el puerto no las tiene, sigue y lo dice al diagnóstico; y lo que falla con
  el puerto ya abierto (configurarlo, sus streams) lo cierra antes de lanzar. Con un USB de verdad, igual que antes.
- **Probado** en la Ubuntu de WSL, sin `socat` (no está): un puente pseudoterminal-TCP en Python, con la VM-Java de
  servidor (`--listen`) detrás. Con el jar de antes, `bp placa <pty> info` daba «PureJavaIllegalStateException:
  ioctl(m_FD, TIOCMGET, m_ioctl) == -1»; con el nuevo, `info` entero, y `bp run --placa=<pty>` de un programa, con su
  salida. En la Pico 2 W, por su USB, `info` y un `run`, como antes. La red, sin nada nuevo: los dos rojos de siempre
  (`#918`, y sola, PASS en 278 s; y `#941`).

#### ✅ `#932` — con el FS lleno, la imagen deja en `/lib`, a 0 bytes, los módulos que no pudo copiar (abierta el 5-dic · vista en la Nucleo, en el lote del H5 · Eduardo: *«Abre ficha y lo dejamos como pendiente»* · **hecha** el 7-dic, `d9e71e2` de `runtime`: **CERRADA**; las placas, con su próxima imagen: vista en la Nucleo el 15-dic)

- **Lo visto** (5-dic, la Nucleo con la imagen de `#931`): su FS, lleno (26 ficheros de pruebas de otros días en
  `/app`; la tanda deja los suyos allí). Nueve de los módulos que la imagen lleva dentro no cupieron en `/lib` y se
  quedaron allí a 0 bytes, con el aviso «lib: /lib/X.mod NO se pudo instalar (N bytes)» en el log. Con el FS liberado y
  el `Stdlib.pack` nuevo, un reinicio lo dejó bien: `/lib`, vacía (lo sirve el pack).
- **Por qué** (el código): `bpvm_mods_sincronizar` (`src/bpvm_mods.c`) llama al `put` de la familia y, si falla, avisa
  y devuelve el fallo; el `put` de las tres familias (`fs_put`) escribe con `bpvm_fs_write`, y el fichero queda creado.
  Nadie quita lo que dejó. Al reponer uno que ya estaba (de otra versión), el mismo camino: «NO se pudo reponer».
- **Lo que pasa después** (del código, sin probarlo): en el siguiente arranque, la misma regla lo ve («no es un
  módulo») y lo repone si cabe, o lo quita si lo sirve el pack; en la STM32, el arranque vacía `/lib` antes
  (`clear_lib`) y lo intenta otra vez. Mientras tanto, `/lib` va delante de la zona de packs al buscar un módulo: qué
  dice un programa que importe uno de ésos, sin mirar.
- **El arreglo, a la vista:** si el `put` falla, quitar lo que dejó (en `bpvm_mods_sincronizar`, común a las
  familias); y su prueba en `test/test_mods.c`, con un `put` que deje el fichero a medias (el `put_roto` de hoy no lo
  crea).
- **Hecho** (7-dic, noche; Eduardo: *«continuamos 932, 933, etc»*; `d9e71e2` de `runtime`): en
  `bpvm_mods_sincronizar`, al instalar un módulo que faltaba, si el `put` falla, se quita lo que dejó (y si no se puede,
  el aviso lo dice). Al reponer uno que ya estaba no hace falta, y no se toca: littlefs no confirma la escritura que
  falla, y el de antes sigue entero.
- **Lo que pasaba después** (del código, sin probarlo en una placa): `/lib` va delante de la zona de packs al buscar un
  módulo, y el de 0 bytes, de otro tamaño que el del pack, le ganaba: un módulo vacío que tapaba al bueno.
- **Probado:** `test_mods`, de 46 a 56 comprobaciones: un `put` que deja el fichero a medias; y el FS lleno de verdad
  (un relleno de 4 KB en 4 KB en `/app`): instalar falla y no deja nada; reponer falla y el de antes sigue entero
  (49152 bytes); con sitio otra vez, se instala y se repone. Sin el arreglo, tres en rojo. Las nueve imágenes compilan
  (la Pico, las seis ESP32, la Nucleo y la Discovery), y no se grabó ninguna. La red, sin nada nuevo (la de `#933`).
- **Visto en una placa** (15-dic, la Nucleo, en la parte 7 de `#931`): con la zona de packs recién formateada, la
  imagen quiso poner en `/lib` sus 17 módulos y el FS, con los programas de `/app`, se llenó: «fs: put
  '/lib/Time.mod' (6724 B) FALLO lfs=-28 NOSPC» y «lib: /lib/Time.mod NO se pudo instalar (6724 bytes)», sin el «y lo
  que dejó… no se pudo quitar». Con el `Stdlib.pack` nuevo, la imagen quitó de `/lib` los otros 16 (los sirve el
  pack), y no había ningún `Time.mod` que quitar.

#### ✅ `#931` — los errores, con su código: que las pruebas miren el código y no el texto (propuesta de Eduardo, 5-dic · analizada el mismo día · **decidida** el mismo día: un número por grupos, en decimal, con diez grupos · **el paso 1, hecho** el mismo día, `6fa3be3` de `toolchain` y `0c60443` de `runtime` · el paso 2, **empezado el 10-dic** —Eduardo: *«ok 931»*—: la parte 1, `9e90216` de `runtime`; la 2a, `9fa283c` de `toolchain` y `793e153` de `runtime`; la 2b, `d69d1ee` de `toolchain` y `e59555f` de `runtime`; la 3, `24bc3a0` de `toolchain` y `fe5db2e` de `runtime`; la 4a, el 14-dic, `1f47fa3` de `toolchain` y `aa1d4f5` de `runtime`; la 4b, el mismo día, `2a537b5` de `toolchain` y `6efcb72` de `runtime`; la 4c, también, `3764dc0` de `toolchain` y `36f5181` de `runtime`; la 4d, también, `91a0e6c` de `toolchain` y `cb85d05` de `runtime`; la 5, también, `09810d5` de `toolchain` y `cdabbfc` de `runtime`; la 6a y la 6b, el 15-dic, `e8a29c0` de `runtime`; la 6c, también, `4455c24` de `runtime`; la 7, en la Nucleo y la DK2, también; y en la Pico 2, la S31 y la P4, por la noche, con el `malloc` de la Pico de 64 a 96 KB, `d47082d` de `runtime`; y los dos contratos que quedaban, con sus sensores, en la Pico 2: **CERRADA**)

- **La propuesta** (Eduardo, 5-dic, mirando el H8): *«Los errores y excepciones que tengan un código de error, y en
  vez de verificar los textos, verifiquemos los códigos.»*
- **Hoy:** una excepción lleva su clase y su `msg`. La clase dice la familia (`RuntimeError` y sus hijas de V8/H7.5);
  cuál de los errores es, sólo el texto, que la VM forma en su idioma (desde el H8.4, una placa sin `idioma` habla
  inglés). Cada error de la VM ya tiene una identidad fija, su clave en `mensajes/Vm` o `VmC`
  (`charcodeatIdxFueraRango`), pero se queda donde se forma el texto: a quien fabrica la excepción (`throwBpError` en la
  VM-Java, `bpvm_throw_error_clase` en la VM-C) sólo le llega el texto. Y un programa que mire `e.msg` hace otra cosa
  según el idioma de la placa.
- **Lo que compara textos** (medido el 5-dic: los 225 programas del corpus de paridad, en la VM-C, en español y en
  inglés): 51 cambian de salida porque imprimen el mensaje (eso lo vigila la paridad: las dos VMs, lo mismo); 8 se
  darían por fallados en inglés, con 124 comprobaciones sobre unas 40 claves: `ErroresConTipo` 43, `ParseNumero` 30,
  `Utf8Descodifica` 20, `NatErrores` 10, `SonidoParalelo` 8, `CharCodeAtFuera` 7, `NpShowTope` 4 y `JsonErrores` 2
  (éste mezcla el texto de `Json`, en español, con el de la VM dentro: va con `#927`). En las placas, `PinesPantalla`
  (`#929`). Fuera del corpus, `h13-errores.sh` (163 trozos de los errores del compilador) y 21 pruebas de C, con el
  español fijado.
- **Propuesto** (5-dic):
  1. `Exception`, con un segundo campo: `code: integer`; 0, sin código (las de quien programa, salvo que lo ponga).
  2. Cada error de la VM, un número fijo, escrito una vez junto a su clave en un fichero propio
     (`mensajes/Codigos.properties`: `charcodeatIdxFueraRango=3005`) y que no se reutiliza nunca; por tramos según la
     clase (1xxx, los aritméticos; 3xxx, los de índice…). La tabla de la VM-C, generada de él (`gen_mensajes.py`); la
     VM-Java lo lee. La paridad, por construcción.
  3. Al lanzar, las dos VMs pasan la clave y no el texto: forman el texto y ponen el código.
  4. Las pruebas comparan `e.code`. El texto sigue en su línea, para quien la lee (y la paridad lo compara entre las
     dos VMs); lo que lleva dentro (el índice, la longitud) deja de compararse con lo escrito en la prueba.
  Un número y no la clave: no reserva nada al lanzar (con el heap lleno, importa), en la placa son 2 bytes por error,
  y no convierte en contrato un nombre en español.
- **Lo que cuesta:** un campo en una clase pública de `Core`: cambia su interfaz, y con ella los 35 módulos de la
  stdlib y sus packs (como un destructor en `Mutex`, `#831`; la dist de V9 los rehace igual; en las placas, regrabar).
  Unos 200 sitios que lanzan en cada VM, y en la VM-C las capas que forman el error abajo (los pines, los buses, el
  SPI, el I2C, las familias) y lo lanzan arriba: pasarían la clave con el texto. En la flash, de 0,5 a 1,4 KB.
- **Por pasos:** (1) el mecanismo y las claves de las pruebas (unas 40, y las de `PinesPantalla`): cierra `#929`; (2)
  los demás errores de la VM, y que ninguno salga con 0; (3) más adelante, los `throw` de la stdlib (con `#927`), el
  compilador (`h13-errores.sh`; «error BP…» es otro formato, con sus lectores: el IDE, la IA, `bp`) y el código en la
  traza.
- **Decidido en parte** (Eduardo, 5-dic): *«Los códigos de error con un número pero este número va por grupos. El grupo
  va en la parte alta. Que grupos? Los de compilación, los runtime, los del LVGL, los de la BD, etc. Así el error 1
  del compilador es diferente del error 1 de las VMs, y cada uno sigue su orden, sin mezclarse.»*
- **Propuesto, la forma:** en decimal, grupo × 10 000 + número (el error 5 del grupo 2, 20005), porque BP imprime los
  enteros en decimal y así lo lee quien mira la salida, la persona o la IA; con el grupo en los 16 bits de arriba, el
  mismo error se imprime 131077 (0x00020005). Hasta 9 999 errores por grupo: el compilador entero son unos 1 300
  textos, contando avisos y lo demás.
- **Propuesto, los grupos** (cuántos, estimado por el nombre de las claves de `mensajes/Vm` y `VmC`, y los `throw` de
  la stdlib): 1, compilación (el compilador de BP y JC; unas 1 300 claves con los avisos); 2, ejecución (el lenguaje
  al correr: aritmética, null, índices, conversiones, cadenas, arrays, hilos, memoria; unos 140); 3, GUI (LVGL: la
  pantalla, los widgets, el motor y su driver, teclados y ratones; unos 20, y 5 de `Gui`); 4, BD (SQLite y el ORM:
  hoy, 2 `throw` con el texto del motor; el número podría ser el del propio SQLite, que ya los tiene); 5, carga y
  enlace (un programa o un pack que no carga, los overlays; unos 80); 6, ficheros (unos 40, con la SD); 7, E/S del
  micro (pines y buses, ADC, PWM, PIO, NeoPixel, perro guardián; unos 80, y unos 150 `throw` de la stdlib); 8, red
  (WiFi, Bluetooth, TCP; unos 15); 9, sonido (unos 13); 10, JSON (11 `throw`). Del 100 en adelante, para los packs y
  los programas de otros. El cable ya tiene los suyos (`NOT_FOUND`, `BUSY`…): fuera.
- **Propuesto, quién numera:** un fichero por grupo, junto a los mensajes de quien los lanza; se añade al final y un
  número no se reutiliza nunca. Un grupo que lanzan las VMs y la stdlib (la E/S) tiene un solo fichero.
- **Decidido** (Eduardo, 5-dic: *«Me parece bien»*; y *«Los programas, librerias y dispositivos que tengan sus
  propios códigos de error, les añadimos nuestro prefijo y así quedan todos los errores diferenciados. El usuario
  puede inventarse sus propios códigos de error ( sin prefijo ) o con un prefijo que no se utilice.»*): en decimal y
  con los diez grupos; un código de fuera, con su número y nuestro grupo delante (el 19 de SQLite, una restricción
  violada: 40019; los de SQLite, aun los extendidos, no pasan de 9 999); los de quien programa, del 1 al 9 999 sin
  grupo, o con uno libre (del 100 en adelante).
- **El nombre, `code`, mirado** (5-dic): tres ejemplos ya llevan su propio `var code` en su excepción (`ExcField`,
  `ExcLib`, `ThrowGenTest`), lo natural para quien programa. Con una stdlib de prueba con `code` en `Exception`
  (fuera del repositorio), compilan y dan lo mismo que hoy, en las dos VMs: el campo de la hija tapa al del padre
  dentro de ella, y desde fuera lo leen con su getter.
- **Decidido, cómo lanza lo que no es la VM** (5-dic, Eduardo, a la pregunta: *«Builtin por código»*): el `this` null
  de un método privado (lo comprueba el compilador) y lo que lanza el C del AOT en una native (ése y las conversiones
  estrechas) llevaban el texto escrito por ellos, en español, y no tenían qué número poner (salía 0). Ahora, por una
  primitiva nueva, la 358 (`__throwCodigo(tipo, código, dato)`): la VM busca la clave de ese código, forma el texto en
  su idioma con el dato y lanza con la clase y el código. El compilador toma el número de la misma tabla que las VMs
  (`MivmEmitter.codigoDe`: una clave sin código no compila). Con una VM anterior, «builtin 358 no soportado», sólo en
  el camino del error. Con ella, lo que quedaba de `#928`.
- **Decidido, las capas de abajo** (5-dic, Eduardo: *«Parámetro, en el paso 2»*): los errores que la VM-C forma abajo
  en un `(char* err, size_t cap)` y lanza arriba (los pines, los buses, la WiFi, el sonido) llevarán su código en un
  `int32_t* cod` junto a `(err, cap)`, en el paso 2; las funciones que exportan los packs mantienen su firma, con un
  envoltorio. Con él, `PinesPantalla` (`#929`, sólo en la placa).
- **Hecho, el paso 1** (5-dic, `6fa3be3` de `toolchain`; `0c60443` y, los blobs, `5a3d5f1` de `runtime`):
  - `Exception`, con `code: integer` (su tercer slot; 0, sin código) y los constructores `Exception(m, c)` y
    `RuntimeError(m, c)`. Las VMs lo escriben si la clase lo tiene (con un `Core` de antes, sin él, no tocan nada).
    `Core`, de 379 a 380 nombres con la 358 (el umbral, 384); la stdlib y su pack, rehechos (fuera de `Core`, sólo
    cambia el sello, 4 bytes), y los blobs de las tres familias, regenerados.
  - Los códigos, en `toolchain/miVM/src/main/resources/edu/bpgenvm/mensajes/codigos/`: `grupos.properties` (los
    diez) y un fichero por grupo con `clave=número` (`ejecucion`, `ficheros`, `micro`, `sonido`); se añade al final y
    un número no se reutiliza. La VM-Java los lee (`edu.bpgenvm.util.Codigos`); la VM-C, la tabla generada de ellos
    (`gen_mensajes.py`: `bpvm_codigo(id)` y, al revés, `bpvm_msg_de_codigo`); el compilador, del jar de la miVM.
  - Con código, 52 claves: las 40 de la ejecución (20001–20040: la aritmética, los null, los índices de los arrays y
    las cadenas, las conversiones, el UTF-8, los mutex), 7 de los ficheros (60001–60007), el NeoPixel (70001) y 4 del
    sonido (90001–90004). Las dos VMs lo ponen al lanzar (la VM-Java, `throwBpErrorClave`; la VM-C, por la clave:
    `BPVM_RT_THROW_ID_DE`, `bpvm_throw_error_cod`), y los helpers del AOT también.
  - Las pruebas: las siete del corpus que comparaban textos (`ErroresConTipo`, `ParseNumero`, `Utf8Descodifica`,
    `NatErrores`, `SonidoParalelo`, `CharCodeAtFuera`, `NpShowTope`) miran el código; del texto, sólo el dato que
    importa (el índice, la cita). Y las del AOT: `test-aoterrores` pasa en inglés con las 13 (ya no aparta la
    estrecha); `test-aotestrecha`, con una pasada en inglés (`NatEstrecha` imprime el código de cada una de las cuatro
    estrechas, con el AOT y sin él); `test-aotprivado` miraba el texto español del método de un null: mira el 20007.
- **Probado:** las siete y las tres del AOT, en las dos VMs y en los dos idiomas, con paridad; el corpus de paridad en
  la VM-C, en español y en inglés (los 225): en español, ningún FALLO; en inglés, de los 8 que se daban por fallados
  queda `JsonErrores` (2: el texto de `Json`, con `#927`), y los mismos 51 cambian de salida con el idioma (imprimen
  el mensaje). Las pruebas del compilador y del IDE (Maven). Un programa con trece errores de la VM, uno propio, uno
  sin código, una subclase con `super(m, c)` y `Exception(m, c)`, igual en las dos VMs y los dos idiomas; y el ejemplo
  del manual (§11). Los programas compilados con el `Core` de antes corren con el nuevo, y las VMs nuevas con el `Core`
  de antes (el enlace tardío). La red: VERDE salvo las pruebas de C, 116 de 117, por `test-cola`, que acabó por su tope
  (el 124 de `#918`); sola, PASS en 273 s. La paridad, 225; MOD8, 216 y los 9 de siempre; dos workers, 225; hacia atrás,
  59. La primera, antes de partir las líneas largas, roja por `test-cola` (el 127 de `#918`, explicado allí).
- **En las placas** (5-dic, por la tarde, con el lote del H5; Eduardo: *«Sí, las dos»*): la S31 y la Nucleo,
  recompiladas con los blobs nuevos y grabadas, cada una con su `Stdlib.pack` nuevo. La tanda
  (`compat/informes/tanda_931_5dic.md`), verde en las dos: `NatErrores` y `NatEstrecha` —las del AOT, que lanzan por
  la 358—, idénticas al oráculo con el código nativo de cada una (RISC-V y ARM); y las del corpus que miran el código.
  Y la Pico 2, con el H3 (Eduardo: *«Tienes la Pico2 conectada»*): lo mismo, su tanda al mismo informe; las dos de la
  GUI, saltadas (no tiene pantalla).
- **Lo que cuesta en la flash, medido** (en la S31: entre sus dos imágenes sólo está `#931`): 4,1 KB, +3518 bytes de
  código y +584 de constantes, no los 0,5 a 1,4 estimados. Lo mayor, las dos funciones que `gen_mensajes.py` escribe
  como un `switch`: `bpvm_codigo`, +800, y `bpvm_msg_de_codigo`, +712; 1,5 KB por 52 claves, unos 29 bytes por clave.
  Luego, `bpvm_call_builtin` (+762), `bpvm_interp_run_quantum` (+716) y el `Core` embebido (+564). Una tabla de
  pares, la clave y su número, que sirviera a las dos, serían unos 6 bytes por clave (sin medir): cuenta en el paso 2,
  que añade claves. En la Nucleo, +3808 de código, pero entre sus dos imágenes hay más que `#931`.
- **Queda:** el paso 2 —los demás errores de la VM, y que ninguno salga con 0; las capas de abajo, con su parámetro;
  `PinesPantalla`; y los contratos de los buses (`SpiContrato`, `I2cContrato`, `PioSpiContrato`), que comparan el texto
  del error, y en una placa que habla inglés dan por distintos el mismo error en dos idiomas (el H3, en `#884`)—; y las
  demás placas, en su lote (con el OK de Eduardo). Hasta grabarlas, una placa con la imagen de antes da «builtin 358 no
  soportado» en vez del error, sólo en esos dos caminos (el método privado de un null; una estrecha en una native).
- **El paso 2, medido** (9-dic, un censo de las dos VMs, sin tocar código; los números de las capas, por la firma de
  sus funciones, y alguna rara se puede escapar):
  - Las claves de los errores que ve un programa: 308 (195 de `Vm`, 113 de `VmC`), y con código, 52. Y 67 de la carga
    y el enlace, que un programa sólo ve por `Overlay.load` (al arrancar, paran la VM).
  - Los sitios que lanzan sin código: 156 en la VM-Java (todos en `VirtualMachine.java`) y 267 en la VM-C. Lo mayor,
    «No space in heap», un texto sin clave: unos 55 sitios en la VM-C y 2 en la VM-Java. Y la excepción de la memoria
    que la VM tiene hecha de antemano reemplaza a cualquier otra cuando no queda memoria, también a las que llevan
    código.
  - Las capas de abajo que forman el texto del error (`char* err, size_t cap`): unas 70 funciones de la VM y 17 de los
    firmwares (la Pico, 1; las ESP32, 13; el P4, 3), y 12 punteros a función. Dos ya devuelven el código.
  - Las claves de `MiVm` que ve un programa (`eventraiseAridadFueraRango`, `promptErrorEnviandoIde`, las dos del
    sandbox de ficheros y las de la carga por `Overlay.load`): el generador sólo numera las de `Vm` y `VmC`.
  - En la flash: los dos `switch` que escribe el generador cuestan unos 29 bytes por clave (lo medido en el paso 1);
    con unas 380 claves, unos 11 KB. Una tabla de pares, la clave y su número, unos 6 bytes por clave: unos 2,3 KB.
- **Propuesto, el paso 2** (9-dic), por partes y con la red en cada una:
  1. El generador escribe una tabla de pares en vez de los dos `switch`, medida en una imagen antes y después (sin
     grabarla).
  2. Una clave con su código para cada error que ve un programa, en las dos VMs: «No space in heap» pasa a ser una
     clave, y la excepción hecha de antemano lleva su código; los prefijos sin clave («Overlay.load: », «GUI: »,
     «Sound.play: », «sandbox: »), también claves; y las de `MiVm` que ve un programa, a `Vm`.
  3. El grupo de cada error, el de la operación que lo lanza: el «sin memoria» de `readFile`, al 6 (ficheros); el del
     heap, al 2; el puente de las `native`, al 2; un pack que no ofrece lo que se le pide, al 5; el `prompt`, al 2. El
     Bluetooth, al 8, y los teclados y los ratones, al 3, como dice la lista de los grupos.
  4. Las capas de abajo, con su `int32_t* cod` (lo decidido el 5-dic); las funciones que exportan los packs mantienen
     su firma, con un envoltorio.
  5. Que no vuelva a pasar: el generador comprueba que toda clave con la que se lanza lleva código, y la VM-Java deja de
     lanzar un texto sin clave (salvo lo del programa: su `throw` y `RuntimeError(m)`).
  6. Las pruebas: el corpus en los dos idiomas, y las que miran el código. `PinesPantalla` y los contratos de los buses,
     por el código, en las placas, con `#929`.
  7. Las placas, en un lote, con el OK de Eduardo.
- **El paso 2, empezado** (10-dic, por la noche; Eduardo, a cuál de las sueltas seguía: *«ok 931»*): tomado como el sí
  a lo propuesto el 9-dic, con la regla de los grupos —cada error, al de la operación que lo lanza—, y así se le dijo
  antes de poner ningún número (el `readFile` sin memoria, al 6 y no al 2; el «No space in heap», al 2; el `Net.recv`
  sin memoria, al 8).
  - **La parte 1, hecha** (`9e90216` de `runtime`): `gen_mensajes.py` escribe los códigos en dos tablas —la clave, en
    16 bits, y su código, en el orden de los códigos— y `bpvm_codigo` y `bpvm_msg_de_codigo` los buscan con un bucle
    (sólo al lanzar un error); eran dos `switch`. Medido en la imagen de la Pico 2, sin grabarla: las dos búsquedas, de
    1544 bytes a 396 (el `text`, −1160 en la de la Pico 2 y −1144 en la de la Metro). El `switch` de la clave, GCC lo
    hacía una tabla densa de 4 bytes por clave entre la primera con código y la última (1120 bytes), y el del código,
    un árbol de comparaciones (400); ahora, 6 bytes por código y 84 de código. Con las unas 380 claves del paso 2,
    unos 2,4 KB en vez de unos 5,5. Las tres pruebas del AOT que lanzan por código (`test-aotprivado`,
    `test-aotestrecha` y `test-aoterrores`, también en inglés), igual; la red, VERDE (23 min; 235 en MOD9, 226 y los
    9 SKIP de siempre en MOD8, 235 con dos workers).
  - **El censo, otra vez** (10-dic, con lo que añadió el H10): en la VM-Java, 143 sitios lanzan el TEXTO de una clave
    (`throwBpRuntimeError(tc, M.t("k", …))`) y 20 más un texto hecho fuera (de las capas de abajo, la carga, el
    Bluetooth…); en la VM-C, 122 lanzan el texto de una clave que se ve en la misma línea o justo antes, y 105 lo
    demás: 35, el «No space in heap»; el resto, las capas de abajo (los pines, los buses, la carga) y algunos con la
    clave elegida por un `?`. Ninguna de las claves de esos 143 y 122 tiene código todavía.
  - **Lo que sigue, por partes, con la red en cada una:** (2a) el cambio mecánico en las dos VMs —lanzar con la clave,
    `throwBpErrorClave` y `builtin_throw_id`/`builtin_throw_cod`—, que no cambia nada de lo que sale (el código sigue
    en 0); (2b) lo demás de los builtins: el «No space in heap» con su clave (y su español) y las dos excepciones
    hechas de antemano con su código, las claves de `MiVm` que ve un programa a `Vm`, y las que comparten dos
    operaciones de grupos distintos (`bufferNulo` y `fueraBuffer`: los ficheros y la red, desde el H10), partidas en
    dos; (3) los números, por grupos, con una prueba por grupo; (4) las capas de abajo.
  - **La parte 2a, hecha** (`9fa283c` de `toolchain` y `793e153` de `runtime`): las dos VMs lanzan con la clave, con
    su texto y su clase de antes. En la VM-Java, 144 sitios con `throwBpErrorClave`: los 143 del censo y el de
    `File.read` y `File.write`, con la clave elegida por un `?` (106 RuntimeError, 20 IOError, 11 de null, 6 de índice
    y 1 aritmético, contados antes y después). En la VM-C, 127 de `builtins.c`: los 122 del censo y, a mano, los que
    eligen la clave con un `?` (`readFile`, `writeFile` y sus hermanos), los dos de `abierto2` (`rename` y `copyFile`)
    y el de la GUI sin sitio. Para los RuntimeError, dos atajos, `builtin_throw_rt` y `builtin_throw_rt_txt`; y fuera
    `builtin_throw_nula`, `_indice` y `_aritmetica`, que ya no llama nadie. Ninguna de esas claves tiene código
    todavía: el 0 de antes, y nada cambia en lo que sale (el texto de la GUI sin sitio ya no se corta a 95 bytes, pero
    mide unos 55). Las pruebas de la miVM (98) y del compilador (477), bien; la imagen de la Pico 2, casi igual (un
    bloque de uf2 más); la red, VERDE (23 min; 235 en MOD9, 226 y los 9 SKIP de siempre en MOD8, 235 con dos workers).
  - **Para la 2b, además de lo dicho:** en `builtins.c`, 8 sitios con el `bpvm_msgf` en la misma línea del `if` (el
    ADC, el SPI y las operaciones de una transacción), y en el intérprete, 4 que lanzan el texto de una clave
    (`receptorObjetoCadenaArray`, tres, e `invokeIfazClaseObjeto`); en la VM-Java, 2 con claves de `MiVm`
    (`eventraiseAridadFueraRango` y `promptErrorEnviandoIde`). Y el español del «No space in heap», no en la 2b sino
    en la 3, con su número: `test-oom` corre la VM-C en el idioma del sistema y busca el texto inglés (y `ArrayEnorme`
    y el simulador también lo miran); en la 3 pasan a mirar el código.
  - **La parte 2b, hecha** (`d69d1ee` de `toolchain` y `e59555f` de `runtime`): el «No space in heap», con su clave
    (`heap.sinSitio`) en las dos VMs —36 sitios de `builtins.c`, 2 del intérprete y el `sinSitio()` de la VM-Java—, y
    las dos excepciones hechas de antemano (la de sin memoria y la del heap descarrilado), con su clave y su código;
    en español, de momento, el mismo texto inglés. `Net.tcpRead` y `Net.tcpWrite`, con `net.bufferNulo` y
    `net.fueraBuffer` (los mismos textos; `bufferNulo` y `fueraBuffer` se quedan para `File.read` y `File.write`).
    `promptErrorEnviandoIde`, de `MiVm` a `Vm`: el generador sólo da código a las claves de `Vm` y `VmC` (la VM-C no
    tiene ese camino; su tabla, un texto más). Y los restos de la 2a: los 8 `if` de una línea y los 4 del intérprete.
    Nada cambia en lo que sale. Las pruebas de la miVM (98) y del compilador (477), bien; la imagen de la Pico 2, +24
    bytes; la red, VERDE (23 min; 235 en MOD9, 226 y los 9 SKIP de siempre en MOD8, 235 con dos workers).
  - **Nombrado, no tocado** (como `#758`): `eventraiseAridadFueraRango` se queda en `MiVm`, sin código. La aridad de un
    `__eventRaise` la pone el compilador, y la comprobación al ejecutar es un seguro: la VM-C lo trata así (un aviso,
    y el hilo muere); la VM-Java lo lanza como un RuntimeError, que un `try` del programa podría tragarse.
  - **Decidido, para la 3** (Eduardo, 10-dic, a si `countNegativo`, `countMayor` y `null` —numerados el 5-dic en el 2,
    20033 a 20035, y que sólo lanzan las transacciones de los buses— pasan al 7, por la regla: *«muevelos»*): en el 7,
    con su número nuevo; sus líneas en el 2, comentadas (un número no se reutiliza; la V9 no se ha publicado).
  - **El censo, ancho** (10-dic, al acabar la 2b): el de antes miraba los `throw` de los builtins, y se dejaba el
    puente de las `native` (10 lanzamientos sin código, en `interp.c` y `bpvm_nativa.c`: la pila sin sitio, la GUI
    desde una `native`, los del contexto…), los `fallo` de `File` (read y write, seek, readLine y flush) y el hilo que
    no nace (`Thread.start`, en las dos VMs), con la clave escrita unas líneas antes del `throw`. Si se numeran sus
    claves sin tocarlos, la VM-C daría 0 donde la VM-Java da el código. De ahí la regla para la 3: una clave se numera
    cuando TODOS sus caminos, en las dos VMs, lanzan con ella; esos tres, en la 3, con su clave; lo demás (unas 50
    claves), con sus capas, en la 4.
  - **La parte 3, hecha** (`24bc3a0` de `toolchain` y `fe5db2e` de `runtime`): los números, 151 claves, cada una al
    grupo de la operación que la lanza: 70 de la ejecución (20041–20110), 12 de la GUI (30001–30012), 8 de la carga
    (50001–50008), 29 de los ficheros (60008–60036), 25 del micro (70002–70026) y 7 de la red (80001–80007); tres
    ficheros nuevos, `gui`, `carga` y `red`. Con las del paso 1, 200 claves con código. `null`, `countNegativo` y
    `countMayor`, del 2 al 7 (70002–70004), con sus líneas del 2 comentadas. Los grupos que pedían pensarlo: el puente
    de las `native` (`puente.*`) y lo que lanzan sus helpers (`native.*`), al 2; un pack que no da lo que se le pide
    (`pack.*`) y el argumento de `Overlay.exe` que no cabe, al 5; el recurso que falta (`recurso.noEsta`), al 3: sólo
    lo lanzan la fuente y la imagen de la GUI.
  - **Antes de numerar, que todos sus caminos lanzaran con su código** (la regla de la 2b): en la VM-C, el puente de
    las `native` (`puente_throw`) y la `native` detenida, los `fallo` de `File` y el recurso que falta; `Thread.start`
    sin pila, en las dos VMs. Y dos cosas que estaban para la 4, porque sus claves eran de las que se numeraban: las
    primitivas (`bpvm_prim_*`: el «No space in heap» y los tamaños negativos que escriben en su búfer) dejan su código
    en un `int32_t* cod` junto a su texto, como lo decidido el 5-dic para las capas; y los helpers del AOT lanzan con
    la clave (`h_throw_id`).
  - **Dos ángulos muertos del censo**, arreglados por el camino: no miraba `h_throw_runtime`, el envoltorio de los
    helpers del AOT, y sus 14 claves (`native.*` y `pack.*`) no salían en ninguna lista; y una clave que sólo se
    lanzaba sin código no salía ni en la de numerar ni en la de la 4. Ahora mira todas las formas de lanzar, con
    código y sin él: en la VM-C, 395 sitios, 349 con código. De los 46 sin él, 35 son de las capas, para la 4 (los
    pines y los buses, 21; la WiFi, 4; la carga de un overlay, 2; la GUI que no está, 1; los pulsos, el PWM, el
    NeoPixel, el ADC y el pin analógico, 7); 6, los envoltorios sin código; 4, el texto que deja una excepción que
    nadie atrapa, al parar el programa (no es un `throw`); y 1, el `throw` del propio programa.
  - **El «No space in heap», en español:** «No hay sitio en el heap», con su código, 20050. Las pruebas que miraban el
    texto inglés miran el código (`test-oom`, con `OomCatch`; `ArrayEnorme`) o el texto español (el simulador,
    `overlay_smoke`). Y los docs que lo citaban (el manual, la guía del IDE, `BUILTINS` y `OPCODES`), con su código;
    el manual, además, con los grupos nuevos y lo que aún sale con 0.
  - **La prueba por grupo:** `samples/ErroresPorGrupo.bp`, al corpus. Un error de cada grupo que estrena números (el
    2, el 3, el 5, el 6, el 7 y el 8), lanzado por la VM y mirado por su código; por los builtins de abajo, porque la
    stdlib (`IO.File`, `Overlay.tryExe`…) mira antes y lanza los suyos, todavía sin código (el paso 3 de la
    propuesta, con `#927`). Y `NpShowTope`, con los tres del array en el 7.
  - **Probado:** `ErroresPorGrupo` en las dos VMs, en español y en inglés, con paridad; `NpShowTope`, `ArrayEnorme` y
    `test-oom`; las pruebas de la miVM (98) y del compilador (477). La imagen de la Pico 2, +1248 bytes (+1224 la de
    la Metro): las dos, la de la 2b y ésta, compiladas desde carpetas de la misma longitud, porque las rutas de los
    fuentes entran en la imagen (ésta, desde el árbol, mide 2 KB menos). La red, VERDE la segunda vez (23 min; 236 en
    MOD9, 227 y los 9 SKIP de siempre en MOD8, 236 con dos workers; las pruebas de C, 118); la primera, roja sólo por
    `test-malnacida`, que llamaba a dos primitivas con la firma de antes (busqué los llamadores en `src` y no en todo
    el repositorio).
  - **De paso, `#980`** (en las sueltas): `IO.pathAbsolute` con una ruta de más de 255 bytes; la VM-C lanza y la
    VM-Java la devuelve. De antes; ninguna prueba lo pisaba.
  - **Lo que queda del paso 2:** la 4, las capas de abajo: en la VM-C, los 35 sitios del censo; en la VM-Java, los 12
    que lanzan un texto hecho fuera y los 2 del sandbox; con ellas, 27 claves que la VM-Java ya lanza con su clave y
    la VM-C forma abajo (25 del micro —los pines, los buses, el ADC, la UART—, `overlay.sueltaHilos` y
    `heapDescarrilado`, por el camino de un overlay); los prefijos sin clave («GUI: », «Overlay.load: »,
    «sandbox: »); y los textos que el AOT escribe en el C de una `native`. Luego, la 5 (que no vuelva a pasar), la 6
    (el corpus en los dos idiomas; `PinesPantalla`, con `#929`) y la 7 (las placas, con el OK de Eduardo). Eran
    «unas 100» claves para la 3 y «unas 50» para la 4, contadas a ojo en la 2b: fueron 151 y 27, porque las
    primitivas y los helpers del AOT entraron en la 3.
  - **La parte 4, en cuatro** (14-dic; Eduardo, *«continuamos con #931»*, y *«OK»* a empezar por la 4a): (4a) el
    micro, el grupo 7: las capas de los pines y los buses, en las dos VMs, y una prueba que da cada error en las dos
    y lo mira por su código; (4b) la radio, el 8: la WiFi y el Bluetooth (la razón del IDF, en el texto, como dato);
    (4c) la carga, el 5: los overlays y los tres errores del enlace del AOT, por su `aot_<módulo>_lanza` (sin subir
    la ABI: los packs lo toman al rehacerse en la tanda de la versión); (4d) los prefijos, «GUI: » (el 3) y
    «sandbox: » (el 6).
  - **La 4a, hecha** (`aa1d4f5` de `runtime` y `1f47fa3` de `toolchain`): el porqué de un pin o de un bus lo
    escribe la capa de abajo, y la VM lo lanza con el código de la clave con que se escribió.
    - En la VM-C, `bpvm_msgf_cod`: el texto, y en `*cod` el código de su clave. Las capas lo dejan en un
      `int32_t* cod` nuevo, al final de su firma (lo decidido el 5-dic): `gpio.c`, `bpvm_machine.c`, `bpvm_bus.c`,
      `i2c.c` y `spi.c` (`uart.c` ya lo tenía). Quien lo lanza al programa, con él: los builtins de los pines, los
      buses, el PWM, los pulsos, el NeoPixel y el ADC, 27 sitios. Quien lo lleva al log —el arranque, el ENV, la HAL
      de los packs, la SD, y la pantalla, el táctil y el sonido de los firmwares— pasa NULL. Lo que se exporta a los
      packs (la BIOS), con la firma de antes: la ABI no cambia.
    - En la VM-Java, `busDeQuien` y `busReservaPin` devuelven un `Fallo` —la clave y sus datos— en vez del texto:
      quien lo lanza, con su código; la PIO, el texto, que es un dato del error de su máquina (`pioMaquina`).
    - 53 claves con número, 70034 a 70086: los pines (7 en las dos VMs; 13 sólo en la VM-C: lo que no tiene el micro
      de una placa, y los pines del sistema, de la placa y de los packs), el pin que es de un bus, de la PIO o de una
      UART, la instancia que no existe, los buses (7 en las dos y 6 en la VM-C), el I2C (8), el SPI (4), y el
      NeoPixel, el ADC y el RS485 de la placa. Con ellas, lo que `#1000` vio de paso (13-dic): la UART que no existe
      (70057), y el pin de la placa o de un bus que la UART no puede tomar (70050 a 70054).
    - Antes de numerar, el censo de cada clave: todos sus caminos que lanzan, con ella (la regla de la 2b); los
      demás van al log. El censo de la parte 3 no miraba las carpetas de los firmwares de `esp32c3` a `esp32s31`
      (sólo `esp32`): ahora sí.
    - La prueba: `samples/ErroresDelMicro.bp`, al corpus: 24 errores del micro que da el PC, cada uno por su código;
      igual en las dos VMs, en español y en inglés, en MOD8 y escrito en JC. Lo que sólo da una placa (un pin del
      sistema o de la placa, uno sin PWM…): sus capas, en las pruebas de C (`test-bus`, `test-placa`); su código, en
      la 7.
    - El manual (los dos): los pines y los buses, con su código; sin él, la radio y los `throw` de la stdlib.
    - Probado: las pruebas de C de las capas, de la miVM (98) y del compilador (491); compiladas las nueve imágenes,
      con los avisos de siempre; la imagen de la Pico 2, +792 bytes (+808 la de la Metro), sin RAM nueva (las dos, la
      de `HEAD` y ésta, compiladas desde carpetas del mismo largo). La red, VERDE (23 min; 241 en MOD9, 231 y los 10
      SKIP de siempre en MOD8, 241 con dos workers; las pruebas de C, 135); y el corpus en JC, verde (13 min; 239 y
      los 2 SKIP de siempre).
    - Lo que queda, contado: en la VM-C, de los 35 sitios de las capas del censo de la parte 3, 27 con la 4a y 1 con
      `#1000` (la UART); quedan 7: los overlays (2, para la 4c), la GUI que no está (1, para la 4d), y la WiFi y el
      Bluetooth (4, para la 4b). En la VM-Java, los cuatro que lanzaban el texto de `busDeQuien` y `busReservaPin`,
      hechos; quedan los overlays (2), el Bluetooth (3) y los dos del sandbox.
  - **La 4b, hecha** (`6efcb72` de `runtime` y `2a537b5` de `toolchain`; Eduardo, *«OK, 4b»*, y *«OK, sigue»* a lo
    propuesto): el porqué de la radio —la WiFi y el Bluetooth— lo escribe la capa común o la radio de debajo, y la VM
    lo lanza con el código de su clave.
    - En la VM-C, el `int32_t* cod` de la 4a, en la capa común: `bpvm_wifi.c` (encender, y el fichero: leerlo y
      mirarlo) y `bpvm_bt.c` (encender, buscar y conectar); el motivo de una placa sin radio o con su tabla mal,
      también con su código. Y `bpvm_msg_cod`, para una clave sin datos. Los cuatro builtins que lanzan, con él; el
      arranque y el fin de un RUN, que van al log, pasan NULL.
    - La tabla del Bluetooth, en su versión 3: `encender` y `buscar`, con `cod`. La publican el firmware y el PC,
      ningún pack: `bt_host.c`, `bt_esp32.c` y el enlace de la P4 con su C6 (`radio_p4.c`; el de la WiFi, sin
      código: lo suyo va al log). La de la WiFi no cambia: lo que falla debajo, lo cuenta su tarea, al log.
    - Los motivos de `/sys/wifi.json`, que estaban escritos en el código (en español, sin clave): 8 claves nuevas,
      `wifi.cfg.*`, en los dos idiomas.
    - En la VM-Java, el Bluetooth simulado devuelve la clave del motivo, no su texto, y la VM lo lanza con ella.
    - 28 claves con número, 80008 a 80035: el Bluetooth apagado, que no busca ni conecta (2, en las dos VMs); y en
      la VM-C, una placa sin radio o con su tabla mal (6), lo que no se pudo preparar (4), `/sys/wifi.json` (8), la
      radio de las ESP32 (4) y el enlace de la P4 con su C6 (4).
    - Visto de paso: por `Air.Bluetooth`, un `scan` o un `connect` con el Bluetooth apagado no llega a la VM. La
      stdlib lo mira antes y lanza el suyo, con el mismo texto en español y sin código: va con los `throw` de la
      stdlib (`#927`). Los de la VM, 80008 y 80009, salen si se apaga entre las dos miradas, o llamando a su builtin.
      Lo mismo un `turnOn` en una placa sin él. Eduardo: *«La opción A»*: se queda así, con `#927`.
    - La prueba: `samples/ErroresDeLaRadio.bp`, al corpus: los dos errores que da el PC, llamando a sus builtins
      (como `ErroresConTipo` con el del Mutex), cada uno por su código; igual en las dos VMs, en español y en inglés,
      en MOD8 y escrito en JC. Lo demás no sale en el PC: lo de la VM-C, en `test-wifi`, que lo mira ahora por su
      código; en las placas, en la 7.
    - El manual (los dos): la radio, con su código (80020, encender la WiFi de una placa sin `/sys/wifi.json`); sin
      él, los `throw` de la stdlib, también el `scan` con el Bluetooth apagado.
    - Probado: las pruebas de C de la radio (`test-wifi`, 117; `test-bt`, 15), de la miVM (98) y del compilador
      (491); compiladas las nueve imágenes, con los avisos de siempre; la imagen de la Pico 2, +616 bytes y 8 de RAM,
      los dos `s_motivo_cod` (+624 y 8 la de la Metro). La red, VERDE (23 min; 242 en MOD9, 232 y los 10 SKIP de
      siempre en MOD8, 242 con dos workers; las pruebas de C, 135); y el corpus en JC, verde (13 min; 240 y los 2
      SKIP de siempre).
    - Lo que queda, contado: en la VM-C, de los 7 sitios de las capas, 4 con la 4b; quedan 3, los overlays (2, para
      la 4c) y la GUI que no está (1, para la 4d). En la VM-Java, los tres del Bluetooth, hechos; quedan los overlays
      (2) y los dos del sandbox.
  - **La 4c, hecha** (`36f5181` de `runtime` y `3764dc0` de `toolchain`; Eduardo, *«La opción A. Sigue 4c»*, y *«OK»* a
    lo propuesto: la A para los overlays, la B para el AOT): los errores de la carga —los de un overlay— y lo que una
    native busca al correr y no está, con su código.
    - Los overlays, en las dos VMs (la A): cada condición del programa que llama, con su clave y su código —otro
      cargado ya, hilos vivos, ficheros abiertos, el recolector apagado, algo fijo en medio; y al descargar, hilos
      vivos y lo que queda del programa (un objeto suyo, o algo que lo apunta)—; y el programa que no carga, uno
      solo, `overlay.noCarga` («Overlay.load: {0}»), con su porqué —el que escriben el cargador o el enlazador— como
      dato: el texto, igual byte a byte. En la VM-C, el `int32_t* cod` de la 4a en `bpvm_overlay_cargar`, `cerrar`,
      `soltar`, `apartar` y `lo_que_queda`; y el heap descarrilado, con su clave también en el camino del overlay.
    - El AOT (la B): el C de una native ya no lleva el texto, en español (`#928`), de lo que busca al correr y no
      está: lo lanza por un builtin interno nuevo, el -5 (`BPVM_NATIVA_ENLACE`, como los cuatro del `try`), con su
      código y tres nombres —el módulo de la native, la native y lo que pide—, y la VM pone el texto de su clave, en
      su idioma, empezando por lo que hay que hacer: «AOT: recompila 'X': su native 'f' pide 'X.g'…». Sin tocar la
      ABI ni la tabla de helpers: una VM de antes lo rechaza con el error de un `try` ajeno.
    - 14 claves con número: 13 del grupo 5 —los overlays (10, 50009 a 50018) y el enlace del AOT (3, 50019 a 50021,
      sólo en la VM-C)— y `heapDescarrilado` (20111), en el 2. Y fuera `builtin_throw` (un RuntimeError sin código):
      los overlays eran su último uso, salvo la GUI (la 4d), y sin ellos la Nucleo, la esp32 y la c3 avisaban de una
      función sin usar.
    - La prueba: `samples/ErroresDeLaCarga.bp`, al corpus: lo que da un programa solo —fuera de Main, con otro hilo
      vivo, con un fichero abierto, y uno que no carga—, cada uno por su código; igual en las dos VMs, en español y
      en inglés, en MOD8 y escrito en JC. Lo que necesita otro programa, en `tools/overlay_smoke.py`, que ahora
      imprime y mira también el código, en las dos VMs y en el micro simulado. Y el AOT, en `test-aotenlace` (nueva):
      el C de una native, con su versión (la encuentra) y con otra sin lo que pide (el 50020, en los dos idiomas); el
      C, sin el texto.
    - El manual (los dos): la carga, con su código (50014, un `Overlay.load` de un programa que no carga).
    - Probado: las pruebas de la miVM (98) y del compilador (491; dos, que miraban el texto en español del C, miran
      ahora los nombres y el código); compiladas las nueve imágenes, con los avisos de siempre; la imagen de la
      Pico 2, +840 bytes (los textos de las claves nuevas, en los dos idiomas) y la misma RAM (igual la de la
      Metro). La red, VERDE (24 min; 243 en MOD9, 233 y los 10 SKIP de siempre en MOD8, 243 con dos workers; las
      pruebas de C, 136); y el corpus en JC, verde (13 min; 241 y los 2 SKIP de siempre).
    - Lo que queda: en la VM-C, de los 7 sitios de las capas, la GUI que no está (1, para la 4d); en la VM-Java, los
      dos del sandbox (la 4d). El recolector apagado (50012) no sale desde BP: sólo quien empotra la VM-C
      (`bpvm_set_gc_enabled`); ni algo fijo en medio (50013), que ninguna prueba provoca.
  - **La 4d, hecha** (`cb85d05` de `runtime` y `91a0e6c` de `toolchain`; Eduardo, *«OK, adelante»* a analizarla, y
    *«OK»* a lo propuesto: una clave para cada prefijo, con su porqué como dato): los dos prefijos que quedaban sin
    clave.
    - «GUI: », en la VM-C: el primer `Gui.Screen()` de una placa con la GUI por un pack (la C5, la C6, la P4, la S31
      y la DK2) a la que le falta algo de su pantalla —el pack de LVGL, su motor, el driver, una línea del ENV—, con
      `gui.noHay` («GUI: {0}»), 30013; el porqué, el que escribe `gui_pack.c` (generado, sin tocar), como dato: el
      texto, igual byte a byte. En el PC no sale: el anfitrión y el micro simulado llevan la GUI dentro.
    - «sandbox: », en la VM-Java: con `--workdir` (como la corre el IDE), una ruta que no empieza por «/» y se sale
      de la carpeta —en Windows, una con unidad, «C:/x»—, con `sandbox.fuera` («sandbox: {0}»), 60039 (un
      `IOError`); su porqué, el de `ModuleManager`, como dato. Una con «/» no llega: la VM-Java tiene siempre su
      flash. En la VM-C y en la placa, «C:» es una carpeta (el 60001 de un fichero que no está): esa diferencia, de
      antes, se queda (la VM-Java del PC conoce las unidades, por `App.projectPath()`, `#981`).
    - La prueba: `test-guipack` mira el código y el texto con el motivo de «sin pack», por la misma llamada que el
      builtin (el builtin mismo, en una placa, en la 7); y `tools/rutas_smoke.py`, su caso 7: la VM-Java con
      `--workdir` y como el IDE, el 60039 en los dos idiomas (fuera de Windows, «C:/x» es relativa: el 60001).
    - Los docs: el manual (los dos), los códigos de la GUI (30013); y en la GUI, §23.4 «Si falta algo», cada caso
      con su código (50005, 30013 y 30011). Después (Eduardo, *«Arregla la tabla en inglés»*), esa tabla en inglés,
      con lo que dice la VM en inglés: salía en español desde el H8. El motivo del driver SPI de pantalla, en
      español: lo escribe el driver, que sólo habla español («GUI: screen: ENV lcd: falta 'dc'»).
    - De paso, `test-wifi` (Eduardo, *«OK, A»*): la primera red de la 4d salió ROJA por «no enciende: off, y la radio
      apagada», que fallaba 1 de cada 8 pasadas desde que existe (con la 4c, igual: 5 de 41). La tarea de la WiFi pone
      el estado y luego, tras escribir al log, apaga la radio; la prueba contaba los apagados al ver OFF, y uno tardío
      caía en la cuenta del paso siguiente (visto: el estado, OFF, y dos apagados en vez de uno). Ahora cada paso
      espera su apagado, con el tope de `llega()` (`apagadas(n)`), en vez de 20 ó 50 ms fijos: 200 pasadas, 0 fallos;
      y con la radio sin apagar tras no encender (un sabotaje), 5 de 5 rojas. Sólo la prueba: la WiFi se porta bien.
      Visto, sin tocar: «se cae: noNetwork» espera 20 ms fijos a que se vaya la IP (la tarea la quita tras el estado,
      como el apagado); no falló en ninguna de las 200 pasadas del arreglo.
    - Probado: las pruebas de la miVM (98) y del compilador (491); compiladas las nueve imágenes, con los avisos de
      siempre; la imagen de la Pico 2, +48 bytes (los textos de las dos claves, en los dos idiomas) y la misma RAM
      (la Metro, +40). La red, VERDE a la segunda (30 min; 243 en MOD9, 233 y los 10 SKIP de siempre en MOD8, 243
      con dos workers; las pruebas de C, 136); y el corpus en JC, verde (14 min; 241 y los 2 SKIP de siempre).
    - **La parte 4, hecha:** ningún prefijo sin clave en las dos VMs. Sin código quedan, a propósito, el `throw` del
      programa y los de la stdlib (el paso 3, con `#927`), y `eventraiseAridadFueraRango` (un seguro: nombrado, no
      tocado, en la 2b). Lo siguiente, la 5: que no vuelva a pasar.
  - **La 5, hecha** (`cdabbfc` de `runtime` y `09810d5` de `toolchain`; Eduardo, *«No se, demasiados cambios a estas
    alturas. Me da miedo que entremos otra vez en bucle de errores»* a la grande —un tipo nuevo para las claves, que
    comprobaran gcc y javac: unos 600 sitios—, y *«Si, me parece mas razonable»* a ésta): que no vuelva a pasar, con
    una comprobación que sólo lee el código; y los tres errores que encontró, con su número.
    - Lo encontrado: tres errores que la VM lanzaba con el código 0, porque su clave no tenía número y la VM, al no
      encontrarlo, pone 0 sin avisar. El censo de la parte 4 daba por buenas las formas «con código» sin mirar si la
      clave lo tenía. Son `fueraBuffer` —`File.read()` y `File.write()` con un trozo que se sale del buffer, un
      `IndexError`, en las dos VMs— y, en la VM-C, la lectura que falla a medias en `readFile` y `readFileBytes`
      (`readfileErrorLectura` y `readfilebytesErrorLectura`; la VM-Java lo lee todo de una vez, y da el 60001).
    - Con su número: 60040, 60041 y 60042. El código de las VMs, sin tocar; en la VM-C, sólo su tabla generada.
    - La comprobación, en `scripts/gen_mensajes.py` (`revisa_lo_que_se_lanza`; en los dos modos, y la red la corre en
      `check_mensajes`): lee el C de la VM-C —sin sus pruebas, sus herramientas ni lo de terceros— y el Java de la
      miVM, y sale en rojo, con el fichero y la línea, si (1) una clave con la que se lanza no tiene código: en la
      VM-C, la sigue desde cada llamada a una forma de lanzar —las que acaban pasándola a `bpvm_codigo`, que encuentra
      solas: hoy, 15— hasta donde se escribe: en la llamada, en una variable (lo que se le asigna en el bloque donde
      se declara, como el alcance de C) o en lo que devuelve una función; si no sabe qué clave llega, lo dice. En la
      VM-Java, una clave de `Vm` escrita fuera del texto de un mensaje (`M.t`, `M.m`). O si (2) se lanza un texto sin
      clave fuera de lo del programa: su `throw` (`BUILTIN_THROW_ERROR` y `h_throw_str`; `THROW_RTE`, `THROW_ERROR` y
      `THROW_CODIGO`) y el seguro de `__eventRaise` (`EVENT_RAISE`). Hoy: 404 llamadas en la VM-C y 258 claves
      escritas en la VM-Java, todas con su código; sin clave, los 6 sitios del programa. Tarda 2 s.
    - Probada con sabotajes en memoria, sin tocar el código: un texto sin clave en un builtin y en otro `case` de la
      VM-Java, una forma nueva con una clave sin código, una clave sin código en un `Fallo`, una asignada fuera de un
      bucle y reasignada dentro (con el lanzamiento dentro), y una que llega por un camino que no sigue (el campo de
      un `struct`): cada uno, su fallo, en su línea. Y sin los tres números, los tres, en sus cuatro sitios.
    - Lo que no ve: una capa de abajo de la VM-C que escribe su texto y no pone su código (su `int32_t* cod`), y una
      forma de lanzar muy distinta de las de hoy. Lo primero lo ve la paridad, cuando una prueba mira el código.
    - Descartado (Eduardo): el tipo nuevo, quitar `throwBpError` y tocar `eventraise`, que se queda como se decidió
      en la 2b.
    - La prueba: `samples/ErroresFueraDelBuffer.bp`, al corpus: `read` y `write` con un trozo que se sale, por sus
      builtins (`IO.File` pasa siempre el buffer entero), cada uno por su código, el 60040; igual en las dos VMs, en
      español y en inglés, en MOD8 y escrito en JC. La lectura a medias no se provoca en el PC.
    - El manual, sin cambios: decía «casi todos» los que lanza la VM, y lo sigue siendo (el seguro de
      `__eventRaise`, a propósito).
    - Probado: las pruebas de la miVM (98) y del compilador (491); la imagen de la Pico 2, +40 bytes (las tres
      entradas de la tabla) y la misma RAM. Las otras imágenes, sin compilar: el C que cambia es sólo esa tabla
      generada, la misma en todas, sin una clave nueva. La red, VERDE (24 min; 244 en MOD9, 234 y los 10 SKIP de
      siempre en MOD8, 244 con dos workers; las pruebas de C, 136); y el corpus en JC, verde (13 min; 242 y los 2 SKIP
      de siempre).
    - Tras la red, el seguimiento de la variable, corregido: miraba sólo el bloque más interior con una asignación,
      y no veía una clave asignada fuera de un bucle y reasignada dentro, con el lanzamiento dentro (el sabotaje del
      bucle, escrito para probarlo); ahora, el bloque donde se declara. Con el código de hoy da lo mismo: el
      generador, vuelto a correr, y los sabotajes, bien.
    - Para un programa sólo cambia eso: los tres errores, de 0 a su número. Lo siguiente, la 6: el corpus en los dos
      idiomas y las pruebas que miran el código; `PinesPantalla`, con `#929`.
  - **La 6, en tres** (15-dic; Eduardo, *«continuamos 931»*, y a lo propuesto, *«Haz 6a y 6b. La 6c como veas»*): (6a)
    el corpus, también en inglés, en la red; (6b) `PinesPantalla` y `PinesPlaca`, por el código (`#929`); y (6c) los
    contratos de los buses, por el código (lo que dejó `#884`).
  - **La 6a y la 6b, hechas** (`e8a29c0` de `runtime`; en BasicPlus, `compat.sh` y `PinesPlaca`):
    - El corpus en inglés: `compat.sh check-ingles`, con las dos VMs en inglés, comparadas entre sí (sin referencia:
      lo que se mira es que digan lo mismo). En la red, en el grupo C (7:30, sin alargarla: el C sigue acabando antes
      que el A), y en `check-serie`. Un sample que compara sus errores con textos en español lleva `// idioma: es — <su
      porqué>`, y esa pasada lo salta, con la razón a la vista; una marca que el arnés no conoce, FAIL. Hoy la lleva
      sólo `JsonErrores` (los textos de `Json` y, dentro, uno de la VM).
    - `PinesPantalla`: un pin de la pantalla, por el 70046 (`pin.deLaPantalla`); uno del bus del táctil, por el 70054
      (`bus.pinDelBus`) y el dato, su bus («I2C 0», igual en los dos idiomas); el bus con otros pines, por el 70060
      (`bus.yaEs.pides`). Las líneas FALLO llevan el código (con una imagen anterior a la 4a, el 0). De quién es el bus
      —la imagen, el ENV o el programa— va en el texto y no tiene código: sale en la línea OK, a la vista, y ya no se
      comprueba (antes se buscaba «el táctil de la pantalla», en español).
    - `PinesPlaca`: el porqué de cada pin del sistema, de su código (del 70044 al 70050, y el 70052), con las palabras
      de antes; en inglés no daba ninguna línea `sistema:`.
    - Probado: la pasada en inglés, con un corpus pequeño (el SKIP con su razón; la marca desconocida, FAIL; y un
      sample que da FALLO con un error en español pasa en inglés y falla en español: las dos VMs hablan inglés de
      verdad). `PinesPantalla`, con una copia que abre un bus del programa en el PC (el original, sin pantalla de la
      imagen, dice «nada que comprobar»): OK y FALLO donde tocan, con el 70054 y el 70034, en las dos VMs y en los dos
      idiomas. `PinesPlaca`, en el PC, la misma salida que antes: los pines del sistema sólo existen en las placas (el
      micro simulado no lee los del ENV). La red, VERDE (25 min; en inglés, 243 y el SKIP de `JsonErrores`); el corpus
      en JC, verde.
    - Queda, de la 6, la 6c; y en las placas, con la 7: `PinesPantalla` en la P4, la DK2 y la S31, y `PinesPlaca`,
      otra vez en la S31 y la P4 Waveshare, para `PLACAS.md`.
  - **La 6c, hecha** (`4455c24` de `runtime`, los blobs; en BasicPlus, la stdlib, su pack y los contratos; Eduardo, *«La
    6c como veas»*): los cuatro contratos de los buses comparan cada error por su código, y una línea distinta es FALLO
    (lo que dejó `#884`).
    - La stdlib: 22 `throw` que repiten un error de la VM, con su código (el texto, en español, hasta `#927`). Lo que se
      mira de un array —`__checkArray` de `I2c` y de `Spi`, y el `checkArray` de `Spi.Transaction`, una copia—, del
      70002 al 70005; y lo que cabe en una transacción y en un `Spi.Device` de los buses por software y de la PIO
      (`modSoftI2C`, `modSoftSpi` y `modPio`), el 70006, el 70013, el 70014 y del 70073 al 70075. Los tres de
      `Spi.Transaction`, además de los 19 del análisis: con ellos, la transacción del SPI dice lo mismo que la del I2C,
      que ya pasaba por `__checkArray`. Fuera, para el paso 3 (con `#927`): los errores propios de los buses por
      software (sus constructores y sus transferencias), que los contratos no tocan.
    - Los contratos (`I2cContrato`, `SpiContrato`, `PioSpiContrato` y `PioI2cContrato`): el código de cada línea del
      acta, al lado. Dos líneas dicen lo mismo con el mismo código y, si es un error, los mismos números —el dato:
      «count (5)», la dirección— aunque su texto esté en otro idioma; lo demás, con el mismo texto. Las distintas
      llevan su código, y con alguna, `FALLO`.
    - Medido, en el PC: hoy, en inglés, 14, 13, 13 y 14 distintas, sin FALLO; con la 6c, 0 en los dos idiomas, con
      paridad. En español, la salida de antes, salvo las líneas que el contrato ya da por distintas (el tope del
      periférico): ahora, con su código. En contra: los contratos nuevos con la stdlib de antes, FALLO en los cuatro y
      en los dos idiomas; y un número cambiado en el `count` del SPI por software, con su código, FALLO.
    - La stdlib, rehecha en limpio (sin `bpstdlib/out`): cambian esos cinco módulos y, de paso, `Air` y `Log`, que
      desde el 10-dic (el H10, los streams de `IO`) sellaban la interfaz de antes de `IO`: un programa que los
      importaba daba en las dos VMs, en el stderr, «compilado contra otra interfaz (8caadca9 != 736ea054); enlace
      tardío», y funcionaba, con el enlace tardío. Cambian en esos 4 bytes. Los blobs de las tres familias (`I2c` y
      `Spi` van embebidos) y `packs/Stdlib.pack`, rehechos.
    - El manual, en los dos idiomas: los `throw` de la stdlib siguen con 0, salvo éstos.
    - Probado: los contratos, a mano, en las dos VMs y en los dos idiomas; con el arnés, en inglés, en MOD8 y en JC. La
      red, VERDE (25 min; en inglés, 243 y el SKIP de `JsonErrores`); el corpus en JC, verde.
    - Queda, en las placas (la 7): la imagen nueva y su `Stdlib.pack`, juntos. Con una de las dos de antes, los
      contratos dan FALLO, y es lo que tienen que decir.
  - **La 7, en la Nucleo y la DK2** (15-dic; Eduardo, desde fuera: *«Puedes grabar las que ya están conectadas, el
    resto hay que esperar a que vuelva»*; y a formatear la zona de packs de la Nucleo, *«Si»*): las dos, con la
    imagen de hoy y el `Stdlib.pack` nuevo, juntos.
    - Grabadas por el número de serie de su ST-Link; se ve que arrancan la de hoy porque instalan el `I2c` y el `Spi` de
      la 6c. El pack: en la Nucleo, con la zona formateada (el viejo, borrado, seguía ocupando, y el nuevo, de 328 KB,
      no cabía); en la DK2, en su sitio, y su pack de la GUI carga igual. En las dos, `/lib` vacía: lo sirve el pack,
      con los mismos bytes que la imagen; `/app`, como estaba.
    - La tanda (`compat/informes/tanda_931_p7_15dic.md`, en inglés): en la DK2, 12 de 12; en la Nucleo, 10, y las dos
      de la GUI saltadas (no tiene pantalla). Las del corpus que miran el código y corren en una placa
      (`ErroresConTipo`, `ErroresDeLaCarga` y `ErroresFueraDelBuffer`): 47, 4 y 2 bien, y ningún FALLO; el informe
      dice «0 comprobaciones OK» porque la tanda contaba sólo las líneas `OK`, y éstas escriben `ok` (arreglado el
      mismo día, Eduardo: *«Cambia la tanda»*, `5e20d4b` de `runtime`). `NatErrores` y `NatEstrecha`, idénticas, con
      el nativo. La captura de `GuiShot`, bien.
    - `PinesPantalla` (`#929`), por el código: en la DK2, 11 OK —los pines de la pantalla (70046), los del bus del
      táctil (70054) y el I2C con otros pines (70060)—; en la Nucleo, «nada que comprobar». `PinesPlaca`, dos vueltas
      iguales en cada una: los pines del sistema, con su porqué de siempre, por el código. Cambian las listas de los
      buses, por `#1000` (la UART 1, la del cable, y la LPUART1; y el I2C 6 de la DK2): leídas otra vez, y
      `docs/PLACAS.md`, rehecho.
    - Los contratos, en la Nucleo. `SpiContrato`: 40 iguales y 0 distintas, en inglés (antes de la 6c, 13 distintas
      sin decirlo), sin el BME688, que está en la S31 desde el 5-dic: los dos buses leen ceros. `I2cContrato` no
      arranca: «SoftI2C 80/81: el pin 81 (scl) no sube: sin resistencia, o alguien lo sujeta», el error con nombre de
      un bus sin pull-up. Una sonda: abierto antes que nada, lo mismo; y por el periférico, la búsqueda no encuentra a
      nadie. El BME280 no está en la Nucleo.
    - Queda, cuando vuelva Eduardo: las ESP32 y la Pico 2 —`PinesPantalla` en la P4 y la S31; `PinesPlaca`, otra vez
      en la S31 y la P4 Waveshare; los errores de la radio, en una placa—; `I2cContrato`, en una placa con el sensor;
      y los dos de la PIO, en la Pico 2.
  - **La 7, en la Pico 2, la S31 y la P4 de Waveshare** (15-dic, por la noche; Eduardo, *«OK, al menos lo que nos dé
    tiempo»*): sin grabar nada. La S31 y la P4, con sus imágenes de la 3c de `#990` y su `Stdlib.pack`, que llevan la
    6a, la 6b y la 6c; la Pico 2, con la de esta noche (el punto 4 de `#990`).
    - La tanda (`compat/informes/tanda_931_p7_15dic.md`, la segunda, en inglés): en la S31 y en la P4, 12 de 12; en la
      Pico 2, 10, y las dos de la GUI saltadas (no tiene pantalla). `ErroresConTipo`, `ErroresDeLaCarga` y
      `ErroresFueraDelBuffer`: 47, 4 y 2 bien en cada una, y ningún FALLO. `NatErrores` y `NatEstrecha`, idénticas,
      con el nativo: el de ARM en la Pico 2 y el de RISC-V en las dos ESP32. Las capturas de `GuiShot`, bien (800x480
      y 480x800). `PinesPantalla` y `PinesPlaca`, en `#929`, que se cierra.
    - Los errores de la radio, en una placa, con un programa a mano (`RadioPlaca`, fuera del corpus: lo que mira
      depende de la placa), dos veces seguidas: en la Pico 2, sin radio, encender la WiFi da el 80010, y el Bluetooth
      (por su builtin: `Air.Bluetooth` lanza antes el suyo, sin código), el 80013; en la P4, sin `/sys/wifi.json`,
      encender la WiFi da el 80020. La S31 lleva el suyo: no se toca, que se conectaría. Un `/sys/wifi.json` que no
      vale y la radio que no arranca no se provocan en una placa sin romper algo: los mira `test-wifi`, por su código.
    - **`PioI2cContrato` en la Pico 2, con el BME280 por el GP0 y el GP1: sin memoria, y arreglado** (`d47082d` de
      `runtime`). Paraba siempre igual, a los 0,7 s, con «derailed heap»: el primer GC no encontraba en el `malloc` de
      la placa los 1 308 B de su mapa, con más de 200 KB del heap de BP sin usar. Medido con `log=1` (la línea `mem:`):
      sólo cargar `modPio` con lo que importa —nueve módulos, sin correr nada— llevaba `malloc` a 63 972 B de los 64 KB
      que le dejaba la Pico. El 7-dic el contrato pasó; lo que creció desde entonces, por el censo de la carga en el PC
      (`censo_carga`, con la stdlib de aquel día y la de hoy): de 46,9 a 57,7 KB —`Uart` importa ahora `IO`, los dos
      casi el doble, y la tabla de símbolos pasó de 4 a 8 KB—. `PioSpiContrato`, lo mismo. Eduardo, *«De momento
      ampliamos el espacio de malloc 64K a 96K que lo sacamos del heap»*: el margen de `malloc` de la Pico, de 64 a
      96 KB, y el heap de BP, de 278 a 246. Con la imagen nueva, grabada en la Pico 2: `PioI2cContrato`, 43 iguales y
      ninguna distinta (la tanda, en el informe), con `malloc` a 72 164 B como mucho; `PioSpiContrato`, 40 iguales sin
      el sensor; y la tanda de la parte 7 otra vez, como antes (10, y las dos de la GUI saltadas).
    - **Los dos que quedaban, en la Pico 2** (Eduardo cableó los sensores, uno cada vez): `PioSpiContrato`, con el
      BME688 (traído de la S31) por el GP2 al GP5, y su id, 0x61, por los dos buses: 40 iguales y ninguna distinta; e
      `I2cContrato`, con el BME280 por el GP4 y el GP5: 43 y ninguna. Dos veces cada uno, a mano y en la tanda (en el
      informe). Con eso, la parte 7, hecha, y `#931`, **CERRADA**.

#### ✅ `#930` — textos que escribe el IDE y que el H7 dejó en español: «exit 1 (…) en 2 ms», la placa «en COM15», las líneas de `[sim]` y `[vm-java]` al arrancar y parar (abierta el 5-dic, al mirar Eduardo el H8 con el IDE en inglés · Eduardo: *«OK»* a apuntarla y arreglarla de una vez, tras su prueba · **hecha** el mismo día, `e3e91bf` de `toolchain`; vista por Eduardo y **CERRADA el 8-dic**)

- **Lo visto** (Eduardo, con el IDE en inglés y la VM-Java como placa): «[Explorer] VM finished: exit 1 ("ALOAD: index
  out of range 99 (length=3)", ThrowSinAtrapar.bp:26 (Main)) en 2 ms». Ese «en» lo escribe el IDE en el código
  (`AbstractBpvmBackend.formatoDuracion`); y la línea entera le llega también a la IA, en el `fin` de `ejecutar_placa`,
  y la escribe `bp run --placa` («bp: exit 1 (…) en 2 ms»).
- **El censo** (5-dic): un cribado de los literales de BpIde con pinta de español que no pasan por `T.t` ni `T.m`,
  fuera de los comentarios y de las trazas: 48, mirados uno a uno. Los que ve alguien, 12:
  - `AbstractBpvmBackend.formatoDuracion`: « en N ms» y « en N s» (la consola, la barra de estado, la IA y `bp`);
  - `PicoExplorer.quePlaca`: «esp32p4 en COM15», en el resultado de reiniciar la placa (la persona y la IA);
  - `VmJavaRunner`: el aviso de la stdlib que no encuentra, «escuchando en …» y «parada»;
  - `SimRunner`: «…, sin podar: …», el aviso de la librería de packs, el de la zona de packs de la última vez,
    «escuchando en …» y «parado» (también en `bp`, que lo usa);
  - `AotBuild`: «gcc devolvió N compilando aot_X.c» y el del `.o` que direcciona datos en absoluto (la consola, cuando
    el AOT de una native falla).
  Los demás, no: las trazas (`diag`); los errores internos (los de `Comandos` al montar los comandos, «fallo en
  future», que `motivo` desenvuelve, y «clearLog no soportado», que los tres backends tapan); las herramientas y las
  pruebas (`EnvDialogShot`, `flagsRiscvParaPruebas`); y lo que reconoce un mensaje de la VM o de la placa por su texto
  (lo dejado a propósito en el H7.4: `PacksPlaca`, `Despliegue`, «la descarga llegó dañada»).
- **Por qué se escaparon:** el censo del H7 contaba frases; éstos son trozos (« en ») o líneas con su prefijo (`[sim]`,
  `[vm-java]`) que parecían trazas.
- **Hecho** (5-dic, `e3e91bf` de `toolchain`): los de la consola, a sus recursos (en español, el texto de antes, letra
  por letra). Y dos, sin palabras, porque los leen a la vez la persona y la IA, y la IA en inglés: el fin del programa,
  «exit 1 (…), 2 ms», y la placa con su puerto, «esp32p4 (COM15)». Probado: `TextosSmoke` y `VmJavaRunnerSmoke` en los
  dos idiomas, y una prueba del camino del panel con la VM-Java como placa (la del 5 y el 6 de `#921`).
- **Cerrada** (8-dic; Eduardo, con el IDE en uso desde entonces: *«930 ya están no? ya he abierto el IDE varias veces y
  he visto el icono»*, el de `#922`).

#### ✅ `#929` — `PinesPantalla` se comprueba con los textos en español, y en una placa que habla inglés —lo de por defecto desde el H8.4— se da por fallada (abierta el 4-dic · la tanda de V7 en la P4, la del arreglo de las cachés de la S31 · **decidida** el 5-dic: con el paso 2 de `#931` · el 8-dic, lo mismo en `PinesPlaca`: pierde los pines del sistema · el 13-dic, igual en la P4 Waveshare, con `#1000` · **el 15-dic, por el código**, con la 6b de `#931`, `e8a29c0` de `runtime`; en las placas, con su parte 7: la DK2, el mismo día · y la P4 y la S31, por la noche: **CERRADA**)

- **Lo visto** (`compat/informes/tanda_v7_p4c5_4dic.md`): en la P4, `PinesPantalla` FALLO: «FALLO la luz (26): the
  esp32p4 pin 26 belongs to the screen: it cannot be used», y lo mismo con el reset del panel (27), los dos pines del
  bus del táctil y el I2C abierto con otros pines. Lo que comprueba está bien —los pines, reservados; el bus,
  compartido con sus tres dispositivos—: es el texto.
- **La causa:** la prueba se comprueba a sí misma buscando los mensajes en español («es de la pantalla», «es del I2C
  N», «el táctil de la pantalla»), y desde el H8.4 una placa sin la clave `idioma` en su ENV habla inglés (la P4 de
  Eduardo, como está: *«Yo lo dejaría como está»*). No se vio antes: en el PC no hay pantalla de la imagen («nada que
  comprobar»), y en las placas, la tanda del H8.4 fue la de V9, que no la lleva. En la DK2 pasará lo mismo.
- **Propuesto:** que acepte el mensaje en los dos idiomas (el texto de cada uno, de `mensajes/VmC` y su `_es`), y así
  sigue comprobando el porqué (que el pin es de la pantalla, y no que no existe). Es una prueba, no la VM.
- **Con `#931`** (5-dic, la propuesta de Eduardo de los códigos): la prueba miraría el código de cada error (el pin de
  la pantalla, el bus del táctil, el I2C con otros pines), sin texto y en cualquier idioma. Se decide con ella.
- **Decidido** (5-dic, con `#931`; Eduardo: *«Parámetro, en el paso 2»*): sus errores los forma la VM-C abajo, en un
  `(err, cap)` (los pines y los buses); con el paso 2 de `#931` llevarán su código, y la prueba lo mirará a él. Hasta
  entonces, como está: en una placa que habla inglés, se da por fallada.
- **Lo mismo, en `PinesPlaca`** (8-dic, H9, al leer la S31 para `docs/PLACAS.md`): el porqué de cada pin del sistema lo
  saca del mensaje en español (« es de… : no se puede usar»); en inglés no lo encuentra y no da ninguna línea
  `sistema:`, sin decir nada. La S31 habla inglés (sin `language` en su ENV): su tabla de `PLACAS.md` sale sin la fila
  del sistema. Las demás placas se leyeron antes del H8.4, en español; con `placas_doc.py --mira`, una que hable inglés
  saldría «contesta OTRA COSA». Con el paso 2, que mire el código; y después, leer otra vez la S31.
- **Y en la P4 Waveshare** (13-dic, grabada con la imagen de `#1000`, que habla inglés): igual, sin ninguna línea
  `sistema:`; en `PLACAS.md` se queda su lectura del 25-nov, y se lee otra vez con la S31. Al leerla: su ENV no lleva
  `audio` (la placa: «sonido: esta placa no lo tiene»), y los pines del sonido de esa lectura (9, 10, 12, 13 y 53)
  salen libres.
- **Hecho, por el código** (15-dic, con la 6b de `#931`, `e8a29c0` de `runtime`; en BasicPlus, `PinesPlaca`):
  `PinesPantalla` mira el 70046 (un pin de la pantalla), el 70054 y su bus (un pin del bus del táctil) y el 70060 (el
  bus con otros pines); `PinesPlaca` saca el porqué de cada pin del sistema de su código (del 70044 al 70050, y el
  70052). De quién es el bus del táctil va en el texto, sin código, y ya no se comprueba: sale en la línea OK. En el
  PC, lo de siempre (sus casos sólo existen en las placas). **Queda:** verlo en las placas, con la parte 7 de `#931`
  —`PinesPantalla` en la P4, la DK2 y la S31; `PinesPlaca`, otra vez en la S31 y la P4 Waveshare, para `PLACAS.md`—.
- **En la DK2** (15-dic, la parte 7 de `#931`, en inglés): 11 OK y ningún FALLO, cada uno por su código —los seis
  pines de la pantalla, los dos del bus del táctil y el I2C 2 abierto con otros pines—; el bus del táctil, compartido
  (el GT911, el 93), y el PWM de CN1, libre. `PinesPlaca`, en la DK2 y en la Nucleo, con su porqué de siempre. Quedan
  la P4 y la S31 (`PinesPantalla`), y la S31 y la P4 Waveshare (`PinesPlaca`).
- **En la P4 y la S31, y CERRADA** (15-dic, por la noche; la parte 7 de `#931`, en inglés, con sus imágenes de la 3c de
  `#990`, que llevan la 6b). «La P4» del 4-dic es la de Waveshare: el mismo `uniqueId` (`E8F60AE0B380`), en COM15.
  - `PinesPantalla`, todo OK y cada uno por su código: en la S31, 12 —siete pines de la pantalla (70046), los dos del
    bus del táctil (70054), el bus compartido (cuatro dispositivos), el I2C 0 con otros pines (70060) y un pin del
    conector, libre—; en la P4, 7 —la luz y el reset del panel, los dos del bus del táctil, el bus compartido (tres
    dispositivos), el I2C 0 con otros pines y un pin corriente, libre—.
  - `PinesPlaca`, dos vueltas iguales en cada una (`placas_doc.py --lee` y `--mira`): la S31, con sus 16 líneas
    `sistema:`, por su código (antes, ninguna); la P4 Waveshare, con los pines del sonido otra vez (su línea `audio`,
    devuelta a su ENV antes de leerla: Eduardo, *«si»*). Las dos, con la UART del sistema (la 4a de `#990`) y su lista
    de UART de `#1000`. `docs/PLACAS.md`, rehecho.
  - Visto de paso: la UART de bajo consumo (la 4 en la S31; la 5 en la P4) sale en «cualquiera de los del programa»,
    y sólo va por los de su dominio. Era así antes; su fila es la 4b de `#990`.

#### ✅ `#928` — en inglés, una native y el intérprete no dicen lo mismo: la división por cero y las conversiones estrechas que escribe el AOT llevan su texto en español (abierta el 3-dic, al pasar la red del H8.4 · Eduardo: *«Puedes hacer lo de la división»* · **la división, hecha** el 3-dic, `f260f0f` de `toolchain` y `aff1819` de `runtime`; **las estrechas y el método de un null, hechos con `#931`** el 5-dic, `6fa3be3` de `toolchain` y `0c60443` de `runtime`: **CERRADA**)

- **Lo visto** (la red del H8.4: `test-aotestrecha` y `test-aoterrores`, en rojo con la biblioteca en inglés): dos
  errores de una native los lanza el C que escribe el AOT, con su propio texto, copia del del intérprete: la división
  y el resto por cero de los enteros («División por cero», «Módulo por cero»: `AotCEmitter`, `#791`) y las
  conversiones estrechas (`byte`, `int8`, `word`, `int16`: «I32_TO_U8: valor fuera de rango 300»; V7/H5, la opción A
  de Eduardo, *sin tocar la ABI*). El intérprete los dice con la tabla, en el idioma de la VM: en inglés, «Division
  by zero» y «I32_TO_U8: value out of range 300». En español, iguales; en inglés, no, y desde el H8.4 es el idioma de
  las placas sin la clave `idioma`. Lo demás que lanza una native va por los helpers de la VM (los índices, los null,
  `charAt`, la división de un `long`) y sale en el idioma de la VM. El del método de un null lo escribe el compilador
  en el `.mod` y en el C: en español en los dos (`#927`).
- **Las pruebas**, con el español fijado, como las demás que miran textos de la VM: siguen vigilando que el texto del
  emisor sea el del intérprete, en español.
- **Para decidir:** la división, sin tocar la ABI: el camino del cero, por los helpers que ya están (`idiv64` e
  `imod64` lanzan el error del intérprete, con su clave y su clase); cambiaría sólo el emisor del AOT, y el `.mdn` de
  los packs con natives que dividen, al rehacerlos. Las estrechas no tienen helper: uno nuevo (la ABI del `.mdn`) o
  una primitiva nueva, por `call_builtin`; o se quedan en español, dicho, como lo de `#927`.
- **Analizado** (3-dic, sin placas a mano; Eduardo, en remoto): **a quién le toca:** sólo a las natives de quien
  programa. La única de la stdlib, la de `SQLite`, ni divide ni estrecha, y ningún pack lleva estos textos. **La
  división:** el arreglo es sólo del emisor (el camino del cero, por `idiv64` e `imod64`); vale con el firmware de hoy
  (la ABI 9 ya los tiene), y las pruebas del AOT que dividen (`test-aoterrores`, `test-aotswitch`, `test-aottuplas`)
  podrían pasar también en inglés. **Las estrechas:** una primitiva nueva, como la 308 (`__throwError`, que el C del
  AOT ya llama por `call_builtin`, sin tocar la ABI; con una VM anterior, «builtin no soportado», sólo en el camino
  del error). Pero las primitivas salen de `Core.bp` (`gen_builtins.py`): una más cambia la interfaz de `Core`, y con
  ella la stdlib entera, y la tienen que tener las dos VMs. **Propuesto:** la división, ya; las estrechas, con el
  mecanismo de `#927` (un mensaje pedido por su clave), que serviría también para esto; hasta entonces, en español, y
  dicho.
- **Decidido** (3-dic, Eduardo: *«Puedes hacer lo de la división»*): la división, ya; las estrechas, con `#927`.
- **Hecho, la división** (3-dic, `f260f0f` en `toolchain` y `aff1819` en `runtime`): en el C que escribe el AOT, el
  camino del cero de un `a / b` o un `a mod b` de 32 bits llama al `idiv64` (o al `imod64`) de los helpers con el
  divisor a 0, que lanza el `ArithmeticError` del intérprete con el texto de su tabla, en el idioma de la VM: el texto
  ya no va en el C. El camino de siempre, sin la llamada. Un único sitio en el emisor (`emitDivisionEntera`: los `/=`
  y `mod=` van por ella). Vale con el firmware de hoy: la ABI 9 ya los tiene.
- **Probado:** el C de las natives de las pruebas (las 29 de la red, la de `SQLite` y la de `FloatNat`), antes y
  después: sólo cambia esa rama, en las tres que dividen entre una variable (`NatErrores`, `NatSwitch`, `NatTuplas`);
  los `.mod` y `.dbg` de 37 programas, idénticos. Las 467 pruebas del compilador. `test-aoterrores`, con una pasada
  nueva en inglés (`--en`): lo mismo con el AOT que sin él, 12 de 13 líneas (la estrecha, aparte), y que las tres
  divisiones de 32 bits por cero vayan por los helpers, sin texto en el C. Las demás del AOT que dividen
  (`test-aotswitch`, 49 de 49; `test-aottuplas`) y las pruebas de C enteras, 117 de 117.
- **Queda, con `#927` (aplazada el 4-dic):** las estrechas; hasta entonces, su texto en español, también con la VM
  en inglés (en `test-aoterrores`, la línea que se aparta en la pasada en inglés). Y el del método de un null, igual
  en los dos caminos (lo escribe el compilador, en el `.mod` y en el C), en español.
- **Hecho, lo que quedaba, con `#931`** (5-dic, `6fa3be3` de `toolchain` y `0c60443` de `runtime`), sin esperar a
  `#927`: las estrechas y el método de un null ya no llevan su texto en el C ni en el `.mod`. El C del AOT y el
  compilador lanzan con el código del error por la primitiva 358 (`__throwCodigo`; en el C, por `call_builtin`, sin
  tocar la ABI), y la VM pone el texto, en su idioma. `test-aoterrores` pasa en inglés con las 13 (sin apartar la
  estrecha), y `test-aotestrecha`, con una pasada nueva en inglés, 23 de 23: el código y el texto, los mismos con el
  AOT y sin él.

#### 🧊 `#927` — los mensajes de los módulos (la stdlib, escrita en BP), sólo en español (abierta el 3-dic, al decidir el H8.4 · Eduardo: *«En los módulos no lo hemos pensado pero también se podría hacer, un resource que se incluye en el código compilado, o en los packs. Aquí no pasa nada que se grabe en archivos.»* · analizada el 4-dic · 🧊 **aplazada** el mismo día: *«Lo aplazamos de momento»* · 🧊 **para V10**, 16-dic, Eduardo: *«#927 a v10»*)

- **Lo visto** (H8.2): los mensajes de la stdlib, escrita en BP —unos 74 `throw`: «List: índice fuera de rango 3»,
  «Map.put con una clave null», «SPI 0: ya se soltó con release()»—, siguen en español en las dos VMs, y el del método
  privado de un null, que el compilador mete en el programa. Para traducirlos, un programa BP tendría que poder pedir
  un mensaje por su clave.
- **La idea de Eduardo:** un resource, en el código compilado (el .mod) o en los packs; aquí, que vayan en ficheros no
  es problema (al revés que los de la VM, que tienen que estar siempre: un error puede ser justo el del FS).
- **Por analizar** (después del H8.4): cómo lo pide un programa; dónde va (en el .mod o en el pack, y con qué formato);
  el idioma, el de la VM (en la placa, su ENV; en el PC, el del sistema o el de quien la arranca); y si sirve también
  para los programas de quien usa BasicPlus.
- **Analizado** (4-dic, sin tocar código; Eduardo, en remoto). **El censo**, mayor que el de arriba: 194 `throw` con
  texto en 23 módulos, 7,1 KB (`modPio`, 76 y 3,3 KB; `Spi` 14, `Assert` 13, `modPcUart` 13, `I2c` 10…), y un aviso
  de `Gui` que se imprime. Hoy un programa BP no puede saber en qué idioma habla la VM: en la placa,
  `Machine.getEnv("idioma")` da la clave del ENV (sin ella, «»; con un valor que no vale, ese valor), no el idioma; en
  el PC, «».
- **Lo que hay debajo** (mirado en el código): un texto de un `.mod` va en su bloque de datos
  (`ModWriter.addConstantString`), y el cargador de la VM-C lo copia **siempre a la RAM**, también con el módulo XIP en
  un pack (`loader.c`: sólo el código se queda en la flash). Así que hoy los textos de error de los módulos que carga
  un programa están en el bloque de la VM, con el heap de BP: con `Core`, `Gui`, `Json`, `I2c` y `Collections`,
  ~1 KB; con `modPio`, 3,3 KB más.
- **Dónde van los textos, las opciones:**
  - (a) **En el `.mod`, los dos idiomas**, y el programa elige al fallar, con una primitiva que dé el idioma de la
    VM. Con un ejemplo (`Spi.bp:124`): hoy, `throw RuntimeError(op + ": count negativo (" + intToString(count) +
    ")")`; con (a), junto a `Spi.bp`, `Spi.properties` (`countNegativo={0}: negative count ({1})`) y
    `Spi_es.properties` (`countNegativo={0}: count negativo ({1})`), como los del compilador, y en el código `throw
    RuntimeError(texto("countNegativo", op, intToString(count)))`. El compilador lee los dos al compilar y escribe lo
    de hoy una vez por idioma, con un `if` sobre la primitiva; una clave que no está, o con otros huecos, no
    compila. Sin tocar el formato del `.mod` ni la ABI. **Cuesta RAM:** el otro idioma, en cada módulo cargado (en el
    ejemplo, ~1 KB más; el heap de la C3, 96 KB con las pilas de los hilos). Y flash: ~2 KB por imagen (lo
    embebido) y ~9 KB el `Stdlib.pack`.
  - (b) **En ficheros, leídos al fallar** (lo de Eduardo: *«o en los packs»*): los mismos ficheros, en el
    `Stdlib.pack` (en la placa, flash mapeada: leerlos no pasa por el FS) y en el PC en `bpstdlib/`; la misma línea
    en el código, y el compilador comprueba la clave; al fallar, la VM busca el texto en el fichero del módulo, en su
    idioma. **Libera RAM:** en el `.mod` queda la clave, no el texto (en el ejemplo, medio KB menos; con un número
    por clave, ~1 KB): fuera de la memoria, como los de la VM desde el H8.4. Más trabajo: la búsqueda, en las dos
    VMs (el pack, la carpeta de la stdlib y `/lib`, lo embebido en la imagen con sus ficheros); el `Stdlib.pack` y
    las imágenes, con ellos; y sin el fichero (un pack viejo), la clave con sus datos.
  - (c) En la tabla de la VM (la del H8.4, en la flash): sin RAM, pero ata la stdlib al firmware (un mensaje nuevo,
    una imagen nueva) y cada imagen llevaría los textos de módulos que no tiene. Descartada.
- **Lo del compilador y `#928`** (el método privado de un null, en el `.mod` y en el C del AOT; las estrechas, en el
  C del AOT): con la primitiva, el compilador escribe los dos textos (los de la VM los tiene: `lexer-java` lleva los
  ficheros de miVM); en el C del AOT, los dos en el `.mdn` (unas decenas de bytes), y la primitiva, por
  `call_builtin`, como `__throwError`. Hace falta con (a) y con (b).
- **La primitiva:** un builtin nuevo en las dos VMs y un nombre más en `Core` (tiene 379; a los 384 se baraja su
  interfaz); da «es» o «en», el idioma de la VM. Los programas de quien usa BasicPlus, lo mismo que la stdlib: sus
  ficheros junto a su `.bp`.
- **Propuesto:** (b), por el criterio de Eduardo para los de la VM (*«No hace falta que estén en memoria»*): los
  textos, fuera de la RAM, y la placa gana lo que hoy ocupan; y la primitiva, para lo del compilador y `#928`. Si el
  trabajo de (b) pesa más que esa RAM, (a) es más corto: el compilador y la primitiva.
- **Aplazada** (4-dic, Eduardo: *«Si y no, es complicado. De momento no nos metemos con el idioma de los módulos,
  para eso necesitamos un mecanismo que hoy no tenemos (y en el que sinceramente no había pensado). Lo aplazamos de
  momento.»*): falta el mecanismo —un programa BP que pida un mensaje por su clave, en el idioma de la VM—. Hasta
  entonces, la stdlib habla español; y con ella, las estrechas de `#928` y el texto del método de un null.
- **Para V10** (Eduardo, 5-dic, con `#931`): *«Esto de soportar diferentes idiomas en BP y JC no lo haremos ahora,
  probablemente para V10.»* Una pieza que falta, de su pregunta (*«¿en BP tenemos algo equivalente a
  String.format()…?»*): un `format` con huecos (`{0}`, `{1}`, como los recursos del IDE, del compilador y de las VMs),
  que deje el texto en un fichero de recursos. Hoy BP sólo formatea un valor cada vez (`formatDouble(x, dec)`, el
  `x:dec` de Pascal, en `Core` desde `#446`; `doubleToString`, `toHex`, `padLeft`, `padRight`) y lo demás va con `+` o
  `StringBuilder`; la interpolación (`"Hola $nombre"`) se quedó en idea en la gramática, y no serviría: se resuelve al
  compilar. BP no tiene funciones con un número variable de argumentos, pero sí literales de array:
  `format("el pin {0} no existe en {1}", [intToString(pin), micro])`, en BP, en `Str`.
- **Lo del compilador y `#928`, hecho con `#931`** (5-dic), sin la primitiva del idioma: el compilador (el método
  privado de un null) y el C del AOT (ése y las estrechas) ya no escriben el texto; lanzan con el código del error
  por una primitiva nueva, la 358 (`__throwCodigo`), y la VM pone el texto en su idioma. Queda lo de la stdlib.
- **El mecanismo, para V10** (Eduardo, 6-dic: *«A ver un tema, para IDEAS de V10. Los módulos multilenguaje»*): un
  proyecto BP dice en su fichero los idiomas de la aplicación; cada módulo, un recurso con su nombre, uno por idioma
  (`_es`, `_en`…), un `.properties` de Java (UTF-8, una línea por entrada: `mikey.text = mi texto`), que se carga con
  el módulo en un map global del módulo, clave y texto: las claves del idioma (el de la variable de entorno; en la
  placa, la clave `language` de su ENV, la del H8.4: `#943`) y, las que falten, las del idioma por defecto, el inglés.
  Lo de hoy sigue valiendo. De momento, sólo con packs: los recursos, dentro, como ficheros sueltos, para que
  cualquiera pueda editarlos (los de la stdlib, en el pack estándar); si funciona bien, se amplía. Cuesta RAM, el map
  en el heap, y flash, los ficheros: *«no lo podemos hacer gratis»*; con flash grande y PSRAM, apenas se nota. Cambia
  lo propuesto arriba (los textos, fuera de la RAM): el map se carga con el módulo. Con sus palabras, en
  `docs/V10_IDEAS.md` §E1.
- **El Bluetooth, con ella** (14-dic, de la 4b de `#931`; Eduardo: *«La opción A»*): por `Air.Bluetooth`, un
  `scan` o un `connect` con el Bluetooth apagado, y un `turnOn` en una placa sin él, no llegan a la VM: la
  stdlib lo mira antes y lanza el suyo, en español y sin código (0). Se quedan así, con los demás `throw` de la
  stdlib.
- **A V10** (16-dic; Eduardo, a la pregunta de pasarla a V10: *«#927 a v10»*): la ficha entera, con el mecanismo de
  arriba (`docs/V10_IDEAS.md` §E1). Hasta entonces, la stdlib habla español.

#### 🧊 `#926` — las trazas de diagnóstico y el log de la placa, sólo en español (abierta el 2-dic, al abrir el H8 · Eduardo: *«Lo podemos dejar para mas adelante, de momento no lo tocamos, pero apuntalo como pendiente»* · **más adelante** · 🧊 **para V10**, 15-dic)

- **Lo visto:** lo que el IDE, el compilador y las VMs escriben para quien los desarrolla —las trazas a la salida de
  errores (`diag()`, `System.err`) y el log de la placa (`log=1`, `bpvm_diag`)— sigue en español. En la VM-C, unas 265
  frases (14,5 KB); en el IDE, las que dejó el H7 a propósito.
- **Por qué no ahora:** las lee quien arregla BasicPlus, no quien lo usa; y en la placa ocupan flash. Se verá después
  del H8.
- **Visto de paso** (5-dic, el arranque de la Pico 2 en inglés): una línea del log con los dos idiomas, «sd: this board
  declares no SD reader (there is no 'sd' entry in the env) — no se monta». `bpvm_sd_placa.c` mete el motivo, que ya
  sale en el idioma de la placa (`BPVM_M_sd_noDeclara`), en su formato del log, en español. Con esta ficha.
- **A V10** (15-dic; Eduardo: *«#926 lo pasamos a V10»*), con la línea mezclada del `sd:` (que el 15-dic salió también
  en la Nucleo y la DK2). Lo que le propuse: dejar las trazas en español, como el código, y arreglar sólo ésa; o
  traducirlas por la tabla de mensajes, del orden de 14 KB más de flash en cada imagen.

#### ✅ `#925` — `bp` habla en español, y lo que comparte con el IDE, en el idioma del sistema (abierta el 2-dic, al hacer el H7.2 · fuera del IDE: Eduardo, *«Si ves algo que hay que revisar que no es del IDE lo apuntas como pendiente»* · analizada el 4-dic · **decidida** el mismo día: (a), el idioma del PC, con `--idioma=` · **CERRADA el 4-dic**, el H8.5: `094a12a` en `toolchain`)

- **Lo visto:** `bp` (`PlacaCli` y los demás de la línea de órdenes) escribe sus mensajes en español. La subida a la placa,
  `Despliegue`, la comparte con el IDE (`#857`) y desde el H7.2 va por recursos (`422a1a6` de `toolchain`): en `bp`, que
  no tiene menú de idioma ni preferencias, sale en el idioma del sistema. Con el sistema en inglés, `bp` mezcla los dos.
- **Por qué importa:** a `bp` lo usa también la IA, y lo decidido en el H7 es que lo que va a la IA vaya en inglés.
- **Por decidir:** el idioma de `bp` —el del sistema, como el IDE sin elegir, o el inglés siempre, por la IA— y pasar a
  recursos sus propios mensajes.
- **Analizado** (4-dic, sin tocar código; Eduardo, en remoto): **lo de `bp`**, cinco clases: `Bp`, `Pruebas`,
  `CapturaPng` e `Instalacion` (en `lexer-java`) y `PlacaCli` (en el IDE); unos 200 literales, 7,7 KB, y de ellos la
  ayuda (`bp help`), 39 líneas. Ninguna prueba ni script mira esos textos (la red mira el código de salida y lo que
  imprime el programa). **Lo que ya va en el idioma del sistema dentro de `bp`:** el compilador y la VM-Java
  (`Mensajes`); las dos VMs de `bp test` y la VM-C de `bp run --c`, a las que `bp` les pasa el suyo; y lo que
  comparte con el IDE (`Despliegue`, `PacksPlaca`, `SimRunner`: `Textos`, que fuera del IDE no tiene preferencias).
  Las placas y el micro simulado, el de su ENV. Con el sistema en español, todo en español (menos la placa sin la
  clave); en inglés, todo en inglés menos lo de `bp`: es la mezcla.
- **Lo que `bp` no puede:** el IDE tiene dos salidas —la ventana, para la persona, y el MCP, para la IA— y a cada una
  le da su idioma (el H7); `bp` tiene una, y no sabe quién la lee: la persona en su terminal o la IA en su shell.
- **Las opciones:** (a) **el del sistema**, como lo demás del PC (la guía para la IA ya lo dice del compilador y de
  las VMs); (b) **el inglés siempre**, por la IA: entonces también el compilador y las VMs que arranca `bp` (si no,
  otra mezcla), y en un sistema en español, `bp` en inglés y el IDE en español; (c) **el elegido en el IDE** (sus
  preferencias; sin él, el del sistema): una elección para toda la instalación, y `bp` ya las lee (el puerto del
  micro simulado). Con cualquiera, `--idioma=es|en` delante de la orden (`bp --idioma=en build X.bp`), como el de la
  VM-C: quien lo quiera fijo lo pide, y la guía para la IA se lo dice (una variable de entorno, en cambio, no se ve
  en la orden).
- **Propuesto:** (a), con `--idioma=`. Una regla para todo lo del PC fuera del IDE, y con el sistema en español, los
  mismos bytes que hoy (la prueba: cada orden, antes y después, byte a byte). La IA lee el español (los errores del
  compilador ya le llegan así por `bp`); si se quiere que le llegue en inglés, `--idioma=en`. El trabajo: un fichero
  `mensajes/Bp` en `lexer-java` para las cuatro clases y los de `PlacaCli` en los del IDE (`T.t`); que `--idioma=`
  llegue también a `Textos`; y la guía para la IA, que dice aún que casi todo lo de `bp` va en español y cita
  `falta el modulo 'SQLite'` (con el sistema en inglés, «the module 'SQLite' is missing»).
- **Decidido** (4-dic, Eduardo: *«El idioma del PC por defecto»*): lo propuesto, (a): `bp`, en el idioma del sistema,
  y `--idioma=es|en` para fijarlo.
- **Hecho** (4-dic, `094a12a` en `toolchain`): los textos de `Bp`, `Pruebas`, `CapturaPng` e `Instalacion`, en
  `basicplus/bp/mensajes/Bp` (91 claves; los de `CapturaPng`, los mismos que los del Python que sustituyó); los de
  `PlacaCli`, en los del IDE (24). `bp --idioma=es|en <orden>`: la propiedad `basicplus.idioma`, la que ya usaban las
  pruebas, que manda en `bp` y en lo que arranca; otro valor, un error. `Textos`, sin el IDE arrancado, sigue a
  `Mensajes`: así le llega a lo que comparte con el IDE. Y tres cosas que salieron al hacerlo: **la traza con sus
  nombres** («  en X», «  llamado desde Y»), que estaba a pelo en `Traza.lineas`, va en el idioma de los mensajes
  («  in X», «  called from Y»: no «at», que es el de la traza cruda de la VM Java, justo encima), y `bp test` las
  reconoce en los dos; **`bp run` de un módulo de un pack** sacaba el nombre del pack del texto «el pack …»: ahora va
  aparte; y **los motivos de `ReglaDeSubida`** (la subida de una librería: «ya en la placa, idéntico»), en el jar del
  compilador y que no tocaron ni el H7 ni el H8, salían en español en una línea por lo demás inglesa, en `bp` y en el
  IDE en inglés: a `Compilador`. La guía para la IA (`AGENTS.md`), con el idioma de `bp` y sus ejemplos en inglés, y
  lo que cita del IDE y de las placas como les llega ya (`image 8.5`, `the board is busy`…).
- **Probado:** una batería de 56 órdenes de `bp` (todas, con sus errores, `bp test` con pruebas que fallan de cada
  manera, `bp png` con capturas buenas y malas, el micro simulado aparte del de Eduardo), antes y después: en español,
  byte a byte lo mismo, salvo la ayuda (su párrafo nuevo, el del idioma) y dos valores del sim que cambian en cada
  arranque; con `--idioma=en`, todo en inglés salvo lo que no es de aquí: las trazas de diagnóstico de las VMs y del
  sim (`[miVM] tabla de simbolos…`, `[sim] escuchando en…`: `#926`), el texto de las excepciones de la stdlib (`#927`)
  y lo que imprimen los programas. Surefire de la miVM (75) y del compilador (467); `TextosSmoke`, `TrazaVmLocalSmoke`
  y `PuertosSmoke`.
- **Queda, de otras fichas:** en el informe de la VM Java de una excepción, « (valor=…, classPtr=…)» sigue a pelo
  (diagnóstico: `#926`).

#### ✅ `#924` — los mensajes del compilador y de las VMs, sólo en español (abierta el 2-dic, al hacer el H7 · fuera del IDE: Eduardo, *«Pero de momento nos centramos en el IDE. Si ves algo que hay que revisar que no es del IDE lo apuntas como pendiente»* · **decidida el 2-dic: el H8** · **CERRADA el 5-dic**, con el H8)

- **Lo visto:** desde el H7 el IDE habla en inglés y en español, pero lo que no es suyo sigue sólo en español: los
  errores y avisos del compilador (`lexer-java`), y lo que dicen las dos VMs (los errores de carga y de enlace, las
  excepciones…). Lo ve quien usa el IDE en inglés, en la consola y en la tabla de errores, y le llega a la IA en los
  errores de compilar y de ejecutar (y en la «salida», la consola tal cual).
- **Por decidir:** si se traducen —el compilador, con su propio mecanismo; las VMs, la Java y la C, y en la C el tamaño
  de los textos en las placas— o si basta con decirle a la IA en qué idioma le llega cada cosa (Eduardo, 2-dic: *«A la
  IA igual le iría bien saber si los mensajes están en un idioma para no tener que investigar»*; eso, en el H7.3).
- **Decidido** (Eduardo, 2-dic, al acabar el H7): se traducen, con recursos. *«Los mensajes deberían hacerse con
  resources igual que los formularios. En este caso el fichero/los ficheros de mensajes pueden tener el nombre que
  queramos y se cargan al arrancar.»* Y en las placas: *«En la VM-C de los micros los mensajes no se cargan en RAM,
  directamente de la flash.»*
- **El censo** (2-dic; las cadenas que parecen una frase en español, sin comentarios): el compilador (`lexer-java`),
  unas 2 190 (85 KB; de ellas, unas 150 van en código emitido o en volcados, no son mensajes); la VM-Java, unas 830
  (26 KB; unas 220, el mensaje de una excepción que ve el programa); la VM-C, unas 1 190 en `src/` (49 KB: unas 110,
  excepciones que ve el programa —3,4 KB—; unas 120, errores que manda al IDE por el cable —3,8 KB—; unas 265,
  diagnóstico y log —14,5 KB—; el resto, formatos y trozos) y unas 380 en los firmwares (19 KB, casi todo log). Más que
  el IDE (1 300–1 500). Por dónde salen: el compilador escribe sus errores en texto («fichero:línea:columna: error
  sintáctico: …») y el IDE los lee con una expresión que busca esas palabras en español; el mensaje de una excepción lo
  imprime el programa si quiere, así que va al `stdout` y lo compara la paridad: el mismo texto en las dos VMs.
- **Por decidir, para empezar:** si es un hito; en las placas, la tabla en la imagen (las dos lenguas siempre, la que
  diga el entorno) o un fichero en la zona de packs, leído de la flash como un pack; el idioma de `bp` (`#925`); y si
  las trazas de diagnóstico y el log de la placa se quedan en español, como en el IDE.
- **Decidido el mismo día** (Eduardo): *«OK, un hito H8»*; en las placas, en la flash pero no en la zona de packs
  (*«a veces hay que formatearla y se pueden perder los mensajes»*), con el idioma elegido al grabar; las
  trazas y el log, más adelante (`#926`); el idioma de `bp`, en su fase (`#925`). Sigue en el H8.
- **Cerrada el 5-dic, con el H8** (Eduardo vio el IDE en inglés: las VMs y el compilador, en su idioma). Lo que queda
  va en sus fichas: `#926`, `#927` y `#929`.

#### ✅ `#923` — `bp run --placa` no compila las funciones `native`: el paso del AOT sólo lo hace el IDE, y corren interpretadas sin decirlo (abierta el 1-dic · visto con `Bench` en la Nucleo-U575 y la Metro · **decidida** el 9-dic, Eduardo: *«Lo mismo que el IDE»* · **hecha y CERRADA** el mismo día, `e178324` de `toolchain`; vista en la Pico 2)

- **Lo visto:** `bp run --placa=COM5 samples/benchmarks/Bench.bp`: «fib(28) AOT = 317811 in 8057 ms», lo mismo que el
  interpretado (8054); en la Metro, igual. Eduardo: *«Lo de que no funciona el native, por que?»*.
- **La causa:** `bp run --placa` lo hace `PlacaCli`, del jar del IDE: compila el `.mod` y lo sube, pero no pasa las
  funciones `native` por el gcc de la placa (`AotBuild`, el `.mdn`). Eso sólo lo hace el IDE, en su «Run on Device»
  (`FrmMain.runAotPass`, con la receta que da la placa: aquí, `ARMV8M_MAIN_SOFTFP`, y el gcc de ARM está en este PC).
  Sin `.mdn`, la función `native` corre interpretada: el mismo resultado y el mismo tiempo. Y no se dice: es lo del
  hallazgo 40 de H13, que en el IDE ya avisa.
- **Por qué importa:** la IA trabaja con `bp` además de con el IDE; un programa con `native` iría interpretado en la placa
  sin que nadie lo supiera.
- **Por decidir:** que `bp run --placa` haga el mismo paso que el IDE, o, al menos, que diga que las `native` van
  interpretadas (y por qué: sin gcc, sin receta…).
- **Decidido** (Eduardo, 9-dic, a las dos: *«Lo mismo que el IDE»*): `bp run --placa` compila las `native` con el gcc
  de la placa, como el «Run on Device» del IDE y con su código (`AotBuild`, la receta y la ABI que da la placa), y
  sube los `.mdn`; lo que no pueda (sin gcc, sin receta), lo dice. Probado en una placa.
- **Hecha** (9-dic). Los dos pasos del AOT del IDE están ahora en `AotBuild`, para el IDE y para `bp`:
  - `pasoDeLaPlaca`, el del «Run on Device» (era `FrmMain.runAotPass`);
  - `pasoDelPack`, el del build de un proyecto que sale en pack (era `FrmMain.pasoAotDelPack`).

  El aviso de la ABI de helpers pasa a `Despliegue` (era de `PicoExplorer`), para que `bp` no cargue una ventana.
- **`bp run --placa`** (`PlacaCli`), tras leer el INFO de la placa y antes de subir, compila para ella las `native`
  del programa (o del proyecto), y van dentro de su `.mod`. Sin arquitectura, lo dice, y por qué puede ser: en el
  micro simulado, «es lo normal»; en una placa, el «arch» de su INFO.
- **Un pack ya lleva los suyos.** `bp build` y `bp run` de un proyecto que sale en pack pasan por el paso del pack,
  como el IDE; antes, el pack salía sin los `.mdn`. Sin el jar del IDE, `bp` lo dice. La referencia (lo de `bp`), en
  los dos idiomas.
- **Visto, sin placa:**
  - `AotDeBpSmoke`, nueva: una placa ARM por su INFO (arch 40, la receta `ARMV8M_MAIN_SOFTFP`, la ABI 9), el micro
    simulado, otra ABI y el pack, con el control sin el paso. 22 de 22.
  - `bp run --sim samples/benchmarks/Bench.bp`: lo dice («En el micro simulado es lo normal…»).
  - `bp build` del proyecto de la prueba: con el jar del IDE, el pack lleva `NatLib.ARMV8`; sin él, lo dice.
  - `TextosSmoke`, bien; las del compilador, 477 de 477.

  De paso salieron `#974` y `#975`, que ya estaban en el IDE.
- **Visto en la Pico 2** (COM11, con el OK de Eduardo): `bp run --placa=COM11 samples/benchmarks/Bench.bp`. El
  interpretado, 9238 ms; el nativo, 148 ms (×62). El `stderr` dice el paso: la receta de la placa y el nativo,
  dentro del `.mod`. La segunda vez, el `.mod` sale igual y no se vuelve a subir. Con el `bp` de la 8.5 (el del ZIP,
  la contraprueba), el nativo tarda lo mismo que el interpretado (9135 ms) y no dice nada.
- **Y un fallo cazado allí:** lo que dice el compilador al pasar por el AOT («-- cargado import…») salía por el
  `stdout`, delante de la salida del programa. Ahora va al `stderr` (`#855`: el `stdout`, sólo del programa). Cerrada.

#### ✅ `#922` — el IDE no tenía icono: sus ventanas llevaban la taza de Java (abierta el 1-dic · Eduardo: *«No tenemos iconos en el IDE. Le he pedido a Claude que me diseñe uno»* · **hecha**, `9a957e2` de `toolchain`; vista en Windows por Eduardo y **CERRADA el 8-dic**, sin lanzadores en el ZIP)

- **El icono:** uC32, un chip sobre azul, en `docs/iconos`: el SVG, el `.ico` de Windows (del 16 al 256) y los PNG del 16
  al 512 (el `.zip`, lo mismo junto).
- **Hecho:** las dos ventanas del IDE (la principal y «Gestión de placa») lo llevan, y los diálogos, el de su ventana
  (`Iconos`). Los PNG del 16 al 256 los copia el pom de `docs/iconos` al jar al compilar, como el manual. **Probado:**
  `Iconos` lee los seis del jar y una ventana los lleva, en Windows y en Linux.
- **En WSLg no se ve** (Eduardo: *«no veo el icono»*): la ventana lo lleva (su `_NET_WM_ICON`, leído de sus propiedades
  de X: del 16 al 128), pero la barra de título la pinta el gestor de ventanas de WSLg (Weston, WSLg 1.0.66), que no lo
  usa (no está en su `_NET_SUPPORTED`) y pone uno suyo. En Windows y en un escritorio Linux, sí. En WSLg, lo que queda es
  un `.desktop` con el icono (WSLg lleva los `.desktop` al menú Inicio de Windows): por probar, con el ZIP de Linux.
- **Quedaba:** en los ZIP, el icono del lanzador: en Linux, un `.desktop` con el PNG (con el ZIP de Linux, `#921`); en
  Windows, `bpide.bat` no lleva icono (un acceso directo, con el `.ico`). Y la ventana de un programa con GUI en la VM-Java
  sigue con la taza: es la del programa.
- **Visto y decidido** (Eduardo, 8-dic): *«ya he abierto el IDE varias veces y he visto el icono»*. Y el lanzador, en
  ninguno de los dos (un `.desktop` y un acceso directo llevan rutas, y el ZIP no sabe dónde se descomprime): *«damos un
  ZIP para que cada uno lo descomprima donde quiera, tanto en Windows como en Linux. El que quiera que se cree un
  .desktop o un bat. Se supone que un usuario que va a desarrollar aplicaciones debería saber hacerlo.»* Cerrada.

#### ✅ `#921` — el IDE en Linux (abierta el 1-dic · probado con Eduardo en la Ubuntu de WSL, con el ZIP de la 8.5 · hechos el 1, el 2, el 3, el 4, el 8 y el 9, `9a957e2` de `toolchain` y `d069c1e` de `runtime`; el 10 el 4-dic, `e368b4e` de `toolchain`, y el 7 el mismo día, `26a063c` de `toolchain`; de lo que asomó con el 7, el 7 el 9-dic, `d6c77e2` de `toolchain`; de lo que asomó, el 3 y el 4, resueltos por `#981` (comprobado el 11-dic); el 6 el 11-dic, `8185799` de `runtime`, `6fffb89` de `toolchain` y los scripts en BasicPlus; de lo que asomó con el 6, el 2 y el 1 el mismo día, `69d27a9` y `702c4f9` de `runtime`, el 4 el 12-dic, `779ad23` de `runtime`, y el 3, a V10 (`#985`); el 5 el 16-dic, `d6e9f9b`, `7735849` y `8848396` de `runtime`, `32236f6` de `toolchain` y los scripts en BasicPlus, y el IDE del ZIP nuevo, visto con Eduardo el mismo día (lo que asomó con el 4, en `#987`, cerrada); el 10, visto con Eduardo el 16-dic, y lo que asomó al verlo, hecho el mismo día, `1425e2e` de `toolchain` · **CERRADA el 16-dic**)

Eduardo, 1-dic: *«Teníamos pendiente probar el IDE en linux»* (del H5, «la VM-Java en Linux»; y de antes, «el IDE en
Linux»). La prueba: el ZIP de la 8.5 descomprimido en la Ubuntu de WSL (recién instalada: el OpenJDK 8 y WSLg; sin
`gcc` hasta que Eduardo puso `build-essential`), con la VM-C y el micro simulado de Linux compilados del árbol de hoy en
su `bin/` (sin ventana).

- **Funciona:** el IDE se ve bien (Eduardo: *«Se ve bien»*); compila y ejecuta en la VM-Java (con las rutas de Linux:
  `~/.basicplus/flash/app` y la stdlib del ZIP), en el micro simulado (la VM-C de Linux haciendo de placa: el pack, XIP)
  y el Run en la placa con el micro simulado. Y `bp`, por línea de órdenes: lo mismo.
- **Lo que falla:**
  1. El IDE no arranca con el OpenJDK de Ubuntu: `AWTError: Assistive Technology not found:
     org.GNOME.Accessibility.AtkWrapper` (su `accessibility.properties` nombra la de GNOME sin instalarla). Para probar,
     con `-Djavax.accessibility.assistive_technologies=`.
  2. El ZIP no trae lanzador del IDE para Linux: sólo `bpide.bat`.
  3. «Run Window (VM-C)» busca sólo `bpgenvm-c.exe`; y la VM-C de Linux no carga un programa por su ruta absoluta
     (`#919`: `bp run --c` lo da).
  4. Compilar la VM-C en Linux pide `-D_GNU_SOURCE` y `-lm` a mano (`#919`); y `make sim` lo llama `bpvm-sim.exe`
     también en Linux (y `SimRunner` busca primero el `.exe`: en un `bin/` con los dos, cogería el de Windows).
  5. La ventana de la GUI (LVGL con la SDL2) en Linux: el `Makefile` sólo sabe usar la SDL2 de MinGW.
  6. No hay ZIP de Linux.
  7. Con el Explorer conectado a la VM-Java del PC (la del IDE, haciendo de placa), «en la placa» no sube a `/lib`: su
     sandbox rechaza `/lib/Core.mod` (en Linux, «path absoluto rechazado por sandbox»; por el código, en Windows
     también, «path escapa del workdir»).
  8. Eduardo, con una captura: *«tiene menos resolución que la de Windows»*. No es la escala (Windows al 100 %, la
     pantalla de 1920×1200): sin escritorio (WSLg no lo da), Java no suaviza el texto y pone el aspecto Metal, en
     negrita; y «Consolas» no está, y Java pone Dialog, que es proporcional (la `i`, 3 px; la `W`, 11): el editor y la
     consola, con letra de palo.
  9. Eduardo: *«el lado izquierdo no se puede reducir y hay poco espacio para el código»*. Los doce botones del panel de
     la placa en fila eran el mínimo del lado izquierdo (en Linux, 968 px de 1920; en Windows, 790), y el divisor no
     pasaba de ahí.
  10. Eduardo: *«En los puertos muestra 'ttyS0' 'ttyS1' ... pero como se cual es el puerto?»*. Los `ttyS0`…`ttyS7` de la
     Ubuntu de WSL no son de nadie (en `/sys`, «platform» y de tipo 0: sin hardware detrás), y el IDE los lista todos. La
     placa, en Linux, sale como `ttyACM0` (la Pico, las ESP32 con USB propio, la Nucleo) o `ttyUSB0` (con un chip
     USB-serie). Y en WSL2 no llega el USB de Windows: la Pico 2 (el COM11, USB 2E8A:0009) no se ve en la Ubuntu; hace
     falta `usbipd-win`, que no está instalado. Que la placa no salga es de WSL (Eduardo: *«en la práctica solo nos
     afecta a nosotros»*); los `ttyS` vacíos, también en un Linux real (en Ubuntu, del 0 al 31). **Una mejora, no un
     fallo** (Eduardo: *«no es crítico pero hace la vida más fácil a los usuarios»*); en sus programas él enseña sólo
     `ttyUSB` y `ttyACM`, y duda si dejarlo opcional, *«por si aparecen otros puertos»*. **La regla** (Eduardo: *«si»*),
     sin opción: se ocultan sólo los `ttyS` que el kernel marca sin UART detrás (`/sys/class/tty/ttySN/type` a 0); lo
     demás sale (un `ttyS` de verdad, el `ttyAMA0` de una Raspberry, un `rfcomm`), los USB primero y con su nombre.
     Un caso a cubrir, el cable USB-TTL de Eduardo (a la UART de un micro): `ttyUSB` con un chip FTDI, CP210x, CH340 o
     PL2303; `ttyACM` con uno CDC-ACM (CH9102, o una Pico haciendo de adaptador). El suyo, un FTDI FT232R (USB 0403:6001;
     en Windows, el COM18, «USB Serial Port»): en Linux, `ttyUSB0`, y su nombre por USB, «FT232R USB UART».
- **El orden** (Eduardo: *«OK»*): primero lo que hace que el IDE arranque y ejecute en Linux —el 1, el 2 y el 3, con la
  regla de las rutas de `#919`—; después, el ZIP de Linux.
- **Hecho** (`9a957e2` de `toolchain`, `d069c1e` de `runtime` y el lanzador en BasicPlus; en el IDE, por ver con Eduardo):
  - El 1: la VM-Java quita la que no está antes de cargar AWT (`Asistencia`); el IDE, por el Toolkit (su ventana es un
    JFrame y, al cargarse la clase, AWT ya ha leído qué cargar): sigue sin ella, y lo dice (*«bpide: Assistive
    Technology not found: …: se sigue sin ella (la trae el paquete libatk-wrapper-java-jni)»*). **Probado:** el IDE
    arranca en la Ubuntu sin el `-D`; un programa con GUI en la VM-Java, también.
  - El 2: `bpide`, con su plantilla en `scripts/zip/` como la de `bp`; `montar-zip.sh` lo pone en el ZIP.
  - El 3 (y `#919`): la VM-C y el micro simulado, con el nombre de cada sistema (`IdePrefs.ejecutable`). Las rutas, con
    la regla B de Eduardo (*«B»*): las que da el PC son del PC; las de un programa BP, de la placa. Fuera de Windows, el
    `main` de la VM-C del PC marca las suyas —el programa, `--libdir` y `--basedir`— con `pc:` (`BPVM_FS_MARCA_PC`), y
    `fs_host.c` las usa tal cual. **Probado** en Linux: `bp run --c samples/hello.bp`, y la orden de «Run Window
    (VM-C)», a mano (sin ventana: es el 5).
  - El 4: el `Makefile`, fuera de Windows, `-D_GNU_SOURCE` y `-lpthread -lm`, y `make sim` sin `.exe`. **Probado:**
    `make` y `make sim` en Linux, sin avisos; y `make` en Windows.
  - El 8: sin escritorio (`XDG_CURRENT_DESKTOP` vacío) y si nadie lo ha dicho, el texto suavizado
    (`awt.useSystemAAFontSettings=on`; con escritorio, el que diga él); y la letra fija, `IdePrefs.letraFija`: Consolas
    si está, y si no, la Monospaced de Java (DejaVu Sans Mono). **Probado** en un banco, en Linux: el texto de una
    etiqueta, 163 colores (sin suavizar, 2).
  - El 9: las filas de la barra del panel de la placa, si no caben, siguen debajo (`FilaPartida`), y la barra de estado
    no pone ancho mínimo: el mínimo baja a 296 px en Linux y a 232 en Windows. El arranque, como siempre: el divisor, al
    ancho de la barra en una fila. **Probado** en un banco, en Windows y en Linux: de una fila a 200 px, ningún botón
    fuera. Y el IDE recuerda dónde se deja el divisor (Eduardo: *«si»*): al soltarlo se guarda (`IdePrefs.ladoIzquierdo`)
    y al arrancar sale ahí; si nunca se movió, el de siempre. **Probado** con el IDE entero (Eduardo, con la versión
    nueva: *«no puedo reducir la columna de la izquierda»*): el mínimo del lado izquierdo, 298 px en Linux y 234 en
    Windows; arrastrado con el ratón de X en WSLg (`Robot`), de 970 a 345; y recordado, con unas preferencias de prueba:
    arrastrado a 400, y el arranque siguiente, en 400 (en Linux y en Windows).
- **El 10, hecho** (4-dic, `e368b4e` de `toolchain`), con la regla: en `SerialPorts`, fuera los `ttyS` con `type` a 0;
  los USB primero, y cada grupo por su nombre y su número (purejavacomm los da al revés: `ttyS7`…`ttyS0`); sin
  `/sys/class/tty` (Windows), la lista tal cual. Cada USB, con el nombre de su aparato (el `product` de su carpeta de
  `/sys`, subiendo desde el `device` del terminal): en la lista del combo, «ttyUSB0 (FT232R USB UART)» (la lista se abre
  tan ancha como sus filas; el combo cerrado mide lo de siempre), y en lo que se le dice a la IA si pide uno que no hay.
  El puerto que se elige solo, en Linux, el primer USB. **Probado:** `PuertosSmoke` (nuevo: un `/sys` de mentira en una
  carpeta temporal), en Windows y en la Ubuntu de WSL; allí, con lo de verdad, los ocho `ttyS` con `type` 0: la lista,
  vacía. En Windows, la de siempre. Las pruebas del IDE que tocan el panel de la placa (`GuionSmoke`, contra el micro
  simulado), verdes. **Por ver con Eduardo:** la lista abierta, a ojo, y un USB de verdad (el FTDI por `usbipd`, o la
  Raspberry).
- **El 10, visto con Eduardo** (16-dic, con el IDE del ZIP de prueba en la Ubuntu 22.04 de WSL): sin nada, la lista,
  vacía (*«Los puertos salen vacios»*); con el FTDI pasado por `usbipd`, su puerto (*«Si, se ve el puerto»*).
  **Asomó**, al conectar (su usuario, `duardo`, no está en el grupo `dialout`, y `/dev/ttyUSB0` es `crw-rw---- root
  dialout`): el IDE dijo *«ttyUSB0 is busy: another program has it open (the IDE, connected to that board? a serial
  monitor?) [errno() == 13]»*. El 13 es `EACCES`, sin permiso, no ocupado: purejavacomm (1.0.5, visto con `javap`)
  reintenta abrir hasta el plazo y lanza siempre `PortInUseException`, con el errno sólo en su texto (`errno() == N`).
  Lo mismo con un `PcUART` en la VM-Java (*«está ocupado»*), mientras la VM-C da *«no se puede abrir»* y en su stderr
  *«sin permiso (¿el usuario está en el grupo dialout?)»*: las dos VMs, distintas. **Lo acordado** (Eduardo: *«OK»*):
  el IDE (y `bp placa`, y la IA), con el 13, que lo diga y qué hacer; la VM-Java decide por ese errno como la VM-C por
  el suyo (en Windows, como hoy: jtermios lo da todo por ocupado menos el 2); la documentación, con `dialout`; y lo
  visto al buscar el `bp.bat` del que habló Eduardo (*«Hay bp.bat pero nada para linux»*): en Linux, el aviso del
  servidor de la IA dice `bpide.bat --ia=…`, y la referencia §16 no nombra Linux. **Hecho** (16-dic, `1425e2e` de
  `toolchain`; en BasicPlus, `AGENTS.md` y la documentación): la VM-Java lee el errno del texto de purejavacomm
  (`PuertosPc.errnoAlAbrir`, pública para el IDE) y decide como la VM-C (`porQueNoAbre`): sin permiso, *«no se puede
  abrir»* y el aviso de `dialout` por el stderr; `ENOENT` o `ENOTDIR`, no existe; `EBUSY` o sin errno, como antes;
  otro, no se puede abrir, con su número. El IDE, con el 13: *«ttyUSB0: sin permiso para abrirlo: en Linux, tu usuario
  tiene que estar en el grupo dialout (sudo usermod -aG dialout $USER, y volver a entrar)»*; vale también para `bp
  placa` y para la IA. El aviso del servidor de la IA, con el lanzador de cada sistema (`IdePrefs.lanzadorDelIde`).
  **Asomó, al probarlo:** `bp placa ttyUSB0`, con el nombre de la lista del IDE, buscaba una placa en la red (*«is its
  WiFi on…?»*): `PlacaCli` toma por puerto serie también los `tty…` y los `rfcomm…` de Linux; su ayuda y `AGENTS.md`,
  con `ttyUSB0`. La documentación: la guía del IDE §1 y la referencia §14.5.1 (`dialout`) y §16 (Linux: `bp` y
  `ttyUSB0`). **Probado** en la Ubuntu, con el FTDI: sin el grupo, el IDE (Eduardo, con su captura) y `bp placa`
  (`ttyUSB0` y `/dev/ttyUSB0`) lo dicen, y un `PcUART` da lo mismo en las dos VMs; con el grupo (Eduardo: `sudo
  usermod -aG dialout duardo`; vale en una sesión nueva de WSL, sin reiniciarla), el IDE y `bp placa` abren el puerto
  y dicen que no contesta (no hay placa detrás), y las dos VMs lo abren; y el aviso de la IA, con `./bpide` (Eduardo,
  con su captura). En Windows, `UartPcPar` (COM40↔COM41), igual en las dos VMs, con «no existe» y «ocupado»; las
  pruebas de la VM-Java y del compilador, bien; y la red, **VERDE** (29 min, con los mismos SKIP que la de la tarde).
- **El 7, analizado** (4-dic, sin tocar código; **por decidir**): no es de Linux. En Windows, `bp run
  --placa=127.0.0.1:7399 samples/hello.bp` contra una VM-Java con la orden de `VmJavaRunner` (`--listen 7399
  --workdir <carpeta>`) da *«PUT_BEGIN: path escapa del workdir: /lib/Core.mod»*: el Run en la VM-Java como placa no
  va en ningún sistema (`#848` la arrancó; su prueba, el HELLO y el LIST: no un Run). La causa: tiene DOS raíces. El
  programa ve la de una placa —una ruta con `/`, en su flash (`flash/`, `#808`, con `/sys`, `/lib`, `/app` y
  `/data`)—, pero el cable (PUT, GET, LIST, STAT, DEL, RUN) va a su `--workdir` (`fs/`) y sólo admite rutas relativas
  (`ModuleManager.resolveInWorkdir`: `/lib/…` y `/app/…` son absolutas en Linux y se salen del workdir en Windows).
  Y su `STAT` sólo sabe de `path`: al de por nombre del Despliegue (`#466`) contesta INVALID_PARAM, y el IDE lo toma
  por «no lo tiene» y lo sube todo, la stdlib también, a `/lib`. Por lo mismo, lo que el programa escribe en `/data`
  no sale en el árbol del panel (el LIST es de `fs/`). Y el error llega como INTERNAL_ERROR (sólo un
  IllegalStateException da INVALID_PATH). **Propuesto:** una raíz, la de la placa: el cable, con las rutas de `/` en
  la flash, como el programa; el RUN, con la resolución de una placa (`/app/<proyecto>`, `/app`, `/lib`) y su stdlib
  detrás, como un pack (si el IDE trae otra, la sube a `/lib`, que va delante); y el `STAT` por nombre, con esa
  resolución. En la VM-Java, no en el IDE: un trato aparte en el IDE sería un gemelo (lo de `#463`).
- **El 7, decidido** (4-dic, Eduardo: *«En realidad hay que trabajar internamente con rutas relativas y un directorio
  de trabajo. Si en un programa BP la ruta dice '/sys' en realidad, internamente hay que sumar '.'»*): una raíz, el
  directorio de trabajo, y por dentro, rutas relativas a él: la `/sys` de un programa BP (y la del cable, que es la
  misma ruta de la placa) es, por dentro, `./sys`. Lo que falta de lo propuesto (el RUN con la resolución de una placa
  y el `STAT` por nombre) va encima de eso. **Por hacer**, en la VM-Java.
- **El 7, hecho** (4-dic, `26a063c` de `toolchain`), en la VM-Java: una ruta de la placa por el cable (`/lib/Core.mod`)
  va a la raíz por la misma traducción que la de un programa (`VirtualMachine.enFlash`: `./lib/Core.mod`); una
  relativa, al `--workdir`, como siempre (el Run local del IDE manda relativas); lo que se sale, `INVALID_PATH`.
  Encima, el `STAT` por nombre, con el orden de la placa: la carpeta `base`, el nombre, `/app`, `/lib` y, detrás, la
  stdlib de la VM, como el Stdlib.pack de una placa (`pack:Stdlib/X.mod`). Y el `RUN` de una ruta de la placa
  (`/app/<proyecto>/X.mod`), con su resolución (`ModuleManager.comoEnLaPlaca`): la carpeta del programa, su
  directorio de trabajo (como el Run local, `#808`); sus módulos, ahí, en `/app` y en `/lib` de la raíz y, detrás, la
  stdlib; el aviso de la sombra, con ese `/lib`. El panel (`VmJavaRunner`) la arranca con UNA carpeta,
  `~/.bpide-vmjava/flash`: su raíz, su workdir y su directorio de trabajo (antes, `fs/` y `flash/`). **Probado:** `bp
  run --placa` contra una VM-Java arrancada como la arranca el panel: `hello.bp` (Core, *«ya en la placa, idéntico
  [la placa lo tiene en pack:Stdlib/Core.mod]»*, y la salida, la del Run local), un proyecto (su `Util`, a
  `/app/<proyecto>/`, y reemplazado allí si es de una versión anterior) y un programa con `/data/x` y una ruta
  relativa; dos pruebas nuevas en `DebugServerTest` (el cable, a la raíz; el `STAT` por nombre, en su orden);
  Surefire (77 y 467), las pruebas de humo del IDE que arrancan la VM-Java y la red, VERDE.
- **Lo que asomó con el 7** (sin tocar; por ver con Eduardo):
  1. La VM-Java como placa se cierra al acabar el programa (`Main`: una ejecución por proceso): para el segundo Run
     desde el panel hay que arrancarla otra vez.
  2. Su `LIST` es el de una carpeta, no el de una placa (la VM-C da todo el FS, con las rutas enteras: `/app/X.mod`):
     el Despliegue sube siempre el principal y no borra huérfanos, y el árbol del panel sólo enseña `app`, `data`,
     `lib` y `sys`.
  3. En la VM-Java, `App.mainModulePath()`, `App.projectPath()` e `IO.pathAbsolute` dan rutas del PC; en una placa,
     de la placa.
  4. Un programa sin proyecto: su ruta relativa va a `/app` (como en el Run local); en una placa, a la raíz.
  Y el 5-dic (Eduardo, con el IDE en inglés, un programa que acaba en un error en la VM-Java como placa; de paso, sus
  trazas en español —«[DebugServer] cliente desconectado»—, que son de `#926`):
  5. La línea de la traza («in ThrowSinAtrapar.bp:26 (Main)») sale dos veces. Con un error, la VM-Java manda dos
     EXITED (la excepción plegada y el fin, como en el Run local: `#788`), y el camino de la placa
     (`AbstractBpvmBackend.run`) la escribe con cada uno; el del Run local (`TrazaDeLaVmLocal`), sólo con el primero.
     Una placa manda uno.
  6. Cada línea de la VM-Java como placa lleva otra en blanco detrás: `VmJavaRunner` acaba las suyas en «\n» y la
     consola pone el suyo. `#874` se lo quitó a `SimRunner` (y a `[vm-java ERROR]`), no a `VmJavaRunner`.
  7. El aviso del AOT sin arquitectura («I don't know the device's architecture…») sale antes de mirar si el programa
     tiene alguna `native`, y su explicación habla del micro simulado o de una placa: a la VM-Java, que nunca ejecuta
     código nativo, no le cuadra. Así desde V5 (H13, el hallazgo 40).
  **De lo que asomó, el 5 y el 6, hechos** el mismo día, con `#930` (`e3e91bf` de `toolchain`): la traza, una vez por
  Run, como en el Run local; y las líneas de `VmJavaRunner`, sin su «\n». Probado por el camino del panel (la VM-Java
  como placa, `ThrowSinAtrapar`): la traza una vez y ninguna línea en blanco; con el jar de antes, la misma prueba
  falla. El 7 de lo que asomó, por decidir. **El 1 y el 2, hechos** el 9-dic con `#865` (sus piezas 5 y 4,
  `ee5d714` de `toolchain`): la VM-Java como placa sigue tras el programa, y su `LIST` es el de la placa.
- **El 7 de lo que asomó, decidido y hecho** (9-dic; Eduardo, a la pregunta: *«Sin native, nada»*), `d6c77e2` de
  `toolchain`. Con `#923`, `bp run --sim` y `--placa` pasan por el mismo paso que el IDE, y con un programa sin
  ninguna `native` (`hello.bp`) el micro simulado decía que las `native` correrían interpretadas; una placa,
  «compilando…» y «sin funciones native…». Ahora el paso de la placa (`AotBuild.pasoDeLaPlaca`) mira primero si el
  programa tiene alguna (en un proyecto, cualquiera de sus fuentes), con la pregunta del emisor
  (`AotMain.tieneNative`); sin ninguna, no dice nada, en el IDE y en `bp`. Con alguna, lo de siempre: el aviso de la
  arquitectura incluido, y su explicación, también contra la VM-Java. **Probado:** en `AotDeBpSmoke` (30 de 30), un
  programa sin `native` no dice nada en la placa ARM ni en el micro simulado, y uno con la `native` en la librería
  del proyecto la encuentra y compila; con el jar de antes, las tres del silencio fallan. Y con `bp run --sim`,
  `hello.bp` sin nada del AOT y con la salida de antes, y `Bench.bp` con su aviso. La red (20:48 a 21:19), VERDE.
- **La red** (1-dic): VERDE salvo `test-cola`, cortada por su tope (`#918`); sola, PASS. El 4-dic, con el 7: VERDE.
- **El 3 y el 4 de lo que asomó, resueltos por `#981`** (11-dic, comprobado antes de verlo con Eduardo): la VM-Java
  haciendo de placa, arrancada como la arranca el panel (`--listen --placa`, la raíz en una carpeta vacía), y un
  programa suelto por `bp run --placa`: `App.projectPath()`, `/app`; `App.mainModulePath()`, `/app/Rutas921.mod`;
  `IO.pathAbsolute("x")`, `/app/x`; y lo que escribe con una relativa, en `/app` (no en la raíz). Lo mismo que en una
  placa (la S31, con `#981`: un programa suelto en `/app` escribe en `/app`). No queda nada que decidir de los dos.
- **El 6, hecho** (11-dic; Eduardo, a las preguntas: un ZIP para los dos sistemas, *«si»*; una Ubuntu 22.04 en WSL para
  compilar lo de Linux, *«hecho»*), `8185799` de `runtime`, `6fffb89` de `toolchain` y los scripts en BasicPlus:
  - **Un ZIP**, `Micro32-Suite-X.Y.zip`, sin `-win`: en `bin/`, los de Windows y, al lado, los de Linux (`bpvm-sim` y
    `bpgenvm-c`, de x86-64); cada sistema coge el suyo por el nombre, con `.exe` sólo en Windows (`IdePrefs.ejecutable`,
    `Bp.nombreDeLaVmC`), sin tocar el IDE. `montar-zip.sh` no monta una 8.5 sin `-win` (la 8.5 se publicó con él).
  - **Los de Linux, de la Ubuntu 22.04 de WSL** (`scripts/linux_bin.py`): un binario de Linux pide la glibc con que se
    compiló, o una posterior; compilados en la Ubuntu 26.04, pedían la 2.43, y en casi ninguna otra arrancaban. En la
    22.04 piden la 2.34; el tope que se mira, la 2.35 (Ubuntu 22.04, Debian 12 y posteriores). Se compilan las fuentes
    como están (`git stash create`), con SQLite en el simulado, como en Windows; sin LVGL: es el 5. `montar-zip.sh`
    los mete si son de x86-64, de esa glibc y de las fuentes de hoy (`fuente.txt`).
  - **Los permisos** (`scripts/zip_con_permisos.py`): el ZIP lo escribe Python, con los modos de Unix que `unzip` y los
    gestores de archivos ponen al descomprimir (`bp`, `bpide` y los dos de Linux, 755; lo demás, 644). Y un guardián:
    si falta un ejecutable de la lista, o un fichero empieza como uno de Unix (`#!` o ELF) y no está en ella, no hay
    ZIP. **Lo cazó en el primer montaje:** el `cp` del bash de Git, con `bin/bpvm-sim.exe` ya copiado, escribió el
    `bpvm-sim` de Linux DENTRO del `.exe` (la magia del `.exe` de Cygwin); sin él, el ZIP salía con los de Linux en el
    sitio de los de Windows. Ahora los copia `linux_bin.py --copiar`.
  - **La prueba de Linux, en `montar-zip.sh`:** el ZIP, en la 22.04, como lo usaría quien lo baja: `unzip`, los
    permisos, `bp run` con las dos VMs desde una carpeta sin `BpVM.cfg` y `bp test` de las pruebas de ejemplo.
  - La documentación: la guía del IDE (§1 y §13), en los dos idiomas (`./bpide`, `unzip` y la glibc); la guía para IA
    del ZIP (`bp` y `bpide --ia` en Linux); `PUBLICAR.md` (el paso de los de Linux, el nombre nuevo y los README de la
    9.0); y `rendimiento_versiones.py`, con el nombre nuevo desde la 9.0.
  - **Probado:** un ZIP de prueba (`MONTAR_ETIQUETA=v9-prueba`) con los guardianes de siempre en verde; por dentro, 917
    entradas, y en `bin/`, los `.exe` (PE) y los de Linux (ELF, 755). En la Ubuntu 22.04 (glibc 2.35) y en la 26.04
    (2.43): `unzip`, los permisos, `bp run` con las dos VMs y `bp test`, bien. El IDE de este ZIP en Linux, por ver con
    Eduardo, con el 10.
  - **Lo que asomó con el 6** (Eduardo, 11-dic: *«Lo de la Raspberry lo dejamos para V10. De momento lo probamos en el
    PC. […] Lo de la ruta muy larga OK.»*): 1) el `aot_SQLite.c` de `bpgenvm-c/build/sql`, del que salen los
    simulados del ZIP (los de los dos sistemas), era del 27-oct, de antes de `#931`, y nada lo regenera (el `Makefile`
    sólo avisa si falta); con el emisor de hoy cambian dos funciones que SQLite no llama, así que el simulado se
    portaba igual. Regenerado (no está en git). Una vez por versión, antes de las pruebas finales: **hecho** (abajo).
    2) Una ruta del PC que no cabe en la VM-C, cortada sin decirlo: **hecho** (abajo). 3) El ARM64 (la Raspberry de
    Eduardo), con un compilador cruzado y probado en ella: **a V10**, `#985`. 4) Asomó con el 2: el porqué de una
    carga que falla (el `fallo` del entry, `include/bpvm_entry.h`, de 256) se corta, sin decirlo, con una ruta de más
    de 166 bytes en inglés y 168 en español: *«no encuentro '…»*, sin el final. En el PC, la ruta va entera delante
    (la pone `test/main.c`); en la placa, el RUN del REPL manda sólo el porqué. **Hecho** (abajo).
- **El 2 de lo que asomó con el 6, hecho** (11-dic, `69d27a9` de `runtime`): el corte de verdad no estaba en
  `test/main.c` (allí, a los 1 096 bytes), sino en la VM, a los 255, y en los dos sistemas: el `.mod` y la carpeta de
  `--basedir` se guardan, absolutos y, fuera de Windows, con `pc:` delante, en búferes de 256 (`g_basedir` y
  `g_mainmod` de `fs_facade.c`, y el `resolved` del entry); con una más larga, el programa corría con otra carpeta, y
  del `.mod` decía que no lo encontraba. Ahora la VM-C lo dice y sale con 2, sin ejecutar nada, como con un argumento
  que no cabe (`#764`): `cli.rutaNoCabe`, *«la ruta no cabe: {0} ({1} bytes; el tope es {2})»*, con la ruta del PC
  (la absoluta, si se dio relativa) y su tope (255; fuera de Windows, 252, por la marca). `absoluta()` también lo
  dice (en Windows, `_fullpath` no da una de 260 o más). `--libdir`, como estaba: el montaje no la admite, y lo dice.
  Probado: `rutas_smoke`, el caso 6 (la carpeta de 255 bytes, entera; con 256, relativa y de 307 con la de donde se
  lanza, o el `.mod` de 256, sale con 2 y lo dice; con la VM-C de antes, los tres fallan), y en la Ubuntu 22.04, con
  la marca (252, entera; con 253, el tope es 252). La red, en verde (23 min; `rutas_smoke`, 35).
- **El 1 de lo que asomó con el 6, hecho** (11-dic, `702c4f9` de `runtime` y los scripts en BasicPlus): el puente de
  SQLite del simulado, una vez por versión. Eduardo, a la pregunta de cómo podía haber un SQLite desfasado (no es el
  motor, sino el C que escribe el compilador de las `function native` de `SQLite.bp`: el de las placas lo escribe el
  compilador al construir su pack, y `test-sqltexto` en cada vuelta; el del simulado era una copia guardada que nadie
  rehacía): *«yo veo sentido que se haga una vez por versión, antes de las pruebas finales. No es algo que toquemos
  normalmente»*, y *«OK, con el punto 3 incluido»* (que `montar-zip.sh` lo mire):
  - `make aot-sqlite` (en `bpgenvm-c`) lo escribe con el compilador de hoy, como `test-sqltexto` (sale igual), y lo
    cambia sólo si sale distinto; `make aot-sqlite-comprobar`, lo mismo sin cambiarlo. El `make sim` de cada día,
    como estaba; los dos «falta», con `make aot-sqlite` en vez de la orden de java.
  - `PUBLICAR.md`: el paso, en el del simulado, y el orden: la red → `make aot-sqlite` → `make sim LVGL=1 SQLITE=1` →
    `linux_bin.py` → montar el ZIP.
  - `montar-zip.sh` no monta si el puente no es el del compilador de hoy, si el simulado no lo lleva
    (`aot_SQLite_register`) o es anterior al puente, o si los de Linux salieron de otro (eso ya lo miraba
    `linux_bin.py`: la huella del puente va en su `fuente.txt`).
  - **Probado** con `montar-zip.sh`: para en los cuatro casos (el puente del 27-oct, uno regenerado después del
    simulado, un simulado sin SQLite, y los de Linux de otro puente), y con todo al día monta el ZIP de prueba entero
    (917 entradas; los dos simulados, con el puente; en la Ubuntu 22.04, bien). La red, en verde (23 min; lo mismo
    que la anterior, línea a línea).
- **El 4 de lo que asomó con el 6, hecho** (12-dic, `779ad23` de `runtime`; Eduardo, a que no se corte nunca, con 512:
  *«si»*): el porqué de una carga, entero. Mirado otra vez: en la placa, el «no encuentro» no sale (el RUN mira antes
  que el fichero exista y contesta «fichero no existe»); lo que se cortaba allí eran los demás mensajes de carga con
  la ruta, que se forman en el `load_error` de la VM y se copian al `fallo`, los dos de 256: el de un `.mod` que no
  cuadra con su cabecera, con una ruta de más de unos 165 bytes; el que añade el motivo de un módulo («no hay memoria
  del sistema…»), desde unos 110; el de 0 bytes, desde unos 220. Y en el PC, además, el «no encuentro», desde 166.
  - `BPVM_FALLO_MAX` (`bpvm.h`), 512: la ruta más larga (`BPVM_FS_PATH_MAX`, 256) y 256 para lo demás (lo más largo
    de hoy, con el nombre de módulo más largo, unos 220); como `link_error` (`#523`), entero, como en miVM. De él,
    `load_error` y `fallo`; lo que los copia ya iba con `sizeof` (el mensaje del RUN, el `det` de la carga, el motivo
    de un overlay), y el de `Overlay.load`, de 320 a `BPVM_FALLO_MAX + 128`. Un aserto de compilación en `bpvm.c`,
    en C99 puro, por si la ruta más larga crece (con 500, no compila).
  - El coste, en la pila: cada nivel lleva su copia del porqué. En el PC (`-fstack-usage`): `bpvm_repl_run`, de 1488
    a 2000 bytes, durante todo el programa (en la placa, en la tarea `vm`); la carga, 512 más mientras dura; y
    `Overlay.load`, en la tarea `run`, 1344 más mientras dura. La VM, 256 bytes más de `malloc`.
  - Probado: `test-loaderr` (la de `#421`), con cuatro casos nuevos: un `.mod` cortado por la mitad en una ruta de
    200 bytes y uno que no existe de 244, en los dos idiomas; comparan el `fallo` con el mensaje formado entero con
    la misma tabla y miran que pase de 255. Rojos con la VM-C de antes (los cuatro, cortados), verdes con ésta. Y a
    la red, donde no estaba desde que se hizo (16-ago). Compilan la Pico, la C3 y la Nucleo. La red, en verde (24
    min; sin ella en su lista: `test-loaderr`, aparte, como la corre la red, en verde).
  - En la Pico 2, con la imagen del 10-dic y con ésta: el ejemplo de `samples/overlay`, igual que en el PC, byte a
    byte; a la tarea `run` le sobran 7164 bytes de 16 KB (antes, 8496), y a `vm`, 7928 (antes, 8952): lo que crecen
    los marcos, casi al byte. Y un `MethodCall.mod` cortado, en una ruta de 205 bytes: el EXITED trae el porqué
    entero, 301 bytes («…does not match its header: truncated or from another version»); antes, 261, cortado en
    «its h».
  - **Asomó**: `Overlay.load` con una ruta de más de 255 bytes; la VM-C la corta sin decirlo (`read_bp_string`, en
    un búfer de 256), y la VM-Java la usa entera. Como `#980` con `IO.pathAbsolute`; abierta como `#987` (Eduardo,
    12-dic: *«OK»* a que las dos lancen el mismo error).
- **Queda:** nada (16-dic): el 10, visto con Eduardo, y lo que asomó al verlo, hechos (abajo). Y antes, el 5 (16-dic,
  abajo; y con él, que `montar-zip.sh` mire que los de Linux llevan LVGL, como mira los de Windows) y el IDE del ZIP
  nuevo (`./bpide`), visto con Eduardo el mismo día (Eduardo, 11-dic: *«Lo de ver el ZIP lo podemos hacer durante las
  pruebas finales»*) (lo que asomó con el 4 de lo que asomó con el 6, en `#987`, cerrada; lo de lo que asomó con el 7,
  todo hecho o resuelto: el 3 y el 4, por `#981`).
- **El 5, analizado** (16-dic; **decidido y hecho**, abajo): hoy los de Linux van sin LVGL, y un programa con GUI
  corre sin ventana y sin decirlo. Las dos Ubuntu de WSL, sin la SDL2. Dos maneras:
  - (A) Como en Windows: la SDL2 2.30.9, la del `SDL2.dll`, compilada de sus fuentes en la 22.04, en `bin/` junto a
    los binarios (`libSDL2-2.0.so.0`, que buscan a su lado). Así carga X11 sólo al abrir la ventana, y los binarios
    siguen pidiendo sólo la glibc: sin GUI, corren en cualquier Linux, como hoy.
  - (B) La de la distribución, que habría que instalar: sin ella, los dos binarios no arrancan, ni sin GUI.
  - Y en los dos sistemas, sin pantalla (por SSH, un servidor): LVGL no mira si la SDL abrió la ventana
    (`lv_sdl_window_create`), y el programa corre sin que se vea nada, con un aviso que no dice por qué («sin
    windowID»). La VM lo diría y pararía, con `--no-screen` en el mensaje.
  - Propuesta, la (A). Cambian el `Makefile`, `linux_bin.py` (que compila la SDL2 y mira que los dos la lleven: la
    otra mitad del 5), `zip_con_permisos.py`, `gui_display_sdl.c` y la documentación. Hace falta el OK para bajar
    `SDL2-2.30.9.tar.gz` (a `third_party`, fuera de git) y que Eduardo instale en la 22.04 las cabeceras de X11.
  - Eduardo, 16-dic: *«Cuando esté en casa»*: se decide entonces.
- **La (A), decidida** (16-dic, por la tarde; Eduardo: *«ok, descarga sdl2»*). Bajado `SDL2-2.30.9.tar.gz` de la
  release de la SDL en GitHub (`libsdl-org/SDL`, `release-2.30.9`) a `bpgenvm-c/third_party`, fuera de git: 7 681 555
  bytes, los que da GitHub (para las de 2024 no da la suma); SHA-256
  `24b574f71c87a763f50704bbb630cbe38298d544a1f890f099a4696b1d6beba4`. Sus 77 cabeceras, las del paquete de MinGW del
  `SDL2.dll` (difieren las dos que se generan al compilar). Falta que Eduardo instale en la 22.04 las cabeceras de X11
  (la parte de X11 de la lista de la SDL, su `docs/README-linux.md`); `cmake` y `pkg-config` no hacen falta: el fuente
  trae su `configure`.
  - **Visto al mirar el fuente:** LVGL pide a la SDL un renderer acelerado (`LV_SDL_ACCELERATED 1`, en
    `include/lv_conf.h`). En Windows es Direct3D; en Linux, sólo los de OpenGL: sin OpenGL al compilar la SDL, o en la
    máquina (WSL, SSH, una máquina virtual), `SDL_CreateRenderer` no da ninguno («Couldn't find matching render
    driver») y la ventana sale vacía. **Propuesto:** en Linux, el de software (`LV_SDL_ACCELERATED 0`, sólo allí). LVGL
    ya dibuja todo él; la SDL sólo copia la imagen a la ventana. Así no hace falta OpenGL, ni para compilar ni en la
    máquina. Windows, como está.
  - **Probado** (16-dic, por la tarde; Eduardo, *«prueba ahora»*, con las cabeceras de X11 ya instaladas): la SDL2,
    compilada en la 22.04 con su `configure`: el vídeo de X11, cargado al abrir la ventana; como acelerado, sólo el
    de OpenGL ES; y sólo pide la libc y la libm (la glibc 2.34). El `Makefile` de la VM-C, para Linux (sin commitear):
    `SDL2_DIR`, la carpeta de la SDL; su biblioteca, copiada junto al binario, que la busca a su lado (`$ORIGIN`). En
    Windows no cambia nada: con `LVGL=1`, `make -n` da lo mismo que antes. La VM-C de Linux con `LVGL=1`, sin avisos.
  - `GuiDemo`, en la ventana de WSLg: con el renderer acelerado de hoy, la ventana sale negra (Eduardo: *«solo sale
    el marco»*) y la VM avisa «sin windowID»: la 22.04 tiene OpenGL y EGL, pero no `libGLESv2`. Con el de software
    (cambiado sólo en la copia de la prueba), la ventana enseña el programa: sus píxeles, leídos de X11, son los de
    la captura de LVGL, 0 distintos de 153 600. Y la ventana sale a los 0,1 s con el programa y la stdlib en el disco
    de la Linux; desde `/mnt/c`, el disco de Windows visto desde WSL, a los 3-6 s.
  - **El de software en Linux, decidido** (Eduardo, 16-dic: *«OK, por software»*): `include/lv_conf.h`,
    `LV_SDL_ACCELERATED` a 1 sólo con `_WIN32`.
  - **Sin pantalla, mirado en la 22.04:** sin `DISPLAY` (por SSH, en un servidor), la VM-Java ya sigue sin ventana,
    como con `--no-screen` (sale 0), pero la VM-C se cuelga: la SDL no falla, cae sola en su vídeo «offscreen» (una
    ventana en memoria, que no se ve y nadie cierra) y `Gui.run()` espera para siempre (lo cortó el plazo, rc 124).
    Y con un `DISPLAY` que no contesta (`ssh -X` sin servidor X al otro lado; probado con `:99`), la VM-Java falla
    antes de imprimir nada: «fallo interno de la VM: java.awt.AWTError: Can't connect to X11 window server…» (sale
    3). No puede seguir sin ventana: Java decide si hay pantalla sólo por `DISPLAY` al arrancar, y su AWT, si no
    conecta, ya no arranca en esa JVM. **Decidido** (Eduardo, 16-dic): sin `DISPLAY`, *«Sin ventana, avisando»*: las
    dos VMs, como con `--no-screen`, con un aviso a su salida de errores (`gui.sinPantalla`, en `mensajes/Vm`); con un
    `DISPLAY` que no contesta, *«Error en Gui.Screen(), las dos»*: un `RuntimeError` atrapable,
    `gui.pantallaNoContesta` («GUI: la pantalla no contesta (DISPLAY=:99): para ejecutar sin ventana, --no-screen»),
    con su código, el 30014; como una placa cuyo panel no arranca (`#473`). La VM-C distingue los dos casos como Java:
    por `DISPLAY`.
  - **Hecho** (`d6e9f9b` en el runtime y `32236f6` en el toolchain): la VM-C, en `gui_display_sdl.c` (sin
    `DISPLAY`, la ventana de `--no-screen` y el aviso; si la SDL no abre la pantalla o elige un vídeo que no se ve
    —«offscreen», «dummy», «evdev»—, por debajo sin ventana, y el dato para el error) y en el builtin de
    `Gui.Screen()` (sólo el PC: `BPVM_LVGL`); la VM-Java, en `GuiBackend` (lo mira una vez, antes de tocar Swing; con
    la pantalla muerta, `start()` como sin pantalla) y en su `Gui.Screen()`. **Probado en la 22.04** (`GuiDemo` y una
    prueba que atrapa el error), las dos VMs con la misma salida: sin `DISPLAY`, el aviso y sin ventana, sale 0; con
    `DISPLAY=:99`, el error 30014 (sin atrapar, sale 1; atrapado, sigue, y `Gui.run()` vuelve en seguida); con
    `--no-screen`, como antes; y en la pantalla de WSLg, la ventana. En Windows, la VM-C con `LVGL=1`, sin avisos
    nuevos, y la ventana, como antes. **La red, en VERDE** (31 min), con los mismos SKIP que la de `#953`. Y en la
    22.04, la biblioteca de las ventanas del Java (`libawt_xawt.so`) va en el `openjdk-8-jre-headless`: con él, la
    VM-Java abre la ventana en la pantalla de WSLg.
  - **La segunda parte, hecha** (16-dic): `scripts/linux_bin.py` compila en la 22.04 la SDL2 de sus fuentes
    (`bpgenvm-c/third_party/SDL2-2.30.9.tar.gz`, con su SHA-256; si sale sin el vídeo de X11, para) y la VM-C y el
    micro simulado con `LVGL=1`; la `libSDL2-2.0.so.0`, sin los símbolos de depurar (1,9 MB), a su lado en `bin/`.
    `--comprobar`, además, que los dos la pidan y la busquen allí (`$ORIGIN`); `--probar-zip`, además, `GuiDemo` sin
    `DISPLAY` en las dos VMs. `montar-zip.sh`, con ella en la lista de `zip_con_permisos.py`. Y la documentación (GUI
    §18.4, §23.2 y el 30014 en §23.4; la guía del IDE, §1; `PUBLICAR.md`; el README de `third_party`). El puente de
    SQLite de los simulados era de antes de `#931`: rehecho (`make aot-sqlite`). **El ZIP de prueba**
    (`Micro32-Suite-v9-prueba.zip`), bien en Windows y en la 22.04; **y con Eduardo, en WSLg**, el IDE del ZIP: Run (la
    VM-Java), Run Window (la VM-C) y el micro simulado, con sus ventanas, enteras y respondiendo (Eduardo: *«Todo
    bien»*; el micro simulado, la primera vez, sin inicializar: lo normal en uno nuevo). **Asomó**: la ventana del
    micro simulado se llamaba «LVGL Simulator». Su título llevaba una raya (—), y en el locale «C», en el que corre la
    VM a propósito, Xlib no la pasa a UTF-8: la SDL no cambiaba el `_NET_WM_NAME`, el que enseñan los escritorios. Con
    un guion (Eduardo: *«Guion (-), en los dos»*), `8848396` de `runtime`.

#### ✅ `#920` — los samples del id del BME688 por SPI dan por hecho que el sensor está en la página alta: tras el de las medidas, leen otro registro y dicen FAIL (abierta el 29-nov · vista en el H3, con el contrato del SPI · Eduardo, 5-dic: *«#920 Si»* · **hecha y CERRADA el 5-dic**, `ef5e18ff`)

- **Lo que pasa:** en SPI la memoria del BME688 va en dos páginas, que elige el bit 4 de 0x73. `Bme688Spi.bp` (las medidas)
  cambia de página a cada registro y acaba en la baja; `Bme688SpiId.bp` (y sus versiones de la ESP32 y la Nucleo) lee 0xD0
  sin mirarla. Visto en la Pico 2: tras `Bme688Spi`, «chip_id = 185 (esperado 97)», FAIL; recién encendido, bien.
- **El arreglo propuesto:** antes de leer el id, la página alta (leer 0x73 y escribirlo con el bit 4 a 0), como ya hace el
  contrato del SPI (`samples/SpiContrato.bp`). Son tres samples de prueba de la placa.
- **Hecho** (5-dic, `ef5e18ff`): eso, en los tres (`Bme688SpiId`, `_Nucleo` y `_Esp32`), con el comentario de la
  cabecera al día (decía que el id no pedía cambiar de página). **Probado** en la Pico 2 con el BME688 y la imagen de
  hoy: las medidas, y tras ellas el sample de antes, «chip_id = 187», FAIL (el fallo, reproducido); el arreglado, 97,
  OK, dos veces seguidas y otra vez tras las medidas. Los de la Nucleo y la ESP32-S3, compilados; en su placa, con el
  resto del H3.

#### ✅ `#919` — la VM-C del PC en Linux: no compila tal cual (`CLOCK_MONOTONIC` sin `_GNU_SOURCE`, y sin `-lm`) y con una ruta absoluta del PC no encuentra el programa ni la stdlib (abierta el 28-nov, en el H5, al probar la UART del PC en la Ubuntu de WSL · **decidido** el 1-dic, la regla B de Eduardo: *«B»* · hecha con `#921` y **CERRADA** el mismo día, `d069c1e` de `runtime`)

- **Lo que pasó:** compilada en Linux (gcc 13, en WSL), `platform_pthread.c` no compila con `-std=c99`: glibc no declara
  `CLOCK_MONOTONIC` ni `CLOCK_REALTIME` sin `_POSIX_C_SOURCE` o `_GNU_SOURCE`; y el enlace pide `-lm` (en Windows, las
  funciones matemáticas vienen solas). Con `make CFLAGS_EXTRA=-D_GNU_SOURCE LDFLAGS="-lpthread -lm"`, sin tocar fuentes,
  compila y corre.
- **Y las rutas:** con `bpgenvm-c /mnt/c/…/X.mod`, «no encuentro '/mnt/c/…/X.mod' (buscado en el proyecto, tal cual, en
  /app, /lib y en la zona de packs)»; y con `--libdir=/mnt/c/…`, no encuentra la stdlib. Con rutas relativas, bien; y en
  Windows, `C:/…` va bien. Parece que una ruta que empieza por `/` se toma por una de la placa (por mirar en `fs_host.c`).
- **Por qué importa:** Eduardo, el 7-nov, de la UART del PC: *«serviría para VM que se ejecuten en Windows y Linux»*; y
  `bp` y el IDE le pasan rutas absolutas.
- **Por decidir:** lo de compilar es pequeño (`_POSIX_C_SOURCE` en `platform_pthread.c`, o `_GNU_SOURCE` en el `Makefile`
  fuera de Windows, y `-lm`); lo de las rutas pide una regla, por ejemplo que sea de la placa sólo lo que empieza por sus
  carpetas (`/app`, `/lib`, `/sys`…) y lo demás, del PC.
- **Decidido** (Eduardo, 1-dic, la regla «por quién la da»: *«B»*): las rutas que da el PC son del PC; las de un
  programa BP, de la placa. **Hecho** con `#921` (su punto 3; y lo de compilar, su punto 4).

#### ✅ `#918` — en la red, un sabotaje de `test-cola` salió con 127 y la prueba lo dio por no cazado; repetida, verde (abierta el 28-nov · la red de después del `case null` del H4 · el 127, esporádico: apuntado, con su rastro puesto · el 127, explicado el 5-dic: el sabotaje de la GUI SÍ arranca, y a veces rompe el montón de C (0xC0000374), que el bash da como 127 · el 124, el tope: la prueba ya no cabe en sus 300 s, ni sola —1-dic, 287 s— · **el 124, hecho el 7-dic: su tope en la red, 600 s** · **el 127: la (b), hecha el 7-dic, `4c916b1` de `runtime`, y no basta —con una sola pasada, 1 de 540 muere igual—; la (a), decidida el 9-dic, Eduardo: «Sí, la (a)»** · **hecha y CERRADA** el 9-dic, `c913bd5` de `runtime`)

- **Lo que pasó:** la red del 28-nov, VERDE salvo las pruebas de C, 116 de 117: «FAIL test-cola: el sabotaje
  --sabotaje-gui no se caza (salida 127)». Los quince sabotajes de antes, rojos como deben, con el mismo ejecutable
  (`build/test_cola.exe`).
- **Lo que dice el 127:** no es un veredicto (`test_cola.c` sólo devuelve 0, 1 o 2): el programa no llegó a correr.
  `timeout` da 127 cuando no puede lanzarlo, y en el bash de Git también sale 127 si al arrancar le falta una DLL. O sea,
  algo del entorno en ese momento, no de la cola.
- **Repetida enseguida** (`make test-cola`, sola): PASS, y sus veintiún sabotajes, rojos.
- **La clase:** esporádica, una vez (no se le conocen condiciones que la provoquen): se apunta; si vuelve, hay un problema
  de verdad y se busca. No se cierra por no repetirse.
- **El rastro, puesto** (el `Makefile` del runtime): la pasada buena y los sabotajes, menos el primero, tiraban su stderr
  (`2>/dev/null`), y con un 127 el porqué se perdía. Ahora lo guardan (`build/cola.err`, `build/cola_sabN.err`) y, si la
  prueba sale roja, enseña sus tres últimas líneas con la marca «FAIL», que es lo que la red (`compat.sh`) enseña de una
  prueba roja. Comprobado con un ejecutable que no existe: «FAIL     stderr: timeout: failed to run command
  './no_existe.exe': No such file or directory». Y `make test-cola`, con el cambio: PASS, con sus veintiún sabotajes rojos.
- **Otra vez, el 28-nov por la tarde** (la red del H5, que no toca la cola): ahora con salida **124**, el `timeout 240` de
  la red, ya en los sabotajes (la pasada buena, OK; los sabotajes 3 y 4, rojos como deben, y ahí se cortó). La red entera
  fue más lenta que nunca (20:55, frente a unos 13 minutos), con el equipo cargado: por mí (arranqué la Ubuntu de WSL y
  compilé `builtins.c` para ARM mientras corría) y por otros procesos (`wgc_renderer_host`, con mucha CPU). Sola,
  enseguida: PASS, con sus veintiún sabotajes rojos, pero en **4:54**, más que los 240 s del tope (lo de siempre, unos
  3:15). **Por mirar en la próxima red, con el equipo tranquilo:** lo que tarda sola y en la red; si no cabe en el tope
  sin carga, puede que sea la prueba la que ha crecido: los 3:15 son del 23-oct, y sus sabotajes 21 a 24 (`#762`,
  `#829`, `#830` y `#831`), de noviembre.
- **La red siguiente** (29-nov, la del SPI del H3, con el equipo tranquilo): VERDE, y las pruebas de C, 117 de 117: cupo.
  Un dato a favor de la carga; no la cierra (sigue en mirarlo, sola y en la red).
- **1-dic, otra vez 124** (la red de `#921`, lenta: 21:41): la pasada buena, OK; cortada en los sabotajes 3 y 4. Es el
  `timeout 300` que `compat.sh` le pone a `make test-cola` entero (la pasada buena lleva además el suyo, 240, del
  `Makefile`). **Sola, enseguida y con el equipo tranquilo:** PASS, con sus veintiún sabotajes rojos, en **287 s**; el
  28-nov, sola, 294. Ya no cabe con margen ni sin carga (13 s sobre 300): no es la carga, es que la prueba ha crecido
  (195 s el 23-oct; los sabotajes 21 a 24, de noviembre). **Por decidir:** subirle su tope en `compat.sh`, o partirla en
  dos (la pasada buena y los sabotajes). No se cierra hasta que quepa con margen.
- **3-dic, otra vez 124** (la red del H8.3: 22:28; mientras corría, yo compilaba fuentes de la Pico, de uno en uno,
  para medir la pila): la pasada buena, OK; cortada en los sabotajes 3 y 4, como el 1-dic. **Sola, enseguida:** PASS,
  con sus veintiún sabotajes rojos, en **266 s** (el 1-dic, 287): el H8.3 no la ha hecho más lenta, y sigue sin caber
  con margen. Sigue por decidir.
- **4-dic, otra vez 124** (la red del H9, la del arreglo de las cachés de la S31: 22:31; mientras corría, yo sólo leía
  código y documentación): la pasada buena, OK; cortada en los sabotajes, tras el 5. **Sola, enseguida:** PASS, con sus
  veintiún sabotajes rojos, en **269 s**. Igual que el 3-dic: sin carga cabe, pero sin margen. Sigue por decidir.
- **5-dic, otra vez 127, y ahora con su porqué** (la red de `#931`, a las 12:23): el mismo sabotaje que el 28-nov, el de
  la GUI (`--sabotaje-gui`). El rastro del 28-nov habló: el programa SÍ corrió —su stderr, 7 de sus 20 pasadas, la
  última tras una colecta— y murió sin una palabra y sin escribir su veredicto (el `.out`, vacío). **Reproducido** desde
  PowerShell, que da el código entero: 18 a la vez, 270 veces; 269, con su veredicto (salida 1), y una, muerta con
  **0xC0000374 (STATUS_HEAP_CORRUPTION)** y el `.out` vacío, como en la red; con 3 a la vez, 24 de 24 bien. O sea: el
  sabotaje hace lo que dice —dos runs tocan la GUI a la vez, «como antes»— y a veces rompe de verdad el montón de C;
  Windows mata el proceso, y el bash de Git da 127 a un código de Windows que no sabe traducir. No es la VM ni el
  entorno: es la receta, que sólo da este sabotaje por cazado si el programa llega a escribir su veredicto. **Por
  decidir** (Eduardo): (a) que la receta acepte esa muerte, como ya aceptan otros sabotajes su salida de 128 o más —con
  cuidado: 127 es también «no se pudo lanzar», y eso lo dice su stderr—; (b) que la prueba pare en la primera pasada con
  un builtin fuera del run 0 (una en vez de veinte: menos ocasiones de romper); o las dos. El 124, aparte, sigue igual.
- **6-dic, otra vez 124** (la red del sonido de la S31, a las 10:23; mientras corría, yo sólo leía): la pasada buena,
  OK; cortada en los sabotajes 3 a 5. **Sola, enseguida:** PASS, con sus veintiún sabotajes rojos, en **290 s**: sin
  carga cabe, con 10 s de margen. Sigue por decidir.
- **6-dic, otra vez 124** (la red de los pines de la S31, a las 11:06: 22:50; mientras corría, yo probaba el I²C en la
  placa y escribía la referencia): la pasada buena, OK; cortada en los sabotajes 3 a 5, como la de las 10:23. **Sola,
  enseguida:** PASS, con sus veintiún sabotajes rojos, en **295 s**: 5 s de margen. Sigue por decidir.
- **Decidido** (7-dic, noche; Eduardo: *«1) y 2) si»*): el 124, subirle el tope sólo a ella; el 127, la (b), que el
  sabotaje de la GUI pare en la primera pasada que lo caza.
- **Hecho:** en `compat.sh`, el tope de `test-cola`, 600 s; las demás pruebas de C, en sus 300. En `test_cola.c`
  (`gui_dos_runs`, `4c916b1` de `runtime`): con el sabotaje, sale en cuanto una pasada encuentra un builtin de la GUI
  fuera del run 0, y el informe dice las pasadas hechas; sin él, las veinte, como antes.
- **En la red** (7-dic, a las 18:48, la de `#941`): VERDE entera, y `test-cola`, dentro de su tope nuevo (acabó a las
  18:58:51; el grupo B iba por la prueba 100 de 118 a las 18:53:51). El sabotaje de la GUI, cazado en su primera
  pasada: «SABOTEADO: 0 de 1 bien».
- **Y la (b) no basta** (7-dic, medido como el 5-dic: el sabotaje de la GUI, 18 a la vez, 30 rondas): 539 de 540 con su
  veredicto, y uno muerto con 0xC0000374, sin veredicto, en su única pasada, tras una colecta. El 5-dic, con veinte
  pasadas, 1 de 270. Con un caso en cada lado no se sabe cuánto baja, pero no desaparece: el montón se rompe ya en la
  primera pasada. **Lo que queda, la (a)** (por decidir, Eduardo): que la receta dé el sabotaje por cazado si el
  proceso muere así; 127 es también «no se pudo lanzar», y eso lo distingue su stderr (el programa corrió si hay
  líneas de la VM).
- **Decidido** (Eduardo, 9-dic: *«Sí, la (a)»*): la receta da el sabotaje de la GUI por cazado si el programa corrió
  (su stderr tiene líneas de la VM) y murió sin veredicto; si no llegó a correr, sigue siendo un fallo.
- **Hecha la (a)** (9-dic, `c913bd5` de `runtime`, el `Makefile`): el sabotaje de la GUI, cazado también si su stderr
  dice que se enlazó («[bpvm] enlace:», que la VM escribe al empezar) y salió con 127, o con 128 o más. Sin esa línea
  (no llegó a correr), con salida 1 sin veredicto, con el plazo (124) o con 0, sigue siendo un fallo.
- **Visto:** la regla, con su texto del `Makefile` (sacado con `awk`, con sus `$$`) y un `test_cola` falso, en siete
  casos, bien; con el `Makefile` de antes, las dos muertes tras enlazarse salían FAIL, y los demás casos, igual. Las dos
  muertes de verdad (la del 5-dic y la del 7-dic, con 0xC0000374 y el `.out` vacío) tienen esa línea en su stderr, la
  8: las habría dado por cazadas. `make test-cola`, entera: PASS, con sus veintiún sabotajes rojos (esta vez, el de la
  GUI con su veredicto).

#### ✅ `#912` — los resultados de ejecutar (la IA) mezclan lo que imprime el programa con lo de compilar, subir y ejecutar (abierta el 25-nov · de la prueba final · hecha y **CERRADA** el mismo día, `f0f2ec5` de `toolchain`)

- La IA tenía que buscar en la `salida` de la consola lo que imprimió su programa. **Hecho** (Eduardo: *«4) si»*): `imprime`, sólo lo
  que imprime el programa, tal cual, en `ejecutar`, `ejecutar_placa`, `ejecutar_ventana` (las dos salidas de la VM-C se leen aparte: lo
  suyo va por la de errores) y `placa_ejecutar`; `salida` sigue siendo lo que se ve. Si no llegó a ejecutarse, no está. **Probado** por
  los comandos, con el IDE sin ventana: un programa que acaba bien, uno que falla y uno que no compila, en el PC, en la ventana de la
  VM-C, en el micro simulado y en la P4. `SubidaSmoke`.

#### ✅ `#893` — la guía para IA que el IDE deja en una carpeta no se pone al día: se queda la de la primera vez (abierta el 25-nov · vista en la carpeta de pruebas: la del 23 no sabía de packs ni de guiones · hecha el mismo día)

- El IDE la escribe si falta y no la vuelve a tocar (`GuiaIa.dejaEn`): con un IDE nuevo, o con la instalación en otra carpeta
  (lleva sus rutas), la IA leía la de antes.
- **Hecho** (Eduardo: *«hacemos todo lo que propones»*): lleva al final una marca con la huella de su texto; la que dejó otro IDE
  y nadie ha cambiado se pone al día al encender el servidor; una cambiada, o sin la marca, no se toca, y se dice.
  `GuiaIaSmoke`. La guía del IDE (§13).
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*).

#### ✅ `#870` — la entrada del programa (`IO.prompt`): en el PC, un diálogo en la pantalla de Eduardo aunque lo lance la IA; en la placa, vacío y sin preguntar a nadie (abierta el 23-nov · el análisis del H2.4)

- **Lo que pasa:** con la VM del PC, el IDE contesta cada `PROMPT_REQUEST` con un diálogo (`PromptDialog`, en
  `FrmMain.runOnVmRemote`) y el programa espera, también si lo lanzó la IA: le sale a Eduardo, y la IA no puede contestar.
  En la placa (y en el micro simulado), el panel no pone quien atienda (`setPromptHandler`), y el `BpvmClient` contesta
  vacío (`{}`, «PROMPT_REQUEST sin handler; respondiendo vacío»): el programa sigue con la respuesta vacía, también
  lanzado desde la ventana.
- **Decidido (Eduardo, 23-nov): contesta quien lo lanzó** (*«Contesta quien lo lanzó»*): desde la ventana, el diálogo,
  también en la placa; desde la IA, el resultado dice «el programa pide un dato: …» (lo que pide), y la IA lo contesta
  con un comando.
- **Cuándo:** con la segunda fase del H2.4, o antes, si en el H1 hace falta.
- **Hecho (25-nov; Eduardo: *«hacemos todo lo que propones»*):** lanzado por su nombre (la IA, un guion), el comando acaba donde el
  programa pide (`pide`: su título y sus campos), y `responder` le da los valores y devuelve cómo sigue: el fin, otra
  parada (depurando) u otros datos. Desde la ventana o la consola, el formulario de siempre. En un guion, los da la línea
  siguiente; si no es `responder`, el guion para y lo dice. En la placa no hay nada que hacer: la VM-C no tiene
  `IO.prompt` (lanza un error atrapable, y está dicho); lo de «contesta vacío» era sólo del cliente. Probado con el IDE sin
  ventana: dos peticiones seguidas, un JSON mal escrito, pararlo mientras espera, un guion con y sin `responder`, y
  depurando.
- **Hecho cuando:** un programa con `IO.prompt`, lanzado desde la ventana, pregunta con el diálogo; lanzado por la IA, su
  resultado dice qué pide y la IA lo contesta.
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*).

#### ✅ `#869` (y `#878`, la misma) — el IDE presenta a la placa con un nombre puesto a mano: el micro simulado, como «bpvm-java v1»; cualquier placa por serie, como «bpvm-pico» (abierta el 22-nov · la tercera prueba de verdad del H2.3: la IA tuvo que mirar qué proceso atendía el puerto para saber que era la VM-C)

- **Lo visto:** conectado al micro simulado, el resultado de conectar dice «bpvm-java v1 @ 127.0.0.1:5099»; la IA lo
  comprobó por su cuenta («Comprobé que quien atiende ese puerto (127.0.0.1:5099) es `bpvm-sim.exe`»).
- **Lo que pasa:** cada placa dice quién es en su `HELLO_REPLY` (`serverName`: `bpvm-pico`, `bpvm-esp32p4`,
  `bpvm-esp32c3`…, `bpvm-stm32`, `bpvm-sim`; la VM Java, `bpvm-java`), y el `BpvmClient` sólo se queda con el
  `serverBuild`. El saludo que enseña el IDE lo pone cada backend a mano (`helloLabel`): el de TCP, «bpvm-java v1»; el de
  serie, «bpvm-pico wire-v1» (también con la P4, la S3 o una STM32); el de red, «bpvm wire-v1». El nombre del backend
  (`displayName`) ya se arregló así una vez («quien construye el backend sabe a cuál se conecta»); éste quedó.
- **Lo mismo de fondo, en el log:** el backend de TCP da por hecho que al otro lado está la VM Java: «Log» contesta
  «LOG_DUMP no soportado en VM Java (solo placa)» sin preguntar, y «Clr Log», «clearLog no soportado»; el micro
  simulado (el REPL de la VM-C) sí atiende `LOG_DUMP` y `LOG_CLEAR`.
- **Propuesto:** el saludo, con el `serverName` del `HELLO_REPLY` (sin él, el de ahora); y el Log y el Clr Log por TCP,
  preguntando al otro lado como por serie (`logDump`, `logClear`): lo que no lo atienda, que lo diga él.
- **Hecho cuando:** conectado al micro simulado, el IDE dice «bpvm-sim»; a la P4 por serie, «bpvm-esp32p4»; y el Log y
  el Clr Log del micro simulado funcionan (con la VM Java, el error que dé ella).
- **Decidido (Eduardo, 22-nov): después** (*«Cierra el H2.3; #869 después»*).
- **Hecho (25-nov; Eduardo: *«hacemos todo lo que propones»*), con `#878`:** el saludo, con el nombre que da el otro lado en su
  HELLO (`bpvm-sim`, `bpvm-esp32c5`, `bpvm-esp32p4`, `bpvm-stm32`, `bpvm-java`; visto en los cinco, con el IDE sin ventana), y por
  la red, dicho; el Log y el Clr Log por TCP se le preguntan al otro lado: el micro simulado los atiende, y la VM Java dice
  que no los tiene.
- **Visto otra vez** (23-nov, la prueba de la IA del H1.3, su punto 4): «conectado a 127.0.0.1:5099 — bpvm-java v1», y la
  IA tuvo que mirar qué proceso escuchaba en el 5099 para saber que era la VM-C.
- **CERRADA el 27-nov:** vista por Eduardo con el ZIP de prueba de la V8.5 (*«Las pruebas OK»*).

#### ✅ `#868` — refrescar la placa justo después de un Run on Device: «la placa está ocupada ejecutando un programa (… parar)», y no lo está (abierta el 22-nov · salió en la batería de después de `#867`: una vez de cuatro, en la prueba del servidor MCP · **CERRADA el mismo día**, `f1a42b8` en `toolchain`)

- **Lo visto:** en la prueba del servidor MCP (por HTTP, con el micro simulado), `placa_refrescar` justo detrás de
  `ejecutar_placa` contestó, una vez de cuatro, «la placa está ocupada ejecutando un programa (para recuperar el
  control, parar)», con el programa ya acabado.
- **Medido** (la ventana sin enseñar, el micro simulado; 20 vueltas de `ejecutar_placa` y en seguida
  `placa_refrescar`): 15 de 20 «ocupada»; con 1,5 s de espera entre los dos, 0 de 20. El desplazamiento prueba la causa.
- **Lo que pasa:** al acabar un Run on Device, el IDE avisaba del fin —lo que espera el comando `ejecutar_placa`: la IA
  sigue— y DESPUÉS lanzaba su propio refresco del árbol (`uploadAndRun` → `onRefresh`). El `placa_refrescar` de la IA se
  cruzaba con ese LIST, y la placa (el REPL de la VM-C) contesta BUSY a un listado con otro en curso («ya hay un listado
  en curso»; con un programa en marcha, en cambio, los LIST troceados sí se atienden, `#495`). Y el IDE traducía TODO
  BUSY por «ocupada ejecutando un programa (… parar)» (`#256`): a la IA la mandaba a parar un programa que no existía.
- **Hecho** (`f1a42b8` en `toolchain`): el fin del run, después del refresco (`refresca().whenComplete(…)`, como
  subir y borrar, IDE-7); el BUSY, con el motivo que da la placa, en la consola, en el estado y en el resultado del
  comando («la placa está ocupada: ya hay un listado en curso (si es un programa en marcha, «parar» lo para; si no, basta
  con repetirlo)»); y en las instrucciones para la IA, «con la placa, una herramienta cada vez».
- **Probado:** 20 de 20 sin espera (antes, 15 «ocupada»); con un programa en marcha, `placa_info` dice «ejecución en
  curso: sólo HELLO, KILL, RESET, STAT y GET/LIST troceados», `placa_refrescar` va y `parar` lo para (código 130). La
  batería de siempre, igual.
- **Lo que queda a la vista, sin decidir (Eduardo):** dos órdenes A LA VEZ a la placa siguen chocando —dos refrescos
  simultáneos, la mitad de las veces—, porque el IDE manda cada acción desde su hilo y la placa atiende un listado o una
  transferencia cada vez. Ahora el que pierde lo sabe («… basta con repetirlo»), y a la IA se le pide una cada vez; que
  el IDE las pusiera en fila sería el arreglo de fondo, pero cambia cómo conviven el programa en marcha y su «parar».

#### ✅ `#867` — el IDE no encuentra la stdlib si se lanza desde una carpeta sin `BpVM.cfg` y el fuente está fuera de la instalación: «no se puede llamar a 'strlen'» (abierta el 22-nov · salió en la prueba de Claude Code del H2.3, en la consola de Eduardo · **CERRADA el mismo día**, `0651fc0` en `toolchain`; Eduardo: *«Ahora»*)

- **Lo visto:** el `Hola.bp` de la IA, en `C:\tmp\prueba_Ia`, compiló con «no se localizó .bp ni .bpi para import 'Core';
  se omitirá» y `classes=0` («Hola» no usa la stdlib, y pasó).
- **Reproducido** (la ventana sin enseñar, un fuente fuera del repo que usa `strlen` y `parseInt`): lanzado desde la raíz
  del repo, compila y ejecuta; lanzado desde una carpeta sin `BpVM.cfg`, «no se puede llamar a 'strlen'» y «… a
  'parseInt'» — un error que no dice la causa.
- **Lo que pasa:** el compilador, que corre DENTRO del IDE, busca el `BpVM.cfg` (y con él la stdlib) en la carpeta desde
  la que se lanzó el IDE y subiendo desde el fuente (`Main.Ctx.autodiscoverFromSource`); el IDE, para la VM del PC, lo
  mismo (`resolveStdlibDir`: junto al fuente, el proyecto, la carpeta de trabajo). Ninguno mira junto al IDE. Con el ZIP
  abierto con doble clic funciona (arranca en su carpeta); desde un acceso directo o una terminal en otra carpeta, no. Los
  packs, en cambio, sí se los pasa el IDE al compilador (`setPacksDir`, H10.4).
- **Hecho cuando:** el IDE, si ni el fuente, ni el proyecto, ni la carpeta desde la que se lanzó tienen un `BpVM.cfg`,
  compila y ejecuta con la stdlib de la propia instalación (el `BpVM.cfg` junto al jar, o subiendo desde él); sin pisar
  nunca la de un fuente que tenga la suya (`#467`).
- **Hecho** (`0651fc0` en `toolchain`): el compilador tiene un respaldo del HOSPEDADOR (`Main.setCfgDelHospedador`), que
  sólo se usa si no aparece ningún cfg, y que se retira si aparece después (el constructor de `Ctx` sólo mira la carpeta
  de arranque; `compileFile` sube luego desde el fuente): sus carpetas no se quedan delante de las del cfg del fuente.
  El IDE se lo da al arrancar (`IdePrefs.cfgDeLaInstalacion`: el `BpVM.cfg` junto al jar o subiendo desde él; sin él,
  `bpstdlib/` y `bpdevices/` junto al jar), y lo usan también la VM del PC, lo que se sube a la placa, la VM Java del
  panel y el aviso de los packs (`IdePrefs.cfgPara`). El compilador por línea de órdenes no cambia (no lo pone).
- **Probado** (la ventana sin enseñar, lanzada desde una carpeta sin cfg): el fuente de fuera con `strlen` y `parseInt`
  compila y ejecuta (4 y 42); un proyecto, igual (8 y 100); y un fuente con SU cfg (una stdlib mínima con `Marca.mod`)
  usa la suya: `Marca` sí y `Json` no, como antes del cambio. Desde la raíz del repo, la batería de siempre, igual.
- **Visto en la máquina de Eduardo** (22-nov, la consola de la segunda prueba de verdad del H2.3, con el fuente en la
  misma carpeta, `C:\tmp\prueba_Ia`): «interfaz de 'Core' desde Core.mod» y `classes=19`, donde la primera vez salió
  «no se localizó … 'Core'» y `classes=0`. Y al subir, el `Core.mod` de esa stdlib, idéntico al del `Stdlib.pack` de la
  Pico 2 (crc `69CD983A`): no se sube.

#### ✅ `#866` — cerrar una pestaña del editor con su «×» tira lo que no se ha guardado, sin preguntar (abierta el 22-nov · salió al repasar las acciones que quedaban sin comando, H2.2 · **CERRADA el mismo día**, `0038e24` en `toolchain`, con la tanda (a) del H2.3; probado por Eduardo: *«OK, todo funciona»*)

- **Lo que hay:** `closeTabAt` quita la pestaña sin mirar nada: el IDE no lleva la cuenta de qué pestañas tienen
  cambios sin guardar (no hay marca de «modificado»). Una edición sin guardar se pierde con un clic.
- **Por eso no tiene comando:** cerrar una pestaña, llamado por su nombre, dejaría a la IA tirar trabajo (la regla de
  `#728`: nunca tirar trabajo sin guardar).
- **Hecho cuando:** el IDE sabe qué pestañas tienen cambios (y lo enseña: el título con su marca), la «×» pregunta
  antes de tirarlos, y cerrar pestaña, si se quiere, tiene su comando, que con cambios sin guardar no cierra y lo dice.
- **Hecho, con la tanda (a) del H2.3** (`0038e24` en `toolchain`): las pestañas lo saben y lo enseñan («*»), la «×» con
  cambios pregunta, y salir (Exit y cerrar la ventana) también; probado por Eduardo en el IDE. El comando de cerrar
  pestaña, sin hacer: no lo pide nadie aún (si llega, con cambios sin guardar no cierra y lo dice).

#### ✅ `#865` — Run on Device contra la VM Java del panel no funciona: «PUT: path escapa del workdir: /lib/Machine.mod» (abierta el 22-nov, en el H2.2 · Eduardo, con su captura: *«Hay algún problema con VM-Java (quizás no hay partición?)»* · **fuera del H2** el 7-dic, al cerrarlo: *«#865 fuera de H2, no tiene que ver nada con la IA»*; una suelta, **pendiente** · **en parte, hecha** el 4-dic con el 7 de `#921` · **hecha y CERRADA** el 9-dic, `ee5d714` de `toolchain`)

- **Lo visto:** con «VM Java (TCP v1)» conectada desde el panel (su «Arrancar», `#848`), el Run on Device de `Bench`
  acaba en «VM error [INTERNAL_ERROR]: PUT: path escapa del workdir: /lib/Machine.mod». **Reproducido** con la ventana sin
  enseñar: falla CUALQUIER programa, también uno sin imports (el `PUT_BEGIN` de `/lib/Core.mod`).
- **Lo que pasa:** el Run on Device habla a la VM Java como a una placa, que es lo que dice el protocolo
  (`BPVM_WIRE_PROTOCOL.md`): rutas de placa (`/app/…`, `/lib/…`) y, por cada dependencia, el STAT por nombre (`#466`:
  «¿tienes `Core.mod`, donde sea?», que la placa resuelve con su orden de búsqueda). La VM Java (`DebugServer`) no: su
  STAT sólo acepta `path` (al de por nombre contesta un error, que el IDE lee como «no lo tiene»), y resuelve toda ruta
  dentro de su carpeta de trabajo, así que `/lib/Core.mod` cae en la raíz del disco («escapa»). No es de `#848`: la
  opción «VM Java (TCP v1)» ya estaba; `#848` la deja a un clic.
- **Decidido (Eduardo, 22-nov): la VM Java como placa, completa** (*«Placa completa, 1 a 5»*), y para después de
  las acciones del IDE (*«apúntalo y terminamos con las acciones del IDE»*). Fuera de la V8.5: *«Para v9»* (25-nov). Las
  cinco piezas, con lo que se vio del código:
  1. **Rutas de placa** (`/app`, `/lib`, `/sys`) dentro de su carpeta: todas las órdenes de ficheros pasan por
     `DebugServer.workdirPath` → `ModuleManager.resolveInWorkdir`, que en Windows resuelve `/lib/x` contra la raíz
     del disco. Una ruta con `/` delante, desde la raíz de la carpeta.
  2. **El STAT por nombre** (`name`, `base`, `crc`): hoy `sendStatReply` sólo lee `path` (al otro, INVALID_PARAM).
     Resolverlo con el orden de la placa (`base` → literal → `/app` → `/lib` → su stdlib) y contestar con `path` (la
     stdlib, como `/lib/X.mod`, que es donde la pondría la placa), `magic`, `gen`, `ifaceCrc` y `crc`.
  3. **`/lib` en su orden de búsqueda** de módulos, delante de su stdlib (lo que se sube a `/lib` manda, como en la
     placa): mirar el del `ModuleManager` (el `path` tal cual, los `modulePaths`, el `stdlibDir`).
  4. **El LIST de la placa**: hoy devuelve los hijos de UN directorio con su nombre a secas; la placa, en el `LIST`
     de `/` (y su `LIST_PART`), todo, con la ruta entera (`/app/Hello.mod`). El árbol del panel se arma con eso.
  5. **Varios programas seguidos**: el modo servidor de `Main` crea UNA vez la VM, el cargador, el controlador y el
     `DebugServer`; espera UN RUN (`runModuleRequest`, un `CompletableFuture` de un solo uso: el segundo RUN contesta
     BUSY «ya se ejecutó un módulo en este proceso»), ejecuta, manda el EXITED, **cierra el servidor y el proceso
     acaba**. El Run del IDE lo usa así (una VM por Run), y la red, sin servidor. Para la placa: un bucle, con un
     interruptor que sólo pone el «Arrancar» del panel (`VmJavaRunner`): cada RUN, una VM y un cargador NUEVOS (la
     misma configuración, carpeta y flash), y el servidor apuntando al nuevo (`DebugServer.vm` es `final`; la salida
     del programa —`setProgramOut`— y el `setPromptSender` se ponen en el `accept`); la sesión (`activeSession`) y el
     RUN, rearmados al acabar; sin cerrar el servidor.
- **Hecho cuando:** un Run on Device contra la VM Java del panel ejecuta un programa con imports de la stdlib, y otro
  detrás sin reiniciarla; el árbol del panel enseña su FS como el de una placa; y la red, igual (cambia la VM de
  referencia).
- **En parte, hecha** (4-dic, con el 7 de `#921`, `26a063c` de `toolchain`: «la VM-Java como placa, con UNA raíz;
  encima, el STAT por nombre y el RUN de una ruta de la placa»): las piezas 1 y 2, y el RUN de `/app/…`. Por ver, las
  otras: el 3 (`/lib` delante de su stdlib), el 4 (el LIST de la placa) y el 5 (varios programas seguidos: hoy, la
  VM-Java del panel acaba con el programa). Anotado el 8-dic, al contar los pendientes: la ficha no lo decía.
- **Hecha** (9-dic, `ee5d714` de `toolchain`; la elegí yo, con Eduardo en remoto: *«continuamos por los pendientes que
  creas mas convenientes»*), las tres que faltaban:
  - **El 3** ya estaba con el 7 de `#921` (el `/lib` de la raíz, delante de la stdlib, al ejecutar una ruta de la
    placa). Faltaba verlo: con un `Saludo` en `/lib` y otro distinto en la stdlib, gana el de `/lib`; sin él, el de la
    stdlib.
  - **El 4**, el LIST de la placa (`repl_list`): el FS entero desde la raíz, a lo ancho, sólo los ficheros, con su ruta
    de la placa (los de la raíz, a secas), sin la carpeta `sd` (`#967`); el `path`, sin mirar; troceado, una parte por
    carpeta con ficheros. El protocolo (§6.2 y sus ejemplos), al día.
  - **El 5**, `--placa`, que sólo pone el «Arrancar» del panel (`VmJavaRunner`): un programa tras otro, cada uno en una
    VM nueva —la misma configuración, carpeta y flash— que `Main` da al servidor al acabar el anterior, antes de su
    EXITED (`DebugServer.siguientePrograma`). La salida va al mismo cliente; el reloj es el de la anterior
    (`VirtualMachine.sigueDe`); el RUN se rearma; los puntos de parada siguen. Un fallo de Java en un programa no tumba
    la VM. Sin `--placa`, como siempre: el Run del IDE, una VM por Run; la red, sin servidor.
  - **Lo que el bucle sacó:** el KILL sin programa contesta `NO_SESSION` «no hay programa en ejecución», como las
    placas (antes, `KILL_REPLY`, y la VM quedaba marcada: el programa siguiente moría al empezar); la sesión acaba con
    el EXITED aunque el cliente se haya ido (si no, la VM se quedaba ocupada), y antes de mandarlo; y al acabar cada
    programa, sus conexiones de red, cerradas, como la placa (`n_fin_de_run`): hasta hoy, las cerraba el fin del
    proceso.
- **Visto** (9-dic): tres pruebas nuevas en `DebugServerTest` (el LIST, otro programa detrás y la sesión sin cliente);
  las 91 de la VM-Java y las 472 del compilador, bien. A mano, `bp run --placa` contra la VM-Java con `--placa`:
  `CoreRefs` (Core, de su stdlib), `ThreadPrint` y `ArgDemo`, uno tras otro sin reiniciarla, con la misma salida que la
  VM-Java y la VM-C directas; `bp placa … stop` sin programa, `NO_SESSION`; `bp placa … ls`, `/app/CoreRefs.mod` y
  `/app/ThreadPrint.mod`; el humo del panel (`VmJavaRunnerSmoke`), bien. La red (07:21 a 07:44), VERDE: la paridad,
  232; MOD8, 223 y los 9 de siempre; las pruebas de C, 118. Cerrada.

