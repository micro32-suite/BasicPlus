// `?.` y `?[]` de C# en JC (V9 H4, #745, el tema 18; Eduardo, 28-nov: «A mi el operador ? no me gusta. Si lo hace el
// traductor por mi bien pero al lenguaje no se lo añadimos»). JC no lo tiene ni lo tendrá: se escribe la condición que es.
// `x?.W`: `x` una vez —si calcula algo, a una temporal delante— y `(x != null ? W : null)`, con `W` sobre ese valor (lo que
// da un número, en su caja: `x?.Length` es un int?); como sentencia, `if (x != null) { W; }`. Lo de dentro de `W` no se
// adelanta: iría antes de mirar el null (BajoCondicional). Lo que va detrás del `?`: un miembro, un método (uno de
// extensión también) o un índice del programa; y de .NET, lo de una cadena que el traductor ya sabe (`ToLower`, `Trim`…,
// su `Length`), el `Length` de un array, el `Count` de una List y `ToString`.
using System.Collections.Generic;
using System.Linq;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.CSharp.Syntax;

namespace Cs2Jc
{
    sealed partial class Traductor
    {
        /// Los receptores de los `?.` que se están escribiendo: lo que es `.B` o `[i]` detrás del `?` (el de más adentro, arriba).
        readonly Stack<string> enlaces = new Stack<string>();

        /// ¿Se lee `x` dos veces sin que cambie ni calcule nada? Lo simple, `this`, y detrás de otro `?`, un campo o una
        /// propiedad automática (`a?.b?.c`).
        bool SeLeeOtraVez(ExpressionSyntax x) =>
            EsSimple(x) || x is ThisExpressionSyntax
            || (x is MemberBindingExpressionSyntax mb && (m.GetSymbolInfo(mb).Symbol is IFieldSymbol || EsAutomatica(m.GetSymbolInfo(mb).Symbol as IPropertySymbol)))
            || (x is ParenthesizedExpressionSyntax p && SeLeeOtraVez(p.Expression));

        static bool EsAutomatica(IPropertySymbol p) =>
            p != null && !p.IsIndexer && p.DeclaringSyntaxReferences.Select(r => r.GetSyntax()).OfType<PropertyDeclarationSyntax>()
                .Any(d => d.AccessorList != null && d.AccessorList.Accessors.All(a => a.Body == null && a.ExpressionBody == null));

        /// El valor de `x` en `x?.W`: tal cual, si se lee otra vez sin más; si no, a una temporal delante, si se puede adelantar.
        string ReceptorCondicional(ConditionalAccessExpressionSyntax ca)
        {
            var x = ca.Expression;
            if (SeLeeOtraVez(x)) return Expr(x);
            if (sacar == null || BajoCondicional(ca) || AlgoAntes(ca))
                return Rechaza(ca, Porque.Pendiente("un ?. sobre algo que calcula, donde no se puede adelantar"));
            if (sacar.Hechos.TryGetValue(x, out var hecho)) return hecho;
            string t = Temporal();
            sacar.Antes.Add(Tipo(m.GetTypeInfo(x).Type, x) + " " + t + " = " + Expr(x) + ";");
            sacar.Adelantados.Add(x);
            return sacar.Hechos[x] = t;
        }

        /// `W` sobre el receptor `r` (el de un T?, su valor).
        string DentroDeCondicional(ConditionalAccessExpressionSyntax ca, string r, System.Func<string> escribe)
        {
            enlaces.Push(EsNullable(m.GetTypeInfo(ca.Expression).Type) ? r + ".value()" : r);
            try { return escribe(); }
            finally { enlaces.Pop(); }
        }

        /// `x?.W`, en una expresión.
        string AccesoCondicional(ConditionalAccessExpressionSyntax ca)
        {
            string r = ReceptorCondicional(ca);
            if (r == Hueco) return Hueco;
            string w = DentroDeCondicional(ca, r, () => Expr(ca.WhenNotNull));
            if (w == Hueco) return Hueco;
            var tw = m.GetTypeInfo(ca.WhenNotNull).Type;
            if (tw != null && tw.IsValueType && !EsNullable(tw))
            {
                string caja = ClaseDeCaja(tw);
                if (caja == null) return Rechaza(ca, Porque.Pendiente("un ?. que da un " + NombreCompleto(tw)));
                w = "new " + caja + "(" + w + ")";
            }
            return "(" + r + " != null ? " + w + " : null)";
        }

        /// `x?.W;` como sentencia: `if (x != null) { W; }`; lo que se adelante dentro de `W`, dentro del `if`. Otro `?` detrás
        /// (`a?.b?.M();`), otro `if` dentro.
        void SentenciaCondicional(ExpressionStatementSyntax es, ConditionalAccessExpressionSyntax ca) =>
            EmiteConSacar(es, false, () => CuerpoCondicional(ca));

        void CuerpoCondicional(ConditionalAccessExpressionSyntax ca)
        {
            string r = ReceptorCondicional(ca);
            if (r == Hueco) return;
            Linea("if (" + r + " != null)");
            Linea("{");
            sangria++;
            DentroDeCondicional(ca, r, () =>
            {
                if (ca.WhenNotNull is ConditionalAccessExpressionSyntax otro) EmiteConSacar(otro, false, () => CuerpoCondicional(otro));
                else EmiteConSacar(ca.WhenNotNull, true, () => Linea(ExprSentencia(ca.WhenNotNull) + ";"));
                return null;
            });
            sangria--;
            Linea("}");
        }

        const string ArrayComoObjeto = "un array donde va un object (en JC un array no es un objeto)";

        /// ¿Un array que va a un object?
        static bool ArrayDondeVaUnObjeto(ITypeSymbol de, ITypeSymbol a) => de is IArrayTypeSymbol && a?.SpecialType == SpecialType.System_Object;

        /// El `?.` cuyo `W` empieza por este `.B` o este `[i]`: el más cercano de los de fuera.
        static ConditionalAccessExpressionSyntax CondicionalDe(SyntaxNode enlace) =>
            enlace.Ancestors().OfType<ConditionalAccessExpressionSyntax>().FirstOrDefault(c => c.WhenNotNull.Span.Contains(enlace.Span));

        /// El tipo de lo que hay detrás del `?` (de un T?, el suyo).
        ITypeSymbol TipoDelEnlace(SyntaxNode enlace)
        {
            var ca = CondicionalDe(enlace);
            var t = ca == null ? null : m.GetTypeInfo(ca.Expression).Type;
            return DeNullable(t) ?? t;
        }

        /// `.B` detrás de un `?`: el miembro, sobre su receptor.
        string MiembroEnlazado(MemberBindingExpressionSyntax mb)
        {
            if (enlaces.Count == 0) return RechazaNodo(mb);
            string r = enlaces.Peek();
            var s = m.GetSymbolInfo(mb).Symbol;
            if (s is IMethodSymbol || s is IEventSymbol) return Rechaza(mb, Porque.H7(Porque.Delegados));
            if (!(s is IFieldSymbol || (s is IPropertySymbol p && !p.IsIndexer)) || s.IsStatic)
                return Rechaza(mb, Porque.Pendiente("un ?. sobre " + mb.Name.Identifier.ValueText));
            if (DelPrograma(s))
            {
                CompruebaAcceso(s, mb);
                return r + "." + NombreDe(s);
            }
            string clave = NombreCompleto(s.ContainingType) + "." + s.Name;
            if (clave == "System.String.Length") return "strlen(" + r + ")";
            if (clave == "System.Array.Length") return "len(" + r + ")";
            if (s.Name == "Count" && EsLista(s.ContainingType)) return r + ".length()";
            return Rechaza(mb, Porque.DeNet(clave));
        }

        /// `.M(…)` detrás de un `?`: la llamada sobre su receptor. Del programa, la suya (una de extensión, `Ext.M(x, …)`); de
        /// .NET, las de una cadena que el traductor ya sabe (MetodosNet) y `ToString`.
        string LlamadaEnlazada(InvocationExpressionSyntax inv)
        {
            if (enlaces.Count == 0) return RechazaNodo(inv);
            string r = enlaces.Peek();
            var ms = m.GetSymbolInfo(inv).Symbol as IMethodSymbol;
            if (ms == null) return Rechaza(inv, Porque.Pendiente("una llamada sin resolver"));
            if (ms.MethodKind == MethodKind.DelegateInvoke) return Rechaza(inv, Porque.H7(Porque.Delegados));
            if (ms.ReducedFrom != null)
            {
                if (!DelPrograma(ms.ReducedFrom)) return Rechaza(inv, Porque.DeNet(NombreCompleto(ms.ContainingType) + "." + ms.Name));
                if (ArrayDondeVaUnObjeto(TipoDelEnlace(inv), ms.ReducedFrom.Parameters[0].Type)) return Rechaza(inv, Porque.Pendiente(ArrayComoObjeto));
                string resto = Argumentos(inv.ArgumentList, ms);
                return Receptor(ms.ContainingType, inv) + "." + NombreDe(ms.ReducedFrom) + "(" + r + (resto.Length > 0 ? ", " + resto : "") + ")";
            }
            if (DelPrograma(ms))
            {
                if (ms.IsStatic) return Rechaza(inv, Porque.Pendiente("un ?. sobre un estático"));
                CompruebaAcceso(ms, inv);
                return r + "." + NombreMetodo(ms) + "(" + Argumentos(inv.ArgumentList, ms) + ")";
            }
            if (MetodosNet.TryGetValue(Firma(ms), out var fn))
            {
                if (fn.StartsWith("CsSystem.")) imports.Add("CsSystem");
                string resto = Argumentos(inv.ArgumentList, ms);
                return fn + "(" + r + (resto.Length > 0 ? ", " + resto : "") + ")";
            }
            switch (Firma(ms))
            {
                case "System.String.ToString()": return r;
                case "System.Int32.ToString()": case "System.Int64.ToString()": case "System.Int16.ToString()":
                case "System.Byte.ToString()": case "System.SByte.ToString()": case "System.UInt16.ToString()":
                case "System.Double.ToString()": case "System.Single.ToString()":
                    return "(\"\" + (" + r + "))";
                case "System.Boolean.ToString()": return "(" + r + " ? \"True\" : \"False\")";
                case "System.Object.ToString()":
                    if (!(TipoDelEnlace(inv)?.IsValueType ?? true)) return r + ".toString()";
                    break;
            }
            return Rechaza(inv, Porque.DeNet(NombreCompleto(ms.ContainingType) + "." + ms.Name));
        }

        /// `[i]` detrás de un `?`: el elemento de un array, el carácter de una cadena o el de una List, o el indexador del
        /// programa.
        string ElementoEnlazado(ElementBindingExpressionSyntax eb)
        {
            if (enlaces.Count == 0) return RechazaNodo(eb);
            string r = enlaces.Peek();
            var args = eb.ArgumentList.Arguments;
            if (m.GetSymbolInfo(eb).Symbol is IPropertySymbol p && p.IsIndexer)
            {
                if (!DelPrograma(p))
                    return EsLista(p.ContainingType) && args.Count == 1 ? r + "[" + Expr(args[0].Expression) + "]"
                         : Rechaza(eb, Porque.DeNet(NombreCompleto(p.ContainingType) + "[i]"));
                if (ConOpcionales(p) || args.Any(a => a.NameColon != null))
                    return Rechaza(eb, Porque.Pendiente("un ?[] de un indexador con opcionales, params o nombres"));
                string a = ArgumentosEnGenerico(args, ((IPropertySymbol) p.OriginalDefinition).Parameters);
                string get = NombresDeIndexador(p).Get;
                return args.Count == 1 && get == "get" ? r + "[" + a + "]" : r + "." + get + "(" + a + ")";
            }
            var t = TipoDelEnlace(eb);
            if (t is IArrayTypeSymbol at && at.Rank == 1 && args.Count == 1) return r + "[" + Indice(args[0].Expression) + "]";
            if (EsCadena(t) && args.Count == 1) return "charCodeAt(" + r + ", " + Indice(args[0].Expression) + ")";
            return Rechaza(eb, Porque.Pendiente("un ?[] de este tipo"));
        }
    }
}
