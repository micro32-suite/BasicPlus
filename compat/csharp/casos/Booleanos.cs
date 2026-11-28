// Un bool como texto (Eduardo, 28-nov: «arregla lo del bool»): .NET escribe «True» y «False», y JC, «true» y «false». En
// una suma de cadenas, en WriteLine, en un formato, en `$"…"`, una constante, su ToString, y un bool? (vacío si es null).
using System;

class Programa
{
    static bool Par(int n) { return n % 2 == 0; }

    static int Main()
    {
        bool si = true;
        bool no = false;
        Console.WriteLine(si);
        Console.WriteLine(no);
        Console.WriteLine("si=" + si + " no=" + no);
        Console.WriteLine("4 es par: " + Par(4) + ", 3 es par: " + Par(3));
        Console.WriteLine("comparar: " + (3 > 2) + " " + (si && no));
        Console.WriteLine($"interpolado: {si} y {Par(7)}");
        Console.WriteLine("formato: {0} {1}", no, si);
        Console.WriteLine("constante: " + true);
        Console.WriteLine("ToString: " + no.ToString());
        bool? quizas = true;
        bool? nada = null;
        Console.WriteLine("nullable: [" + quizas + "] [" + nada + "]");
        return 0;
    }
}
