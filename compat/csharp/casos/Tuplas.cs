// Caso del traductor C# -> JC (V9 H4, #745, el tema 15): las tuplas, a las de JC (manual de JC §6.6). El tipo, sin los
// nombres; la tupla escrita, con la conversión de cada elemento a su tipo (un int que va a un long); devolverla, también al
// redefinir; desempaquetarla en variables, en las que declara (`var (a, b)`, `(int c, long d)`, con `_`) y en casillas de
// un array; el intercambio `(x, y) = (y, x)`; leer un elemento (`t.Item1`, `t.resto`) de una variable, un parámetro, un
// campo y una llamada; y `ValueTuple.Create`. Se comprueba solo: Main devuelve 0.
using System;

class Base
{
    public virtual (int, long resto) Par ()
    {
        return (1, 2);
    }
}

class Hija : Base
{
    public override (int, long resto) Par ()
    {
        return (3, 4);
    }
}

class Programa
{
    static (int, string) guardada = (5, "cinco");

    static (int, long resto) Divide (int a, int b) => (a / b, a % b);

    static int Suma ((int a, int b) t)
    {
        return t.a + t.b;
    }

    static int Main ()
    {
        int q = 0;
        long r = 0;
        (q, r) = Divide (17, 5);
        if (q != 3 || r != 2)
            return 1;

        int x = 1, y = 2;
        (x, y) = (y, x);
        if (x != 2 || y != 1)
            return 2;

        var (a, b) = Divide (9, 4);
        (int c, long d) = Divide (7, 2);
        (var e, _) = Divide (5, 5);
        if (a != 2 || b != 1 || c != 3 || d != 1 || e != 1)
            return 3;

        var t = Divide (17, 5);
        if (t.Item1 != 3 || t.resto != 2 || t.Item2 != 2)
            return 4;

        (int, string) p = ValueTuple.Create (1, "dos");
        if (p.Item1 != 1 || p.Item2 != "dos")
            return 5;

        if (Suma ((4, 5)) != 9 || guardada.Item1 != 5 || guardada.Item2 != "cinco")
            return 6;

        int[] casillas = new int[2];
        (casillas[0], casillas[1]) = (7, 8);
        if (casillas[0] != 7 || casillas[1] != 8)
            return 7;

        Base o = new Hija ();
        var (h1, h2) = o.Par ();
        int deLaBase = new Base ().Par ().Item1;
        if (h1 != 3 || h2 != 4 || deLaBase != 1)
            return 8;

        Console.WriteLine ("tuplas, bien");
        return 0;
    }
}
