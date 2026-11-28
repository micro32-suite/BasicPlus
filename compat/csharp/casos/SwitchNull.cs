// Caso del traductor C# -> JC (V9 H4, #745): `case null` en un switch de cadenas, que JC tiene (una cadena null va a su
// `case null`; sin él, al default), solo, junto a otros valores y como una constante null (`case (string) Nada:`); y el
// switch sobre un T? (int?, long?, bool?), que en JC es una caja: el null, delante, con un `if` (lo de su `case null` o,
// si no lo hay, lo del default) y, si no, el switch sobre su valor; el sujeto, una vez (una llamada, en una temporal); el
// `break` del final, fuera del `if`; y un `continue` del bucle de fuera. Se comprueba solo.
using System;

class Programa
{
    const object Nada = null;
    static int llamadas;

    static int PorCadena(string s)
    {
        switch (s)
        {
            case "uno": return 1;
            case "dos":
            case null:
                return 2;
            default: return 9;
        }
    }

    static int SoloNull(string s)
    {
        switch (s)
        {
            case (string) Nada: return 0;
            case "x": return 1;
        }
        return 5;
    }

    static int PorEntero(int? a)
    {
        int r;
        switch (a)
        {
            case 0: r = 10; break;
            case 1:
            case null:
                r = 11;
                break;
            default: r = 12; break;
        }
        return r;
    }

    static int SinCaseNull(int? a)
    {
        switch (a)
        {
            case 3: return 3;
            default: return -1;
        }
    }

    static long? Valor()
    {
        llamadas++;
        return 7L;
    }

    static int PorLlamada()
    {
        switch (Valor())
        {
            case 7L: return 7;
            case null: return -2;
        }
        return -3;
    }

    static int PorBool(bool? b)
    {
        switch (b)
        {
            case true: return 1;
            case false: return 0;
            default: return -1;
        }
    }

    static int Suma(int?[] xs)
    {
        int s = 0;
        foreach (int? x in xs)
        {
            switch (x)
            {
                case null: continue;
                case 2: s += 20; break;
                default: s += x.Value; break;
            }
        }
        return s;
    }

    static int Main()
    {
        if (PorCadena("uno") != 1 || PorCadena("dos") != 2 || PorCadena(null) != 2 || PorCadena("tres") != 9) return 1;
        if (SoloNull(null) != 0 || SoloNull("x") != 1 || SoloNull("y") != 5) return 2;
        if (PorEntero(0) != 10 || PorEntero(1) != 11 || PorEntero(null) != 11 || PorEntero(5) != 12) return 3;
        if (SinCaseNull(3) != 3 || SinCaseNull(null) != -1 || SinCaseNull(4) != -1) return 4;
        if (PorLlamada() != 7 || llamadas != 1) return 5;
        if (PorBool(true) != 1 || PorBool(false) != 0 || PorBool(null) != -1) return 6;
        if (Suma(new int?[] { 1, null, 2, null, 4 }) != 25) return 7;
        Console.WriteLine("switch con null, bien");
        return 0;
    }
}
