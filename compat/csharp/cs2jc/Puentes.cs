// El método puente (V9 H4, el tema 22; Eduardo: «OK, por el traductor»): lo que implementa o redefine con un tipo concreto
// lo que se declaró con `T`. En JC `T` se borra: la interfaz dice `Object Get ()` y la clase `int Get ()`, que no es el mismo
// método, y JC no deja que sí lo sea (ni con otra clase: no acepta otro tipo de retorno, lo dijo una sonda). Como Java, la
// clase lleva un puente: un método con el nombre y la firma borrada de lo declarado, que le reenvía al suyo, sacando de su
// caja (o con su cast) lo que entra, y metiendo en ella lo que sale. El suyo, como JC no distingue dos métodos por lo que
// devuelven, lleva otro nombre, como un miembro oculto (`X_Get`, Explicitas.cs): quien lo llama por la clase, o lo redefine,
// va a él; quien lo llama por la interfaz o por el padre, al puente, que es lo que C# hace con el mismo método.
// Sólo los métodos (no las propiedades ni los indexadores), sin parámetros de tipo propios, que implementan o redefinen una
// cosa (o varias con la misma firma) y nada con la suya; lo demás, como estaba: no se traduce.
using System.Collections.Generic;
using System.Linq;
using Microsoft.CodeAnalysis;

namespace Cs2Jc
{
    sealed partial class Traductor
    {
        /// Un puente: lo declarado (el método de la interfaz o del padre, el de su declaración, con `T`), el de la clase que lo
        /// implementa o lo redefine, el nombre en JC de lo declarado y lo que se le anota.
        sealed class Puente
        {
            public IMethodSymbol Declarado, Real;
            public string Nombre, Anotacion;
        }

        /// Los puentes que escribe cada clase.
        readonly Dictionary<INamedTypeSymbol, List<Puente>> puentes = new Dictionary<INamedTypeSymbol, List<Puente>>(SymbolEqualityComparer.Default);
        /// De cada método con puente, lo declarado que cubre (de las interfaces, o el del padre). En JC ya no implementa ni
        /// redefine nada: no lleva anotaciones.
        readonly Dictionary<ISymbol, HashSet<ISymbol>> conPuente = new Dictionary<ISymbol, HashSet<ISymbol>>(SymbolEqualityComparer.Default);

        /// ¿Cubre un puente lo que `cm` implementa de `im`?
        bool Puenteado(IMethodSymbol cm, IMethodSymbol im) =>
            conPuente.TryGetValue(cm.OriginalDefinition, out var ds) && ds.Contains(im.OriginalDefinition);

        /// ¿Tiene `s` un puente (y en JC, otro nombre y ninguna anotación)?
        bool TienePuente(ISymbol s) => s is IMethodSymbol && conPuente.ContainsKey(s.OriginalDefinition);

        /// Antes de escribir nada: qué métodos llevan puente, y su nombre en JC.
        void BuscaPuentes(IEnumerable<INamedTypeSymbol> tipos)
        {
            foreach (var c in tipos.Where(t => t.TypeKind == TypeKind.Class || (t.TypeKind == TypeKind.Struct && EsStructSinEstado(t))))
                foreach (var cm in c.GetMembers().OfType<IMethodSymbol>())
                {
                    if (cm.IsStatic || cm.IsImplicitlyDeclared || cm.IsGenericMethod) continue;
                    if (cm.MethodKind != MethodKind.Ordinary && cm.MethodKind != MethodKind.ExplicitInterfaceImplementation) continue;
                    var implementa = c.AllInterfaces.Where(DelPrograma)
                        .SelectMany(i => i.GetMembers().OfType<IMethodSymbol>().Where(x => x.MethodKind == MethodKind.Ordinary))
                        .Where(im => SymbolEqualityComparer.Default.Equals(c.FindImplementationForInterfaceMember(im), cm)).ToList();
                    var padre = cm.OverriddenMethod != null && DelPrograma(cm.OverriddenMethod) ? cm.OverriddenMethod : null;
                    var distintos = implementa.Where(im => FirmaBorrada(im) != FirmaBorrada(cm)).ToList();
                    bool redefine = padre != null && FirmaBorrada(padre) != FirmaBorrada(cm);
                    if (distintos.Count == 0 && !redefine) continue;
                    // una sola cosa (o varias con la misma firma), y nada con la suya: con otro nombre, eso dejaría de cubrirlo
                    if (redefine ? implementa.Count > 0
                                 : padre != null || distintos.Count < implementa.Count || distintos.Select(FirmaBorrada).Distinct().Count() > 1)
                        continue;
                    var declarado = redefine ? padre : distintos[0];
                    if (!SePuedePuentear(declarado.OriginalDefinition, cm, c)) continue;
                    string nombre = NombreMetodo(declarado);
                    if (!ocultos.ContainsKey(cm.OriginalDefinition)) ocultos[cm.OriginalDefinition] = NombreTipo(c) + "_" + Ident(declarado.Name);
                    conPuente[cm.OriginalDefinition] = new HashSet<ISymbol>(
                        (redefine ? new[] { padre } : distintos.ToArray()).Select(x => x.OriginalDefinition), SymbolEqualityComparer.Default);
                    string anotacion = redefine ? "@override{}"
                        : "@implement{ " + string.Join(", ", distintos.Select(x => NombreTipo(x.ContainingType)).Distinct()) + " }";
                    if (!puentes.TryGetValue(c, out var lista)) puentes[c] = lista = new List<Puente>();
                    lista.Add(new Puente { Declarado = declarado.OriginalDefinition, Real = cm, Nombre = nombre, Anotacion = anotacion });
                }
        }

        /// ¿Se puede escribir el puente? Los mismos parámetros, sin `ref`, `out` ni `params`; lo que cambia, un número con su caja
        /// de BP, o una referencia (con su cast); un array no va donde va un `T` (en JC no es un objeto). Y que en la clase no haya
        /// ya otro método con el nombre y los parámetros del puente.
        bool SePuedePuentear(IMethodSymbol declarado, IMethodSymbol real, INamedTypeSymbol c)
        {
            if (declarado.Parameters.Length != real.Parameters.Length || declarado.IsGenericMethod) return false;
            bool Cambia(ITypeSymbol d, ITypeSymbol r)
            {
                if (EnFirma(d) == EnFirma(r)) return true;
                if (r is IArrayTypeSymbol || d is IArrayTypeSymbol) return false;
                if (r.IsValueType && !EsStructSinEstado(r)) return ClaseDeCaja(r) != null;
                return true;
            }
            for (int i = 0; i < real.Parameters.Length; i++)
            {
                var d = declarado.Parameters[i];
                var r = real.Parameters[i];
                if (d.RefKind != RefKind.None || r.RefKind != RefKind.None || d.IsParams || r.IsParams || !Cambia(d.Type, r.Type)) return false;
            }
            if (declarado.ReturnsVoid != real.ReturnsVoid || (!real.ReturnsVoid && !Cambia(declarado.ReturnType, real.ReturnType))) return false;
            string firma = string.Join(",", declarado.Parameters.Select(p => EnFirma(p.Type)));
            return !c.GetMembers().OfType<IMethodSymbol>().Any(o => !SymbolEqualityComparer.Default.Equals(o, real) && o.MethodKind == MethodKind.Ordinary
                && Ident(o.Name) == NombreDe(declarado) && string.Join(",", o.Parameters.Select(p => EnFirma(p.Type))) == firma);
        }

        /// Los puentes de la clase que se está escribiendo: el nombre y la firma de lo declarado (sin `T`), y el reenvío al suyo.
        void EmitePuentes(INamedTypeSymbol s)
        {
            if (!puentes.TryGetValue(s, out var lista)) return;
            var donde = Declaracion(s);
            foreach (var p in lista)
            {
                var dps = p.Declarado.Parameters;
                var rps = p.Real.Parameters;
                string acceso = p.Anotacion == "@override{}" ? AccesoDe(p.Declarado) : "public";
                Linea(p.Anotacion);
                Linea(acceso + " function " + Tipo(p.Declarado.ReturnType, donde) + " " + p.Nombre + "("
                      + string.Join(", ", dps.Select((x, i) => Tipo(x.Type, donde) + " " + Ident(rps[i].Name))) + ")");
                Linea("{");
                string args = string.Join(", ", rps.Select((x, i) => EntraEnPuente(dps[i].Type, x.Type, Ident(x.Name), donde)));
                string llamada = "this." + NombreMetodo(p.Real) + "(" + args + ")";
                Linea("   " + (p.Real.ReturnsVoid ? llamada : "return " + SaleDePuente(p.Declarado.ReturnType, p.Real.ReturnType, llamada)) + ";");
                Linea("}");
            }
        }

        /// Lo que entra por el puente, como lo quiere el método de la clase: un número, fuera de su caja; una referencia, con
        /// su cast.
        string EntraEnPuente(ITypeSymbol declarado, ITypeSymbol real, string x, SyntaxNode donde)
        {
            if (EnFirma(declarado) == EnFirma(real)) return x;
            if (real.IsValueType && !EsStructSinEstado(real)) return "((" + ClaseDeCaja(real) + ") " + x + ").value()";
            return "((" + TipoPlano(real, donde) + ") " + x + ")";
        }

        /// Lo que sale del método de la clase, como lo da lo declarado: un número, en su caja; una referencia, tal cual (va
        /// hacia arriba).
        string SaleDePuente(ITypeSymbol declarado, ITypeSymbol real, string llamada)
        {
            if (EnFirma(declarado) == EnFirma(real)) return llamada;
            if (real.IsValueType && !EsStructSinEstado(real)) return "new " + ClaseDeCaja(real) + "(" + llamada + ")";
            return llamada;
        }
    }
}
