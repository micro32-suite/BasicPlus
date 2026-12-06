# V10 — ideas y diseño

> 📒 **El cuaderno de V10**, abierto el 6-dic-2026 con V9 todavía en curso, hermano de `V8_IDEAS.md`: lo que Eduardo
> deja para V10, y su diseño **antes** de escribir código. El estado de cada cosa vive en `FICHAS.md`; aquí, la idea y
> lo que se vaya hablando de ella.
>
> **Lo que ya va a V10**, con su ficha: el bajo consumo, dormir y despertar el equipo (`#490`); la segunda vuelta de
> periféricos, con drivers nuevos (`#939`); y los mensajes de los módulos en varios idiomas (`#927`), que tiene aquí su
> mecanismo (§E1).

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
