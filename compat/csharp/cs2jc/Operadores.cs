// Los operadores propios de C# en JC (V9 H4, #745, el tema 16; Eduardo, 28-nov: «OK, haz el tema 16 por el traductor»).
// JC no tiene la sobrecarga de operadores, y para traducirlos no hace falta: en C#, un operador es un método estático
// (`op_Addition`) y su uso, una llamada. Así se escriben: cada `operator +` de una clase, una función estática suya con ese
// nombre (una conversión, con el tipo al que convierte, `op_Implicit_int`: dos pueden diferir sólo en eso, y JC no elige
// por lo que devuelve); y cada uso —`a + b`, `-a`, una conversión implícita o un cast, `a += b`, `a++`, `a && b` con su `&`
// y su `false`, `if (a)` con su `true`—, su llamada. El lenguaje, el compilador y las VMs, igual.
using System.Linq;
using System.Text.RegularExpressions;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.CSharp.Syntax;
using Microsoft.CodeAnalysis.Operations;

namespace Cs2Jc
{
    sealed partial class Traductor
    {
        /// ¿Un operador propio, de una clase del programa?
        bool EsOperadorPropio(IMethodSymbol op) =>
            op != null && DelPrograma(op) && (op.MethodKind == MethodKind.UserDefinedOperator || op.MethodKind == MethodKind.Conversion);

        /// El nombre de su función: el de .NET (`op_Addition`, `op_Equality`…); el de una conversión, con los tipos de C# de
        /// los que sale y a los que llega (`op_Implicit_Euro_int`): dos pueden diferir sólo en lo que dan, y en JC un enum es un
        /// int y un uint, un long (test-801, test-882).
        static string NombreDeOperador(IMethodSymbol op, SyntaxNode donde)
        {
            var o = op.OriginalDefinition;
            if (o.MethodKind != MethodKind.Conversion) return o.Name;
            string Plano(ITypeSymbol t) => Regex.Replace(t.ToDisplayString(SymbolDisplayFormat.MinimallyQualifiedFormat), "[^A-Za-z0-9]", "_");
            return o.Name + "_" + Plano(o.Parameters[0].Type) + "_" + Plano(o.ReturnType);
        }

        /// `public static V operator + (V a, V b) { … }` y `public static implicit operator int (Euro e) { … }`: una función
        /// estática de la clase, con el nombre de su operador. Uno `checked` (C# 11), fuera, como `checked`; uno de una
        /// interfaz (`static abstract`), todavía no.
        void EmiteOperador(BaseMethodDeclarationSyntax d)
        {
            var s = m.GetDeclaredSymbol(d) as IMethodSymbol;
            if (s == null) { RechazaNodo(d); return; }
            var conCheck = d is OperatorDeclarationSyntax od ? od.CheckedKeyword : ((ConversionOperatorDeclarationSyntax) d).CheckedKeyword;
            if (!conCheck.IsKind(SyntaxKind.None)) { Rechaza(d, Porque.Fuera(Porque.Checked)); return; }
            if (s.IsAbstract || s.IsVirtual) { Rechaza(d, Porque.Pendiente("un operador abstracto o virtual (de una interfaz)")); return; }
            var tipo = d is OperatorDeclarationSyntax o ? o.ReturnType : ((ConversionOperatorDeclarationSyntax) d).Type;
            Linea("public static function " + Tipo(s.ReturnType, tipo) + " " + NombreDeOperador(s, d) + "(" + Parametros(d.ParameterList) + ")");
            Cuerpo(d.Body, d.ExpressionBody, false);
        }

        /// La llamada a un operador propio, con sus argumentos ya escritos. El de una clase genérica que da su `T`: lo que da,
        /// fuera de su caja o con su cast (como SaleDeGenerico), que en JC el `T` es un Object.
        string LlamaOperador(IMethodSymbol op, SyntaxNode donde, params string[] args)
        {
            if (args.Contains(Hueco)) return Hueco;
            string r = Receptor(op.ContainingType, donde) + "." + NombreDeOperador(op, donde) + "(" + string.Join(", ", args) + ")";
            if (!(op.OriginalDefinition.ReturnType is ITypeParameterSymbol) || op.ReturnType is ITypeParameterSymbol) return r;
            var real = op.ReturnType;
            if (real.IsValueType)
            {
                string caja = ClaseDeCaja(real);
                return caja == null ? Rechaza(donde, Porque.Pendiente("un genérico de " + NombreCompleto(real))) : "((" + caja + ") " + r + ").value()";
            }
            return real.SpecialType == SpecialType.System_Object ? r : "((" + TipoPlano(real, donde) + ") " + r + ")";
        }

        /// Un operando, como argumento del parámetro `i` de `op`: lo que va a un `T`, en su caja; un número de otro tipo, con
        /// su conversión escrita; lo demás, con la de su sitio (otra conversión propia, también).
        string ArgumentoDeOperador(ExpressionSyntax e, IMethodSymbol op, int i)
        {
            var declarado = op.OriginalDefinition.Parameters[i].Type;
            if (declarado is ITypeParameterSymbol) return EntraEnGenerico(e, declarado);
            return ArgumentoDe(e, op.Parameters[i]);
        }

        /// `a + b`, `a == b`… con un operador propio: su llamada. `a && b` (y `a || b`), con su `&` (o `|`) y su `false` (o
        /// `true`): como C#, `T.op_False(a) ? a : T.op_BitwiseAnd(a, b)`, con `a` en una variable (se lee dos veces).
        string OperadorBinario(BinaryExpressionSyntax b, IBinaryOperation bo)
        {
            var op = bo.OperatorMethod;
            if (bo.IsLifted) return Rechaza(b, Porque.Pendiente("un operador propio con un T?"));
            if (b.IsKind(SyntaxKind.LogicalAndExpression) || b.IsKind(SyntaxKind.LogicalOrExpression))
            {
                var u = OperadorDeVerdad(m.GetTypeInfo(b.Left).Type, b.IsKind(SyntaxKind.LogicalAndExpression) ? "op_False" : "op_True");
                if (!EsOperadorPropio(u) || !EsSimple(b.Left))
                    return Rechaza(b, Porque.Pendiente("&& o || con operadores propios, sobre algo que calcula"));
                string x = ArgumentoDeOperador(b.Left, u, 0);
                return "(" + LlamaOperador(u, b, x) + " ? " + x + " : " + LlamaOperador(op, b, x, ArgumentoDeOperador(b.Right, op, 1)) + ")";
            }
            return LlamaOperador(op, b, ArgumentoDeOperador(b.Left, op, 0), ArgumentoDeOperador(b.Right, op, 1));
        }

        /// `-a`, `!a`, `~a`, `+a` con un operador propio: su llamada.
        string OperadorUnario(PrefixUnaryExpressionSyntax pu, IUnaryOperation uo)
        {
            if (uo.IsLifted) return Rechaza(pu, Porque.Pendiente("un operador propio con un T?"));
            return LlamaOperador(uo.OperatorMethod, pu, ArgumentoDeOperador(pu.Operand, uo.OperatorMethod, 0));
        }

        /// Una conversión propia que C# aplica en su sitio (`Euro e = 5;`, `int n = euro;`): la llamada a la del operador, con
        /// lo de antes (`5` a su parámetro, si es otro número) y lo de después (lo que da, al tipo del sitio) escrito.
        string ConversionPropia(ExpressionSyntax e, IMethodSymbol op)
        {
            if (!EsOperadorPropio(op)) return Rechaza(e, op == null ? Porque.H7(Porque.Operadores) : Porque.DeNet("conversión " + NombreCompleto(op.ContainingType)));
            var de = m.GetTypeInfo(e).Type;
            var p = op.Parameters[0].Type;
            string x = ExprBase(e);
            if (x == Hueco) return Hueco;
            if (de != null && !SymbolEqualityComparer.Default.Equals(de, p))
            {
                if (EsNumerico(de) && EsNumerico(p)) x = "(" + Tipo(p, e) + ") (" + x + ")";
                else if (de.IsValueType || p.IsValueType) return Rechaza(e, Porque.Pendiente("una conversión propia con otra delante"));
            }
            string r = LlamaOperador(op, e, x);
            var a = m.GetTypeInfo(e).ConvertedType;
            if (a != null && !SymbolEqualityComparer.Default.Equals(a, op.ReturnType))
            {
                if (EsNumerico(a) && EsNumerico(op.ReturnType)) r = "((" + Tipo(a, e) + ") " + r + ")";
                else if (a.IsValueType || op.ReturnType.IsValueType) return Rechaza(e, Porque.Pendiente("una conversión propia con otra detrás"));
            }
            return r;
        }

        /// `(T) x` con una conversión propia (implícita o explícita): su llamada; lo que da, al tipo del cast (un número, con
        /// su conversión; una clase, con su cast: `(Y) A.op_Explicit_X(a)`, que lanza si no es una Y, como en C#).
        string CastPropio(CastExpressionSyntax c, IMethodSymbol op)
        {
            var a = m.GetTypeInfo(c).Type;
            string r = LlamaOperador(op, c, ArgumentoDeOperador(c.Expression, op, 0));
            if (r == Hueco || a == null || SymbolEqualityComparer.Default.Equals(a, op.ReturnType)) return r;
            if (EsNumerico(a) && EsNumerico(op.ReturnType)) return "((" + Tipo(a, c) + ") " + r + ")";
            if (!a.IsValueType && !op.ReturnType.IsValueType) return "((" + TipoPlano(a, c.Type) + ") " + r + ")";
            return Rechaza(c, Porque.Pendiente("una conversión propia con otra detrás"));
        }

        /// La conversión de un cast que Roslyn no cuelga de él (su `GetOperation` da null): una propia con otra detrás —`(Y) a`,
        /// con `explicit operator X (A)` y `Y : X`—, que son dos, las dos «implícitas» y con el cast por sintaxis (test-115,
        /// test-119; visto con una sonda). Se busca desde la operación de arriba: la de fuera, la primera.
        IConversionOperation ConversionEscondida(CastExpressionSyntax c) =>
            c.Ancestors().Select(a => m.GetOperation(a)).FirstOrDefault(o => o != null)?
             .DescendantsAndSelf().OfType<IConversionOperation>().FirstOrDefault(o => o.Syntax == c);

        /// `a += b` con un operador propio: `a = T.op_Addition(a, b)`. `a`, una variable, un parámetro o un campo, que se lee
        /// y se escribe; sin conversiones por medio.
        string CompuestoPropio(AssignmentExpressionSyntax a, ICompoundAssignmentOperation ca)
        {
            if (ca.IsLifted || !EsSimple(a.Left) || !ca.InConversion.IsIdentity || !ca.OutConversion.IsIdentity)
                return Rechaza(a, Porque.Pendiente("un compuesto con un operador propio sobre algo que calcula, o con conversiones"));
            return TalCual(a.Left) + " = " + LlamaOperador(ca.OperatorMethod, a, Expr(a.Left), ArgumentoDeOperador(a.Right, ca.OperatorMethod, 1));
        }

        /// ¿Un `++` o un `--` sobre una clase sin su operador? C# lo hace con el de un número, y las conversiones propias de
        /// ida y vuelta por dentro (`a = (A) ((int) a + 1)`, test-450): eso, todavía no.
        bool IncConConversiones(ExpressionSyntax operando)
        {
            var t = m.GetTypeInfo(operando).Type;
            return t != null && !EsNumerico(t) && !EsEnum(t) && !EsEnumEntero(t) && !EsNullable(t) && t.TypeKind != TypeKind.Pointer
                   && !(m.GetOperation(operando.Parent) is IIncrementOrDecrementOperation io && io.OperatorMethod != null);
        }

        /// `a++` o `++a` con un operador propio, como sentencia: `a = T.op_Increment(a)`.
        string IncPropio(ExpressionSyntax operando, IIncrementOrDecrementOperation io, SyntaxNode donde)
        {
            if (io.IsLifted || !EsSimple(operando)) return Rechaza(donde, Porque.Pendiente("++ o -- propio sobre algo que calcula"));
            return TalCual(operando) + " = " + LlamaOperador(io.OperatorMethod, donde, ArgumentoDeOperador(operando, io.OperatorMethod, 0));
        }

        /// Una condición (if, while, do, for, ?:) de una clase con su `operator true`: `T.op_True(x)`, como C#. Una que es
        /// bool, o que llega a bool por una conversión propia (ya escrita en `x`), tal cual.
        string CondicionPropia(ExpressionSyntax c, string x)
        {
            var t = m.GetTypeInfo(c).Type;
            if (x == Hueco || t == null || t.SpecialType == SpecialType.System_Boolean || m.GetConversion(c).IsUserDefined) return x;
            var verdad = OperadorDeVerdad(t, "op_True");
            return EsOperadorPropio(verdad) ? LlamaOperador(verdad, c, x) : x;
        }

        /// El `operator true` (`op_True`) o el `operator false` (`op_False`) de un tipo, o de su base; null si no lo tiene.
        static IMethodSymbol OperadorDeVerdad(ITypeSymbol t, string nombre)
        {
            for (var b = t as INamedTypeSymbol; b != null; b = b.BaseType)
            {
                var o = b.GetMembers(nombre).OfType<IMethodSymbol>().FirstOrDefault(x => x.MethodKind == MethodKind.UserDefinedOperator);
                if (o != null) return o;
            }
            return null;
        }
    }
}
