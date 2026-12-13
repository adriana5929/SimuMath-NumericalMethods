from utilidades.funciones import (
    interpretar_funcion,
    evaluar_funcion,
    derivar_funcion
)

from utilidades.validaciones import (
    validar_numero,
    validar_tolerancia,
    validar_entero
)


def calcular_newton_raphson(
    funcion_texto,
    p0,
    tolerancia=1e-5,
    max_iteraciones=100
):
    """
    Encuentra una raíz mediante el método
    de Newton-Raphson.
    """

    # Interpretar la función
    funcion = interpretar_funcion(funcion_texto)

    # Calcular la primera derivada
    derivada = derivar_funcion(funcion)

    # Validar los parámetros
    p0 = validar_numero(p0, "Aproximación inicial")

    tolerancia = validar_tolerancia(tolerancia)

    max_iteraciones = validar_entero(
        max_iteraciones,
        "Máximo de iteraciones",
        1
    )

    aproximacion_inicial = p0

    pasos = []

    convergencia = False

    mensaje = "No se alcanzó la tolerancia solicitada."

    p = p0
    fp = evaluar_funcion(funcion, p)

    error_absoluto = None

    for n in range(1, max_iteraciones + 1):

        # Evaluar la función
        fp0 = evaluar_funcion(funcion, p0)

        # Verificar si ya encontramos la raíz
        if fp0 == 0:

            p = p0
            fp = fp0
            error_absoluto = 0.0
            convergencia = True
            mensaje = "Se encontró una raíz."

            break

        # Evaluar la derivada
        dfp0 = evaluar_funcion(derivada, p0)

        # Evitar división entre cero
        if abs(dfp0) < 1e-14:

            mensaje = (
                "La derivada es cero o demasiado "
                "cercana a cero."
            )

            break

        # Fórmula de Newton-Raphson
        p = p0 - fp0 / dfp0

        # Validar la nueva aproximación
        p = validar_numero(p, "Nueva aproximación")

        # Evaluar la nueva aproximación
        fp = evaluar_funcion(funcion, p)

        # Calcular error absoluto aproximado
        error_absoluto = abs(p - p0)

        error_relativo = None
        error_porcentual = None

        if p != 0:

            error_relativo = (
                error_absoluto / abs(p)
            )

            error_porcentual = (
                error_relativo * 100
            )

        # Almacenar la iteración
        pasos.append({
            "iteracion": n,
            "p_anterior": p0,
            "f_p_anterior": fp0,
            "derivada_p_anterior": dfp0,
            "p": p,
            "fp": fp,
            "error_absoluto": error_absoluto,
            "error_relativo": error_relativo,
            "error_porcentual": error_porcentual
        })

        # Criterio de parada
        if fp == 0 or (
            error_absoluto <= tolerancia
            or abs(fp) <= tolerancia
        ):

            convergencia = True

            mensaje = (
                "Se alcanzó el criterio de parada."
            )

            break

        # Detectar estancamiento numérico
        if p == p0:

            mensaje = (
                "El método se estancó debido "
                "a la precisión numérica."
            )

            break

        # Actualizar aproximación
        p0 = p

    return {
        "funcion": funcion,
        "derivada": derivada,
        "aproximacion_inicial": aproximacion_inicial,
        "raiz": p,
        "valor_funcion": fp,
        "iteraciones": len(pasos),
        "error_absoluto": error_absoluto,
        "convergencia": convergencia,
        "mensaje": mensaje,
        "pasos": pasos
    }


