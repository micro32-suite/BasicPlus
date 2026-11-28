// V9 H4, el tema 22: un T con varias restricciones (`where T : Base, IHola`). En JC, T es la primera —la clase, que C# pide
// delante—, y lo de las demás va con su cast, como en Java: un método, una propiedad (leerla y escribirla), un indexador, y
// un T que va como la interfaz (a una variable, a un parámetro, en un return). También por un U (`where T : Base, U`).
using System;

interface IHola
{
    string Hola();
    int Cuenta { get; set; }
    string this[string k] { get; set; }
}

class Base
{
    public string Nombre() { return "base"; }
}

class Las2 : Base, IHola
{
    int cuenta;
    string guardado = "";
    public string Hola() { return "hola"; }
    public int Cuenta { get { return cuenta; } set { cuenta = value; } }
    public string this[string k] { get { return k + "=" + guardado; } set { guardado = value; } }
}

class Caja<T> where T : Base, IHola
{
    T dentro;
    public Caja(T t) { dentro = t; }
    public string Las2Cosas() { return dentro.Nombre() + "/" + dentro.Hola(); }
    public void Suma() { dentro.Cuenta = dentro.Cuenta + 1; }
    public string Indice() { dentro["x"] = "7"; return dentro["k"]; }
    public IHola ComoInterfaz() { return dentro; }
}

class Cadena<T, U> where T : Base, U where U : IHola
{
    public string Usa(T t) { return t.Hola() + "+" + t.Nombre(); }
}

class Programa
{
    static string Saluda(IHola h) { return "saluda: " + h.Hola(); }

    static string Generico<T>(T x) where T : Base, IHola
    {
        IHola h = x;
        return Saluda(x) + " / " + h.Cuenta + " / " + x.Nombre();
    }

    static int Main()
    {
        var c = new Caja<Las2>(new Las2());
        Console.WriteLine(c.Las2Cosas());
        c.Suma();
        c.Suma();
        Console.WriteLine(c.ComoInterfaz().Cuenta);
        Console.WriteLine(c.Indice());
        Console.WriteLine(new Cadena<Las2, IHola>().Usa(new Las2()));
        Console.WriteLine(Generico(new Las2()));
        return 0;
    }
}
