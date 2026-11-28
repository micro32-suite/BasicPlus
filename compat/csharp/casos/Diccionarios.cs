// V9 H4, el tema 22: `Dictionary<TKey, TValue>`, el de CsSystem. Como la Hashtable, sus llaves en el orden en que se meten,
// que es el de C# si no se quita nada; sin sus tipos en JC: lo que entra, en su caja, y lo que sale, con su cast. El
// indexador (leer, escribir, una llave que no está), Add (una que ya está), ContainsKey, ContainsValue, Remove, Count, el
// inicializador `{ { k, v } }`, el foreach con sus pares y el de sus llaves.
using System;
using System.Collections.Generic;

class Animal
{
    public string Nombre;
    public Animal(string n) { Nombre = n; }
}

class Programa
{
    // un bool en una cadena, en JC, sale «true» (en C#, «True»): aquí, sin depender de eso
    static string Si(bool b) { return b ? "sí" : "no"; }

    static int Main()
    {
        var edades = new Dictionary<string, int>();
        edades["ana"] = 30;
        edades.Add("luis", 41);
        edades["ana"] = edades["ana"] + 1;
        Console.WriteLine(edades["ana"] + " " + edades["luis"] + " " + edades.Count);
        Console.WriteLine(Si(edades.ContainsKey("luis")) + " " + Si(edades.ContainsKey("eva")) + " " + Si(edades.ContainsValue(41)));
        foreach (KeyValuePair<string, int> kv in edades)
            Console.WriteLine(kv.Key + "=" + kv.Value);
        Console.WriteLine(Si(edades.Remove("ana")) + " " + Si(edades.Remove("ana")) + " " + edades.Count);

        var porNumero = new Dictionary<int, Animal> { { 2, new Animal("gato") }, { 1, new Animal("perro") } };
        porNumero[3] = new Animal("pez");
        foreach (var kv in porNumero)
            Console.WriteLine(kv.Key + ": " + kv.Value.Nombre);
        foreach (int k in porNumero.Keys)
            Console.Write(k + " ");
        Console.WriteLine(porNumero.Keys.Count);

        try
        {
            Console.WriteLine(edades["nadie"]);
        }
        catch (KeyNotFoundException e)
        {
            Console.WriteLine("no está: " + e.Message);
        }
        try
        {
            edades.Add("luis", 1);
        }
        catch (ArgumentException e)
        {
            Console.WriteLine("ya está: " + e.Message);
        }
        return 0;
    }
}
