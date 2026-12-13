from utilidades.validaciones import validar_numero
import math

import sympy as sp
from utilidades.funciones import x

def error_absoluto(valor_exacto, valor_aproximado):
    """
    Calcula el error absoluto.
    """

    return abs(valor_exacto - valor_aproximado)


def error_relativo(valor_exacto, valor_aproximado):
    """
    Calcula el error relativo.
    """

    if valor_exacto == 0:
        return None

    return (
        error_absoluto(valor_exacto, valor_aproximado)
        / abs(valor_exacto)
    )


def error_porcentual(valor_exacto, valor_aproximado):
    """
    Calcula el error porcentual.
    """

    relativo = error_relativo(
        valor_exacto, valor_aproximado
    )

    if relativo is None:
        return None

    return relativo * 100


def calcular_errores(valor_exacto, valor_aproximado):
    """
    Calcula y retorna todos los errores.
    """

    valor_exacto = validar_numero(
        valor_exacto, "Valor exacto"
    )

    valor_aproximado = validar_numero(
        valor_aproximado, "Valor aproximado"
    )

    return {
        "valor_exacto": valor_exacto,
        "valor_aproximado": valor_aproximado,

        "error_absoluto": error_absoluto(
            valor_exacto, valor_aproximado
        ),

        "error_relativo": error_relativo(
            valor_exacto, valor_aproximado
        ),

        "error_porcentual": error_porcentual(
            valor_exacto, valor_aproximado
        )
    }

def calcular_cota_interpolacion(funcion, nodos, punto):
    """Calcula la cota del residuo de interpolación en un punto."""
    orden = len(nodos)
    derivada = sp.diff(funcion, x, orden)
    extremos = [min(min(nodos), punto), max(max(nodos), punto)]
    intervalo = sp.Interval(*(sp.Rational(str(v)) for v in extremos))

    try:
        dominio = sp.calculus.util.continuous_domain(derivada, x, sp.S.Reals)
        if intervalo.is_subset(dominio) is not True:
            raise ValueError("La derivada no es continua en el intervalo de nodos y evaluación.")
    except Exception as error:
        return {"derivada": derivada, "orden": orden, "M": None,
                "cota_error": None, "diagnostico": str(error)}

    try:
        # M = max |f^(n+1)(x)| en el intervalo que contiene nodos y punto.
        maximo = sp.N(sp.calculus.util.maximum(sp.Abs(derivada), x, intervalo))
        if maximo.is_real is not True or maximo.is_finite is not True:
            raise ValueError("SymPy no encontró un máximo real y finito.")
        M = float(maximo)
    except Exception as error_maximo:
        # Respaldo exacto: evaluar extremos y puntos donde la derivada
        # de f^(n+1) se anula.
        try:
            candidatos = list(intervalo.args)
            siguiente = sp.diff(derivada, x)
            if siguiente != 0:
                trigonometria = list(siguiente.atoms(sp.sin, sp.cos))
                puntos_trig = None
                if len(trigonometria) == 1:
                    trig = trigonometria[0]
                    factor = sp.simplify(siguiente / trig)
                    argumento = trig.args[0]
                    puntos_trig = []
                    pendiente = sp.diff(argumento, x)
                    if (not pendiente.has(x) and pendiente.is_real is True and pendiente != 0
                            and not factor.has(x) and factor.is_finite is True):
                        intercepto = argumento.subs(x, 0)
                        base = 0 if trig.func == sp.sin else sp.pi / 2
                        u0 = float(pendiente * intervalo.start + intercepto)
                        u1 = float(pendiente * intervalo.end + intercepto)
                        minimo_u, maximo_u = min(u0, u1), max(u0, u1)
                        k0 = math.floor((minimo_u - float(base)) / math.pi) - 1
                        k1 = math.ceil((maximo_u - float(base)) / math.pi) + 1
                        puntos_trig = []
                        for k in range(k0, k1 + 1):
                            raiz = sp.N((base + k * sp.pi - intercepto) / pendiente)
                            if float(intervalo.start) <= float(raiz) <= float(intervalo.end):
                                puntos_trig.append(raiz)
                if puntos_trig is not None:
                    candidatos.extend(puntos_trig)
                else:
                    criticos = sp.solveset(siguiente, x, domain=intervalo)
                    if criticos is sp.EmptySet or isinstance(criticos, sp.FiniteSet):
                        candidatos.extend(list(criticos))
                    else:
                        raise ValueError(f"Conjunto crítico no resuelto: {criticos}")
            valores = [sp.N(sp.Abs(derivada.subs(x, c))) for c in candidatos]
            maximo = max(valores, key=float)
            M = float(maximo)
        except Exception as error_respaldo:
            detalle = f"Máximo: {error_maximo}. Respaldo: {error_respaldo}"
            return {"derivada": derivada, "orden": orden, "M": None,
                    "cota_error": None, "diagnostico": detalle}

    producto = 1.0
    for xi in nodos:
        producto *= abs(punto - xi)
    cota = M * producto / float(sp.factorial(orden))
    return {"derivada": derivada, "orden": orden, "M": M,
            "cota_error": cota, "diagnostico": None}


