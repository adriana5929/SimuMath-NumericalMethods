import sympy as sp

from utilidades.funciones import (
    x,
    interpretar_funcion,
    evaluar_funcion
)

from utilidades.validaciones import (
    validar_numero,
    validar_nodos,
    validar_puntos
)

from metodos.errores import (
    calcular_errores,
    calcular_cota_interpolacion
)


def calcular_lagrange(
    nodos,
    punto,
    funcion_texto=None,
    valores=None
):
    """
    Construye el polinomio de interpolación
    de Lagrange.
    """

    nodos = validar_nodos(nodos)
    punto = validar_numero(punto, "Punto")

    funcion = None

    # Obtener los valores de y
    if funcion_texto is not None:

        funcion = interpretar_funcion(funcion_texto)

        valores = [
            evaluar_funcion(funcion, xi)
            for xi in nodos
        ]

    elif valores is None:

        raise ValueError(
            "Debe ingresar una función o valores de y."
        )

    nodos, valores = validar_puntos(nodos, valores)

    # Representación simbólica de los datos
    xs = [sp.Rational(str(v)) for v in nodos]
    ys = [sp.Rational(str(v)) for v in valores]

    cantidad = len(nodos)

    polinomio = sp.Integer(0)

    pasos = []

    # Construir cada polinomio base
    for i in range(cantidad):

        Li = sp.Integer(1)

        for j in range(cantidad):

            if i != j:

                Li *= (
                    (x - xs[j])
                    / (xs[i] - xs[j])
                )

        # Multiplicar por f(x_i)
        termino = ys[i] * Li

        # Sumar al polinomio
        polinomio += termino

        pasos.append({
            "indice": i,
            "xi": nodos[i],
            "yi": valores[i],
            "Li": Li,
            "Li_evaluado": evaluar_funcion(Li, punto),
            "termino": termino,
            "aporte": evaluar_funcion(termino, punto)
        })

    # Expandir el polinomio
    polinomio_expandido = sp.expand(polinomio)

    # Evaluar en el punto solicitado
    valor_aproximado = evaluar_funcion(
        polinomio,
        punto
    )

    valor_exacto = None

    # Inicializar los errores
    errores = {
        "error_absoluto": None,
        "error_relativo": None,
        "error_porcentual": None
    }

    # Inicializar el residuo de interpolación
    residuo = {
        "derivada": None,
        "orden": len(nodos),
        "intervalo": None,
        "intervalo_exacto": None,
        "producto": None,
        "producto_expresion": None,
        "factorial": None,
        "M": None,
        "M_expresion": None,
        "cota_error": None,
        "cota_expresion": None,
        "estimacion_M": None,
        "certificada": False,
        "caso_nodo": False,
        "diagnostico": None,
    }

    # Calcular errores si conocemos la función
    if funcion is not None:

        valor_exacto = evaluar_funcion(
            funcion,
            punto
        )

        errores = calcular_errores(
            valor_exacto,
            valor_aproximado
        )

        # Calcular la cota del error
        residuo = calcular_cota_interpolacion(
            funcion,
            nodos,
            punto
        )

    # Retornar todos los resultados
    return {
        "metodo": "Lagrange",
        "funcion": funcion,
        "nodos": nodos,
        "valores": valores,
        "grado": cantidad - 1,
        "punto": punto,
        "polinomio": polinomio,
        "polinomio_expandido": polinomio_expandido,
        "valor_exacto": valor_exacto,
        "valor_aproximado": valor_aproximado,
        "error_absoluto": errores["error_absoluto"],
        "error_relativo": errores["error_relativo"],
        "error_porcentual": errores["error_porcentual"],
        "derivada_residuo": residuo["derivada"],
        "intervalo_cota": residuo.get("intervalo"),
        "intervalo_cota_exacto": residuo.get("intervalo_exacto"),
        "producto_diferencias": residuo.get("producto"),
        "producto_diferencias_expresion": residuo.get("producto_expresion"),
        "factorial_cota": residuo.get("factorial"),
        "M": residuo["M"],
        "M_expresion": residuo.get("M_expresion"),
        "cota_error": residuo["cota_error"],
        "cota_expresion": residuo.get("cota_expresion"),
        "estimacion_M": residuo.get("estimacion_M"),
        "cota_certificada": residuo.get("certificada", False),
        "caso_nodo_cota": residuo.get("caso_nodo", False),
        "diagnostico_cota": residuo.get("diagnostico"),
        "extrapolacion": not min(nodos) <= punto <= max(nodos),
        "pasos": pasos
    }
