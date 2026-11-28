// V9 H4, el tema 22: el método puente. Lo que implementa o redefine con un tipo concreto lo que se declaró con T (`int Saca ()`
// y `T Saca ()`): en JC la clase lleva un puente con el nombre y la firma de la interfaz (o del padre), que le reenvía al
// suyo, con las cajas; el suyo, con otro nombre. Por la clase, por la interfaz, explícita, con una referencia (`Perro Crea ()`
// y `T Crea ()`, con `T : Animal`), y el del padre, redefinido por una hija y por una nieta.
using System;

interface IFuente<T>
{
    T Saca();
    void Mete(T x);
}

class Numeros : IFuente<int>
{
    int ultimo = 7;
    public int Saca() { return ultimo; }
    public void Mete(int x) { ultimo = x * 2; }
}

class Letras : IFuente<string>
{
    string guardada = "a";
    string IFuente<string>.Saca() { return guardada; }
    void IFuente<string>.Mete(string x) { guardada = guardada + x; }
}

class Animal { public virtual string Nombre() { return "animal"; } }
class Perro : Animal { public override string Nombre() { return "perro"; } }

interface IFabrica<T> where T : Animal
{
    T Crea();
}

class Perrera : IFabrica<Perro>
{
    public Perro Crea() { return new Perro(); }
}

class Caja<T>
{
    public virtual T Dame(T otro) { return otro; }
}

class CajaDeEnteros : Caja<int>
{
    public override int Dame(int otro) { return otro + 100; }
}

class CajaDeEnterosHija : CajaDeEnteros
{
    public override int Dame(int otro) { return otro + 1000; }
}

class Programa
{
    static int PorLaInterfaz(IFuente<int> f, int x)
    {
        f.Mete(x);
        return f.Saca();
    }

    static int Main()
    {
        var n = new Numeros();
        Console.WriteLine(n.Saca());
        IFuente<int> f = n;
        f.Mete(5);
        Console.WriteLine(f.Saca());
        Console.WriteLine(PorLaInterfaz(n, 21));
        IFuente<string> l = new Letras();
        l.Mete("b");
        Console.WriteLine(l.Saca());
        IFabrica<Perro> fab = new Perrera();
        Console.WriteLine(fab.Crea().Nombre());
        Perrera p = new Perrera();
        Console.WriteLine(p.Crea().Nombre());
        Caja<int> c = new CajaDeEnteros();
        Console.WriteLine(c.Dame(1));
        CajaDeEnteros ce = new CajaDeEnterosHija();
        Console.WriteLine(ce.Dame(2));
        Caja<int> c2 = ce;
        Console.WriteLine(c2.Dame(3));
        return 0;
    }
}
