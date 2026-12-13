from utilidades.validaciones import validar_numero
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
            raise ValueError("La derivada no es continua en el intervalo.")

        candidatos = list(intervalo.args)
        derivada_siguiente = sp.diff(derivada, x)
        if derivada_siguiente != 0:
            criticos = sp.solveset(derivada_siguiente, x, domain=intervalo)
            if criticos is sp.EmptySet or isinstance(criticos, sp.FiniteSet):
                candidatos.extend(list(criticos))
            else:
                # function_range permite resolver otros casos simbólicos.
                rango = sp.calculus.util.function_range(sp.Abs(derivada), x, intervalo)
                if isinstance(rango, sp.Interval):
                    maximo = rango.sup
                elif isinstance(rango, sp.FiniteSet) and rango:
                    maximo = max(rango, key=lambda v: float(v))
                elif isinstance(rango, sp.Union):
                    maximo = max((parte.sup for parte in rango.args if isinstance(parte, sp.Interval)), key=lambda v: float(v))
                else:
                    raise ValueError("No se pudo acotar la derivada en el intervalo.")
                candidatos = []
        if candidatos:
            maximo = max((sp.Abs(derivada.subs(x, c)).evalf() for c in candidatos), key=lambda v: float(v))

        if maximo.is_real is not True or maximo.is_finite is not True:
            raise ValueError("El máximo de la derivada no es finito.")
        M = float(maximo)
        producto = 1.0
        for xi in nodos:
            producto *= abs(punto - xi)
        cota = M * producto / float(sp.factorial(orden))
        return {"derivada": derivada, "orden": orden, "M": M, "cota_error": cota}
    except Exception:
        return {"derivada": derivada, "orden": orden, "M": None, "cota_error": None}

