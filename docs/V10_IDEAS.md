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

### En limpio

- **Lo de hoy sigue valiendo:** los textos pueden seguir en el código. Lo multilenguaje es opcional.
- **Hace falta un proyecto BP:** su fichero dice, en un apartado, los idiomas de la aplicación.
- **Un recurso por módulo, con su nombre;** con varios idiomas, uno por idioma: `Modulo_es`, `Modulo_en`… (como los
  `.properties` del IDE, del compilador y de las VMs desde el H7 y el H8).
- **Se carga al cargar el módulo,** sólo el del idioma actual; si no lo hay, el del idioma por defecto.
- **Si falta el del idioma por defecto, un aviso, y lo que se lee es un texto vacío:** que falte un recurso no para el
  programa.
- **Sus entradas, clave y texto, en un map global del módulo,** que ve cualquier función o clase del módulo.
- **Se empieza por los proyectos BP,** y se ve qué tal funciona el mecanismo.

### Con lo que ya hay

- Es el mecanismo que le faltaba a `#927` (Eduardo, 4-dic: *«para eso necesitamos un mecanismo que hoy no tenemos»*):
  con él, la stdlib, que es BP y se compila como proyecto, puede hablar los dos idiomas, como el IDE, el compilador y
  las VMs.
- `#927` dejó apuntadas dos piezas que le hacen falta: el idioma de la VM, que el programa pueda verlo (una primitiva:
  «es» o «en»), y un `format` con huecos (`{0}`, `{1}`) para los textos con datos.
- El idioma de una placa ya existe: el `idioma` de su ENV (H8; sin él, inglés).

### Lo que habrá que decidir, al diseñarlo

- El formato del recurso (¿`.properties`, con los mismos huecos que los demás?) y dónde va en la placa: junto al `.mod`
  en `/app`, dentro del `.mod` o en un pack. Y la RAM: el map, en el heap (la C3 va justa).
- Cuál es «el idioma actual» (¿el de la VM?, ¿el del ENV?) y cuál «el idioma por defecto» (¿uno que diga el proyecto?).
- Cómo se nombra el map en el código.
- Una clave que no está en el recurso cargado. Como sólo se carga uno, el del idioma actual o el de por defecto, ¿el
  aviso y el texto vacío, como cuando falta el recurso? ¿O se busca también en el de por defecto, y entonces se cargan
  los dos? Y si el compilador comprueba las claves, como proponía `#927`.
