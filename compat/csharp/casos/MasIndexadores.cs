// Caso del traductor C# -> JC (V9 H4, #745, el tema 17): los indexadores que faltaban. Con parámetros opcionales, llamado
// con nombres (en su orden) y sin ellos; con `params`, sueltos y con su array, también con `+=` (`x.set(i, x.get(i) + v)`);
// dos que en JC tendrían la misma firma (`this[T]` y `this[object]`: el segundo, `get_2`); uno explícito de una interfaz, solo
// (con el nombre del de la interfaz) y junto a uno de la clase con su firma (la interfaz cambia el suyo, `I_get`, y la clase
// que lo implementa con uno normal le reenvía); y uno que redefine el del padre con un opcional. Se comprueba solo: Main
// devuelve 0.
using System;

class Tres
{
    public int ultimo;

    public int this [int a, int b = 1, int c = 2]
    {
        get { return a * 100 + b * 10 + c; }
        set { ultimo = value * 1000 + a * 100 + b * 10 + c; }
    }
}

class Varios
{
    string guardado = "";

    public int this [params int[] ii]
    {
        get { return ii.Length; }
    }

    public string this [params string[] claves]
    {
        get { return guardado + "/" + claves.Length; }
        set { guardado = value; }
    }
}

class B<T>
{
    public int this [T key] => 1;
    public int this [object key] => 2;
}

interface IA
{
    string this [int i] { get; set; }
}

class Foo : IA
{
    string[] v = new string[3];

    string IA.this [int i]
    {
        get { return v[i]; }
        set { v[i] = value; }
    }
}

interface I
{
    int this [int i] { get; }
}

class C : I
{
    int I.this [int i] => 10 + i;
    public int this [int i] => 20 + i;
}

class D : I
{
    public int this [int i] => 30 + i;
}

class Padre
{
    public virtual int this [string s, int arg] => arg;
}

class Hija : Padre
{
    public override int this [string s, int arg2 = 9] => arg2 + 100;
}

class Programa
{
    static int Main ()
    {
        var t = new Tres ();
        if (t[1] != 112 || t[1, 5] != 152 || t[a: 1, c: 7] != 117 || t[c: 3, a: 2, b: 4] != 243)
            return 1;
        t[c: 3, a: 2] = 9;
        if (t.ultimo != 9213)
            return 2;

        var v = new Varios ();
        if (v[1, 2, 3] != 3 || v[new int[] { 4, 5 }] != 2 || v[7] != 1)
            return 3;
        v["a", "b"] = "x";
        v["a"] += "y";
        if (v["q"] != "x/1y/1")
            return 4;

        if (new B<string> ()["x"] != 1 || new B<string> ()[4] != 2)
            return 5;

        IA a = new Foo ();
        a[1] = "uno";
        if (a[1] != "uno" || a[0] != null)
            return 6;

        var c = new C ();
        I ic = c;
        I id = new D ();
        if (c[1] != 21 || ic[1] != 11 || id[1] != 31)
            return 7;

        Padre p = new Hija ();
        if (new Hija ()["x"] != 109 || p["x", 1] != 101)
            return 8;

        Console.WriteLine ("indexadores, bien");
        return 0;
    }
}
