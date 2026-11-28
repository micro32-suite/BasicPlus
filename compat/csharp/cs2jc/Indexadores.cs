// Los indexadores que faltaban (V9 H4, #745, el tema 17; Eduardo, 28-nov: «OK, tema 17 solo en el traductor»). Un indexador
// es en JC dos métodos, `get(i)` y `set(i, v)`, y `x[i]` su llamada (#794). Lo que faltaba: (1) uno con parámetros opcionales
// o `params`, o llamado con nombres: en la llamada, todos sus valores (los que se salta, escritos, como en un método; su
// declaración, sin ninguno), y `x.get(…)` escrito; (2) dos que en JC tendrían la misma firma (`this[T]` y `this[object]`): el
// segundo, `get_2` y `set_2`; (3) uno explícito de una interfaz (`int I.this[int i]`): como cualquier explícita
// (Explicitas.cs), con el nombre del de la interfaz, y si choca con uno de la clase, la interfaz lo cambia, `I_get` e
// `I_set`, y las clases que lo implementan con uno normal le reenvían.
using System.Collections.Generic;
using System.Linq;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.CSharp.Syntax;
using Microsoft.CodeAnalysis.Operations;

namespace Cs2Jc
{
    sealed partial class Traductor
    {
        /// Los indexadores (su definición) que en JC no se llaman `get` y `set`.
        readonly Dictionary<ISymbol, (string Get, string Set)> nombresDeIndexador =
            new Dictionary<ISymbol, (string Get, string Set)>(SymbolEqualityComparer.Default);

        /// Los nombres de los dos métodos de un indexador en JC: los suyos, los del que sobrescribe o los del de la interfaz que
        /// implementa explícitamente, si cambiaron; si no, `get` y `set`.
        (string Get, string Set) NombresDeIndexador(IPropertySymbol p)
        {
            for (var x = p; x != null; x = x.OverriddenProperty)
            {
                if (nombresDeIndexador.TryGetValue(x.OriginalDefinition, out var n)) return n;
                if (InterfazDe(x) is IPropertySymbol i && nombresDeIndexador.TryGetValue(i.OriginalDefinition, out n)) return n;
            }
            return ("get", "set");
        }

        static bool ConOpcionales(IPropertySymbol p) => p.Parameters.Any(x => x.IsOptional || x.IsParams);

        /// Antes de escribir nada: en cada tipo, de los indexadores que en JC tendrían la misma firma, el segundo y los demás
        /// cambian de nombre (`get_2`, `set_2`…). Qué indexador usa cada `x[i]` lo dice Roslyn.
        void BuscaIndexadores(IEnumerable<INamedTypeSymbol> tipos)
        {
            foreach (var c in tipos)
                foreach (var grupo in c.GetMembers().OfType<IPropertySymbol>()
                             .Where(p => p.IsIndexer && p.ExplicitInterfaceImplementations.Length == 0 && !p.IsOverride)
                             .GroupBy(FirmaDeIndexador))
                {
                    int k = 1;
                    foreach (var p in grupo.Skip(1))
                    {
                        k++;
                        if (!nombresDeIndexador.ContainsKey(p.OriginalDefinition))
                            nombresDeIndexador[p.OriginalDefinition] = ("get_" + k, "set_" + k);
                    }
                }
        }

        /// ¿Implementa este indexador uno de una interfaz (sin ser una explícita)?
        bool ImplementaUnaInterfaz(IPropertySymbol s) =>
            s.ContainingType.AllInterfaces.SelectMany(i => i.GetMembers().OfType<IPropertySymbol>().Where(x => x.IsIndexer))
             .Any(mi => SymbolEqualityComparer.Default.Equals(s.ContainingType.FindImplementationForInterfaceMember(mi), s));

        /// Los argumentos de `x[…]`. Sin opcionales, `params` ni nombres, cada uno a su parámetro (un número que va a un `T`, en
        /// su caja). Si no, como los de una llamada a su `get` (Argumentos): lo que se salta, escrito —su declaración no lleva
        /// valores—, un `params`, su array, y con nombre, en su orden.
        string ArgsDeIndice(ElementAccessExpressionSyntax ea, IPropertySymbol p)
        {
            if (!ConOpcionales(p) && (!ea.ArgumentList.Arguments.Any(a => a.NameColon != null) || NombresEnSuOrden(ea, p)))
                return ArgumentosEnGenerico(ea.ArgumentList.Arguments, ((IPropertySymbol) p.OriginalDefinition).Parameters);
            var g = p.GetMethod;
            if (g == null) return Rechaza(ea, Porque.Pendiente("un indexador sin get con parámetros opcionales, params o con nombre"));
            enLaLlamada[DondeSeDeclara(g)] = true;
            return Argumentos(ea.ArgumentList, g, ea);
        }

        /// ¿Van los argumentos con nombre en el orden de los parámetros, y todos (`base[i: i]`, test-named-01)? Entonces el
        /// nombre no cambia nada: se escriben como vienen.
        static bool NombresEnSuOrden(ElementAccessExpressionSyntax ea, IPropertySymbol p)
        {
            var args = ea.ArgumentList.Arguments;
            if (args.Count != p.Parameters.Length) return false;
            for (int i = 0; i < args.Count; i++)
                if (args[i].NameColon != null && args[i].NameColon.Name.Identifier.ValueText != p.Parameters[i].Name) return false;
            return true;
        }

        /// ¿Se puede leer dos veces sin que cambie nada? Lo simple, y un array escrito de cosas simples (`new string[] { "A" }`).
        bool SinEfectos(ExpressionSyntax e) =>
            EsSimple(e) || e is ThisExpressionSyntax || e is BaseExpressionSyntax
            || (e is ArrayCreationExpressionSyntax ac && ac.Initializer != null && ac.Initializer.Expressions.All(SinEfectos))
            || (e is ImplicitArrayCreationExpressionSyntax ia && ia.Initializer.Expressions.All(SinEfectos));

        /// `x[i] = v`, y `x[i] += v`, por la llamada (`x.set(i, v)`; `x.set(i, x.get(i) + v)`): con otro nombre, opcionales,
        /// `params`, con nombres, varios índices o `base[i]`. El compuesto, con `x` y los índices sin nada que calcular (se leen
        /// dos veces), un operador de C# y sin conversiones por medio (salvo la de una referencia, la de la suma de cadenas).
        string AsignaIndice(AssignmentExpressionSyntax c, ElementAccessExpressionSyntax ea)
        {
            var p = (IPropertySymbol) m.GetSymbolInfo(ea).Symbol;
            var (get, set) = NombresDeIndexador(p);
            string recv = ea.Expression is BaseExpressionSyntax ? "base" : ObjetoDe(ea.Expression, p);   // `((I) t)` (el tema 22)
            string args = ArgsDeIndice(ea, p);
            if (c.IsKind(SyntaxKind.SimpleAssignmentExpression))
                return recv + "." + set + "(" + args + ", " + EntraEnGenerico(c.Right, Declarado(p)) + ")";
            var op = m.GetOperation(c) as ICompoundAssignmentOperation;
            bool simples = SinEfectos(ea.Expression) && ea.ArgumentList.Arguments.All(a => SinEfectos(a.Expression));
            if (!simples || op == null || op.OperatorMethod != null || p.OriginalDefinition.Type is ITypeParameterSymbol || !op.InConversion.IsIdentity
                || !(op.OutConversion.IsIdentity || (op.OutConversion.IsReference && op.OutConversion.IsImplicit)))
                return Rechaza(c, Porque.Pendiente("un compuesto sobre `x[i]` por la llamada, con algo que calcula o con conversiones"));
            string signo = c.OperatorToken.Text.Substring(0, c.OperatorToken.Text.Length - 1);
            string actual = recv + "." + get + "(" + args + ")";
            bool cadena = signo == "+" && (EsCadena(m.GetTypeInfo(c.Right).Type) || EsCadena(p.Type));
            string nuevo = cadena ? "(\"\" + " + actual + " + " + Atomo(c.Right) + ")" : actual + " " + signo + " " + Atomo(c.Right);
            return recv + "." + set + "(" + args + ", " + nuevo + ")";
        }

        /// Lo que falta en una clase que implementa con un indexador normal uno de interfaz que cambió de nombre (`I_get`): los
        /// métodos con esos nombres, que le reenvían. Si su padre ya lo hace, y con el mismo, no hace falta.
        void ReenviaIndexadores(INamedTypeSymbol s)
        {
            foreach (var i in s.AllInterfaces.Where(DelPrograma))
                foreach (var mi in i.GetMembers().OfType<IPropertySymbol>().Where(x => x.IsIndexer && nombresDeIndexador.ContainsKey(x.OriginalDefinition)))
                {
                    var impl = s.FindImplementationForInterfaceMember(mi) as IPropertySymbol;
                    if (impl == null || InterfazDe(impl) != null) continue;      // la explícita ya lleva esos nombres
                    var padre = s.BaseType;
                    if (padre != null && padre.AllInterfaces.Contains(i, SymbolEqualityComparer.Default)
                        && SymbolEqualityComparer.Default.Equals(padre.FindImplementationForInterfaceMember(mi), impl)) continue;
                    var donde = Declaracion(s);
                    var (g, st) = NombresDeIndexador(mi);
                    var (ig, ist) = NombresDeIndexador(impl);
                    string tipo = Tipo(impl.Type, donde);
                    string ps = string.Join(", ", impl.Parameters.Select(x => Tipo(x.Type, donde) + " " + Ident(x.Name)));
                    string args = string.Join(", ", impl.Parameters.Select(x => Ident(x.Name)));
                    if (mi.GetMethod != null)
                    {
                        Linea("@implement{ " + NombreTipo(i) + " }");
                        Linea("public function " + tipo + " " + g + "(" + ps + ")");
                        Linea("{");
                        Linea("   return this." + ig + "(" + args + ");");
                        Linea("}");
                    }
                    if (mi.SetMethod != null)
                    {
                        Linea("@implement{ " + NombreTipo(i) + " }");
                        Linea("public function void " + st + "(" + ps + (ps.Length > 0 ? ", " : "") + tipo + " value)");
                        Linea("{");
                        Linea("   this." + ist + "(" + args + (args.Length > 0 ? ", " : "") + "value);");
                        Linea("}");
                    }
                }
        }
    }
}
