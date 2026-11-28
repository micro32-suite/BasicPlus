// Caso del traductor C# -> JC (V9 H4, #745, el tema 16): los operadores propios, por el traductor. Cada uno, una función
// estática de su clase con el nombre de .NET (`op_Addition`; una conversión, con el tipo al que convierte), y cada uso, su
// llamada: los de dos operandos (+, -, *, ==, !=, <, >), también con un número de otro tipo (un int a un double); los de
// uno (-, !); las conversiones propias, implícitas (en una declaración, un argumento —con otra detrás, a double— y un
// return) y explícitas (un cast, también con otro cast detrás, que lanza); `+=`; `++`; `&&` y `||` con su `&`, su `|`, su
// `true` y su `false`, en el orden de C#;
// e `if`, `while` y `?:` sobre una clase con su `true`. Se comprueba solo: Main devuelve 0.
using System;

class Vector
{
    public double X, Y;

    public Vector (double x, double y)
    {
        X = x;
        Y = y;
    }

    public static Vector operator + (Vector a, Vector b) => new Vector (a.X + b.X, a.Y + b.Y);
    public static Vector operator - (Vector a, Vector b) => new Vector (a.X - b.X, a.Y - b.Y);
    public static Vector operator * (Vector a, double k) => new Vector (a.X * k, a.Y * k);
    public static Vector operator - (Vector a) => new Vector (-a.X, -a.Y);

    public static bool operator == (Vector a, Vector b)
    {
        if ((object) a == null || (object) b == null)
            return (object) a == (object) b;
        return a.X == b.X && a.Y == b.Y;
    }

    public static bool operator != (Vector a, Vector b) => !(a == b);
}

class Euro
{
    public int Centimos;

    public Euro (int c)
    {
        Centimos = c;
    }

    public static implicit operator Euro (int centimos) => new Euro (centimos);
    public static implicit operator int (Euro e) => e.Centimos;
    public static explicit operator double (Euro e) => e.Centimos / 100.0;
    public static Euro operator ++ (Euro e) => new Euro (e.Centimos + 1);
    public static bool operator < (Euro a, Euro b) => a.Centimos < b.Centimos;
    public static bool operator > (Euro a, Euro b) => a.Centimos > b.Centimos;
}

class Bandera
{
    public bool V;

    public Bandera (bool v)
    {
        V = v;
    }

    public static bool operator true (Bandera b) => b.V;
    public static bool operator false (Bandera b) => !b.V;
    public static Bandera operator ! (Bandera a) => new Bandera (!a.V);

    public static Bandera operator & (Bandera a, Bandera b)
    {
        Programa.orden += "&";
        return new Bandera (a.V && b.V);
    }

    public static Bandera operator | (Bandera a, Bandera b)
    {
        Programa.orden += "|";
        return new Bandera (a.V || b.V);
    }
}

class A
{
    public static explicit operator X (A a) => new X ();
}

class X
{
}

class Y : X
{
}

class Programa
{
    public static string orden = "";

    static double Doble (double d) => d * 2;

    static Euro Diez () => 10;

    static int Main ()
    {
        var a = new Vector (1, 2);
        var b = new Vector (3, 4);
        var c = a + b;
        if (c.X != 4 || c.Y != 6)
            return 1;
        var d = (b - a) * 2;
        if (d.X != 4 || d.Y != 4)
            return 2;
        var n = -a;
        if (n.X != -1 || n.Y != -2)
            return 3;
        if (!(a + b == new Vector (4, 6)) || a == b || !(a != b))
            return 4;
        Vector nulo = null;
        if (nulo != null || !(nulo == null))
            return 5;
        c += a;
        if (c.X != 5 || c.Y != 8)
            return 6;

        Euro e = 250;
        int centimos = e;
        if (centimos != 250 || (double) e != 2.5)
            return 7;
        e++;
        if (e.Centimos != 251 || Doble (e) != 502)
            return 8;
        if (Diez ().Centimos != 10 || !(new Euro (1) < new Euro (2)) || new Euro (1) > new Euro (2))
            return 9;

        var si = new Bandera (true);
        var no = new Bandera (false);
        orden = "";
        if (no && si)
            return 10;
        if (orden != "")
            return 11;
        if (si && no)
            return 12;
        if (orden != "&")
            return 13;
        orden = "";
        if (no || si)
            orden += "-";
        else
            return 14;
        if (orden != "|-")
            return 15;
        if (!si)
            return 16;
        var bandera = si;
        int vueltas = 0;
        while (bandera)
        {
            bandera = no;
            vueltas++;
        }
        if (vueltas != 1 || (no ? 1 : 2) != 2)
            return 17;

        X x = (X) new A ();
        if (x == null)
            return 18;
        // con otra detrás: la propia a X, y el cast a Y, que lanza (Roslyn no cuelga del cast ninguna de las dos)
        try
        {
            Y y = (Y) new A ();
            return 19;
        }
        catch (InvalidCastException)
        {
        }

        Console.WriteLine ("operadores, bien");
        return 0;
    }
}
