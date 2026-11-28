// Caso del traductor C# -> JC (V9 H4, #745, el tema 18): `?.` y `?[]`, que JC no tiene (Eduardo: «al lenguaje no se lo
// añadimos»), como la condición que son. Un campo, una propiedad y un método del programa, uno de extensión y lo de una
// cadena de .NET; uno detrás de otro (`a?.b?.c`); sobre algo que calcula (una vez, en su temporal); lo que da un número (un
// int?); `?[i]` de un array y de un indexador; con `??` detrás; y como sentencia, que si es null no llama a nada. Se
// comprueba solo: Main devuelve 0.
using System;

class Nodo
{
    public int Valor;
    public Nodo Siguiente;
    public string Nombre { get; set; }
    public int[] Datos = { 10, 20, 30 };

    public int this [int i] => Valor + i;

    public int Doble ()
    {
        return Valor * 2;
    }

    public void Apunta ()
    {
        Programa.orden += "A" + Valor;
    }
}

static class Ext
{
    public static string Marca (this Nodo n) => "<" + n.Valor + ">";
}

class Programa
{
    public static string orden = "";
    static int llamadas;

    static Nodo Dame (Nodo n)
    {
        llamadas++;
        return n;
    }

    static int Main ()
    {
        Nodo nulo = null;
        var n = new Nodo { Valor = 3, Nombre = "tres", Siguiente = new Nodo { Valor = 4 } };
        // un campo, una propiedad, un método y uno de extensión
        if (n?.Valor != 3 || nulo?.Valor != null)
            return 1;
        if (n?.Nombre != "tres" || nulo?.Nombre != null)
            return 2;
        if (n?.Doble () != 6 || nulo?.Doble () != null)
            return 3;
        if (n?.Marca () != "<3>" || nulo?.Marca () != null)
            return 4;
        // uno detrás de otro
        if (n?.Siguiente?.Valor != 4 || n?.Siguiente?.Siguiente?.Valor != null || nulo?.Siguiente?.Valor != null)
            return 5;
        // lo de una cadena de .NET, con ?? detrás
        string s = null;
        if ((s?.ToUpper () ?? "nada") != "nada" || n?.Nombre?.ToUpper () != "TRES" || n?.Nombre?.Length != 4)
            return 6;
        // sobre algo que calcula: una vez
        llamadas = 0;
        if (Dame (n)?.Valor != 3 || llamadas != 1)
            return 7;
        // ?[i] de un array y de un indexador
        if (n?.Datos?[1] != 20 || n?[2] != 5 || nulo?[2] != null)
            return 8;
        // como sentencia: si es null, no llama
        orden = "";
        n?.Apunta ();
        nulo?.Apunta ();
        n?.Siguiente?.Apunta ();
        if (orden != "A3A4")
            return 9;
        Console.WriteLine ("interrogación, bien");
        return 0;
    }
}
