// `e is T x` de C# en JC (V9 H4, #745, el tema 19; Eduardo, 28-nov: «OK, el tema 19 por el traductor»). JC no tiene
// patrones; éste, el más corriente, es una prueba y una variable: `x` se declara delante de la sentencia con lo que vale
// —`T x = (e is T ? (T) e : null);`, un número con su caja, o 0— y en su sitio queda la prueba, `e is T`. En un while o un
// for, lo de delante va en cada vuelta (como cualquier condición que saca algo). `e`, que se lee dos veces, en una
// variable; si calcula algo, a una temporal delante. Si el método tiene otra local con su nombre (`long s` y `string s` en
// dos ramas), la del patrón cambia de nombre en JC. El `switch` con patrones y los demás (`is null`, `{ X: 1 }`, `and`…),
// todavía no.
using System.Linq;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.CSharp.Syntax;

namespace Cs2Jc
{
    sealed partial class Traductor
    {
        int patrones;

        string Patron(IsPatternExpressionSyntax ip)
        {
            if (!(ip.Pattern is DeclarationPatternSyntax dp) || !(dp.Designation is SingleVariableDesignationSyntax sv))
                return Rechaza(ip, Porque.H7(Porque.Patrones));
            var t = m.GetTypeInfo(dp.Type).Type;
            var x = m.GetDeclaredSymbol(sv) as ILocalSymbol;
            if (t == null || x == null) return Rechaza(ip, Porque.Pendiente("un patrón sin resolver"));
            if (sacar == null) return Rechaza(ip, Porque.Pendiente("un patrón fuera de una sentencia"));
            if (sacar.Hechos.TryGetValue(ip, out var hecho)) return hecho;
            var izq = m.GetTypeInfo(ip.Expression).Type;
            string e;
            if (EsSimple(ip.Expression) || ip.Expression is ThisExpressionSyntax)
            {
                var s = m.GetSymbolInfo(ip.Expression).Symbol;
                if (s != null && sacar.Raiz.DescendantNodesAndSelf().OfType<AssignmentExpressionSyntax>()
                        .Any(a => SymbolEqualityComparer.Default.Equals(m.GetSymbolInfo(a.Left).Symbol, s)))
                    return Rechaza(ip, Porque.Pendiente("un patrón sobre algo que cambia en la misma sentencia"));
                e = Expr(ip.Expression);
            }
            else
            {
                if (BajoCondicional(ip) || AlgoAntes(ip))
                    return Rechaza(ip, Porque.Pendiente("un patrón sobre algo que calcula, donde no se puede adelantar"));
                e = Temporal();
                sacar.Antes.Add(Tipo(izq, ip.Expression) + " " + e + " = " + Expr(ip.Expression) + ";");
            }
            string prueba = PruebaDeTipo(e, izq, t, ip);
            string valor = ValorComo(e, izq, t, ip);
            if (prueba == Hueco || valor == Hueco || e == Hueco) return Hueco;
            string nombre = NombreDePatron(x, sv);
            sacar.Antes.Add(Tipo(x.Type, dp.Type) + " " + nombre + " = (" + prueba + " ? " + valor + " : " + ValorCualquiera(x.Type, dp.Type) + ");");
            return sacar.Hechos[ip] = prueba;
        }

        /// `e is T`, con `e` ya escrito: lo que escribe el `is` de siempre (Binaria), sobre él.
        string PruebaDeTipo(string e, ITypeSymbol izq, ITypeSymbol t, SyntaxNode donde)
        {
            if (PideArgumentos(t)) return Rechaza(donde, Porque.Fuera(Porque.SinT));
            if (EsNullable(izq) && SymbolEqualityComparer.Default.Equals(DeNullable(izq), t)) return "(" + e + " != null)";
            if (izq != null && !izq.IsValueType && (SymbolEqualityComparer.Default.Equals(izq, t) || EsCadena(izq) && t.SpecialType == SpecialType.System_Object
                || (!t.IsValueType && HeredaOEs(izq, t))))
                return "(" + e + " != null)";                                       // lo es si no es null
            if (EsUInt(t)) return Rechaza(donde, Porque.Pendiente("is uint (en una caja, un uint es un Long, como un long)"));
            if (t.IsValueType && ClaseDeCaja(t) != null && izq != null && !izq.IsValueType) return "(" + e + " is " + ClaseDeCaja(t) + ")";
            if (EsStructSinEstado(t)) return "(" + e + " is " + Tipo(t, donde) + ")";
            if (t.IsValueType || EsCadena(t) || (!DelPrograma(t) && ExcepcionJc(t) == null && !EsDeCsSystem(t) && t.SpecialType != SpecialType.System_Object))
                return Rechaza(donde, Porque.Pendiente("is " + NombreCompleto(t)));
            return "(" + e + " is " + Tipo(t, donde) + ")";
        }

        /// Lo que vale `x` si la prueba sale: el valor de un T?, el de la caja de un número, `e` mismo si ya es de su tipo, o
        /// su cast.
        string ValorComo(string e, ITypeSymbol izq, ITypeSymbol t, SyntaxNode donde)
        {
            if (EsNullable(izq) && SymbolEqualityComparer.Default.Equals(DeNullable(izq), t)) return e + ".value()";
            if (izq != null && !izq.IsValueType && (SymbolEqualityComparer.Default.Equals(izq, t) || (!t.IsValueType && HeredaOEs(izq, t)))) return e;
            if (t.IsValueType && ClaseDeCaja(t) != null) return "((" + ClaseDeCaja(t) + ") " + e + ").value()";
            return "((" + Tipo(t, donde) + ") " + e + ")";
        }

        /// ¿Es `de` el tipo `a`, o lo hereda o lo implementa?
        static bool HeredaOEs(ITypeSymbol de, ITypeSymbol a)
        {
            for (var b = de; b != null; b = b.BaseType)
                if (SymbolEqualityComparer.Default.Equals(b, a)) return true;
            return de.AllInterfaces.Contains(a as INamedTypeSymbol, SymbolEqualityComparer.Default);
        }

        /// El nombre en JC de la variable del patrón: el suyo; si el método tiene otra local que se llama igual (en C# pueden
        /// convivir en dos ramas), uno propio, `s_p1` (y lo que la lee, también: `renombradas`).
        string NombreDePatron(ILocalSymbol x, SyntaxNode donde)
        {
            if (renombradas.TryGetValue(x, out var ya)) return ya;
            var cuerpo = donde.Ancestors().FirstOrDefault(a => a is BaseMethodDeclarationSyntax || a is AccessorDeclarationSyntax
                                                              || a is LocalFunctionStatementSyntax || a is BaseTypeDeclarationSyntax);
            bool otra = cuerpo != null && cuerpo.DescendantNodes().Select(n => m.GetDeclaredSymbol(n)).OfType<ILocalSymbol>()
                .Any(o => !SymbolEqualityComparer.Default.Equals(o, x) && o.Name == x.Name);
            if (!otra) return Ident(x.Name);
            string n = Ident(x.Name) + "_p" + (++patrones);
            renombradas[x] = n;
            return n;
        }
    }
}
