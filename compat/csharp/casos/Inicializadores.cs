// Caso del traductor C# -> JC (V9 H4, #745, el tema 14): los inicializadores que faltaban. De una colección (`new List<int>
// { 1, 2 }`, una ArrayList con de todo, una Hashtable con `{ k, v }`), en una declaración, una asignación, un argumento y
// como sentencia; anidados, sobre el miembro que ya hay (`P1 = { X = 1 }`, `Libros = { "a" }`), y por una propiedad, que se
// lee una vez; uno detrás de otro, en el orden de C# (los constructores y las llamadas apuntan en `orden`); en el valor de
// un campo, static o no, y de una propiedad automática; y en la declaración de un for y de un using. Se comprueba solo:
// Main devuelve 0.
using System;
using System.Collections;
using System.Collections.Generic;

class Punto
{
    public int X;
    public int Y;
}

class Linea
{
    public Punto P1 = new Punto ();
    public Punto P2 = new Punto ();
}

class Cosa
{
    public int N;
    public string Nombre;

    public Cosa ()
    {
        Programa.orden += "C";
    }
}

class Caja
{
    public Cosa A;
    public Cosa B;

    public Caja ()
    {
        Programa.orden += "K";
    }
}

class Biblioteca
{
    public string Nombre;
    public List<string> Libros;

    public Biblioteca ()
    {
        Libros = new List<string> { "uno", "dos" };
    }
}

class Externa
{
    Cosa interna = new Cosa ();
    public int lecturas;

    public Cosa Interna
    {
        get { lecturas++; return interna; }
    }
}

class ConCampos
{
    static readonly List<int> valores = new List<int> { 1, 2, 3 };
    Cosa cosa = new Cosa () { N = 7, Nombre = "siete" };
    public List<string> Nombres { get; } = new List<string> { "x", "y" };

    public ConCampos ()
    {
    }

    public ConCampos (int n)
    {
        cosa.N = n;
    }

    public static int Cuantos ()
    {
        return valores.Count;
    }

    public int N ()
    {
        return cosa.N;
    }
}

class Recurso : IDisposable
{
    public int N;

    public void Dispose ()
    {
        Programa.orden += "D";
    }
}

class Programa
{
    public static string orden = "";

    static int Paso (int n)
    {
        orden += n;
        return n;
    }

    static int Cuenta (List<int> l)
    {
        return l.Count;
    }

    static int Main ()
    {
        // una colección, en una declaración
        var lista = new List<int> { 1, 2, 3 };
        if (lista.Count != 3 || lista[0] != 1 || lista[2] != 3)
            return 1;
        ArrayList mezcla = new ArrayList { "uno", null, 3 };
        if (mezcla.Count != 3 || (string) mezcla[0] != "uno" || mezcla[1] != null || (int) mezcla[2] != 3)
            return 2;
        Hashtable tabla = new Hashtable () { { 1, "a" }, { "b", 2 } };
        if (tabla.Count != 2 || (string) tabla[1] != "a" || (int) tabla["b"] != 2)
            return 3;

        // anidados: sobre lo que ya hay
        Linea linea = new Linea { P1 = { X = 1, Y = 5 }, P2 = { X = 3, Y = 6 } };
        if (linea.P1.X != 1 || linea.P1.Y != 5 || linea.P2.X != 3 || linea.P2.Y != 6)
            return 4;
        Biblioteca b = new Biblioteca { Nombre = "la de aquí", Libros = { "tres", "cuatro" } };
        if (b.Nombre != "la de aquí" || b.Libros.Count != 4 || b.Libros[0] != "uno" || b.Libros[3] != "cuatro")
            return 5;
        Externa e = new Externa { Interna = { N = 9, Nombre = "nueve" } };
        if (e.lecturas != 1 || e.Interna.N != 9 || e.Interna.Nombre != "nueve")
            return 6;

        // uno detrás de otro, en el orden de C#: la caja, la primera cosa y su paso, la segunda y el suyo
        orden = "";
        var caja = new Caja { A = new Cosa { N = Paso (1) }, B = new Cosa { N = Paso (2), Nombre = "b" } };
        if (orden != "KC1C2" || caja.A.N != 1 || caja.B.N != 2 || caja.B.Nombre != "b")
            return 7;

        // una colección de objetos con lo suyo, en una asignación
        List<Cosa> cosas = null;
        orden = "";
        cosas = new List<Cosa> () { new Cosa { N = Paso (3) }, new Cosa { N = Paso (4) }, null };
        if (cosas.Count != 3 || cosas[1].N != 4 || cosas[2] != null || orden != "C3C4")
            return 8;

        // en un argumento, y como sentencia (nadie la guarda; lo que calcula, se calcula)
        if (Cuenta (new List<int> { 1, 2, 3, 4 }) != 4)
            return 9;
        orden = "";
        new List<int> { Paso (5), Paso (6) };
        if (orden != "56")
            return 10;

        // en el valor de un campo, static o no, y de una propiedad automática
        if (ConCampos.Cuantos () != 3)
            return 11;
        var c1 = new ConCampos ();
        var c2 = new ConCampos (8);
        if (c1.N () != 7 || c2.N () != 8 || c1.Nombres.Count != 2 || c2.Nombres[1] != "y")
            return 12;

        // en la declaración de un for (que en JC es un while) y en la de un using: cada una, con su sentencia
        int suma = 0;
        for (var l = new List<int> { 1, 2, 3 }; suma < 6; suma += l[l.Count - 1])
        {
        }
        if (suma != 6)
            return 13;
        orden = "";
        using (var r = new Recurso { N = 4 })
        {
            orden += r.N;
        }
        if (orden != "4D")
            return 14;

        Console.WriteLine ("inicializadores, bien");
        return 0;
    }
}
