# V10 — ideas y diseño

> 📒 **El cuaderno de V10**, abierto el 6-dic-2026 con V9 todavía en curso, hermano de `V8_IDEAS.md`: lo que Eduardo
> deja para V10, y su diseño **antes** de escribir código. El estado de cada cosa vive en `FICHAS.md`; aquí, la idea y
> lo que se vaya hablando de ella.
>
> **Lo que ya va a V10**, con su ficha, lo dice `FICHAS.md` (las 🧊 «a V10»). El 11-dic eran once: el bajo consumo
> (`#490`), la segunda vuelta de periféricos (`#939`), los mensajes de los módulos en varios idiomas (`#927`, con su
> mecanismo aquí, §E1), los comentarios de documentación (`#879`), los objetos por dentro en el depurador (`#952`), el
> ratón por Bluetooth (`#956`), los ficheros lentos (`#964`), la memoria USB (`#965`), la zona de los packs (`#966`), lo
> que sigue de los streams (`#979`) y el ARM64 (`#985`); y `#938`, cuando llegue su chip. Las dos ideas de Eduardo del
> 11-dic, sin ficha todavía: §E2 y §E3. El 12-dic, una más: lo que sigue de `#954`, las matrices de LEDs (`#989`).
> Y el 17-dic, del repaso de la documentación (`#1005`): §E4, la API que ve el usuario, sin los ayudantes de dentro.

---

## E1 · Los módulos multilenguaje (Eduardo, 6-dic; con `#927`)

### Lo que dice Eduardo

*«A ver un tema, para IDEAS de V10. Los módulos multilenguaje. Todo lo que hay actualmente sigue valiendo, los textos y
mensajes pueden ir en medio del codigo como hasta ahora. Ahora si queremos hacer programas multilenguaje debemos hacer
un proyecto BP, y en un apartado del fichero del proyecto se indican los lenguajes soportados por la aplicación. En
principio un resource por modulo con su mismo nombre y si hay varios lenguajes, una versión del resource por lenguaje
soportado con el mismo nombre mas "_es" o "_en" o el que corresponda. Los resources se cargan una vez se ha cargado el
módulo y se carga nada mas al que corresponda al lenguaje actual y si no existe, el resource del lenguaje por defecto.
Las entradas se guardan en un map global del módulo con la clave y el texto. El map es accesible por cualquier función
o clase del módulo.»*

Y ese mismo día: *«Empezaremos con los proyectos BP y vemos que tal funciona el mecanismo. Si no se encuentra un
resource dos cosas: si es el de un lenguaje se busca el de por defecto y si es el de por defecto se produce un warning y
se lee un string vacio y así evitamos que la falta de un resource se detenga un programa.»*

Y el mecanismo de la carga, también ese día: *«En el caso de las librerias standar, si están en el pack estandar se
puede incluir los resources. No, el mecanismo es el siguiente. Se carga un módulo. A continuación se intenta cargar el
resource de ese módulo. Para ello se hace lo siguiente: se abre el resource del lenguaje y el de por defecto, se van
cargando las claves del lenguaje. Cuando se termina se cargan las de por defecto que falten en el resource del
lenguaje, así que en el map podemos tener una compinación de los dos resorces. Una vez cargados los resources en el map
se cierran los dos ficheros de resources y pasamos a cargar el siguiente módulo.»*

Y el formato: *«El formato de los resursos yo creo que los .properties de Java un fichero de texto utf-8 con una línea
por entrada tipo mikey.text = mi texto»*.

Y dónde van: *«De momento los recursos los metemos dentro de los Packs, como ficheros independientes. Así cualquiera
puede editarlos, corregirlos o ampliarlos.»* Y: *«De momento nos limitamos a los packs, a ver que tal funciona el
mecanismo. Si funciona bien y estamos contentos podemos ampliarlo.»*

Y lo que cuesta: *«Si, ocupa RAM y los ficheros .properties ocupan Flash, pero es que no lo podemos hacer gratis. Lo
bueno es que si tenemos una Flash grande y memoria PSRAM no nos tendremos que preocupar tanto ( el MAP se almacena en el
Heap )»*.

Y el idioma: *«El idioma será el que indique len en la variable de entorno.»* Y su clave, corrigiendo la errata:
*«Perdón la clave del environment será 'lan' o 'language' la que corresponda.»*

Y en inglés, y por qué: *«Si, la ponemos en inglés. A ver, seamos realistas, aunque yo hablo español la lengua franca
es el inglés. Así que lo que vaya para todo el mundo y solo va en una lengua lo normal es que esté en inglés. En Excel
las funciones matemáticas las traducen, siempre me pareció algo horroroso, las matemáticas son un lenguaje universal y
las fórmulas deberian escribirse siempre igual. Nosotros lo dejamos por defecto en inglés.»*

### En limpio

- **Lo de hoy sigue valiendo:** los textos pueden seguir en el código. Lo multilenguaje es opcional.
- **Hace falta un proyecto BP:** su fichero dice, en un apartado, los idiomas de la aplicación.
- **Un recurso por módulo, con su nombre;** con varios idiomas, uno por idioma: `Modulo_es`, `Modulo_en`…
- **Su formato, el de los `.properties` de Java:** un fichero de texto en UTF-8, con una línea por entrada,
  `mikey.text = mi texto`. Es el de los textos del IDE, del compilador y de las VMs desde el H7 y el H8.
- **Se carga justo después de su módulo, y antes del siguiente:**
  1. se abren dos recursos, el del idioma y el del idioma por defecto;
  2. se cargan en el map las claves del idioma;
  3. después, las del idioma por defecto que falten en el del idioma, así que el map puede tener una combinación de
     los dos;
  4. se cierran los dos ficheros, y se pasa al siguiente módulo.
- **El idioma, el que diga la variable de entorno: en la placa, la clave `language` de su ENV** (`es` o `en`; sin
  ella, inglés). En inglés, como casi todas las del ENV (`stack`, `quantum`, `wifi`, `audio`…); de las dos que dio
  Eduardo, `language`, porque `lan` se leería como la red local (LAN), y las placas tienen red. Era `idioma`, la del
  H8.4 (3-dic), sin publicar: renombrada el 6-dic, ya en V9 (`#943`). En el PC, el idioma que se le da a la VM
  (`--idioma=` en la C, `basicplus.idioma` en la Java).
- **Por defecto, el inglés,** como el de las VMs y el compilador desde el H8: lo que va a todo el mundo en una sola
  lengua, en inglés, la lengua franca.
- **Los recursos traducen textos, no el lenguaje:** las palabras del lenguaje y los nombres de la API se escriben
  igual en todos los idiomas (Eduardo: las funciones de Excel, traducidas, *«algo horroroso»*).
- **Si falta el del idioma por defecto, un aviso, y lo que se lee es un texto vacío:** que falte un recurso no para el
  programa.
- **Sus entradas, clave y texto, en un map global del módulo,** que ve cualquier función o clase del módulo.
- **Dónde van, de momento: dentro de los packs, como ficheros sueltos** (los de la stdlib, en el pack estándar). Así
  cualquiera puede editarlos, corregirlos o ampliarlos.
- **De momento, sólo los proyectos BP y los packs,** a ver qué tal funciona el mecanismo; si funciona bien y estamos
  contentos, se amplía. Un programa que no va en un pack (el del Run del IDE, en `/app`) queda fuera.
- **Cuesta, y se acepta:** RAM, el map (en el heap), y flash, los `.properties`; *«no lo podemos hacer gratis»*. Con una
  flash grande y PSRAM (donde va el heap), apenas se nota. Y como es opcional, en una placa pequeña (la C3) un programa
  puede seguir con los textos en el código.

### Con lo que ya hay

- Es el mecanismo que le faltaba a `#927` (Eduardo, 4-dic: *«para eso necesitamos un mecanismo que hoy no tenemos»*):
  con él, la stdlib, que es BP y se compila como proyecto, puede hablar los dos idiomas, como el IDE, el compilador y
  las VMs.
- `#927` dejó apuntadas dos piezas que le hacen falta: el idioma de la VM, que el programa pueda verlo (una primitiva:
  «es» o «en»), y un `format` con huecos (`{0}`, `{1}`) para los textos con datos.
- El idioma de una placa ya existe: el de su ENV, la clave `language` (H8.4 y `#943`; sin la clave, inglés).
- Un pack ya lleva ficheros sueltos además de sus `.mod`: en la red, `PackRes` lleva un `hola.txt`, que su programa lee
  con `readFile("pack:PackRes/hola.txt")`, igual en las dos VMs del PC; así que el mecanismo se puede probar en el PC
  antes que en la placa. En la placa, la zona de packs está en la flash mapeada: leerlos no pasa por el sistema de
  ficheros (`#927`).

### Lo que habrá que decidir, al diseñarlo

- Lo fino del formato, para el lector de la VM-C: los comentarios (`#`), los espacios alrededor del `=` y un texto con
  un salto de línea.
- Cómo se nombra el map en el código, y si el compilador comprueba las claves, como proponía `#927`.

---

## E2 · Los formularios en varios idiomas (Eduardo, 11-dic)

### Lo que dice Eduardo

*«Una idea es sencilla, lo del soporte multi idioma extenderlo a los formularios. Aquí habrá que trabajar un poco pero
me parece bastante viable.»*

### Con lo que ya hay

- **El formulario ya es un fichero suelto:** el `.win` (JSON, en `resources/`) lo lee `load()` al ejecutar, y viaja con
  el programa, también en el Run del IDE (`/app/formdemo/main.win`). Sus `.properties` irían a su lado, por el mismo
  camino, sin tocar el compilador.
- **Es lo que hace el IDE con sus formularios desde el H7:** uno por defecto, `miform.properties`, y uno por idioma
  (`miform_en.properties`, `miform_es.properties`).
- **Los `.win` se escriben a mano:** el IDE los abre como texto, sin diseñador; no hay un editor visual que adaptar.
- **De la E1 sirve tal cual:** el lector de `.properties` de las dos VMs, el idioma (`language` del ENV), el inglés por
  defecto y qué pasa si falta un recurso.

### Lo que habrá que decidir, al diseñarlo

- **Cómo marca el `.win` un texto traducible:** con una clave en lugar del texto, o con el texto de siempre, que los
  `.properties` sólo sustituyen. Con lo segundo, un formulario sin traducir sigue como hoy, y si falta una traducción se
  ve el texto original, no uno vacío.
- **Cuándo se elige el idioma:** al cargar el formulario, lo sencillo; cambiarlo con el formulario abierto obliga a
  reponer todos sus textos.
- **Las letras:** con español e inglés, nada; un idioma con otro alfabeto pide fuentes de LVGL con sus caracteres, y
  eso es flash.

---

## E3 · Los datos de un formulario, que se refrescan solos (Eduardo, 11-dic)

### Lo que dice Eduardo

*«La otra idea es sencilla de explicar pero no tanto de programar. La idea es que en las pantallas ( los formularios )
los datos se actualicen ( se refresquen ) de forma automática, es lo que en Java con Swing se hace con los binding.
Aquí podríamos aprovechar un evento que diseñamos genérico para avisar de cambios. Esto habrá que estudiarlo, hasta que
punto es viable.»*

### Con lo que ya hay

- **Los hilos:** `raise` encola el evento para el hilo que lo dispara (`tc->id` en `__eventRaise`, igual en las dos
  VMs), y el manejador corre en ese hilo, entre dos cortes (manual, §15.3). Si un hilo que lee un sensor cambia el
  dato, el manejador corre en el del sensor, no en el de la GUI. Tocar la GUI desde ahí es seguro: con un run, los
  hilos de BP se turnan, y con dos, la llamada a la GUI viaja al run 0 (V7/H12); no hace falta el `invokeLater` de
  Swing. Pero el trabajo de pintar se haría en el tiempo del sensor: mejor que el manejador sólo apunte el cambio, y que
  la GUI lo aplique una vez por vuelta (lo mismo que pide la frecuencia, abajo).
- **El enlace por nombre:** `load()` ya suscribe los eventos que nombra el `.win` (`"clic": "onPulsar"`), resolviendo
  el nombre al ejecutar. Un dato enlazado sería lo mismo con una propiedad.
- **Las `property` de BP,** con su `get`/`set` (automáticos, o propios con `field`): el `set` es el sitio natural del
  aviso, y el compilador podría escribirlo en las que se marquen.
- **El camino de vuelta,** de la pantalla al dato: `Gui.Component` ya tiene `onChange`.
- **El evento genérico:** en la stdlib no hay uno (los que hay son los de la GUI, el teclado y el ratón). Sería nuevo,
  como el `PropertyChangeEvent` de Java: quién cambió y qué propiedad.
- **Un solo suscriptor por evento** (`b.onClick := p::pulsado`): lo decidió Eduardo en V4, porque cubre la mayoría de
  los casos y evita gestionar una lista, con la puerta abierta a varios en el futuro (`V4_IDEAS.md`).
- **La cola de eventos:** una por VM, de 16 entradas; llena, descarta el evento y lo dice.

Y lo que añadió Eduardo: *«En Java el disparador del evento ya compara el nuevo valor con el antiguo, si son iguales el
evento no se dispara. En nuestros eventos solamente se puede subscribir un manejador, habrá que estudiar si esto nos
limita demasiado y lo hace inviable o se puede hacer sin problemas.»*

### Lo que habrá que estudiar

- **La frecuencia:** un dato que cambia cien veces por segundo no puede encolar cien eventos ni repintar cien veces
  (LVGL refresca, por defecto, cada 33 ms): el último valor de cada propiedad, una vez por vuelta de la GUI. Si no, se
  repinta de más, y la cola puede llenarse.
- **Cerrar un formulario:** sus suscripciones se van con él; si no, cada vez que se abre suma suscriptores.
- **El formato:** un número en una etiqueta necesita el suyo (`{0} °C`), y con la E2, traducido.
- **El aviso, sólo si el valor cambia,** como en Java: si el compilador escribe el aviso en el `set`, escribe también
  la comparación. Con ella no hay bucles (la pantalla devuelve el mismo valor, y no se avisa). Para un objeto, decidir
  si igual es el mismo objeto o `equals`.
- **Un solo suscriptor:** basta si el suscriptor es el enlazador, uno por objeto del modelo, que reparte el cambio a
  todos los widgets enlazados a esa propiedad, de uno o de varios formularios. Limita cuando otro (la lógica del
  programa) quiere el mismo aviso del mismo objeto: o el enlazador se lo reenvía, o el modelo declara otro evento, o se
  abre la puerta de varios suscriptores (en la VM, el evento guarda un receptor y un destino; pasaría a ser una lista,
  en las dos VMs). Mirarlo con un caso real, `Estacion`.
- **La cola, de 16:** un bucle que cambia muchas propiedades seguidas (una tabla) puede llenarla antes de que el hilo
  atienda los manejadores; con la comparación, sólo cuentan las que cambian.
- **Las listas y las tablas,** enlazadas a una colección: lo más difícil; después.

---

## E4 · La API que ve el usuario, sin los ayudantes de dentro (de `#1005`, 17-dic)

### Lo que se vio

Al repasar la documentación de V9 (`#1005`), `bp api` dio 1 594 declaraciones públicas en la stdlib, los
`bpdevices` y los packs, y 236 que los docs no nombran. De ésas, unas 150 no son para el usuario: son ayudantes que
otro módulo de la stdlib necesita (y por eso son públicos), o las tripas de una clase. Por ejemplo,
`Adc.initChannel`, las properties `ch_` y `pin_` de `Adc.Channel`, o, en los `bpdevices`, `Bme688.Sensor.compTemp` y
`Ad7177.Adc.wreg16`. `bp api` los enseña como API, y una IA que lo lee (`AGENTS.md`) puede usarlos. Eduardo, 17-dic:
a V10.

### Con lo que ya hay

- `bp api` ya esconde lo que empieza por `__` (con `--todo`, lo enseña): es la convención de la stdlib para lo de
  dentro (`manual.html` §3.4).
- `public` es la única visibilidad entre módulos: no hay un «de la stdlib» ni un «del paquete».

### Lo que habrá que decidir

- **Cómo se marca:** renombrar a `__` (cambia la interfaz: un programa que ya lo use deja de enlazar); o una
  anotación que sólo lea `bp api`, sin tocar el lenguaje (no gastar una palabra reservada); o una visibilidad nueva.
- **Cuáles:** el censo, módulo a módulo; con los `bpdevices` y los packs.
