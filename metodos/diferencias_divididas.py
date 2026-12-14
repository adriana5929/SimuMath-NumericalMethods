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


def calcular_diferencias_divididas(
    nodos,
    punto,
    funcion_texto=None,
    valores=None
):
    """
    Construye el polinomio de interpolación
    de Newton mediante diferencias divididas.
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

    cantidad = len(nodos)

    # Crear una matriz de diferencias divididas
    tabla = [
        [None for j in range(cantidad)]
        for i in range(cantidad)
    ]

    # Llenar la primera columna
    for i in range(cantidad):

        tabla[i][0] = valores[i]

    pasos = []

    # Calcular las diferencias divididas
    for j in range(1, cantidad):

        for i in range(cantidad - j):

            numerador = (
                tabla[i + 1][j - 1]
                - tabla[i][j - 1]
            )

            denominador = nodos[i + j] - nodos[i]

            tabla[i][j] = numerador / denominador

            pasos.append({
                "orden": j,
                "fila": i,
                "numerador": numerador,
                "denominador": denominador,
                "resultado": tabla[i][j]
            })

    # Obtener los coeficientes de Newton
    coeficientes = tabla[0].copy()

    # Construir el polinomio
    polinomio = sp.Float(coeficientes[0])

    producto = sp.Integer(1)

    terminos = [{
        "orden": 0,
        "coeficiente": coeficientes[0],
        "termino": polinomio
    }]

    for i in range(1, cantidad):

        producto *= (
            x - sp.Rational(str(nodos[i - 1]))
        )

        termino = (
            sp.Float(coeficientes[i]) * producto
        )

        polinomio += termino

        terminos.append({
            "orden": i,
            "coeficiente": coeficientes[i],
            "termino": termino
        })

    # Expandir el polinomio
    polinomio_expandido = sp.expand(polinomio)

    # Evaluar el polinomio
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
        "metodo": "Diferencias divididas de Newton",
        "funcion": funcion,
        "nodos": nodos,
        "valores": valores,
        "grado": cantidad - 1,
        "punto": punto,
        "tabla": tabla,
        "coeficientes": coeficientes,
        "terminos": terminos,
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
