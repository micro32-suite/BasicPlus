// Caso del traductor C# -> JC (V9 H4, #745, el tema 19): `e is T x`, el patrón que declara. En un bool, un if, un else if
// con el mismo nombre en las dos ramas (en JC, uno cambia de nombre), un while y un for (lo de delante, en cada vuelta); de
// una clase a su hija, de un object a un número (su caja) y de un T? a su valor; y sobre algo que calcula, una vez. Se
// comprueba solo: Main devuelve 0.
using System;

class Animal
{
    public virtual string Voz () => "...";
}

class Perro : Animal
{
    public int Patas = 4;
    public override string Voz () => "guau";
}

class Programa
{
    static int llamadas;

    static object Dame (object o)
    {
        llamadas++;
        return o;
    }

    static int Main ()
    {
        Animal a = new Perro ();
        bool esPerro = a is Perro p0;
        if (!esPerro || !(a is Perro p1) || p1.Patas != 4)
            return 1;
        if (a is Perro p2 && p2.Voz () == "guau")
        {
        }
        else
            return 2;

        // el mismo nombre en dos ramas (como test-pattern-10: el primero, en su bloque)
        object o = 5L;
        if (o == null)
        {
            if (o is int s)
                return 3;
        }
        else if (o is long s)
        {
            if (s != 5)
                return 4;
        }
        else
            return 5;

        // de un elemento de un array: algo que no es una variable, a una temporal
        object[] cosas = { 1, new Perro (), 2 };
        int suma = 0;
        for (int k = 0; k < cosas.Length; k++)
        {
            if (cosas[k] is int n)
                suma += n;
        }
        if (suma != 3)
            return 6;

        // de un T?
        long? quizas = 7;
        if (!(quizas is long q) || q != 7)
            return 7;

        // sobre algo que calcula: una vez
        llamadas = 0;
        if (Dame (new Perro ()) is Perro p3 && p3.Patas == 4 && llamadas == 1)
        {
        }
        else
            return 8;

        // un while y un for: en cada vuelta
        object w = 3;
        int vueltas = 0;
        while (w is int m && m > 0)
        {
            vueltas++;
            w = m - 1;
        }
        if (vueltas != 3)
            return 9;
        int f = 0;
        for (object z = 2; z is int zz && zz > 0; z = zz - 1)
            f += zz;
        if (f != 3)
            return 10;

        Console.WriteLine ("patrones, bien");
        return 0;
    }
}
