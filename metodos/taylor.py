import sympy as sp

from utilidades.funciones import (
    x,
    interpretar_funcion,
    evaluar_funcion
)

from utilidades.validaciones import (
    validar_numero,
    validar_entero
)

from metodos.errores import calcular_errores


def calcular_cota_error(funcion, centro, punto, grado):
    """
    Calcula la cota superior del error de Taylor
    mediante el residuo de Lagrange.
    """

    orden = grado + 1

    derivada = sp.diff(funcion, x, orden)

    if centro == punto:

        return {
            "derivada": derivada,
            "M": None,
            "cota_error": 0.0
        }

    intervalo = sp.Interval(
        min(centro, punto),
        max(centro, punto)
    )

    try:

        # Verificar continuidad de la derivada
        dominio = sp.calculus.util.continuous_domain(
            derivada, x, sp.S.Reals
        )

        if intervalo.is_subset(dominio) is not True:
            return {
                "derivada": derivada,
                "M": None,
                "cota_error": None
            }

        # Máximo del valor absoluto de la derivada
        maximo = sp.maximum(
            sp.Abs(derivada),
            x,
            intervalo
        )

        if (
            maximo.is_real is not True
            or maximo.is_finite is not True
        ):
            raise ValueError("Máximo no determinado.")

        M = float(maximo)

        cota = (
            M * abs(punto - centro) ** orden
            / int(sp.factorial(orden))
        )

        return {
            "derivada": derivada,
            "M": M,
            "cota_error": cota
        }

    except Exception:

        return {
            "derivada": derivada,
            "M": None,
            "cota_error": None
        }


def calcular_taylor(funcion_texto, centro, grado, punto):
    """
    Construye el polinomio de Taylor y calcula
    el valor aproximado y sus errores.
    """

    funcion = interpretar_funcion(funcion_texto)

    centro = validar_numero(centro, "Centro")
    punto = validar_numero(punto, "Punto")
    grado = validar_entero(grado, "Grado", 0)

    # Representación simbólica del centro
    centro_simbolico = sp.Rational(str(centro))

    polinomio = sp.Integer(0)

    pasos = []

    for k in range(grado + 1):

        # Derivada de orden k
        derivada = sp.diff(funcion, x, k)

        # Evaluar la derivada en el centro
        valor_derivada = derivada.subs(
            x, centro_simbolico
        )

        if (
            valor_derivada.is_real is not True
            or valor_derivada.is_finite is not True
        ):
            raise ValueError(
                f"La derivada de orden {k} no está "
                "definida en el centro."
            )

        factorial = sp.factorial(k)

        coeficiente = valor_derivada / factorial

        termino = (
            coeficiente * (x - centro_simbolico) ** k
        )

        polinomio += termino

        pasos.append({
            "orden": k,
            "derivada": derivada,
            "valor_derivada": valor_derivada,
            "factorial": factorial,
            "coeficiente": coeficiente,
            "termino": termino
        })

    polinomio_expandido = sp.expand(polinomio)

    # Evaluar función original y polinomio
    valor_exacto = evaluar_funcion(funcion, punto)

    valor_aproximado = evaluar_funcion(
        polinomio, punto
    )

    # Reutilizar el módulo de errores
    errores = calcular_errores(
        valor_exacto,
        valor_aproximado
    )

    # Calcular la cota del error
    residuo = calcular_cota_error(
        funcion,
        centro,
        punto,
        grado
    )

    return {
        "funcion": funcion,
        "centro": centro,
        "grado": grado,
        "punto": punto,
        "polinomio": polinomio,
        "polinomio_expandido": polinomio_expandido,
        "valor_exacto": valor_exacto,
        "valor_aproximado": valor_aproximado,
        "error_absoluto": errores["error_absoluto"],
        "error_relativo": errores["error_relativo"],
        "error_porcentual": errores["error_porcentual"],
        "derivada_residuo": residuo["derivada"],
        "M": residuo["M"],
        "cota_error": residuo["cota_error"],
        "pasos": pasos
    }