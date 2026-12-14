from utilidades.validaciones import validar_numero
import math

import numpy as np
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

def _elementos_conjunto_finito(conjunto):
    """Extrae raíces de un conjunto SymPy solo si la enumeración es completa."""
    if conjunto == sp.S.EmptySet:
        return []
    if isinstance(conjunto, sp.FiniteSet):
        return list(conjunto)
    if isinstance(conjunto, sp.Union):
        elementos = []
        for parte in conjunto.args:
            elementos.extend(_elementos_conjunto_finito(parte))
        return elementos
    raise ValueError(
        "SymPy no pudo enumerar todos los puntos críticos del intervalo."
    )


def _evaluar_simbolico_finito(expresion):
    """Evalúa una expresión real y finita para los campos numéricos existentes."""
    valor = sp.N(expresion, 30)
    if valor.is_real is not True or valor.is_finite is not True:
        raise ValueError("La expresión produjo un valor no real o no finito.")
    resultado = float(valor)
    if not math.isfinite(resultado):
        raise ValueError("La evaluación excede el rango numérico finito.")
    return resultado


def _estimar_maximo_derivada(derivada, inicio, fin):
    """Busca máximos locales numéricos; el resultado es exploratorio, no una cota."""
    funcion = sp.lambdify(x, sp.Abs(derivada), modules="numpy")
    puntos = np.linspace(float(inicio), float(fin), 2049)

    with np.errstate(all="ignore"):
        valores = np.asarray(funcion(puntos), dtype=float)
    if valores.ndim == 0:
        valores = np.full_like(puntos, float(valores))
    valores = np.broadcast_to(valores, puntos.shape)
    validos = np.isfinite(valores)
    if not np.any(validos):
        return None

    mejor = float(np.max(valores[validos]))
    indices = [
        i for i in range(1, len(puntos) - 1)
        if validos[i - 1] and validos[i] and validos[i + 1]
        and valores[i] >= valores[i - 1]
        and valores[i] >= valores[i + 1]
    ]

    # Refina cada pico muestreado con búsqueda áurea en su vecindad.
    razon = (math.sqrt(5) - 1) / 2
    for indice in indices:
        izquierda, derecha = puntos[indice - 1], puntos[indice + 1]
        c = derecha - razon * (derecha - izquierda)
        d = izquierda + razon * (derecha - izquierda)
        fc = fd = float(valores[indice])
        for _ in range(80):
            try:
                fc = float(funcion(c))
                fd = float(funcion(d))
            except (TypeError, ValueError, OverflowError):
                break
            if not math.isfinite(fc) or not math.isfinite(fd):
                break
            if fc < fd:
                izquierda, c = c, d
                d = izquierda + razon * (derecha - izquierda)
            else:
                derecha, d = d, c
                c = derecha - razon * (derecha - izquierda)
        mejor = max(mejor, fc, fd)

    return mejor


def calcular_cota_interpolacion(funcion, nodos, punto):
    """Calcula una cota certificada o informa por qué no pudo certificarse.

    Para la cota se enumeran exactamente los puntos críticos de
    f^(n+1) en el intervalo cerrado. La búsqueda numérica de respaldo solo
    genera una estimación orientativa y nunca se etiqueta como cota.
    """
    orden = len(nodos)
    derivada = sp.simplify(sp.diff(funcion, x, orden))
    extremos = [min(min(nodos), punto), max(max(nodos), punto)]
    inicio, fin = (sp.Rational(str(v)) for v in extremos)
    intervalo = sp.Interval(inicio, fin)
    nodos_exactos = [sp.Rational(str(v)) for v in nodos]
    punto_exacto = sp.Rational(str(punto))
    producto_exacto = sp.prod(
        (sp.Abs(punto_exacto - nodo) for nodo in nodos_exactos),
        start=sp.Integer(1)
    )
    factorial = sp.factorial(orden)

    resultado = {
        "derivada": derivada,
        "orden": orden,
        "intervalo": (float(inicio), float(fin)),
        "intervalo_exacto": intervalo,
        "producto": _evaluar_simbolico_finito(producto_exacto),
        "producto_expresion": producto_exacto,
        "factorial": factorial,
        "M": None,
        "M_expresion": None,
        "cota_error": None,
        "cota_expresion": None,
        "estimacion_M": None,
        "certificada": False,
        "caso_nodo": producto_exacto == 0,
        "diagnostico": None,
    }

    # En un nodo el interpolante coincide exactamente con f, incluso si
    # determinar el máximo de la derivada no es necesario.
    if resultado["caso_nodo"]:
        resultado.update({
            "cota_error": 0.0,
            "cota_expresion": sp.Integer(0),
            "certificada": True,
        })
        return resultado

    try:
        dominio = sp.calculus.util.continuous_domain(
            derivada, x, sp.S.Reals
        )
    except Exception as error:
        resultado["diagnostico"] = (
            "No se pudo demostrar que la derivada sea continua en "
            f"{intervalo}: {error}"
        )
        return _agregar_estimacion_no_certificada(resultado, inicio, fin)

    try:
        derivada_continua = intervalo.is_subset(dominio) is True
    except Exception as error:
        resultado["diagnostico"] = (
            f"No se pudo verificar continuidad en {intervalo}: {error}"
        )
        return _agregar_estimacion_no_certificada(resultado, inicio, fin)

    if not derivada_continua:
        resultado["diagnostico"] = (
            "La derivada de orden "
            f"{orden} no está demostrada como continua en "
            f"el intervalo cerrado {intervalo}."
        )
        return _agregar_estimacion_no_certificada(resultado, inicio, fin)

    derivada_critica = sp.simplify(sp.diff(derivada, x))
    candidatos = [inicio, fin]

    try:
        if derivada_critica.is_zero is not True:
            dominio_critica = sp.calculus.util.continuous_domain(
                derivada_critica, x, sp.S.Reals
            )
            try:
                critica_continua = (
                    intervalo.is_subset(dominio_critica) is True
                )
            except Exception as error:
                raise ValueError(
                    "No se pudo verificar continuidad de la derivada "
                    f"crítica: {error}"
                ) from error
            if not critica_continua:
                raise ValueError(
                    "No se pudo demostrar que la derivada de "
                    "f^(n+1) exista y sea continua en todo el intervalo."
                )
            conjunto_critico = sp.solveset(
                derivada_critica, x, domain=intervalo
            )
            candidatos.extend(
                _elementos_conjunto_finito(conjunto_critico)
            )

        magnitudes = [
            sp.simplify(sp.Abs(derivada.subs(x, candidato)))
            for candidato in candidatos
        ]
        # Max sobre una lista finita de valores exactos es una expresión
        # simbólica exacta, aunque SymPy no la reduzca a un único término.
        M_expresion = sp.simplify(sp.Max(*magnitudes))
        cota_expresion = sp.simplify(
            M_expresion * producto_exacto / factorial
        )
        M = _evaluar_simbolico_finito(M_expresion)
        cota = _evaluar_simbolico_finito(cota_expresion)
        resultado.update({
            "M": M,
            "M_expresion": M_expresion,
            "cota_error": cota,
            "cota_expresion": cota_expresion,
            "certificada": True,
        })
        return resultado
    except Exception as error:
        resultado["diagnostico"] = (
            "SymPy no pudo certificar el máximo de la derivada "
            f"en {intervalo}: {error}"
        )
        return _agregar_estimacion_no_certificada(resultado, inicio, fin)


def _agregar_estimacion_no_certificada(resultado, inicio, fin):
    """Añade una estimación de M sin convertirla en una cota de error."""
    try:
        resultado["estimacion_M"] = _estimar_maximo_derivada(
            resultado["derivada"], inicio, fin
        )
    except Exception as error:
        resultado["estimacion_M"] = None
        resultado["diagnostico"] += (
            f" La estimación numérica de respaldo también falló: {error}"
        )
    return resultado


