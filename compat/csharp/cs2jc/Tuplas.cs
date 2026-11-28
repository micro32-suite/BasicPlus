// Las tuplas de C# en JC (V9 H4, #745, el tema 15; Eduardo, 28-nov: «Lo hacemos»). JC tiene las suyas (manual de JC §6.6,
// manual §8.2): el tipo `(int, string)`, devolverla (`return (a, b);`, el único sitio donde JC escribe una tupla), guardarla y
// pasarla, y desempaquetarla sobre destinos que ya existen, `(q, r) = f();`, con `_` para descartar. No tienen nombres ni
// `t.Item1`, no se imprimen y no entran en una lista (no son un Object). Lo de C# que va a eso, se escribe: una tupla fuera
// de un `return`, por una función del módulo que la devuelve; leer un elemento, desempaquetándola delante a una temporal; lo
// demás, todavía no.
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.CSharp.Syntax;

namespace Cs2Jc
{
    sealed partial class Traductor
    {
        static bool EsTupla(ITypeSymbol t) => t is INamedTypeSymbol nt && nt.IsTupleType;

        /// `(int, long rest)`, o `ValueTuple<int, long>`: `(int, long)`, sin los nombres. De 2 a 7 elementos (con 8, C# las
        /// anida), y ninguna dentro de otra.
        string TipoDeTupla(INamedTypeSymbol nt, SyntaxNode donde)
        {
            var els = nt.TupleElements;
            if (els.Length < 2 || els.Length > 7) return Rechaza(donde, Porque.Pendiente("una tupla de " + els.Length + " elementos"));
            if (els.Any(x => EsTupla(x.Type))) return Rechaza(donde, Porque.Pendiente("una tupla dentro de otra"));
            return "(" + string.Join(", ", els.Select(x => Tipo(x.Type, donde))) + ")";
        }

        /// Los tipos de los elementos de la tupla a la que va `e` (la de su sitio, o la suya), o null.
        static IList<ITypeSymbol> TiposDeTupla(TypeInfo info)
        {
            var nt = EsTupla(info.ConvertedType) ? (INamedTypeSymbol) info.ConvertedType : info.Type as INamedTypeSymbol;
            return nt != null && nt.IsTupleType ? nt.TupleElements.Select(x => x.Type).ToList() : null;
        }

        /// `(a, b)`, cada elemento con el tipo del destino (`return (1, 2);` en una función `(int, long)`: el 2, un long).
        string TuplaEscrita(TupleExpressionSyntax t)
        {
            if (t.Arguments.Any(a => a.Expression is DeclarationExpressionSyntax)) return Rechaza(t, Porque.Pendiente("desempaquetado"));
            var destinos = TiposDeTupla(m.GetTypeInfo(t));
            if (destinos == null) return Rechaza(t, Porque.Pendiente("una tupla sin su tipo"));
            if (destinos.Count != t.Arguments.Count || destinos.Count < 2 || destinos.Count > 7)
                return Rechaza(t, Porque.Pendiente("una tupla de " + t.Arguments.Count + " elementos"));
            return TuplaDe(t, destinos, t.Arguments.Select((a, i) => ElementoConvertido(a.Expression, destinos[i])).ToList());
        }

        /// Una tupla de estos valores: tras un `return`, escrita, `(a, b)`; en otro sitio, que JC no la lee, la llamada a la
        /// función del módulo que la devuelve (EmiteTuplas), `CsTupla_int_string(a, b)`.
        string TuplaDe(SyntaxNode donde, IList<ITypeSymbol> tipos, List<string> valores)
        {
            if (valores.Contains(Hueco)) return Hueco;
            if (donde.Parent is ReturnStatementSyntax || donde.Parent is ArrowExpressionClauseSyntax) return "(" + string.Join(", ", valores) + ")";
            var enJc = tipos.Select(x => Tipo(x, donde)).ToList();
            if (enJc.Contains(Hueco)) return Hueco;
            string nombre = "CsTupla_" + string.Join("_", enJc.Select(x => Regex.Replace(x, "[^A-Za-z0-9]", "_")));
            tuplasDeFuera[nombre] = enJc;
            return nombre + "(" + string.Join(", ", valores) + ")";
        }

        /// Las funciones que crean una tupla fuera de un `return`: su nombre y los tipos de sus elementos, en JC.
        readonly SortedDictionary<string, List<string>> tuplasDeFuera = new SortedDictionary<string, List<string>>(StringComparer.Ordinal);

        void EmiteTuplas()
        {
            foreach (var t in tuplasDeFuera)
            {
                Linea("");
                Linea("public function (" + string.Join(", ", t.Value) + ") " + t.Key + "("               // public: la llaman las clases
                      + string.Join(", ", t.Value.Select((x, i) => x + " v" + i)) + ")");
                Linea("{");
                Linea("   return (" + string.Join(", ", t.Value.Select((x, i) => "v" + i)) + ");");
                Linea("}");
            }
        }

        /// Un elemento de una tupla, con el tipo de su sitio: el mismo, tal cual; un número, con su conversión escrita; una
        /// referencia que va a otra (su base, una interfaz), tal cual. Otra cosa (un número a un Object, una tupla dentro), no.
        string ElementoConvertido(ExpressionSyntax e, ITypeSymbol destino)
        {
            var te = m.GetTypeInfo(e).Type;
            if (EsTupla(destino) || EsTupla(te)) return Rechaza(e, Porque.Pendiente("una tupla dentro de otra"));
            if (destino == null || (te == null && EsNullEscrito(e)) || SymbolEqualityComparer.Default.Equals(te, destino)) return Expr(e);
            if (te != null && EsNumerico(te) && EsNumerico(destino)) return "(" + Tipo(destino, e) + ") " + Atomo(e);
            if (te != null && !te.IsValueType && !destino.IsValueType) return Expr(e);
            return Rechaza(e, Porque.Pendiente("un elemento de una tupla de otro tipo que el suyo"));
        }

        /// `ValueTuple.Create(1, "2")`: la tupla, con los tipos de la que da.
        string CreaTupla(InvocationExpressionSyntax inv, IMethodSymbol ms)
        {
            var args = inv.ArgumentList.Arguments;
            if (!(ms.ReturnType is INamedTypeSymbol nt) || !nt.IsTupleType || args.Any(a => a.NameColon != null)
                || args.Count != nt.TupleElements.Length || args.Count < 2)
                return Rechaza(inv, Porque.Pendiente("un ValueTuple.Create de otra forma"));
            var tipos = nt.TupleElements.Select(x => x.Type).ToList();
            return TuplaDe(inv, tipos, args.Select((a, i) => ElementoConvertido(a.Expression, tipos[i])).ToList());
        }

        /// `new ValueTuple<int, string>(1, "2")`: lo mismo.
        string NuevaTupla(ObjectCreationExpressionSyntax oc, INamedTypeSymbol nt)
        {
            var args = oc.ArgumentList?.Arguments;
            if (args == null || oc.Initializer != null || args.Value.Count != nt.TupleElements.Length || args.Value.Count < 2
                || args.Value.Any(a => a.NameColon != null))
                return Rechaza(oc, Porque.Pendiente("un new ValueTuple de otra forma"));
            var tipos = nt.TupleElements.Select(x => x.Type).ToList();
            return TuplaDe(oc, tipos, args.Value.Select((a, i) => ElementoConvertido(a.Expression, tipos[i])).ToList());
        }

        /// `(x, y) = (y, x);`, `(q, r) = f();` y los que declaran (`var (a, b) = f();`, `(int a, var b) = f();`), como
        /// sentencia. Los destinos, que ya existan (las variables que declara, delante, con el valor de su tipo); `_`, el
        /// descarte. Con una tupla que da algo (`f()`), el desempaquetado de JC, si los tipos son los suyos. Con una escrita,
        /// sin tupla: como C#, primero los valores, en orden, a temporales, y después cada destino (así `(x, y) = (y, x)`
        /// intercambia). Uno anidado, en una propiedad, o de un objeto (su Deconstruct), todavía no.
        string Desempaqueta(AssignmentExpressionSyntax a)
        {
            if (!a.IsKind(SyntaxKind.SimpleAssignmentExpression) || sacar == null) return Rechaza(a, Porque.Pendiente("desempaquetado"));
            if (!(m.GetTypeInfo(a.Right).Type is INamedTypeSymbol dt) || !dt.IsTupleType)
                return Rechaza(a, Porque.Pendiente("desempaquetar un objeto (su Deconstruct)"));
            var destinos = new List<string>();
            var tipos = new List<ITypeSymbol>();
            bool bien = true;
            void Declara(VariableDesignationSyntax v)
            {
                switch (v)
                {
                    case DiscardDesignationSyntax _:
                        destinos.Add("_");
                        tipos.Add(null);
                        break;
                    case SingleVariableDesignationSyntax sv when m.GetDeclaredSymbol(sv) is ILocalSymbol l:
                        string n = Ident(sv.Identifier.ValueText);
                        sacar.Antes.Add(Tipo(l.Type, sv) + " " + n + SinValor(l.Type, sv) + ";");
                        destinos.Add(n);
                        tipos.Add(l.Type);
                        break;
                    default:
                        Rechaza(v, Porque.Pendiente("un desempaquetado anidado"));
                        bien = false;
                        break;
                }
            }
            if (a.Left is DeclarationExpressionSyntax de && de.Designation is ParenthesizedVariableDesignationSyntax pv)
                foreach (var v in pv.Variables) Declara(v);
            else if (a.Left is TupleExpressionSyntax te)
                foreach (var arg in te.Arguments)
                {
                    var x = arg.Expression;
                    if (x is DeclarationExpressionSyntax d) { Declara(d.Designation); continue; }
                    var s = m.GetSymbolInfo(x).Symbol;
                    if (s is IDiscardSymbol) { destinos.Add("_"); tipos.Add(null); continue; }
                    bool variable = s is ILocalSymbol || (s is IParameterSymbol ps && ps.RefKind == RefKind.None) || s is IFieldSymbol
                                    || (x is ElementAccessExpressionSyntax ea && m.GetTypeInfo(ea.Expression).Type is IArrayTypeSymbol
                                        && EsSimple(ea.Expression) && ea.ArgumentList.Arguments.All(i => EsSimple(i.Expression)));
                    if (!variable || EsTupla(m.GetTypeInfo(x).Type))
                    {
                        Rechaza(x, Porque.Pendiente("desempaquetar en una propiedad, en una tupla o en algo que no es una variable"));
                        bien = false;
                        continue;
                    }
                    destinos.Add(TalCual(x));
                    tipos.Add(m.GetTypeInfo(x).Type);
                }
            else return Rechaza(a, Porque.Pendiente("desempaquetado"));
            if (!bien) return Hueco;
            if (destinos.Count != dt.TupleElements.Length) return Rechaza(a, Porque.Pendiente("desempaquetado"));
            if (a.Right is TupleExpressionSyntax lit)
            {
                if (lit.Arguments.Count != destinos.Count || destinos.All(x => x == "_"))
                    return Rechaza(a, Porque.Pendiente("desempaquetado"));
                var valores = new List<string>();
                for (int i = 0; i < destinos.Count; i++)
                {
                    var tipo = tipos[i] ?? m.GetTypeInfo(lit.Arguments[i].Expression).Type ?? dt.TupleElements[i].Type;
                    string tmp = Temporal();
                    sacar.Antes.Add(Tipo(tipo, lit.Arguments[i]) + " " + tmp + " = " + ElementoConvertido(lit.Arguments[i].Expression, tipo) + ";");
                    valores.Add(tmp);
                }
                var asignaciones = destinos.Select((d, i) => d == "_" ? null : d + " = " + valores[i]).Where(x => x != null).ToList();
                foreach (var x in asignaciones.Take(asignaciones.Count - 1)) sacar.Antes.Add(x + ";");
                return asignaciones.Last();
            }
            if (!tipos.Select((t, i) => t == null || SymbolEqualityComparer.Default.Equals(t, dt.TupleElements[i].Type)).All(x => x))
                return Rechaza(a, Porque.Pendiente("desempaquetar en una variable de otro tipo que el del elemento"));
            return "(" + string.Join(", ", destinos) + ") = " + Expr(a.Right);
        }

        /// `t.Item1`, o `t.a` con su nombre: JC no lee un elemento de una tupla, así que se desempaqueta delante de la
        /// sentencia a una temporal, `(valor_s1, _) = t;`, y en su sitio, la temporal. La tupla, en una variable, un parámetro
        /// o un campo que la sentencia no cambia; o lo que la da (`f().Item1`), a otra temporal delante, si se puede
        /// adelantar (como un `new` con su inicializador: no bajo &&, ||, ?? o ?:, ni detrás de algo que calcula). Escribir un
        /// elemento, todavía no.
        string ElementoDeTupla(MemberAccessExpressionSyntax ma, IFieldSymbol f)
        {
            var nt = (INamedTypeSymbol) f.ContainingType;
            var els = nt.TupleElements;
            int i = els.IndexOf(els.FirstOrDefault(x => x.Name == f.Name || x.CorrespondingTupleField?.Name == f.Name));
            if (i < 0) return Rechaza(ma, Porque.Pendiente("un elemento de una tupla sin resolver"));
            if ((ma.Parent is AssignmentExpressionSyntax asg && asg.Left == ma)
                || ma.Parent is PostfixUnaryExpressionSyntax || (ma.Parent is PrefixUnaryExpressionSyntax pu
                    && (pu.IsKind(SyntaxKind.PreIncrementExpression) || pu.IsKind(SyntaxKind.PreDecrementExpression))))
                return Rechaza(ma, Porque.Pendiente("cambiar un elemento de una tupla"));
            if (sacar == null) return Rechaza(ma, Porque.Pendiente("leer un elemento de una tupla fuera de una sentencia"));
            if (sacar.Hechos.TryGetValue(ma, out var hecho)) return hecho;
            var s = m.GetSymbolInfo(ma.Expression).Symbol;
            bool simple = s is ILocalSymbol || (s is IParameterSymbol ps && ps.RefKind == RefKind.None) || (s is IFieldSymbol && EsSimple(ma.Expression));
            string tupla;
            if (simple)
            {
                bool cambia = sacar.Raiz.DescendantNodesAndSelf().OfType<AssignmentExpressionSyntax>()
                    .Any(x => SymbolEqualityComparer.Default.Equals(m.GetSymbolInfo(x.Left).Symbol, s));
                if (cambia) return Rechaza(ma, Porque.Pendiente("leer un elemento de una tupla que cambia en la misma sentencia"));
                tupla = Expr(ma.Expression);
            }
            else
            {
                if (BajoCondicional(ma) || AlgoAntes(ma))
                    return Rechaza(ma, Porque.Pendiente("leer un elemento de una tupla bajo &&, ||, ?? o ?:, o detrás de algo que calcula"));
                tupla = Temporal();
                sacar.Antes.Add(Tipo(nt, ma) + " " + tupla + " = " + Expr(ma.Expression) + ";");
            }
            string t = Temporal();
            sacar.Antes.Add(Tipo(els[i].Type, ma) + " " + t + SinValor(els[i].Type, ma) + ";");
            sacar.Antes.Add("(" + string.Join(", ", Enumerable.Range(0, els.Length).Select(k => k == i ? t : "_")) + ") = " + tupla + ";");
            sacar.Adelantados.Add(ma);
            return sacar.Hechos[ma] = t;
        }
    }
}
