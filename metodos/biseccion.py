import math

from utilidades.funciones import (
    interpretar_funcion,
    evaluar_funcion
)

from utilidades.validaciones import (
    validar_intervalo,
    validar_tolerancia,
    validar_entero
)


def calcular_biseccion(
    funcion_texto,
    a,
    b,
    tolerancia=1e-5,
    max_iteraciones=100
):
    """
    Encuentra una raíz mediante el método de bisección.
    """

    # Interpretar la función matemática
    funcion = interpretar_funcion(funcion_texto)

    # Validar los datos de entrada
    a, b = validar_intervalo(a, b)

    tolerancia = validar_tolerancia(tolerancia)

    max_iteraciones = validar_entero(
        max_iteraciones,
        "Máximo de iteraciones",
        1
    )

    intervalo_inicial = (a, b)

    # Evaluar los extremos
    fa = evaluar_funcion(funcion, a)
    fb = evaluar_funcion(funcion, b)

    # Verificar si algún extremo es una raíz
    if fa == 0 or fb == 0:

        raiz = a if fa == 0 else b

        return {
            "funcion": funcion,
            "intervalo_inicial": intervalo_inicial,
            "raiz": raiz,
            "valor_funcion": 0.0,
            "iteraciones": 0,
            "cota_error": 0.0,
            "convergencia": True,
            "mensaje": "Se encontró una raíz en un extremo.",
            "pasos": []
        }

    # Verificar el cambio de signo
    if fa * fb > 0:
        raise ValueError(
            "La función debe tener signos diferentes "
            "en los extremos del intervalo."
        )

    # Número teórico de iteraciones necesarias
    iteraciones_teoricas = max(
        1,
        math.ceil(
            math.log2((b - a) / tolerancia)
        )
    )

    pasos = []

    p_anterior = None
    convergencia = False

    for n in range(1, max_iteraciones + 1):

        # Calcular el punto medio
        p = (a + b) / 2

        # Evaluar la función
        fp = evaluar_funcion(funcion, p)

        # Cota del error absoluto
        cota_error = (b - a) / 2

        # Errores entre iteraciones
        error_absoluto = None
        error_relativo = None
        error_porcentual = None

        if p_anterior is not None:

            error_absoluto = abs(p - p_anterior)

            if p != 0:

                error_relativo = (
                    error_absoluto / abs(p)
                )

                error_porcentual = (
                    error_relativo * 100
                )

        # Guardar los datos de la iteración
        pasos.append({
            "iteracion": n,
            "a": a,
            "b": b,
            "fa": fa,
            "fb": fb,
            "p": p,
            "fp": fp,
            "cota_error": cota_error,
            "error_absoluto": error_absoluto,
            "error_relativo": error_relativo,
            "error_porcentual": error_porcentual
        })

        # Criterio de parada
        if fp == 0 or cota_error <= tolerancia:

            convergencia = True

            if fp == 0:
                cota_error = 0.0

            break

        # Detectar límite de precisión numérica
        if p == a or p == b:
            break

        # Seleccionar el nuevo intervalo
        if fa * fp < 0:

            b = p
            fb = fp

        else:

            a = p
            fa = fp

        p_anterior = p

    # Mensaje final
    if convergencia:
        mensaje = "Se alcanzó el criterio de parada."
    else:
        mensaje = "No se alcanzó la tolerancia solicitada."

    return {
        "funcion": funcion,
        "intervalo_inicial": intervalo_inicial,
        "raiz": p,
        "valor_funcion": fp,
        "iteraciones": len(pasos),
        "iteraciones_teoricas": iteraciones_teoricas,
        "cota_error": cota_error,
        "convergencia": convergencia,
        "mensaje": mensaje,
        "pasos": pasos
    }