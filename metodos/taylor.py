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

from metodos.errores import (
    calcular_errores,
    calcular_maximo_absoluto_derivada,
    evaluar_simbolico_finito,
)


def calcular_cota_error(funcion, centro, punto, grado):
    """
    Calcula la cota superior del error de Taylor
    mediante el residuo de Lagrange.
    """

    orden = grado + 1
    derivada = sp.simplify(sp.diff(funcion, x, orden))
    centro_exacto = sp.Rational(str(centro))
    punto_exacto = sp.Rational(str(punto))
    inicio = min(centro_exacto, punto_exacto)
    fin = max(centro_exacto, punto_exacto)
    intervalo = sp.Interval(inicio, fin)
    factorial = sp.factorial(orden)
    desplazamiento = sp.Abs(punto_exacto - centro_exacto)

    resultado = {
        "derivada": derivada,
        "orden": orden,
        "intervalo": (float(inicio), float(fin)),
        "intervalo_exacto": intervalo,
        "factorial": factorial,
        "desplazamiento": float(desplazamiento),
        "desplazamiento_exacto": desplazamiento,
        "M": None,
        "M_expresion": None,
        "cota_error": None,
        "cota_expresion": None,
        "estimacion_M": None,
        "candidatos_M": None,
        "certificada": False,
        "caso_centro": desplazamiento == 0,
        "diagnostico": None,
    }

    if resultado["caso_centro"]:
        resultado.update({
            "cota_error": 0.0,
            "cota_expresion": sp.Integer(0),
            "certificada": True,
        })
        return resultado

    maximo = calcular_maximo_absoluto_derivada(
        derivada, intervalo
    )
    resultado.update({
        "M": maximo["M"],
        "M_expresion": maximo["M_expresion"],
        "estimacion_M": maximo["estimacion_M"],
        "candidatos_M": maximo["candidatos_M"],
        "certificada": maximo["certificada"],
        "diagnostico": maximo["diagnostico"],
    })
    if not maximo["certificada"]:
        return resultado

    cota_expresion = sp.simplify(
        maximo["M_expresion"] * desplazamiento ** orden / factorial
    )
    resultado.update({
        "cota_error": evaluar_simbolico_finito(cota_expresion),
        "cota_expresion": cota_expresion,
    })
    return resultado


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
        "intervalo_cota": residuo["intervalo"],
        "intervalo_cota_exacto": residuo["intervalo_exacto"],
        "factorial_cota": residuo["factorial"],
        "desplazamiento_cota": residuo["desplazamiento"],
        "desplazamiento_cota_exacto": residuo["desplazamiento_exacto"],
        "M": residuo["M"],
        "M_expresion": residuo["M_expresion"],
        "cota_error": residuo["cota_error"],
        "cota_expresion": residuo["cota_expresion"],
        "estimacion_M": residuo["estimacion_M"],
        "cota_certificada": residuo["certificada"],
        "candidatos_M": residuo["candidatos_M"],
        "caso_centro_cota": residuo["caso_centro"],
        "diagnostico_cota": residuo["diagnostico"],
        "pasos": pasos
    }
